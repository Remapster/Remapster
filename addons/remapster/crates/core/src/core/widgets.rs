//! Draws what lies on the game all the time: the minimap and the compass, with the menu and the edit mode over them.
use super::{Core, RANGE_LINE, act::desk, camera, draw_tiles, hand_over, heading, viewed};
use crate::{
    behaviour::{Turning, ZONE_KINDS},
    board::Shown,
    compass, cone,
    dots::Scene,
    draw::{self, DrawList, Rect, Tex, WHITE},
    input::Button,
    minimap::Layout,
    moving,
    paint::{Paint, quad},
    panel::part_name,
    parts::{Part, Shape},
    rooms::{self, Ground},
    scale::Scale,
    scan::{Sight, Tip},
    sheet::{Icon, Pictures, faint, weather_name},
    state::{Action, Layer, Snapshot},
    theme::Tint,
    tiles::Reach,
    tip::{nearest, note, note_half, say_who},
    view::View,
    widget::Widget,
    words::Word,
    zones,
};

impl Core {
    /// Makes what was drawn of the minimap weaker while the mouse is elsewhere.
    pub(super) fn fade(&mut self, passed: f32, now: &Snapshot, drawn: &mut [draw::Vertex]) {
        let m = &self.behaviour;
        let over = |l: &Layout| {
            now.mouse.is_some_and(|at| l.map_area().has(at) || l.items.iter().any(|item| item.area().has(at)))
        };
        let whole = !m.fades || !self.open.is_none() || self.menu.is_some() || self.layout.as_ref().is_some_and(over);
        let to = if whole { 1.0 } else { m.faded };
        self.strength += (to - self.strength) * (1.0 - (-FADE * passed).exp());
        if (self.strength - to).abs() < 0.004 {
            self.strength = to;
        }
        if self.strength < 1.0 {
            drawn.iter_mut().for_each(|v| v.color = faint(v.color, self.strength));
        }
    }

    /// How strong the paper under the minimap's tiles is. As that shows through a faint tile, it goes away first.
    pub(super) fn under(&self) -> f32 {
        let faded = self.behaviour.faded;
        if self.strength < 1.0 { (self.strength - faded) / (1.0 - faded).max(0.01) } else { 1.0 }
    }

    /// The edit mode, or the menu of the minimap's layers.
    pub(super) fn over_widgets(&mut self, now: &Snapshot, list: &mut DrawList) {
        let Some(Layout { scale, screen: clip, .. }) = self.layout else { return };
        if let Some(edit) = self.open.edit() {
            self.hits.buttons.clear();
            let Some(sheet) = &self.sheets.ready[Widget::Fullmap] else { return };
            let mut p = Pictures { list, clip, sheet };
            let desk = desk(self.laid(), &self.layout, &self.strip);
            let window = Scale::new(clip.h, self.sheets.sizes[Widget::Fullmap]).ui();
            edit.draw(&mut p, &self.themes[Widget::Fullmap], desk, (window, clip), now.mouse, &mut self.hits);
        } else if let (Some(menu), Some(sheet)) = (&self.menu, &self.sheets.ready[Widget::Minimap]) {
            let mut p = Pictures { list, clip, sheet };
            menu.draw(&mut p, &self.themes[Widget::Minimap], scale, clip, now.mouse, &mut self.hits);
        }
    }

    /// The mouse, when it points at what lies on the game and not at something over that.
    fn pointing(&self, now: &Snapshot) -> Option<[f32; 2]> {
        let covered = |at: &[f32; 2]| self.open.panel().is_some_and(|p| p.has(*at));
        now.mouse.filter(|at| self.open.edit().is_none() && self.menu.is_none() && !covered(at))
    }

    /// The name of the button that is under the mouse.
    pub(super) fn say_button(&self, now: &Snapshot, list: &mut DrawList) {
        let Some(layout) = &self.layout else { return };
        let (scale, clip) = (layout.scale, layout.screen);
        let (Some(sheet), theme) = (&self.sheets.ready[Widget::Minimap], &self.themes[Widget::Minimap]) else { return };
        let mut p = Pictures { list, clip, sheet };
        let mouse = self.pointing(now).filter(|_| self.home().is_some());
        let Some(item) = mouse.and_then(|at| layout.items.iter().rfind(|i| i.area().has(at))) else { return };
        let word = match (item.part, now.time, now.weather) {
            (Part::Position | Part::Clock, ..) | (Part::Day, None, _) | (Part::Weather, _, None) => return,
            (Part::Day, Some(time), _) => Word::of_day(time.day),
            (Part::Weather, _, Some(weather)) => weather_name(weather),
            (Part::Lock, ..) if self.behaviour.locked => Word::DoUnlock,
            (part, ..) => part_name(part),
        };
        let half = note_half(&p, word, scale);
        let (edge, away) = (half[0] + 4.0 * scale, item.half[1] + half[1] + 5.0 * scale);
        let y = item.middle[1] + if item.middle[1] > away + half[1] { -away } else { away };
        let x = item.middle[0].min(clip.w - edge).max(edge);
        note(&mut p, word, [x, y].map(f32::round), half, theme.text.size.tips * scale);
    }

