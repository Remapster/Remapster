//! What somebody asks for: every `Action`, and what is dragged and typed.
use super::Core;
use crate::{
    compass::Strip,
    edit::{Desk, Edit},
    frame,
    input::Typed,
    list::List,
    menu::Menu,
    minimap::Layout,
    pack,
    parts::{HEIGHTS, Part, SIZES, Shape, WIDTHS},
    pin_window::{After, Field},
    pins::Pin,
    scale,
    scan::Ready,
    settings::Settings,
    state::{self, Action, Choose, Hold, Layer, Tab},
    title,
    widget::Widget,
    work::MapId,
};
use std::ops::RangeInclusive;

impl Core {
    pub fn act(&mut self, action: Action) {
        let in_front = self.full_visible();
        // Whatever somebody asks for closes the menu, and the name of a pin is as it was typed. The wheel changes nothing there.
        let (menu, list) = (self.menu.take(), self.list.take());
        if !matches!(action, Action::PinName | Action::ZoomAt { .. })
            && let Some(window) = &mut self.pins.window
        {
            window.field = None;
        }
        // Nothing is held twice, also when the launcher lost the release of the button.
        if matches!(action, Action::Hold(..)) {
            self.end_hold();
            self.full.let_go();
            self.pins.window.iter_mut().for_each(|w| w.held = None);
        }
        match action {
            // Its own scrolling leaves a list open.
            Action::Scroll { .. } | Action::Hold(Hold::List, _) => {
                self.list = list;
                if let Some(list) = &mut self.list {
                    match action {
                        Action::Scroll { down } => list.scroll(down),
                        Action::Hold(_, at) => list.hold(at, self.number),
                        _ => {}
                    }
                }
            }
            Action::Drop(at) if list.as_ref().is_some_and(List::holding) => {
                self.list = list;
                self.list.iter_mut().for_each(|list| list.drop(at));
            }
            // The same button closes it.
            Action::List(of) => {
                if !list.is_some_and(|list| title::is_same(list.of, of)) {
                    self.show_list(of);
                }
            }
            Action::OpenMenu(at) => {
                self.menu = self.menu_at(at);
                self.opened += 1;
            }
            Action::CloseMenu | Action::Copy(_) | Action::Nothing => {}
            Action::Escape if menu.is_some() || list.is_some() => {}
            Action::Escape if self.open.edit().is_some() => self.open.close(),
            Action::Escape if self.pins.window.is_some() => self.pins.window = None,
            Action::Escape if !self.open.is_none() => self.open.close(),
            Action::Escape if !self.full.pinned() => self.full.close(),
            Action::Escape => {}
            Action::Details => {
                self.menu = menu.and_then(Menu::details);
                self.opened += 1;
            }
            Action::CentreOn(units) => self.full.centre_on(units),
            Action::ZoomIn | Action::ZoomOut if in_front => self.full.zoom(action == Action::ZoomIn),
            Action::ZoomIn | Action::ZoomOut => {
                self.zoom.step(action == Action::ZoomIn);
                self.keep_zoom();
            }
            Action::ZoomAt { closer, at } => self.full.zoom_at(closer, at),
            Action::Turn(to) => {
                self.change(|own, now| own.turns = Some(to.unwrap_or(now.behaviour.turns.next(true))));
            }
            Action::ToggleRooms => self.change(|own, now| own.rooms = Some(!now.behaviour.rooms)),
            Action::ToggleCone => self.change(|own, now| own.cone = Some(!now.behaviour.cone)),
            Action::ConeFrom(from) => self.change(|own, _| own.cone_from = Some(from)),
            Action::ToggleLock => self.change(|own, now| own.locked = Some(!now.behaviour.locked)),
            Action::Show(show) => self.hidden = !show,
            Action::OnTop(on) => self.change(|own, _| own.over = Some(on)),
            Action::ToggleOver => self.change(|own, now| own.over = Some(!now.behaviour.over)),
            Action::ToggleFade => self.change(|own, now| own.fades = Some(!now.behaviour.fades)),
            Action::TogglePaper => self.change(|own, now| own.paper = Some(!now.behaviour.paper)),
            Action::ToggleContinuity => {
                self.change(|own, now| own.tracking_continuity = Some(!now.behaviour.tracking_continuity));
                // With the setting off a click would not take it away.
                self.dots.unring();
            }
            Action::ToggleHideCompass => self.toggle_hide_compass(),
            Action::ToggleWidget(widget) => {
                self.change(|own, now| {
                    let b = now.behaviour;
                    let on = [b.minimap, true, b.compass][widget as usize];
                    own.on[widget] = widget.stays().then_some(!on);
                });
                if !self.any_stays() && self.open.edit().is_some() {
                    self.open.close();
                }
            }
            Action::ToggleByHeight => self.change(|own, now| own.by_height = Some(!now.behaviour.by_height)),
            Action::ToggleByDistance => self.change(|own, now| own.by_distance = Some(!now.behaviour.by_distance)),
            Action::Wide(larger) => {
                // Never wider than the screen, where another step would show nothing.
                let most = self
                    .strip
                    .as_ref()
                    .map_or(f32::MAX, |s| s.screen.w / s.scale)
                    .clamp(*WIDTHS.start(), *WIDTHS.end());
                self.change(|own, now| {
                    let width = now.compass.place.width.min(most);
                    own.stands[Widget::Compass].size = Some(stepped(width, 20.0, larger, *WIDTHS.start()..=most));
                });
            }
            Action::High(larger) => self.change(|own, now| {
                own.stands[Widget::Compass].high = Some(stepped(now.compass.place.height, 2.0, larger, HEIGHTS));
            }),
            Action::Interface(larger) => {
                let least = scale::least(self.screen[1] as f32);
                let size = stepped(self.size(), scale::STEP, larger, least..=*scale::SIZES.end());
                self.change(|own, _| own.interface = Some(size));
            }
            Action::InterfaceTo(size) => self.interface_to(size.map(f32::from)),
            Action::ToggleShape => self.change(|own, now| {
                let shape = if now.minimap.place.shape == Shape::Circle { Shape::Square } else { Shape::Circle };
                own.buttons.entry(now.of).or_default().shape = Some(shape);
            }),
            Action::Size(larger) => self.change(|own, now| {
                own.stands[Widget::Minimap].size = Some(stepped(now.minimap.place.size, 10.0, larger, SIZES));
            }),
            Action::TogglePart(part) => self.change(|own, now| {
                own.shows[part as usize] = Some(now.minimap.spot(part).is_none());
            }),
            Action::NextTheme(widget, on) => self.next_theme(widget, on),
            Action::UseTheme(widget, package, pack) => self.use_theme(widget, package, pack),
            Action::Themes => self.chat = Some(self.about_themes()),
            Action::ZipTheme(name) => self.zip = (self.zip.0 + 1, name),
            Action::Reset | Action::ResetAll => {
                self.held = None;
                if self.known() {
                    let all = action == Action::ResetAll;
                    let shared = if all { Settings::default() } else { self.shared.clone() };
                    self.replace(Settings::default(), shared);
                    self.put_together();
                    self.keep(1);
                }
            }
            Action::Share => {
                if self.known() {
                    // Who somebody watches is their own affair.
                    let watched = std::mem::take(&mut self.shared.watched);
                    let own = Settings { watched: self.own.watched.take(), ..Default::default() };
                    let shared = Settings { watched, ..self.own.over(&self.shared) };
                    self.replace(own, shared);
                    self.put_together();
                    self.keep(0);
                }
            }
            Action::Settings => {
                if self.open.panel().is_none() && self.can_show() {
                    self.open.show_panel()
                } else {
                    self.open.close()
                }
                self.pins.window = None;
            }
            Action::Tab(tab) => self.open.panel_mut().into_iter().for_each(|panel| panel.tab = tab),
            Action::Edit => {
                // Somebody who comes from the tab of the compass wants to move that, also while it is switched off.
                let of = self.open.only().filter(|widget| widget.stays());
                if self.open.edit().is_some() {
                    self.open.close();
                } else if of.is_none() && !self.behaviour.minimap && !self.behaviour.compass {
                    self.chat = Some("Switch on the minimap or the compass first, there is nothing to move.".into());
                } else if self.can_show() && self.known() {
                    self.open.begin_edit(Edit::new(self.own.clone(), of));
                    self.full.close();
                }
            }
            Action::Undo => {
                if let Some(edit) = self.open.edit_mut() {
                    edit.drop();
                    let mut own = self.own.clone();
                    edit.undo(&mut own);
                    self.change(|to, _| *to = own);
                }
            }
            // The same button closes it.
            Action::OpenLayers => {
                let (layers, turns) = (self.behaviour.layers.minimap, self.behaviour.turns);
                let button = self.layout.as_ref().and_then(|l| l.items.iter().find(|i| i.part == Part::Layers));
                self.menu = button
                    .filter(|_| menu.is_none() && self.shows(Widget::Minimap))
                    .map(|b| Menu::of_minimap(layers, turns, b.area().rect()));
                self.opened += 1;
            }
            // Nothing opens for later while everything hides.
            Action::ToggleFull if self.can_show() => {
                self.open.close();
                self.pins.window = None;
                // A tab of the settings may have shown or hidden it. Without that it may be as somebody wants it already.
                if self.full_visible() == in_front {
                    self.full.toggle(self.menu_open);
                }
            }
            Action::ToggleFull => {}
            Action::CloseFull => {
                self.full.close();
                // Its tab would go on showing it.
                self.open.panel_mut().filter(|p| p.tab == Tab::Full).into_iter().for_each(|p| p.tab = Tab::General);
            }
            Action::TogglePin => {
                // One that only its tab shows stays from now on, pinned.
                if !self.full_visible() || !self.full.keep(true) {
                    self.full.toggle_pin();
                }
            }
            Action::ToggleMaximized => self.change(|own, now| own.maximized = Some(!now.behaviour.maximized)),
            // All of it said, as the settings that the characters share may have another one.
            Action::ResetWindow => {
                self.held = None;
                self.change(|own, _| own.stands[Widget::Fullmap] = frame::first());
            }
            Action::Centre => self.full.centre(self.home()),
            Action::Back => self.full.back(),
            Action::Go(map) => self.full.go(Some(map).filter(|m| self.can_draw(*m)), self.home()),
            Action::GoZone(zone) => self.full.go(self.first_map(zone), self.home()),
            Action::ToggleLayer(state::ViewKind::Minimap, Layer::Route) => {
                self.chat = Some("The route is a layer of the full map. Open that first: rmap full".into());
            }
            Action::ToggleLayer(view, layer) => {
                self.change(|own, now| {
                    let mut shown = [now.behaviour.layers.minimap, now.behaviour.layers.full][view as usize];
                    shown.toggle(layer);
                    own.layers[view as usize] = Some(shown);
                });
                if layer == Layer::Pins && view == state::ViewKind::Full {
                    self.pins.window = None; // of a pin that nobody sees
                }
            }
            Action::Watch(name, on) => {
                self.dots.watch(name, on);
                let names = self.dots.watched().to_vec();
                self.change(|own, _| own.watched = Some(names));
            }
            // Only the full map has the button, and what can be clicked.
            Action::Scan if in_front => {
                if self.ready() == Ready::Yes {
                    self.scan.scan(self.clock);
                    // What it finds is on the player's map.
                    if self.full.shown().map(|(id, _)| id) != self.home() {
                        self.full.centre(self.home());
                    }
                }
            }
            Action::Track(index) if in_front => self.scan.click(self.clock, index),
            Action::Ring(index) if in_front => self.dots.ring(index),
            Action::Scan | Action::Track(_) | Action::Ring(_) => {}
            Action::AddPin(units) => {
                if let Some((id, map)) = self.shown_map()
                    && let Some(at) = Pin::place(map.world(units))
                {
                    self.keep_full();
                    self.open.close();
                    self.pins.add(id, at);
                    self.show_pins();
                    // A window with a name to write opens, and people write. Chat would say it to everybody around.
                    self.pins.window.iter_mut().for_each(|window| window.field = Some(Field::new("")));
                }
            }
            Action::EditPin(pin) => {
                self.keep_full();
                self.open.close();
                self.pins.edit(pin);
            }
            Action::DeletePin(pin) => self.pins.delete(pin),
            Action::PinSymbol(symbol) => self.pins.change(|pin| pin.look.symbol = symbol),
            Action::PinColour(colour) => self.pins.change(|pin| pin.look.colour = colour),
            Action::PinNumber(number) => self.pins.change(|pin| pin.look.number = number.min(9)),
            Action::PinName => {
                if let Some(name) = self.edited().map(|pin| pin.name.clone())
                    && let Some(window) = &mut self.pins.window
                {
                    // A click into the text while it is typed moves the caret and nothing else.
                    match &mut window.field {
                        Some(field) => field.click(),
                        None => window.field = Some(Field::new(&name)),
                    }
                }
            }
            Action::PinDone => self.pins.window = None,
            Action::Hold(Hold::Pin, at) => {
                let place = self.shown_map().and_then(|(_, map)| map.place(self.edited()?.world()));
                if let (Some((_, view)), Some(place)) = (self.full.shown(), place)
                    && let Some(window) = &mut self.pins.window
                {
                    let units = view.units(at);
                    window.held = Some((self.number, [place[0] - units[0], place[1] - units[1]]));
                }
            }
            Action::Hold(Hold::Frame(side), at) => {
                if let Some(window) = self.window.as_ref().filter(|w| w.frame.is_some()) {
                    self.held = frame::Held::new(side, at, self.number, window.all, self.behaviour.window);
                }
            }
            Action::Hold(hold, at) => {
                let laid = self.laid();
                if let Some(edit) = self.open.edit_mut() {
                    edit.hold(hold, at, desk(laid, &self.layout, &self.strip), self.number);
                } else if let Some(window) = &self.window {
                    self.full.hold(hold, at, window);
                }
            }
            Action::Drop(at) if self.held.is_some() => {
                self.drag_window(at, None);
                self.end_hold();
            }
            Action::Drop(at) => {
                if self.pins.window.as_ref().is_some_and(|w| w.held.is_some()) {
                    self.drag_pin(at, None);
                    self.pins.window.iter_mut().for_each(|w| w.held = None);
                } else if self.open.edit().is_some() {
                    self.drag(at, None);
                    self.open.edit_mut().into_iter().for_each(Edit::drop);
                } else if let Some(window) = &self.window {
                    self.full.drop(at, window);
                }
            }
        }
    }

