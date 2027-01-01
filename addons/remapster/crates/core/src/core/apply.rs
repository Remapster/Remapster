//! The settings and the themes put together, and what changes them.
use super::Core;
use crate::{
    behaviour::Behaviour,
    compass::Strip,
    draw::Upload,
    map_look::Tone,
    minimap::Layout,
    parts::Part,
    pin_window::PinWindow,
    scale::{self, Scale},
    settings::{Choice, Settings},
    sheet,
    state::Name,
    theme::Theme,
    tiles::Reach,
    widget::{PerWidget, Widget},
    window::Window,
    work::{ArtRequest, Files, Keep, Worn},
};
use std::sync::Arc;

impl Core {
    /// Something in the files is new.
    pub(super) fn files(&mut self, files: Files) {
        let first = self.files.is_none();
        self.greets |= files.first_start;
        self.shared = files.shared.clone().unwrap_or(std::mem::take(&mut self.shared));
        if let Some((who, own)) = files.own.clone() {
            self.own_of = who;
            self.replace(own, self.shared.clone());
        }
        self.files = Some(files);
        self.names_of_themes = PerWidget::new(|widget| self.name_of(widget));
        self.pins.draw_again(false);
        self.moving.art.draw_again(false);
        self.put_together();
        if first {
            self.ask_for_art(true);
        }
    }

    /// Other settings, and not one of them changed. Then the edit mode has nothing any more that it could undo.
    pub(super) fn replace(&mut self, own: Settings, shared: Settings) {
        (self.own, self.shared) = (own, shared);
        if self.open.edit().is_some() {
            self.open.close();
        }
    }

    /// Another character plays. What the last one opened is not for them.
    pub(super) fn turn_to(&mut self, me: Name) {
        if self.me != me {
            self.open.close();
            self.full.close();
            (self.menu, self.list, self.pins.window) = (None, None, None);
        }
        self.me = me;
    }

    /// What the settings change, and everything that depends on them.
    pub(super) fn put_together(&mut self) {
        if self.files.is_none() {
            return;
        }
        self.behaviour = Behaviour::default();
        self.shared.behave(&mut self.behaviour);
        self.own.behave(&mut self.behaviour);
        let watched = self.own.watched.as_ref().or(self.shared.watched.as_ref());
        self.dots.watch_only(watched.map_or(&[], |names| names));
        self.zoom_for = None;
        self.lay_out();
    }

    /// Finds the place of everything on this screen, and asks for its pictures when they are others.
    fn lay_out(&mut self) {
        self.find_places();
        self.ask_for_art(false);
    }

    fn find_places(&mut self) {
        self.dress();
        self.layout = Layout::new(&self.themes[Widget::Minimap], self.screen, self.sheets.sizes[Widget::Minimap]);
        self.strip = Strip::new(&self.themes[Widget::Compass], self.screen, self.sheets.sizes[Widget::Compass]);
        if let Some(l) = &self.layout {
            let minimap = Reach::Round(l.reach);
            // Enough for the largest window at once, so that no tile is lost while its size changes.
            let largest =
                Window::new(&self.themes[Widget::Fullmap], self.screen, self.sheets.sizes[Widget::Fullmap], None);
            self.tiles.resize(minimap, largest.as_ref().map_or(minimap, Window::reach));
        }
    }

    /// A theme with what the player changed of it.
    fn arranged(&self, widget: Widget, worn: &Worn) -> Theme {
        let mut theme = (*worn.theme).clone();
        self.shared.arrange(widget, worn.of, &mut theme);
        self.own.arrange(widget, worn.of, &mut theme);
        theme
    }

    /// Puts the themes in the colours of the map that shows.
    fn dress(&mut self) {
        let tone = self.tone as usize;
        self.themes = PerWidget::new(|widget| {
            let worn = &self.sheets.worn[widget];
            self.arranged(widget, worn).on(&worn.looks[tone])
        });
        for widget in Widget::MAPS {
            self.looks[widget] = self.numbers.of(&self.sheets.worn[widget].looks[tone], self.behaviour.paper);
        }
        self.place_window();
        // Most often both have the same pins, and then nothing is drawn again when another one shows.
        let [a, b] = Widget::MAPS.map(|w| (&self.themes[w], self.sheets.worn[w].pictures));
        let same = a.1 == b.1 && a.0.pins_as(b.0);
        self.pins_of = PerWidget::new(|w| if same { Widget::Minimap } else { w });
    }