    pub(super) fn compass(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
        let mouse = self.pointing(now);
        let (Some(strip), Some(sheet)) = (&self.strip, &self.sheets.ready[Widget::Compass]) else { return };
        // It has no pictures while it is off, nor right after somebody switched it on.
        if !self.shows(Widget::Compass) || sheet.places.is_empty() {
            return;
        }
        let theme = &self.themes[Widget::Compass];
        let around = compass::Around {
            now,
            camera: camera(now),
            map: self.floor.id(),
            dots: &self.dots,
            scan: &self.scan,
            clock: self.clock,
            behaviour: &self.behaviour,
        };
        let mut p = Pictures { list, clip: strip.screen, sheet };
        self.compass.draw(&mut p, theme, strip, &around, passed);
        // Under a menu of the game the bar is faint, and a name would not be.
        if let Some(tip) = mouse.filter(|_| !now.menu_open).and_then(|at| self.compass.at(strip, at)) {
            // Beside the bar, so that it covers nobody.
            let [_, middle] = strip.all.middle();
            say_who(&mut p, theme, strip.scale, strip.all.h / 2.0, Tip { at: [tip.at[0], middle], ..tip });
        }
        if let Some(one) = self.compass.met().filter(|_| self.behaviour.tracking_continuity) {
            self.scan.arrive(self.clock);
            self.dots.follow(one);
        }
    }