    /// The size that somebody has written, or what there is to say about it.
    fn interface_to(&mut self, size: Option<f32>) {
        let (range, least) = (scale::SIZES, scale::least(self.screen[1] as f32));
        let (from, to) = (range.start(), range.end());
        match size {
            Some(size) if range.contains(&size) => {
                self.change(|own, _| own.interface = Some(size));
                if size < least {
                    let says = "On this screen the interface cannot be smaller than";
                    self.chat = Some(format!("{says} {least}%, as nobody could read it."));
                }
            }
            Some(_) => self.chat = Some(format!("The size of the interface goes from {from} to {to} percent.")),
            None => {
                let (now, command) = (self.size(), self.command);
                self.chat = Some(format!(
                    "The interface has {now}% of its full size. {command} size {from} to {to} changes that."
                ));
            }
        }
    }

    /// Opens a list of the title, if there is anything in it.
    fn show_list(&mut self, of: Choose) {
        let Some(subject) = self.names.subject().filter(|_| self.full_visible()) else { return };
        let Some(files) = &self.files else { return };
        self.list = List::new(of, subject, self.home(), &self.index, &files.words, |map| self.can_draw(map));
        self.opened += 1;
        self.keep_full();
        self.open.close();
        self.pins.window = None;
    }

    /// Somebody works with the full map. If only its tab of the settings shows it, it must not go with them.
    fn keep_full(&mut self) {
        if self.full_visible() {
            self.full.keep(self.menu_open);
        }
    }