    /// Works out where the full map is, without anything else that depends on the settings: also while the mouse moves it.
    pub(super) fn place_window(&mut self) {
        let own = self.held.as_ref().map_or(self.behaviour.window, |held| held.stand);
        let own = (!self.behaviour.maximized).then_some(&own);
        self.window = Window::new(&self.themes[Widget::Fullmap], self.screen, self.sheets.sizes[Widget::Fullmap], own);
    }

    /// Whose pictures those of the pins are.
    pub(super) fn pictures_of(&self, widget: Widget) -> (Widget, u32, Tone) {
        let worn = &self.sheets.worn[widget];
        (widget, worn.pictures, worn.drawn_in(self.tone))
    }

    /// Whether the old paper of the maps goes on beside them.
    pub(super) fn papered(&self, widget: Widget) -> bool {
        self.behaviour.paper && self.sheets.worn[widget].looks[self.tone as usize].sheet.is_some()
    }

    /// The map that shows now is one of this zone, in this widget. Gives the number of the look that its tiles have.
    pub(super) fn look_of(&mut self, zone: u16, widget: Widget) -> u32 {
        let tone = self.index.tone(zone);
        if self.tone != tone {
            self.tone = tone;
            self.dress();
            // The edges of their numbers have the colour of the paper.
            self.pins.draw_again(false);
            self.moving.art.draw_again(false);
            // A theme can have other pictures for these zones.
            self.ask_for_art(false);
        }
        self.paper.ask(self.papered(widget).then_some(self.looks[widget]));
        self.looks[widget]
    }

    /// The player changed something: it counts at once, and the tile thread writes it down.
    pub(super) fn change(&mut self, change: impl FnOnce(&mut Settings, &Current)) {
        if self.files.is_none() || !self.known() {
            return;
        }
        let before = (self.own.clone(), self.zoom_for);
        let [minimap, compass] = [Widget::Minimap, Widget::Compass].map(|w| &self.themes[w]);
        let of = self.sheets.worn[Widget::Minimap].of;
        change(&mut self.own, &Current { behaviour: &self.behaviour, minimap, compass, of });
        // What is as it would be without it is not kept, so that a file can still change it.
        let (mut behaviour, mut theme) = (Behaviour::default(), (*self.sheets.worn[Widget::Minimap].theme).clone());
        self.shared.behave(&mut behaviour);
        self.shared.arrange(Widget::Minimap, of, &mut theme);
        self.own.thin_out(&self.shared, &behaviour, of, &theme);
        if self.own != before.0 {
            self.put_together();
            self.zoom_for = before.1;
            self.keep(0);
        }
    }

    /// Off always goes, so that a player can try it again.
    pub(super) fn toggle_hide_compass(&mut self) {
        if self.cannot_hide && !self.behaviour.hides_compass {
            self.chat = Some(
                "The map cannot hide the game's compass: it does not know this version of the game, or another addon has changed \
                 it."
                    .into(),
            );
            return;
        }
        self.change(|own, now| own.hides_compass = Some(!now.behaviour.hides_compass));
        let (minimap, theme) = (self.behaviour.minimap, &self.themes[Widget::Minimap]);
        let off = |part: Part| theme.buttons[part as usize].is_some() && theme.spot(part).is_none();
        let seen = minimap && theme.spot(Part::Clock).is_some();
        if self.behaviour.hides_compass && !seen && !std::mem::replace(&mut self.told_of_clock, true) {
            // Only what is off: a switch that is on already would go off.
            let switches = [
                (!minimap, "the eye beside \"Minimap\" on the page \"General\""),
                (off(Part::Clock), "\"Clock\" on the page \"Minimap\""),
                (off(Part::Position), "\"Position\" on the page \"Minimap\""),
            ];
            let switches: Vec<_> = switches.into_iter().filter(|s| s.0).map(|s| s.1).collect();
            let mut says = String::from("The game's clock and position are hidden with its compass.");
            if !switches.is_empty() {
                says += &format!(" To see ours, turn on in the settings: {}.", switches.join(", "));
            }
            self.chat = Some(says);
        }
    }

    /// Whether the game's own compass has to be away. Not while the settings of the character are not known.
    pub fn hides_compass(&self) -> bool {
        self.known() && self.behaviour.hides_compass
    }

    /// Whether there is a compass that can be hidden, as we know it.
    pub fn can_hide_compass(&mut self, can: bool) {
        self.cannot_hide = !can;
    }