    pub(super) fn minimap(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
        let (home, mouse) = (self.home(), self.pointing(now));
        if let Some(kind) = home.and_then(|id| self.index.zones.get(&id.zone)).map(|zone| {
            // Whatever else the pack may say is taken for the open world.
            ZONE_KINDS.iter().position(|name| *name == zone.kind).unwrap_or(1)
        }) && self.zoom_for != Some(kind)
        {
            let zoom = &self.behaviour.zoom;
            self.zoom.limit(zoom.min, zoom.max);
            self.zoom.jump(zoom.start[kind]);
            self.zoom_for = Some(kind);
        }
        let zoom = self.zoom.advance(passed);
        let under = self.under();
        let Some(id) = home else {
            self.tiles.stop();
            return;
        };
        let look = self.look_of(id.zone, Widget::Minimap);
        self.want_names((id.zone, Some(id.map)), false);
        let (Some(layout), theme) = (&self.layout, &self.themes[Widget::Minimap]) else { return };
        let map = &self.index.zones[&id.zone].maps[&id.map];
        let Some(at) = map.place(now.at) else { return };

        let (heading, m) = (heading(now), &self.behaviour);
        let turn = match m.turns {
            Turning::North => 0.0,
            Turning::You => -heading,
            Turning::Camera => -camera(now),
        };
        let view = View::new(at, layout.view.middle(), zoom * layout.screen_scale, turn);
        self.tiles.look_home(viewed(id, look, false, &view, Reach::Round(layout.reach)), &mut list.uploads);
        // Without the mask there is no telling where the map ends.
        let (Some(sheet), Some([mask, frame])) = (&self.sheets.ready[Widget::Minimap], self.sheets.around(layout.view))
        else {
            return;
        };

        let whole = Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 };
        let clip = layout.view.and(layout.screen);
        if !(self.papered(Widget::Minimap) && self.paper.draw(list, clip, &view, Some(mask), under)) {
            // The mask itself in the paper's colour is a piece of paper of the view's shape.
            let color = faint(theme.colour(Tint::Paper).premultiplied(), under);
            quad(list, clip, mask.corners(), Paint { tex: Tex::Mask, part: whole, color, mask: None });
        }
        if let Some(data) = self.names.data_of(id) {
            self.marks.see(id, data, &self.index);
            self.moving.see(id, data);
        }
        let (tiles, height, scale) = (&self.tiles, Some(now.at.height), layout.screen_scale);
        let seen = self.seen_of(id);
        let mut parts = moving::On { list, clip, view: &view, map, tiles, mask: Some(mask), height, scale, seen };
        if let Some(seen) = seen {
            let paper = self.papered(Widget::Minimap).then_some(&self.paper);
            rooms::draw(&mut parts, seen, &Ground::new(paper, theme, sheet, self.strength));
        } else {
            draw_tiles(parts.list, clip, tiles, &view, Some(mask));
        }
        let of = self.pictures_of(self.pins_of[Widget::Minimap]);
        self.moving.draw(parts, id, None, self.clock, of, theme);
        let layers = self.behaviour.layers.minimap;
        let wanted = layers.has(Layer::Pins).then_some((id, false));
        self.pins.want(wanted, of, theme, layout.scale);
        let dot = theme.sizes.dots * layout.scale;
        let scene = Scene { view: &view, id, map, layers, target: now.target, height: now.at.height };
        let holds = |at| layout.holds(at, dot / 2.0);
        if self.behaviour.tracking_continuity {
            hand_over(&mut self.scan, &mut self.dots, &scene, self.clock, holds);
        }
        let sight =
            Sight { scene: &scene, dots: &self.dots, clock: self.clock, half: dot / 2.0, here: true, ends: false };
        let (range, width) = (theme.map_colour(Tint::Scan).premultiplied(), RANGE_LINE * layout.scale);
        let mut on_map = Pictures { list, clip, sheet };
        cone::draw(&mut on_map, theme, layout.scale, m, now, &scene, Some(mask));
        self.scan.draw_range(&mut on_map, &sight, range, width, Some(mask));
        let mut picture = Pictures { list, clip: layout.screen, sheet };
        self.marks.draw(&mut picture, &view, id, layers, mask, |at, half| layout.holds(at, half));
        let mouse = mouse.filter(|at| holds(*at) && !layout.items.iter().any(|item| item.area().has(*at)));
        let found = self.scan.draw_found(&mut picture, &sight, holds, mouse, None);
        self.dots.draw(&mut picture, &scene, false, holds);
        if layers.has(Layer::Pins) {
            let shown = Shown { view: &view, id, map };
            self.pins.draw(picture.list, layout.screen, shown, |at, half| layout.holds(at, half));
        }
        self.dots.draw(&mut picture, &scene, true, holds);
        picture.icon(Icon::Arrow, view.middle, heading + turn, WHITE);
        let paint = Paint { tex: Tex::Frame, part: whole, color: WHITE, mask: None };
        quad(picture.list, layout.screen, frame.corners(), paint);
        if picture.sheet.game.is_some() && theme.place.shape == Shape::Square {
            picture.game_frame(layout.view, WHITE);
        }
        let north = layout.north.map(|size| layout.north_spot(turn, size));
        self.dots.draw_edges(&mut picture, &scene, layout, dot, north);
        let tracked = self.scan.draw_tracked(&mut picture, &sight, holds, mouse, None, Some((layout, north)));
        // Nothing here takes a click, so the name comes a little before the mouse is on the dot.
        let on_dot = mouse.and_then(|at| self.dots.at(&scene, at, dot)).filter(|(.., at, _)| holds(*at));
        let on_dot = on_dot.map(|(name, _, at, _)| Tip { at, name, level: 0 });
        if let Some(north) = north {
            picture.icon(Icon::NorthPoint, north, turn, WHITE);
            picture.icon(Icon::North, north, 0.0, WHITE);
        }
        let size = theme.text.size.position * layout.scale;
        for item in &layout.items {
            let middle = item.middle;
            let mut button = |icon: Icon, does: Action| {
                picture.icon(icon, middle, 0.0, WHITE);
                self.hits.buttons.push(Button { does, area: item.area() });
            };
            match item.part {
                Part::ZoomIn => button(Icon::ZoomIn, Action::ZoomIn),
                Part::ZoomOut => button(Icon::ZoomOut, Action::ZoomOut),
                Part::Lock => button(if m.locked { Icon::Lock } else { Icon::Unlocked }, Action::ToggleLock),
                Part::Full => button(Icon::Expand, Action::ToggleFull),
                Part::Layers => button(Icon::Layers, Action::OpenLayers),
                Part::Settings => button(Icon::Settings, Action::Settings),
                Part::North => {}
                Part::Position => {
                    if let Some(cell) = zones::cell(map, now.at) {
                        picture.pill(item.area(), WHITE);
                        picture.position(middle, size, cell);
                    }
                }
                Part::Clock => {
                    if let Some(time) = now.time {
                        picture.pill(item.area(), WHITE);
                        picture.clock(time, middle, size);
                    }
                }
                Part::Day => {
                    if let Some(time) = now.time {
                        picture.pill(item.area(), WHITE);
                        picture.day(time, middle);
                    }
                }
                Part::Weather => now.weather.into_iter().for_each(|w| picture.weather(w, middle)),
            }
        }
        if let Some(tip) = nearest([tracked, found, on_dot], mouse) {
            say_who(&mut picture, theme, layout.scale, dot, tip);
        }
        self.hits.ours = (!m.locked).then(|| layout.map_area());
    }
}

/// How fast the minimap fades, per second.
const FADE: f32 = 8.0;