    /// The map that the full map shows.
    fn shown_map(&self) -> Option<(MapId, &pack::Map)> {
        let (id, _) = self.full.shown().filter(|_| self.full_visible())?;
        Some((id, self.index.zones.get(&id.zone)?.maps.get(&id.map)?))
    }

    /// The pin whose window is open.
    pub(super) fn edited(&self) -> Option<&Pin> {
        self.pins.get(self.pins.window.as_ref()?.pin)
    }

    /// Somebody who adds a pin wants to see it.
    fn show_pins(&mut self) {
        if !self.behaviour.layers.full.has(Layer::Pins) {
            self.change(|own, now| {
                let mut shown = now.behaviour.layers.full;
                shown.toggle(Layer::Pins);
                own.layers[1] = Some(shown);
            });
        }
    }

    /// The mouse is here while a pin is held.
    pub(super) fn drag_pin(&mut self, at: [f32; 2], number: Option<u32>) {
        let held = self.pins.window.as_ref().and_then(|w| w.held).filter(|(before, _)| number != Some(*before));
        if let Some((_, off)) = held
            && let Some((_, view)) = self.full.shown()
            && let Some((_, map)) = self.shown_map()
        {
            let (map, [u, v]) = (map.clone(), view.units(at));
            self.pins.drag(&map, [u + off[0], v + off[1]]);
        }
    }

