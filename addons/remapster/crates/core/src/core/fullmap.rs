//! Draws the full map, and says what is under a right click there.
use super::{Core, RANGE_LINE, draw_tiles, hand_over, heading, viewed};
use crate::{
    board::Shown,
    cone,
    dots::Scene,
    draw::{DrawList, Rect, WHITE},
    full::Pointer,
    input::Area,
    list,
    menu::{self, Menu, Thing},
    moving, pack,
    pin_window::Around,
    rooms::{self, Ground},
    scan::{Sight, Tip},
    sheet::{Icon, Pictures},
    state::{Action, Cell, Hold, Layer, Snapshot},
    theme::Tint,
    tip::{nearest, say_box, say_who},
    title,
    widget::Widget,
    window::Content,
    work::MapId,
    zones,
};

impl Core {
    /// The menu for what is here on the full map, if that shows and nothing of the window lies over it.
    pub(super) fn menu_at(&self, at: [f32; 2]) -> Option<Menu> {
        let (id, view) = self.full.shown().filter(|_| self.full_visible())?;
        let window = self.window.as_ref().filter(|w| w.open_map(at, &view))?;
        let layers = self.behaviour.layers.full;
        let around = |[x, y]: [f32; 2], side: f32| Rect { x: x - side / 2.0, y: y - side / 2.0, w: side, h: side };

        // The dots lie on top of the rest.
        let map = &self.index.zones.get(&id.zone)?.maps.get(&id.map)?;
        let scene = Scene { view: &view, id, map, layers, target: self.target, height: 0.0 };
        let dot = self.themes[Widget::Fullmap].sizes.dots * window.scale;
        let dot = self.dots.at(&scene, at, dot).filter(|_| self.map_drawn && self.home() == Some(id));
        // What lies on top counts: the party and the target, then the pins, then the rest.
        let pin =
            self.pins.at(Shown { view: &view, id, map }, at).filter(|_| layers.has(Layer::Pins) && self.map_drawn);
        let dot = dot.filter(|(.., ours)| *ours || pin.is_none());
        let found = self.names.labels.at(&view, window.map, at).filter(|_| self.map_drawn);
        let (thing, title, over, place) = if let Some((name, watched, on, _)) = dot {
            let over = around(on, 2.0 * self.themes[Widget::Fullmap].sizes.dots * window.scale);
            (Thing::Dot(name, watched), name.text(), over, view.units(on))
        } else if let Some((number, on)) = pin {
            let title = self.pins.get(number).map(|pin| pin.name.clone()).unwrap_or_default();
            (
                Thing::Pin(number),
                title,
                around(on, self.themes[Widget::Fullmap].sizes.pins * window.scale),
                view.units(on),
            )
        } else if let Some(found) = found {
            let to = found.does.and_then(|does| match does {
                Action::GoZone(zone) => self.first_map(zone),
                Action::Go(map) => Some(map).filter(|m| self.can_draw(*m)),
                _ => None,
            });
            let thing = match (found.does, found.layer) {
                (None, Some(layer)) => Thing::Marker(layer),
                (does, _) => Thing::Exit(does.filter(|_| to.is_some_and(|to| to != id))),
            };
            (thing, found.title, found.covers, found.at)
        } else {
            (Thing::Map, String::new(), around(at, 0.0), view.units(at))
        };
        let pins = match (self.pins.good(), self.pins.has_room(id)) {
            (false, _) => menu::Pins::Closed,
            (true, false) => menu::Pins::Full,
            (true, true) => menu::Pins::Room,
        };
        let route = self.index.has_route(id);
        let now = menu::MenuState { layers, route, turns: self.behaviour.turns, locked: self.behaviour.locked, pins };
        Some(Menu::new(&self.themes[Widget::Fullmap].entries, &now, id, thing, title, over, place))
    }