    pub(super) fn keep(&mut self, resets: u32) {
        self.keep = Arc::new(Keep {
            version: self.keep.version + 1,
            who: self.own_of,
            own: self.own.clone(),
            shared: self.shared.clone(),
            resets: self.keep.resets + resets,
            read: self.files.as_ref().map_or([0; 2], |f| f.read),
        });
    }

    /// The settings are those of the character that plays.
    pub(super) fn known(&self) -> bool {
        self.files.is_some() && (self.me.is_empty() || self.me == self.own_of)
    }

    /// The zoom of this kind of zone from now on.
    pub(super) fn keep_zoom(&mut self) {
        if let Some(kind) = self.zoom_for {
            let zoom = self.zoom.target();
            self.change(|own, _| own.zoom[kind] = Some(zoom));
        }
    }

    /// How large the interface is on this screen, in percent.
    pub(super) fn size(&self) -> f32 {
        scale::fitting(self.behaviour.interface, self.screen[1] as f32)
    }

    /// A theme that is worn from now on changes what everything looks like, and so does another size of the interface.
    pub(super) fn upload_art(&mut self, mouse: Option<[f32; 2]>, to: &mut Vec<Upload>) {
        let (front, size, before) = (self.front(), self.size(), self.sheets.sizes[Widget::Fullmap]);
        let Some(files) = &self.files else { return };
        if self.sheets.upload(front, &files.worn, size, to) {
            self.lay_out();
            // All windows of ours have the pictures of the full map.
            let by = self.sheets.sizes[Widget::Fullmap] / before;
            if by != 1.0 {
                (self.menu, self.list) = (None, None);
                self.open.panel_mut().into_iter().for_each(|panel| panel.grow(by, mouse));
                self.pins.window.iter_mut().for_each(PinWindow::forget);
            }
            self.names.draw_again();
            self.pins.draw_again(false);
            self.moving.art.draw_again(false);
        }
    }

    /// Asks for the pictures of the newest themes, as the player arranged them, if they are not the ones that were asked for last.
    /// `lost`: there are none, or they are for another screen, so nothing shows until the new ones are there.
    pub(super) fn ask_for_art(&mut self, lost: bool) {
        let Some(files) = &self.files else { return };
        if lost {
            self.sheets.forget(files.worn.clone(), scale::fitting(self.behaviour.interface, self.screen[1] as f32));
            self.names.forget();
            self.pins.draw_again(true);
            self.moving.art.draw_again(true);
            self.find_places();
        }
        let Some(files) = &self.files else { return };
        let words = &files.words.with_key(self.behaviour.open);
        let minimap = self.arranged(Widget::Minimap, &files.worn[Widget::Minimap]);
        let compass = self.arranged(Widget::Compass, &files.worn[Widget::Compass]);
        let (size, high) = (self.size(), self.screen[1] as f32);
        let Some(layout) = Layout::new(&minimap, self.screen, size) else { return };
        let scale = Scale::new(high, size);
        let shows_compass = self.shows(Widget::Compass);
        let all = Widget::ALL.map(|widget| {
            let worn = &files.worn[widget];
            let (theme, pictures, tone) = (&worn.theme, worn.pictures, worn.drawn_in(self.tone));
            let art = match widget {
                Widget::Minimap => layout.art(&minimap, words, scale, &self.marks.pictures, pictures),
                Widget::Fullmap => ArtRequest {
                    widget,
                    files: pictures,
                    css: theme.css(),
                    map_css: theme.map_css(),
                    items: sheet::items(widget, theme, words, scale, &self.marks.pictures),
                    ..Default::default()
                },
                Widget::Compass if shows_compass => ArtRequest {
                    widget,
                    files: pictures,
                    css: compass.css(),
                    map_css: compass.map_css(),
                    items: sheet::items(widget, &compass, words, scale, &[]),
                    ..Default::default()
                },
                Widget::Compass => ArtRequest { widget, ..Default::default() },
            };
            ArtRequest { tone, ..art }
        });
        self.sheets.ask(all, layout.drawn(), lost);
    }
}

/// What a change of the settings goes by: how all is now.
pub(super) struct Current<'a> {
    pub(super) behaviour: &'a Behaviour,
    pub(super) minimap: &'a Theme,
    pub(super) compass: &'a Theme,
    /// Which theme the minimap has.
    pub(super) of: Choice,
}