    /// The mouse is here while it holds the window of the full map.
    pub(super) fn drag_window(&mut self, at: [f32; 2], number: Option<u32>) {
        if let (Some(held), Some(frame)) = (&mut self.held, self.window.as_ref().and_then(|w| w.frame))
            && held.drag(at, number, &frame)
        {
            self.place_window();
        }
    }

    /// Nobody holds it any more: it stays where it is, and that is kept.
    pub(super) fn end_hold(&mut self) {
        if let Some(held) = self.held.take() {
            self.change(|own, _| own.stands[Widget::Fullmap] = held.stand);
            self.place_window();
        }
    }

    /// Whether a name is typed now, so that every key is for that.
    pub fn types(&self) -> bool {
        self.pins.window.as_ref().is_some_and(|w| w.field.is_some())
    }

    /// The keys cannot be kept from the game, so nobody types.
    pub fn cannot_type(&mut self) {
        self.pins.window.iter_mut().for_each(|w| w.field = None);
    }

    /// A key for the name.
    pub fn typed(&mut self, typed: Typed) {
        self.write(|field, clock| field.typed(typed, clock));
    }

    /// The text of the clipboard for it.
    pub fn paste(&mut self, text: &str) {
        self.write(|field, clock| field.paste(text, clock));
    }

    pub(super) fn write(&mut self, write: impl FnOnce(&mut Field, f64) -> After) {
        let Some(window) = &mut self.pins.window else { return };
        let Some(field) = &mut window.field else { return };
        let (after, name) = (write(field, self.clock), field.text());
        if after == After::Done {
            window.field = None;
        }
        if after != After::Same {
            self.pins.change(|pin| pin.name = name);
        }
    }