    pub(super) fn full_map(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
        if let Some(at) = now.mouse {
            self.drag_window(at, Some(now.number));
        }
        let home = self.home();
        let Some(window) = &self.window else { return };
        let of = |id: MapId| self.index.zones.get(&id.zone)?.maps.get(&id.map);
        let player = home.map(|id| (id, of(id).and_then(|map| map.place(now.at))));
        let pointer = Pointer { at: now.mouse, number: now.number };
        let there = |id| of(id).filter(|_| !self.broken.contains(&id)).map(|map| map.drawn.unwrap_or(pack::SHEET));
        let shown = self.full.frame(passed, window, player, pointer, there);

        // Another map took the place of the one that it was opened on.
        self.menu.take_if(|menu| shown.is_none_or(|(id, _)| Some(id) != menu.map));
        // While it is open nothing but the menu can be clicked.
        if self.edited().map(|pin| pin.map) != shown.map(|(id, _)| id) {
            self.pins.window = None;
        }
        if let Some(at) = now.mouse {
            self.drag_pin(at, Some(now.number));
        }
        let on_window = |at: &[f32; 2]| {
            self.open.panel().is_some_and(|panel| panel.has(*at))
                || self.pins.window.as_ref().is_some_and(|w| w.has(*at))
        };
        let subject = shown.map_or((now.zone, None), |(id, _)| (id.zone, Some(id.map)));
        // So does a list, which marks what shows.
        self.list.take_if(|list| list.subject != subject);
        let free = self.menu.is_none() && self.list.is_none();
        // The other parts of the title can be clicked while a list is open.
        let on_title = now.mouse.filter(|at| self.menu.is_none() && !on_window(at) && !self.grabs());
        let mouse = now.mouse.filter(|at| free && !on_window(at));

        let look = self.look_of(subject.0, Widget::Fullmap);
        self.want_names(subject, true);
        let (Some(window), theme) = (&self.window, &self.themes[Widget::Fullmap]) else { return };
        let of = |id: MapId| self.index.zones.get(&id.zone)?.maps.get(&id.map);
        let layers = self.behaviour.layers.full;
        let has_route = shown.as_ref().is_some_and(|(id, _)| self.index.has_route(*id));
        let route = has_route && layers.has(Layer::Route);
        match &shown {
            Some((id, view)) => self.tiles.look(viewed(*id, look, route, view, window.reach()), &mut list.uploads),
            None => self.tiles.stop(),
        }
        let with_pins = layers.has(Layer::Pins);
        let pins_of = self.pins_of[Widget::Fullmap];
        let wanted = shown.as_ref().map(|(id, _)| (*id, true)).filter(|_| with_pins);
        let pictures = self.pictures_of(pins_of);
        self.pins.want(wanted, pictures, theme, window.scale);
        self.names.labels.show(layers);
        self.map_drawn = false;
        let Some(sheet) = &self.sheets.ready[Widget::Fullmap] else { return };

        let (mut on_map, mut tip) = (None, None);
        let dot = theme.sizes.dots * window.scale;
        let mut picture = Pictures { list, clip: window.map, sheet };
        // Without a map just a sheet of it.
        let view = shown.as_ref().map_or_else(|| window.sheet(), |(_, view)| *view);
        let papered = self.papered(Widget::Fullmap) && self.paper.draw(picture.list, window.map, &view, None, 1.0);
        if !papered {
            window.ground(&mut picture);
        }
        // Without the first tile the rest would lie on an empty sheet.
        if let Some((id, view)) = &shown
            && self.tiles.cells.iter().any(|c| self.tiles.picture(*c).is_some())
        {
            self.map_drawn = true;
            let map = &self.index.zones[&id.zone].maps[&id.map];
            // A ship can come from beyond the sheet, where the window has something else.
            let ([x, y], side) = (view.place([0.0; 2]), pack::UNITS * view.pixels_per_unit);
            let (clip, tiles) = (window.map.and(Rect { x, y, w: side, h: side }), &self.tiles);
            let (height, scale) = (player.filter(|(home, _)| home == id).map(|_| now.at.height), window.screen_scale);
            let seen = self.seen_of(*id);
            let mut parts = moving::On { list: picture.list, clip, view, map, tiles, mask: None, height, scale, seen };
            if let Some(seen) = seen {
                let paper = papered.then_some(&self.paper);
                rooms::draw(&mut parts, seen, &Ground::new(paper, theme, sheet, 1.0));
            } else {
                draw_tiles(parts.list, window.map, tiles, view, None);
            }
            window.grid(&mut picture, view, papered);
            let parts = moving::On { list: picture.list, clip, view, map, tiles, mask: None, height, scale, seen };
            self.moving.draw(parts, *id, self.names.data_of(*id), self.clock, pictures, theme);
            window.beside(&mut picture, view);
            window.shade(&mut picture);
            let here = player.filter(|(home, _)| home == id);
            let scene = Scene { view, id: *id, map, layers, target: now.target, height: now.at.height };
            if here.is_some() && self.behaviour.tracking_continuity {
                hand_over(&mut self.scan, &mut self.dots, &scene, self.clock, |at| window.open_map(at, view));
            }
            let (dots, here_too) = (&self.dots, here.is_some());
            let ends = self.behaviour.tracking_continuity;
            let sight = Sight { scene: &scene, dots, clock: self.clock, half: dot / 2.0, here: here_too, ends };
            let (range, width) = (theme.map_colour(Tint::Scan).premultiplied(), RANGE_LINE * window.scale);
            if here_too {
                cone::draw(&mut picture, theme, window.scale, &self.behaviour, now, &scene, None);
            }
            self.scan.draw_range(&mut picture, &sight, range, width, None);
            let held = self.grabs() || self.pins.window.as_ref().is_some_and(|w| w.held.is_some());
            on_map = mouse.filter(|m| !held && window.open_map(*m, view));
            self.names.labels.draw(list, view, window.map, on_map, &mut self.hits.buttons);
            window.cut(&mut self.hits.buttons, view);
            let mut picture = Pictures { list, clip: window.map, sheet };
            let (near, buttons) = (|at| window.near_map(at), &mut self.hits.buttons);
            let found = self.scan.draw_found(&mut picture, &sight, near, on_map, Some(&mut *buttons));
            if here_too {
                self.dots.draw(&mut picture, &scene, false, near);
            }
            if with_pins {
                let on = Shown { view, id: *id, map };
                self.pins.place_names(&self.names.labels, on, theme, window.scale);
                self.pins.draw_names(picture.list, window.map, on, theme, window.scale);
                self.pins.draw(picture.list, window.map, on, |at, _| window.near_map(at));
            }
            if here_too {
                self.dots.draw(&mut picture, &scene, true, near);
            }
            let tracked = self.scan.draw_tracked(&mut picture, &sight, near, on_map, Some(&mut *buttons), None);
            // A pin lies over those who are not ours.
            let pin = |at| with_pins && self.pins.at(Shown { view, id: *id, map }, at).is_some();
            let on_dot = on_map.filter(|_| here_too).and_then(|at| {
                let (name, _, on, ours) = self.dots.at(&scene, at, 0.75 * dot)?;
                (ours || !pin(at)).then_some(Tip { at: on, name, level: 0 })
            });
            tip = nearest([tracked, found, on_dot], on_map);
            // Nor does one of these take a click from what lies over the map.
            buttons.retain(|b| {
                !matches!(b.does, Action::Track(_) | Action::Ring(_)) || window.open_map(b.area.middle, view)
            });
            if let Some((_, Some(at))) = here {
                picture.icon(Icon::Arrow, view.place(at), heading(now), WHITE);
            }
            let you = here.and_then(|_| zones::cell(of(*id)?, now.at));
            let over = mouse.filter(|m| window.open_map(*m, view)).and_then(|m| Cell::of(view.units(m)));
            window.ruler(&mut picture, view, [over, you]);
        } else {
            if let Some((_, view)) = &shown {
                window.beside(&mut picture, view);
            }
            window.shade(&mut picture);
        }
        let map = shown.map(|(id, _)| id);
        let content = Content {
            full: &self.full,
            map,
            mouse,
            layers,
            route: has_route,
            scan: self.ready(),
            held: self.held.map(|h| h.side),
        };
        window.draw(list, sheet, &content, &mut self.hits);
        let (start, clip) = window.title();
        let title = self.names.title(subject).and_then(|(title, texts, whole)| {
            let open = self.list.as_ref().map(|list| list.of);
            let on = title::On { sheet, clip, theme, scale: window.scale, start, open, mouse: on_title };
            title.draw(list, &on, texts, whole, &mut self.hits)
        });
        let on_edge = mouse.filter(|_| !self.full.holding());
        let mut p = Pictures { list, clip: window.all, sheet };
        window.draw_grabs(&mut p, on_edge, self.held.map(|h| h.side), &self.hits);
        let pins = shown.as_ref().filter(|_| with_pins && self.map_drawn);
        let pins = pins.and_then(|(id, view)| Some(Shown { view, id: *id, map: of(*id)? }));
        if let (Some((_, view)), Some(mouse)) = (&shown, on_map) {
            let mut p = Pictures { list, clip: window.map, sheet };
            let pin = pins.filter(|_| tip.is_none()).and_then(|on| self.pins.at(on, mouse).zip(Some(on)));
            match (tip, pin) {
                (Some(tip), _) => say_who(&mut p, theme, window.scale, dot, tip),
                (None, Some((_, on))) => {
                    if let Some((name, at)) = self.pins.tip(on, mouse) {
                        let (half, width) = (theme.sizes.pins * window.scale / 2.0, p.written(name));
                        let start = say_box(&mut p, theme, window.scale, half, at, width);
                        p.write(name, start, theme.colour(Tint::Text).premultiplied());
                    }
                }
                (None, None) => self.names.labels.draw_tip(list, Some(sheet), view, window.map, mouse),
            }
        }
        // Out of the way of the pins that it has to look at.
        let mut edited = self.pins.window.take();
        let from = list.vertices.len();
        if let (Some(on), Some(edited)) = (pins, &mut edited)
            && let Some(pin) = self.pins.get(edited.pin)
            && let Some(at) = on.map.place(pin.world())
        {
            let side = theme.sizes.pins * window.scale;
            let [x, y] = on.view.place(at);
            let over = Rect { x: x - side / 2.0, y: y - side / 2.0, w: side, h: side };
            // It can be dragged wherever it shows, whatever lies under it.
            if window.open_map([x, y], on.view) {
                let seen = over.and(window.map);
                self.hits.buttons.retain(|b| {
                    let both = b.area.rect().and(seen);
                    !matches!(b.does, Action::Go(_) | Action::GoZone(_) | Action::Track(_) | Action::Ring(_))
                        || both.w * both.h == 0.0
                });
                self.hits.holds.push((Hold::Pin, Area::of(seen)));
            }
            let mouse = now.mouse.filter(|_| free && !self.grabs() && edited.held.is_none());
            let around = Around {
                scale: window.scale,
                within: if window.frame.is_some() { window.around } else { window.map },
                over,
                mouse,
                clock: self.clock,
            };
            let mut picture = Pictures { list, clip: window.around, sheet };
            // Its symbols lie on the usual paper in every zone.
            let theme = &self.sheets.worn[Widget::Fullmap].theme;
            edited.draw(&mut picture, &self.pins, pin, theme, &around, &mut self.hits);
        }
        self.pins.window = edited;
        if let Some(menu) = &self.menu {
            let mut picture = Pictures { list, clip: window.around, sheet };
            menu.draw(&mut picture, theme, window.scale, window.around, now.mouse, &mut self.hits);
        }
        if let Some(open) = &mut self.list {
            if let Some(at) = now.mouse {
                open.drag(at, Some(now.number));
            }
            let (within, up) = window.lists();
            let place =
                list::Place { theme, scale: window.scale, over: title.unwrap_or(Rect { w: 0.0, ..clip }), within, up };
            open.draw(&mut Pictures { list, clip: window.all, sheet }, &place, now.mouse, &mut self.hits);
        }
        // Whoever types has to see it. The map stays under the game's menu.
        if self.pins.window.is_some() {
            list.over_from(from);
            self.hits.over_games = [self.hits.panel, self.hits.menu];
        }
    }
}