    /// Whether the minimap and the compass show, for `desk`.
    pub(super) fn laid(&self) -> [bool; 2] {
        [Widget::Minimap, Widget::Compass].map(|widget| self.shows(widget))
    }

    /// The mouse is here while something is held in the edit mode.
    pub(super) fn drag(&mut self, at: [f32; 2], number: Option<u32>) {
        let Some(edit) = self.open.edit() else { return };
        if !edit.holding() {
            return;
        }
        let mut own = self.own.clone();
        let desk = desk(self.laid(), &self.layout, &self.strip);
        if edit.drag(at, number, desk, self.sheets.worn[Widget::Minimap].of, &mut own) {
            self.change(|to, _| *to = own);
        }
    }
}

/// The next multiple of `step`.
fn stepped(size: f32, step: f32, larger: bool, sizes: RangeInclusive<f32>) -> f32 {
    let steps = size / step;
    let next = if larger { (steps + 0.01).floor() + 1.0 } else { (steps - 0.01).ceil() - 1.0 };
    (next * step).clamp(*sizes.start(), *sizes.end())
}

/// What there is to move. `laid`: see `Core::laid`.
pub(super) fn desk<'a>(laid: [bool; 2], layout: &'a Option<Layout>, strip: &'a Option<Strip>) -> Desk<'a> {
    Desk { minimap: layout.as_ref().filter(|_| laid[0]), compass: strip.as_ref().filter(|_| laid[1]) }
}
