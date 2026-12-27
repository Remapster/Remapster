//! What the addon does, without the game: no unsafe code, no Windows, no files, no threads.
//!
//! Contracts between the parts: `state` (launcher to core), `draw` (core to renderer), `work` (core to the tile thread and
//! back), `pack` (the map pack) and `swap` (how values cross threads). `input` runs on the launcher's thread, the rest on the
//! game's drawing thread, behind `Core`.
#![forbid(unsafe_code)]

pub mod behaviour;
mod board;
mod compass;
mod cone;
mod dots;
pub mod draw;
mod edit;
mod full;
pub mod input;
pub mod labels;
mod layout;
mod marks;
mod menu;
mod names;
pub mod pack;
pub mod package;
pub mod packets;
mod paint;
mod panel;
mod paper;
mod pin_window;
pub mod pins;
pub mod places;
pub mod read;
mod ruler;
pub mod scan;
pub mod settings;
mod sheet;
pub mod state;
pub mod swap;
pub mod theme;
mod tiles;
pub mod view;
pub mod widget;
mod window;
pub mod words;
pub mod work;
mod zones;

use behaviour::{Behaviour, Turning, ZONE_KINDS};
use board::{Board, Shown};
use compass::{Compass, Strip};
use dots::{Dots, Scene};
use draw::{DrawList, Rect, Tex, Upload, WHITE};
use edit::{Desk, Edit};
use full::{Full, Pointer};
use input::{Button, Hits, Typed};
use layout::{Drawn, Layout};
use marks::Marks;
use menu::{Menu, Thing};
use names::Names;
use packets::Order;
use paint::{Paint, quad};
use panel::{Panel, part_name, written};
use paper::Paper;
use pin_window::{After, Around, Field};
use pins::Pin;
use places::{HEIGHTS, Part, SIZES, Shape, WIDTHS};
use scan::{Heard, Ready, Scan, Sight, Tip};
use settings::{Choice, Settings};
use sheet::{Icon, Pictures, Sheet, faint, weather_name};
use state::{Action, Cell, Crowd, Hold, Layer, Name, Snapshot};
use std::{collections::BTreeSet, ops::RangeInclusive, sync::Arc};
use theme::{Theme, Tint};
use tiles::{Look, Reach, Tiles};
use view::{View, Zoom};
use widget::{PerWidget, Widget};
use window::{Content, Window, note, note_half, rect};
use words::Word;
use work::{Art, ArtRequest, Done, Files, Keep, MapId, Pack, Wanted, Worn};
use zones::Floor;

/// How fast the minimap fades, per second.
const FADE: f32 = 8.0;
/// The width of the line around what a widescan reached, on a screen 1080 high.
const RANGE_LINE: f32 = 2.5;

#[derive(Default)]
pub struct Core {
    /// What the files say, but for the settings. `None`: they were not read yet, and nothing shows.
    files: Option<Files>,
    /// The themes of the pictures in `sheets`. Those of the files may be newer, for which `art` asks: a theme changes as a whole.
    worn: PerWidget<Worn>,
    /// The theme that we ship.
    ours: PerWidget<Theme>,
    /// Whose pins each of the two that show the maps has.
    pins_of: PerWidget<Widget>,
    /// `worn` with what the player changed, in the colours of the tone of the map that shows: what everything is drawn with.
    themes: PerWidget<Theme>,
    paper: Paper,
    behaviour: Behaviour,
    /// Of all characters.
    shared: Settings,
    /// What the player changed, and which character that is.
    own: Settings,
    own_of: Name,
    /// The player's character. Until its settings are there nothing shows.
    me: Name,
    keep: Arc<Keep>,
    /// What the themes are called, for the panel.
    names_of_themes: PerWidget<String>,
    /// Something for the player to read.
    says: Option<String>,
    /// How the player writes our command, which each launcher has in another way.
    pub command: &'static str,
    /// Nobody has played with the map before, and nothing was said yet.
    greets: bool,
    /// The pack's index was read, or cannot be.
    indexed: bool,
    /// The game's own compass is not one that can be hidden.
    cannot_hide: bool,
    /// Chat has said that the game's clock goes with it.
    told_of_clock: bool,
    /// The pack that somebody last chose for everything.
    last: Option<Choice>,
    /// A package that somebody wants as a zip, see `Wanted`.
    zip: (u32, Name),

    index: Arc<pack::Index>,
    /// Maps that turned out not to be drawable.
    broken: BTreeSet<MapId>,
    floor: Floor,
    /// The minimap's.
    zoom: Zoom,
    /// The kind of zone that it is for.
    zoom_for: Option<usize>,
    full: Full,
    /// The menu of a right click on the full map, or that of the minimap's layers.
    menu: Option<Menu>,
    panel: Option<Panel>,
    /// The game had no menu open since the panel opened.
    panel_free: bool,
    edit: Option<Edit>,
    /// The last frame of the full map had tiles, and with them names and dots.
    map_drawn: bool,
    hidden: bool,
    /// How strong the minimap is, and whether that is all of it.
    strength: f32,
    clock: f64,
    /// Of the last snapshot.
    menu_open: bool,
    visible: bool,
    number: u32,
    target: Option<u16>,
    dots: Dots,
    marks: Marks,
    scan: Scan,
    pins: Board,
    /// Of the last snapshot: the game would open its own widescan here.
    can_scan: bool,

    screen: [u32; 2],
    layout: Option<Layout>,
    window: Option<Window>,
    strip: Option<Strip>,
    compass: Compass,
    art: PerWidget<Arc<ArtRequest>>,
    /// The pictures of the mask and of the frame that `art` asks for, and those that are in their textures.
    asked: [Option<Drawn>; 2],
    drawn: [Option<Drawn>; 2],
    /// What each widget needs of the pictures.
    items: PerWidget<Vec<Art>>,
    /// Whether the two that show the maps have one sheet, which is that of the minimap: as `art` asks for it, and as it is now.
    joined: [bool; 2],
    /// There when all pictures of `art` are uploaded or about to be.
    sheets: PerWidget<Option<Sheet>>,
    /// The versions of `art` that those are of.
    uploaded: PerWidget<u32>,
    coming: PerWidget<Coming>,
    names: Names,
    tiles: Tiles,
    /// The textures were lost since the last frame.
    lost: bool,

    /// Tiles taken in, also those that were dropped.
    received: u64,
    /// What `wanted` and `hits` gave out last.
    told: Wanted,
    told_hits: Hits,
    hits: Hits,
}

/// The pictures of a request that are finished but not uploaded yet, one for each frame, and the sheets of those who use them.
#[derive(Default)]
struct Coming {
    /// The last one goes first.
    uploads: Vec<Upload>,
    sheets: Vec<(Widget, Sheet)>,
}

impl Core {
    /// It shows nothing before `Done::Files`.
    pub fn new() -> Self {
        Self { strength: 1.0, ours: PerWidget::new(Theme::ours), command: "rmap", ..Self::default() }
    }

    /// Takes what the tile thread finished.
    pub fn done(&mut self, done: Done) {
        match done {
            Done::Files(files) => self.files(*files),
            Done::More | Done::Say(_) | Done::Console(_) | Done::Log(_) => {}
            Done::Paper { version, part, pixels } => self.paper.drawn(version, part, pixels),
            Done::Index(index) => {
                (self.index, self.indexed) = (index, true);
                self.paper.forget();
                self.broken.clear();
                self.marks = Marks::new(&self.index);
                // With the pictures of its markers.
                self.ask_for_art(true);
            }
            Done::Art { widget, version, sheet, places, around } => {
                // An older one is for another screen size or another look, or for textures that are gone.
                if version == self.art[widget].version {
                    let size = [sheet.w as f32, sheet.h as f32];
                    let of = |w: Widget| (w, Sheet::new(Tex::Sheet(widget), size, places.clone(), &self.items[w]));
                    let users = Widget::ALL.into_iter().filter(|w| self.sheet_of(*w) == widget);
                    let sheets = users.map(of).collect();
                    // The sheet comes last: until then the old one is used, whose pictures are elsewhere on it.
                    let around = around.into_iter().flat_map(|a| [Tex::Mask, Tex::Frame].into_iter().zip(a));
                    let all = std::iter::once((Tex::Sheet(widget), sheet)).chain(around);
                    let uploads = all.map(|(to, pixels)| Upload { to, pixels }).collect();
                    self.coming[widget] = Coming { uploads, sheets };
                }
            }
            Done::Tile { key, pixels } => {
                self.received += 1;
                self.tiles.done(key, pixels);
            }
            Done::Labels { version, sheet, places } => self.names.drawn(version, sheet, places),
            Done::PinArt { version, sheet, places } => self.pins.drawn(version, sheet, places),
            Done::Pins { pins, applied, good } => self.pins.read(pins, &applied, good),
            Done::Data(map, data) => self.names.data(map, data),
            Done::NoMap(map) => {
                self.broken.insert(map);
            }
        }
    }

    /// Everybody near the player, when there is a new list.
    pub fn crowd(&mut self, crowd: &Crowd) {
        let index = &self.index;
        self.dots.take(crowd, |id| index.has(id));
    }

    /// A packet about a widescan or tracking.
    pub fn hear(&mut self, heard: &Heard) {
        let in_town = self.index.zones.get(&heard.zone).is_some_and(|zone| zone.kind == "city");
        // Also in a zone without a map here: the compass shows who is tracked.
        self.scan.hear(self.clock, heard, self.floor.id(), in_town);
    }

    /// Somebody scanned this many seconds ago, before this core was there.
    pub fn scanned(&mut self, ago: f64) {
        self.scan.rest(self.clock, ago);
    }

    /// Looks up the names of those whom a scan has found. `name`: what the game calls the one with this index.
    pub fn name(&mut self, name: impl Fn(u16) -> Option<Name>) {
        self.scan.name(name);
    }

    /// What has to go to the server, one by one.
    pub fn order(&mut self) -> Option<Order> {
        self.scan.next_order()
    }

    /// What the button for a widescan does. Without a map there is nothing that could show what it finds.
    fn ready(&self) -> Ready {
        self.scan.ready(self.clock, self.can_scan && self.home().is_some())
    }

    /// Something in the files is new.
    fn files(&mut self, files: Files) {
        let first = self.files.is_none();
        self.greets |= files.first_start;
        self.shared = files.shared.clone().unwrap_or(std::mem::take(&mut self.shared));
        if let Some((who, own)) = files.own.clone() {
            (self.own, self.own_of) = (own, who);
            // What was open is of another character, or was changed in the file.
            self.edit = None;
        }
        self.files = Some(files);
        self.names_of_themes = PerWidget::new(|widget| self.name_of(widget));
        self.pins.draw_again(false);
        self.put_together();
        if first {
            self.ask_for_art(true);
        }
    }

    /// What the settings change, and everything that depends on them.
    fn put_together(&mut self) {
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

    /// Tells a new player once how to go on, as there is nothing to see of all this.
    fn greet(&mut self, zone: u16) {
        if !self.greets || !self.indexed || !self.known() || self.says.is_some() {
            return;
        }
        self.greets = false;
        let command = self.command;
        let opens = self.behaviour.open.map_or_else(|| format!("{command} full"), |key| key.shown());
        // Without a pack there is another line in chat.
        let none = self.index.format != 0 && self.index.zones.get(&zone).is_none_or(|zone| zone.maps.is_empty());
        let start = if none { "This zone has no map yet. " } else { "" };
        self.says = Some(format!(
            "{start}{opens} opens the full map, and a right click on it a menu with pins and settings. {command} lists the commands."
        ));
    }

    /// Finds the place of everything on this screen, and asks for its pictures when they are others.
    fn lay_out(&mut self) {
        self.find_places();
        self.ask_for_art(false);
    }

    fn find_places(&mut self) {
        self.dress();
        self.layout = Layout::new(&self.themes[Widget::Minimap], self.screen);
        self.strip = Strip::new(&self.themes[Widget::Compass], self.screen);
        if let Some(l) = &self.layout {
            let minimap = Reach::Round(l.reach);
            self.tiles.resize(minimap, self.window.as_ref().map_or(minimap, Window::reach));
        }
    }

    /// A theme with what the player changed of it.
    fn arranged(&self, widget: Widget, worn: &Worn) -> Theme {
        let mut theme = (*worn.theme).clone();
        self.shared.arrange(widget, worn.of, &mut theme);
        self.own.arrange(widget, worn.of, &mut theme);
        theme
    }

    /// Puts the themes in the colours of the tone.
    fn dress(&mut self) {
        let tone = self.paper.tone();
        self.themes = PerWidget::new(|widget| {
            let theme = self.arranged(widget, &self.worn[widget]);
            tone.map_or_else(|| theme.clone(), |tone| theme.on(&tone, &self.ours[widget]))
        });
        self.window = Window::new(&self.themes[Widget::Fullmap], self.screen);
        // Most often both have the same pins, and then nothing is drawn again when another one shows.
        let [a, b] = Widget::MAPS.map(|w| (&self.themes[w], self.worn[w].pictures));
        let same = a.1 == b.1 && a.0.pins_as(b.0);
        self.pins_of = PerWidget::new(|w| if same { Widget::Minimap } else { w });
    }

    /// Whether the paper of the maps goes on beside them in the look of a widget.
    fn papered(&self, widget: Widget) -> bool {
        self.behaviour.paper && self.worn[widget].theme.on_our_paper(&self.ours[widget])
    }

    /// The map that shows now is one of this zone. Says whether its tiles lie on paper.
    fn paper_of(&mut self, zone: u16) -> bool {
        let tone = self.index.tone(zone);
        if self.paper.turn_to(tone) {
            self.dress();
            // The edges of their numbers have the colour of the paper.
            self.pins.draw_again(false);
        }
        self.paper.ask(Widget::MAPS.into_iter().any(|widget| self.papered(widget)));
        self.behaviour.paper && tone.is_some()
    }

    /// The player changed something: it counts at once, and the tile thread writes it down.
    fn change(&mut self, change: impl FnOnce(&mut Settings, &Now)) {
        if self.files.is_none() || !self.known() {
            return;
        }
        let before = (self.own.clone(), self.zoom_for);
        let [minimap, compass] = [Widget::Minimap, Widget::Compass].map(|w| &self.themes[w]);
        let of = self.worn[Widget::Minimap].of;
        change(&mut self.own, &Now { behaviour: &self.behaviour, minimap, compass, of });
        // What is as it would be without it is not kept, so that a file can still change it.
        let (mut behaviour, mut theme) = (Behaviour::default(), (*self.worn[Widget::Minimap].theme).clone());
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
    fn toggle_hide_compass(&mut self) {
        if self.cannot_hide && !self.behaviour.hides_compass {
            self.says = Some(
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
                (!minimap, "\"Minimap\" on the page \"General\""),
                (off(Part::Clock), "\"Clock\" on the page \"Minimap\""),
                (off(Part::Position), "\"Position\" on the page \"Minimap\""),
            ];
            let switches: Vec<_> = switches.into_iter().filter(|s| s.0).map(|s| s.1).collect();
            let mut says = String::from("The game's clock and position are hidden with its compass.");
            if !switches.is_empty() {
                says += &format!(" To see ours, turn on in the settings: {}.", switches.join(", "));
            }
            self.says = Some(says);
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

    fn keep(&mut self, resets: u32) {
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
    fn known(&self) -> bool {
        self.files.is_some() && (self.me.is_empty() || self.me == self.own_of)
    }

    /// The zoom of this kind of zone from now on.
    fn keep_zoom(&mut self) {
        if let Some(kind) = self.zoom_for {
            let zoom = self.zoom.target();
            self.change(|own, _| own.zoom[kind] = Some(zoom));
        }
    }

    pub fn act(&mut self, action: Action) {
        let in_front = self.full_visible();
        // Whatever somebody asks for closes the menu, and the name of a pin is as it was typed. The wheel changes nothing there.
        let menu = self.menu.take();
        if !matches!(action, Action::PinName | Action::ZoomAt { .. })
            && let Some(window) = &mut self.pins.window
        {
            window.field = None;
        }
        match action {
            Action::OpenMenu(at) => self.menu = self.menu_at(at),
            Action::CloseMenu | Action::Copy(_) | Action::Nothing => {}
            Action::Escape if menu.is_some() => {}
            Action::Escape if self.edit.is_some() => self.edit = None,
            Action::Escape if self.pins.window.is_some() => self.pins.window = None,
            Action::Escape if self.panel.is_some() => self.panel = None,
            Action::Escape if !self.full.pinned() => self.full.close(),
            Action::Escape => {}
            Action::Details => self.menu = menu.and_then(Menu::details),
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
                if !self.any_stays() {
                    self.edit = None;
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
            Action::Themes => self.says = Some(self.about_themes()),
            Action::ZipTheme(name) => self.zip = (self.zip.0 + 1, name),
            Action::Reset | Action::ResetAll => {
                if self.known() {
                    self.own = Settings::default();
                    if action == Action::ResetAll {
                        self.shared = Settings::default();
                    }
                    self.edit = None;
                    self.put_together();
                    self.keep(1);
                }
            }
            Action::Share => {
                if self.known() {
                    // Who somebody watches is their own affair.
                    let watched = std::mem::take(&mut self.shared.watched);
                    let own = Settings { watched: self.own.watched.take(), ..Default::default() };
                    self.shared = Settings { watched, ..self.own.over(&self.shared) };
                    self.own = own;
                    self.put_together();
                    self.keep(0);
                }
            }
            Action::Settings => {
                let open = self.panel.is_none() && self.can_show();
                (self.panel, self.panel_free) = (open.then(Panel::default), false);
                (self.edit, self.pins.window) = (None, None);
            }
            Action::Tab(tab) => self.panel.iter_mut().for_each(|panel| panel.tab = tab),
            Action::Edit => {
                let begins = self.edit.is_none() && self.can_show() && self.known() && self.any_stays();
                if !self.any_stays() {
                    self.says = Some("Switch on the minimap or the compass first, there is nothing to move.".into());
                }
                self.edit = begins.then(|| Edit::new(self.own.clone()));
                if begins {
                    self.panel = None;
                    self.full.close();
                }
            }
            Action::Undo => {
                if let Some(mut edit) = self.edit.take() {
                    edit.drop();
                    self.change(|own, _| edit.undo(own));
                    self.edit = Some(edit);
                }
            }
            // The same button closes it.
            Action::OpenLayers => {
                let (layers, turns) = (self.behaviour.layers.minimap, self.behaviour.turns);
                let button = self.layout.as_ref().and_then(|l| l.items.iter().find(|i| i.part == Part::Layers));
                self.menu = button
                    .filter(|_| menu.is_none() && self.behaviour.minimap)
                    .map(|b| Menu::of_minimap(layers, turns, rect(b.area())));
            }
            // Nothing opens for later while everything hides.
            Action::ToggleFull if self.can_show() => {
                (self.edit, self.panel) = (None, None);
                self.pins.window = None;
                self.full.toggle(self.menu_open);
            }
            Action::ToggleFull => {}
            Action::CloseFull => self.full.close(),
            Action::TogglePin => self.full.toggle_pin(),
            Action::Centre => self.full.centre(),
            Action::Back => self.full.back(),
            Action::Go(map) => self.full.go(Some(map).filter(|m| self.can_draw(*m)), self.home()),
            Action::GoZone(zone) => self.full.go(self.first_map(zone), self.home()),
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
                        self.full.centre();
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
                    self.panel = None;
                    self.pins.add(id, at);
                    self.show_pins();
                    // A window with a name to write opens, and people write. Chat would say it to everybody around.
                    self.pins.window.iter_mut().for_each(|window| window.field = Some(Field::new("")));
                }
            }
            Action::EditPin(pin) => {
                self.panel = None;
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
            Action::Hold(hold, at) => {
                if let Some(edit) = &mut self.edit {
                    edit.hold(hold, at, desk(&self.behaviour, &self.layout, &self.strip), self.number);
                } else if let Some(window) = &self.window {
                    self.full.hold(hold, at, window);
                }
            }
            Action::Drop(at) => {
                if self.pins.window.as_ref().is_some_and(|w| w.held.is_some()) {
                    self.drag_pin(at, None);
                    self.pins.window.iter_mut().for_each(|w| w.held = None);
                } else if self.edit.is_some() {
                    self.drag(at, None);
                    self.edit.iter_mut().for_each(Edit::drop);
                } else if let Some(window) = &self.window {
                    self.full.drop(at, window);
                }
            }
        }
    }

    /// The map that the full map shows.
    fn shown_map(&self) -> Option<(MapId, &pack::Map)> {
        let (id, _) = self.full.shown().filter(|_| self.full_visible())?;
        Some((id, self.index.zones.get(&id.zone)?.maps.get(&id.map)?))
    }

    /// The pin whose window is open.
    fn edited(&self) -> Option<&Pin> {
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
    fn drag_pin(&mut self, at: [f32; 2], number: Option<u32>) {
        let held = self.pins.window.as_ref().and_then(|w| w.held).filter(|(before, _)| number != Some(*before));
        if let Some((_, off)) = held
            && let Some((_, view)) = self.full.shown()
            && let Some((_, map)) = self.shown_map()
        {
            let (map, [u, v]) = (map.clone(), view.units(at));
            self.pins.drag(&map, [u + off[0], v + off[1]]);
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

    fn write(&mut self, write: impl FnOnce(&mut Field, f64) -> After) {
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

    /// The mouse is here while something is held in the edit mode.
    fn drag(&mut self, at: [f32; 2], number: Option<u32>) {
        let Some(edit) = &self.edit else { return };
        if !edit.holding() {
            return;
        }
        let mut own = self.own.clone();
        let desk = desk(&self.behaviour, &self.layout, &self.strip);
        if edit.drag(at, number, desk, self.worn[Widget::Minimap].of, &mut own) {
            self.change(|to, _| *to = own);
        }
    }

    // ---- The themes ----

    fn next_theme(&mut self, widget: Option<Widget>, on: bool) {
        let Some(files) = &self.files else { return };
        let packs: Vec<_> = files.packs.iter().filter(|p| widget.is_none_or(|w| p.has[w])).copied().collect();
        // The one that was chosen may not be there yet, so that two fast clicks go two on.
        let of = widget.unwrap_or_default();
        let now = PerWidget::new(|w| self.own.themes[w].or(self.shared.themes[w]).unwrap_or_default());
        // For everything it is one that all of its widgets wear. When several are, as each is for another widget, the last one.
        let is_now = |p: &Pack| p.has.iter().all(|(w, has)| !has || now[w] == p.choice());
        let last = packs.iter().position(|p| widget.is_none() && Some(p.choice()) == self.last && is_now(p));
        let all = || packs.iter().position(|p| widget.is_none() && is_now(p));
        let at = last.or_else(all).or_else(|| packs.iter().position(|p| p.choice() == now[of])).unwrap_or(0);
        if let Some(next) = packs.get((at + if on { 1 } else { packs.len().max(1) - 1 }) % packs.len().max(1)) {
            self.wear(widget, next);
        }
    }

    /// For each widget that the pack has. The others keep what they have.
    fn wear(&mut self, widget: Option<Widget>, pack: &Pack) {
        if widget.is_none() {
            self.last = Some(pack.choice());
        }
        self.change(|own, _| {
            for (_, theme) in own.themes.iter_mut().filter(|(w, _)| pack.has[*w] && widget.is_none_or(|of| of == *w)) {
                *theme = Some(pack.choice());
            }
        });
    }

    fn use_theme(&mut self, widget: Option<Widget>, package: Option<Name>, name: Name) {
        let Some(files) = &self.files else { return };
        let packs = files.packs.clone();
        let named = |p: &&Pack| p.name.is(&name) && package.is_none_or(|package| p.package.is(&package));
        let found: Vec<_> = packs.iter().filter(named).collect();
        let whole = package.map_or(name.text(), |package| format!("{}/{}", package.text(), name.text()));
        self.says = Some(match (&found[..], widget) {
            ([], _) => format!("There is no theme \"{whole}\". There can be: {}.", listed(&packs)),
            ([one], Some(widget)) if !one.has[widget] => {
                format!("The theme \"{whole}\" has nothing for the {}.", widget.called())
            }
            ([one], _) => return self.wear(widget, one),
            (several, _) => {
                let all: Vec<_> = several.iter().map(|p| format!("{}/{}", p.package.text(), p.name.text())).collect();
                format!("There is more than one theme \"{whole}\". Write which: {}.", all.join(" or "))
            }
        });
    }

    fn about_themes(&self) -> String {
        let Some(files) = &self.files else { return String::new() };
        let now: Vec<_> = files.worn.iter().map(|(w, _)| format!("{}: {}", w.name(), self.name_of(w))).collect();
        format!("The themes now: {}. There can be: {}.", now.join(", "), listed(&files.packs))
    }

    /// What the theme of a widget is called.
    fn name_of(&self, widget: Widget) -> String {
        let Some(files) = &self.files else { return String::new() };
        let of = files.worn[widget].of;
        files.packs.iter().find(|p| p.choice() == of).map_or_else(|| of.pack.text(), |p| shown_name(p, &files.packs))
    }

    /// A line for the player, once.
    pub fn says(&mut self) -> Option<String> {
        self.says.take()
    }

    /// The menu for what is here on the full map, if that shows and nothing of the window lies over it.
    fn menu_at(&self, at: [f32; 2]) -> Option<Menu> {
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
        let now = menu::Now { layers, turns: self.behaviour.turns, locked: self.behaviour.locked, pins };
        Some(Menu::new(&self.themes[Widget::Fullmap].entries, &now, id, thing, title, over, place))
    }

    fn can_draw(&self, id: MapId) -> bool {
        self.index.zones.get(&id.zone).is_some_and(|z| z.maps.contains_key(&id.map)) && !self.broken.contains(&id)
    }

    /// The player's map, when it can be drawn.
    fn home(&self) -> Option<MapId> {
        self.floor.id().filter(|id| self.can_draw(*id))
    }

    /// Where somebody arrives who goes to a zone: at the player, if they are there, or on its first map.
    fn first_map(&self, zone: u16) -> Option<MapId> {
        let maps = self.index.zones.get(&zone)?.maps.keys().map(|map| MapId { zone, map: *map });
        self.home().filter(|home| home.zone == zone).or_else(|| maps.into_iter().find(|id| self.can_draw(*id)))
    }

    /// Whether the minimap or the compass is on.
    fn any_stays(&self) -> bool {
        self.behaviour.minimap || self.behaviour.compass
    }

    /// Whether the next frame does something with `Snapshot::camera`. Asked before `frame`.
    pub fn needs_camera(&self) -> bool {
        let b = &self.behaviour;
        let on_minimap = b.minimap && (b.cone || b.turns == Turning::Camera);
        !self.hidden && (b.compass || on_minimap || b.cone && self.full.visible(self.menu_open))
    }

    /// Whether the full map has a place now, as far as the last snapshot says.
    fn can_show(&self) -> bool {
        self.visible && !self.hidden && self.window.is_some()
    }

    /// Whether the full map is what shows now.
    fn full_visible(&self) -> bool {
        self.can_show() && self.full.visible(self.menu_open)
    }

    /// Whether the next frame's list belongs over everything the game draws, or under its menus. The renderer asks before `frame`,
    /// with the snapshot that `frame` will get. The full map lies over all of it, but under a menu that is open.
    pub fn on_top(&self, now: &Snapshot) -> bool {
        let shows = now.visible && !self.hidden && self.known() && self.window.is_some();
        if shows && self.full.visible(now.menu_open) {
            return !now.menu_open;
        }
        let ours = self.panel.is_some() || self.edit.is_some() || self.menu.is_some();
        self.behaviour.over || ours && !now.menu_open
    }

    /// Every texture is gone: asks for all of it again.
    pub fn device_lost(&mut self) {
        self.lost = true;
    }

    /// Fills the list for one frame. `seconds` is any clock that goes forward.
    pub fn frame(&mut self, seconds: f64, screen: [u32; 2], now: &Snapshot, list: &mut DrawList) {
        list.clear();
        self.hits.clear();
        // After a pause the zoom goes on from where it was.
        let passed = (seconds - self.clock).clamp(0.0, 0.1);
        let passed = if passed.is_nan() { 0.0 } else { passed as f32 };
        self.clock = seconds;

        if screen != self.screen {
            self.screen = screen;
            self.menu = None;
            self.edit.iter_mut().for_each(Edit::drop);
            self.panel.iter_mut().for_each(Panel::forget);
            self.pins.window.iter_mut().for_each(pin_window::PinWindow::forget);
            self.ask_for_art(true);
        }
        if std::mem::take(&mut self.lost) {
            self.tiles.forget_places();
            self.paper.lose();
            self.ask_for_art(true);
        }
        self.upload_art(&mut list.uploads);
        // The map itself comes first, however coarse. Each of these waits for a frame without another upload.
        if !self.tiles.has_first() {
            self.names.upload(&mut list.uploads, self.behaviour.layers.full);
            self.pins.upload(&mut list.uploads);
            self.paper.upload(&mut list.uploads);
        }

        if !now.me.is_empty() {
            self.me = now.me;
        }
        let now = &Snapshot { visible: now.visible && self.known(), ..*now };
        (self.visible, self.menu_open, self.number) = (now.visible, now.menu_open, now.number);
        if now.visible {
            self.full.wait(passed, now.menu_open);
            self.greet(now.zone);
        }
        self.target = now.target;
        self.dots.after(passed, now);
        self.can_scan = now.can_scan;
        self.scan.after(self.clock, now.visible.then_some(now.zone));
        if now.visible {
            let index = &self.index;
            self.floor.see(self.clock, now.number, now.zone, now.map, |id| index.has(id));
        }
        self.close_what_ended(now);
        self.hits.opens = self.behaviour.open;
        // In a menu the key may be the game's. A fallen player has one open all the time, in which there is nothing to type.
        let has_key = !now.menu_open || now.fallen || self.full_visible();
        self.hits.toggles = !self.types() && self.can_show() && has_key;
        if self.full_visible() {
            self.full_map(passed, now, list);
        } else {
            self.full.hide();
            if now.visible && !self.hidden {
                if let Some(at) = now.mouse {
                    self.drag(at, Some(now.number));
                }
                if self.behaviour.minimap {
                    let from = list.vertices.len();
                    self.minimap(passed, now, list);
                    self.fade(passed, now, &mut list.vertices[from..]);
                    self.say_button(now, list);
                } else {
                    self.tiles.stop();
                }
                let from = list.batches.len();
                self.compass(passed, now, list);
                // What opens over the widgets lies over the compass too, so then all of it is drawn at one place.
                if self.panel.is_none() && self.edit.is_none() && self.menu.is_none() {
                    list.over = from..list.batches.len();
                }
                self.over_widgets(now, list);
            } else {
                self.tiles.stop();
            }
        }
        self.settings_panel(now, list);
    }

    /// The menu, the panel and the edit mode end with what they are for. So nothing keeps the mouse that nobody can see.
    fn close_what_ended(&mut self, now: &Snapshot) {
        let (shows, full) = (now.visible && !self.hidden, self.full_visible());
        let game_menu = now.menu_open && !self.full.pinned();
        if !shows || game_menu || self.menu.as_ref().is_some_and(|m| m.map.is_some() != full) {
            self.menu = None;
        }
        // The window of a pin is on the full map, and what the game asks for comes before it.
        self.pins.window.take_if(|_| !full || now.menu_open);
        // The command for them is typed in a menu of the game, too.
        if let Some(edit) = &mut self.edit {
            edit.free |= !now.menu_open;
            if !shows || full || now.menu_open && edit.free {
                self.edit = None;
            }
        }
        self.panel_free |= !now.menu_open;
        if !shows || now.menu_open && self.panel_free {
            self.panel = None;
        }
    }

    /// Makes what was drawn of the minimap weaker while the mouse is elsewhere.
    fn fade(&mut self, passed: f32, now: &Snapshot, drawn: &mut [draw::Vertex]) {
        let m = &self.behaviour;
        let over = |l: &Layout| {
            now.mouse.is_some_and(|at| l.map_area().has(at) || l.items.iter().any(|item| item.area().has(at)))
        };
        let whole = !m.fades
            || self.edit.is_some()
            || self.panel.is_some()
            || self.menu.is_some()
            || self.layout.as_ref().is_some_and(over);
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
    fn under(&self) -> f32 {
        let faded = self.behaviour.faded;
        if self.strength < 1.0 { (self.strength - faded) / (1.0 - faded).max(0.01) } else { 1.0 }
    }

    /// The edit mode, or the menu of the minimap's layers.
    fn over_widgets(&mut self, now: &Snapshot, list: &mut DrawList) {
        let Some(Layout { scale, screen: clip, .. }) = self.layout else { return };
        if let Some(edit) = &self.edit {
            self.hits.buttons.clear();
            let Some(sheet) = &self.sheets[Widget::Fullmap] else { return };
            let mut p = Pictures { list, clip, sheet };
            let desk = desk(&self.behaviour, &self.layout, &self.strip);
            edit.draw(&mut p, &self.themes[Widget::Fullmap], desk, (scale, clip), now.mouse, &mut self.hits);
        } else if let (Some(menu), Some(sheet)) = (&self.menu, &self.sheets[Widget::Minimap]) {
            let mut p = Pictures { list, clip, sheet };
            menu.draw(&mut p, &self.themes[Widget::Minimap], scale, clip, now.mouse, &mut self.hits);
        }
    }

    /// The mouse, when it points at what lies on the game and not at something over that.
    fn pointing(&self, now: &Snapshot) -> Option<[f32; 2]> {
        let covered = |at: &[f32; 2]| self.panel.as_ref().is_some_and(|p| p.has(*at));
        now.mouse.filter(|at| self.edit.is_none() && self.menu.is_none() && !covered(at))
    }

    /// The name of the button that is under the mouse.
    fn say_button(&self, now: &Snapshot, list: &mut DrawList) {
        let Some(layout) = &self.layout else { return };
        let (scale, clip) = (layout.scale, layout.screen);
        let (Some(sheet), theme) = (&self.sheets[Widget::Minimap], &self.themes[Widget::Minimap]) else { return };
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

    fn compass(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
        let mouse = self.pointing(now);
        let (Some(strip), Some(sheet)) = (&self.strip, &self.sheets[Widget::Compass]) else { return };
        // It has no pictures while it is off, nor right after somebody switched it on.
        if !self.behaviour.compass || sheet.places.is_empty() {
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

    /// Whose sheet the pictures of a widget are on, as `art` asks for them.
    fn sheet_of(&self, widget: Widget) -> Widget {
        if self.joined[0] && Widget::MAPS.contains(&widget) { Widget::Minimap } else { widget }
    }

    /// Hands out one picture for each frame, those of the widget that shows first. A theme is worn when all of its pictures are there.
    fn upload_art(&mut self, to: &mut Vec<Upload>) {
        let front = self.sheet_of(self.front());
        let order = [front].into_iter().chain(Widget::ALL.into_iter().filter(|w| *w != front));
        let [asked, now] = self.joined;
        if asked == now {
            let next = order.into_iter().find_map(|w| self.coming[w].uploads.pop().map(|upload| (w, upload)));
            next.into_iter().for_each(|(widget, upload)| self.hand_out(widget, upload, to));
        } else if Widget::MAPS.into_iter().all(|w| !self.coming[w].uploads.is_empty()) {
            // One sheet becomes two or the other way round, so both of them change in the same frame.
            let order = order.filter(|w| Widget::MAPS.contains(w));
            let around = order.clone().find(|w| self.coming[*w].uploads.len() > 1);
            for widget in order.filter(|w| around.is_none_or(|around| around == *w)) {
                let upload = self.coming[widget].uploads.pop();
                upload.into_iter().for_each(|upload| self.hand_out(widget, upload, to));
            }
            if around.is_none() {
                self.joined[1] = asked;
            }
        } else if let Some(upload) = self.coming[Widget::Compass].uploads.pop() {
            self.hand_out(Widget::Compass, upload, to);
        }
        let Some(files) = &self.files else { return };
        let mut changed = false;
        for widget in Widget::ALL {
            let of = self.sheet_of(widget);
            // Also when it needed no other pictures.
            if self.uploaded[of] == self.art[of].version && self.worn[widget] != files.worn[widget] {
                self.worn[widget] = files.worn[widget].clone();
                changed = true;
            }
        }
        if changed {
            self.lay_out();
            self.names.draw_again();
            self.pins.draw_again(false);
        }
    }

    fn hand_out(&mut self, widget: Widget, upload: Upload, to: &mut Vec<Upload>) {
        for (n, tex) in [Tex::Mask, Tex::Frame].into_iter().enumerate() {
            if upload.to == tex {
                self.drawn[n] = self.asked[n];
            }
        }
        to.push(upload);
        if self.coming[widget].uploads.is_empty() {
            for (user, sheet) in self.coming[widget].sheets.drain(..) {
                self.sheets[user] = Some(sheet);
            }
            self.uploaded[widget] = self.art[widget].version;
        }
    }

    fn front(&self) -> Widget {
        if self.full_visible() { Widget::Fullmap } else { Widget::Minimap }
    }

    fn settings_panel(&mut self, now: &Snapshot, list: &mut DrawList) {
        let shows = self.behaviour.minimap && !self.full_visible();
        if self.panel.is_none() {
            return;
        }
        let one = self.files.as_ref().is_some_and(|files| {
            let [minimap, full, compass] = Widget::ALL.map(|w| files.worn[w].of);
            // A pack without a compass leaves that as it is.
            let has_none = || files.packs.iter().any(|p| p.choice() == minimap && !p.has[Widget::Compass]);
            minimap == full && (compass == minimap || has_none())
        });
        let names = &self.names_of_themes;
        let names = PerWidget::new(|w| names[w].as_str());
        let minimap = &self.themes[Widget::Minimap];
        let place = &self.themes[Widget::Compass].place;
        let compass = [place.width, place.height];
        let what = panel::Now { behaviour: &self.behaviour, minimap, compass, names, one, can_hide: !self.cannot_hide };
        let sheet = &self.sheets[Widget::Fullmap];
        let (Some(panel), Some(layout), Some(sheet)) = (&mut self.panel, &self.layout, sheet) else { return };
        let mut p = Pictures { list, clip: layout.screen, sheet };
        let (screen, over) = ([layout.scale, layout.screen.w, layout.screen.h], shows.then_some(layout.view));
        panel.draw(&mut p, &self.themes[Widget::Fullmap], &what, screen, over, now.mouse, &mut self.hits);
        self.hits.closes = true;
    }

    fn minimap(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
        let (home, mouse) = (self.home(), self.pointing(now));
        if let Some(kind) = home.and_then(|id| self.index.zones.get(&id.zone)).map(|zone| {
            // Whatever else the pack may say is taken for the open world.
            ZONE_KINDS.iter().position(|(name, _)| *name == zone.kind).unwrap_or(1)
        }) && self.zoom_for != Some(kind)
        {
            let zoom = &self.behaviour.zoom;
            self.zoom.limit(zoom.min, zoom.max);
            self.zoom.jump(zoom.start[kind]);
            self.zoom_for = Some(kind);
        }
        let zoom = self.zoom.after(passed);
        let under = self.under();
        let on_paper = home.is_some_and(|id| self.paper_of(id.zone));
        let Some(id) = home else {
            self.tiles.stop();
            return;
        };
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
        let view = View::new(at, layout.view.middle(), zoom * layout.scale, turn);
        self.tiles.look_home(look(id, on_paper, &view, Reach::Round(layout.reach)), &mut list.uploads);
        // Without the mask there is no telling where the map ends.
        let (Some(sheet), [Some(mask), Some(frame)]) =
            (&self.sheets[Widget::Minimap], self.drawn.map(|d| Some(d?.over(layout.view))))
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
        draw_tiles(list, clip, &self.tiles, &view, Some(mask));
        let layers = self.behaviour.layers.minimap;
        let of = self.pins_of[Widget::Minimap];
        let wanted = layers.has(Layer::Pins).then_some((id, false));
        self.pins.want(wanted, (of, self.worn[of].pictures), theme, layout.scale);
        let dot = theme.sizes.dots * layout.scale;
        let scene = Scene { view: &view, id, map, layers, target: now.target, height: now.at.height };
        let holds = |at| layout.holds(at, dot / 2.0);
        if self.behaviour.tracking_continuity {
            hand_over(&mut self.scan, &mut self.dots, &scene, self.clock, holds);
        }
        let sight =
            Sight { scene: &scene, dots: &self.dots, clock: self.clock, half: dot / 2.0, here: true, ends: false };
        let (range, width) = (theme.colour(Tint::Scan).premultiplied(), RANGE_LINE * layout.scale);
        let mut on_map = Pictures { list, clip, sheet };
        cone::draw(&mut on_map, theme, layout.scale, m, now, &scene, Some(mask));
        self.scan.draw_range(&mut on_map, &sight, range, width, Some(mask));
        let mut picture = Pictures { list, clip: layout.screen, sheet };
        if let Some(data) = self.names.data_of(id) {
            self.marks.see(id, data, &self.index);
        }
        self.marks.draw(&mut picture, &view, id, layers, |at, half| layout.holds(at, half));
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
                        picture.icon(Icon::Pill, middle, 0.0, WHITE);
                        picture.position(middle, size, cell);
                    }
                }
                Part::Clock => {
                    if let Some(time) = now.time {
                        picture.icon(Icon::Pill, middle, 0.0, WHITE);
                        picture.clock(time, middle, size);
                    }
                }
                Part::Day => {
                    if let Some(time) = now.time {
                        picture.icon(Icon::Pill, middle, 0.0, WHITE);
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

    fn full_map(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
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
            self.panel.as_ref().is_some_and(|panel| panel.has(*at))
                || self.pins.window.as_ref().is_some_and(|w| w.has(*at))
        };
        let mouse = now.mouse.filter(|at| self.menu.is_none() && !on_window(at));

        let subject = shown.map_or((now.zone, None), |(id, _)| (id.zone, Some(id.map)));
        let on_paper = self.paper_of(subject.0);
        self.want_names(subject, true);
        let (Some(window), theme) = (&self.window, &self.themes[Widget::Fullmap]) else { return };
        let of = |id: MapId| self.index.zones.get(&id.zone)?.maps.get(&id.map);
        match &shown {
            Some((id, view)) => self.tiles.look(look(*id, on_paper, view, window.reach()), &mut list.uploads),
            None => self.tiles.stop(),
        }
        let layers = self.behaviour.layers.full;
        let with_pins = layers.has(Layer::Pins);
        let pins_of = self.pins_of[Widget::Fullmap];
        let wanted = shown.as_ref().map(|(id, _)| (*id, true)).filter(|_| with_pins);
        self.pins.want(wanted, (pins_of, self.worn[pins_of].pictures), theme, window.scale);
        self.names.labels.show(layers);
        self.map_drawn = false;
        let Some(sheet) = &self.sheets[Widget::Fullmap] else { return };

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
            && draw_tiles(picture.list, window.map, &self.tiles, view, None)
        {
            self.map_drawn = true;
            window.grid(&mut picture, view, papered);
            window.shade(&mut picture);
            let here = player.filter(|(home, _)| home == id);
            let map = &self.index.zones[&id.zone].maps[&id.map];
            let scene = Scene { view, id: *id, map, layers, target: now.target, height: now.at.height };
            if here.is_some() && self.behaviour.tracking_continuity {
                hand_over(&mut self.scan, &mut self.dots, &scene, self.clock, |at| window.open_map(at, view));
            }
            let (dots, here_too) = (&self.dots, here.is_some());
            let ends = self.behaviour.tracking_continuity;
            let sight = Sight { scene: &scene, dots, clock: self.clock, half: dot / 2.0, here: here_too, ends };
            let (range, width) = (theme.colour(Tint::Scan).premultiplied(), RANGE_LINE * window.scale);
            if here_too {
                cone::draw(&mut picture, theme, window.scale, &self.behaviour, now, &scene, None);
            }
            self.scan.draw_range(&mut picture, &sight, range, width, None);
            let held = self.full.holding() || self.pins.window.as_ref().is_some_and(|w| w.held.is_some());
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
                self.pins.place_names(&self.names.labels, &picture, on, theme, window.scale);
                self.pins.draw_names(picture.list, window.map, sheet, on, theme, window.scale);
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
            window.shade(&mut picture);
        }
        let content = Content {
            full: &self.full,
            map: shown.map(|(id, _)| id),
            home,
            zone: self.index.zones.get(&subject.0).map(|zone| (subject.0, zone)),
            mouse,
            layers,
            scan: self.ready(),
        };
        window.draw(list, sheet, &content, &mut self.hits);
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
                (None, None) => self.names.labels.draw_tip(list, view, window.map, mouse),
            }
        }
        let (start, clip) = window.title();
        self.names.draw(list, subject, start, clip, [window.scale, window.second()]);
        // Out of the way of the pins that it has to look at.
        let mut edited = self.pins.window.take();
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
                    let both = rect(b.area).and(seen);
                    !matches!(b.does, Action::Go(_) | Action::GoZone(_) | Action::Track(_) | Action::Ring(_))
                        || both.w * both.h == 0.0
                });
                self.hits.holds.push((Hold::Pin, window::area(seen)));
            }
            let mouse = now.mouse.filter(|_| self.menu.is_none() && !self.full.holding() && edited.held.is_none());
            let around = Around { scale: window.scale, within: window.map, over, mouse, clock: self.clock };
            let mut picture = Pictures { list, clip: window.all, sheet };
            // Its symbols lie on the usual paper in every zone.
            let theme = &self.worn[Widget::Fullmap].theme;
            edited.draw(&mut picture, &self.pins, pin, theme, &around, &mut self.hits);
        }
        self.pins.window = edited;
        if let Some(menu) = &self.menu {
            let mut picture = Pictures { list, clip: window.all, sheet };
            menu.draw(&mut picture, theme, window.scale, window.all, now.mouse, &mut self.hits);
        }
    }

    fn want_names(&mut self, subject: names::Subject, full: bool) {
        let (Some(layout), Some(files)) = (&self.layout, &self.files) else { return };
        // Those in the header are drawn before the full map opens, so always in its look.
        let theme = &self.themes[Widget::Fullmap];
        self.names.want(subject, full, &self.index, layout.scale, theme, &files.words);
    }

    /// What the tile thread should do, when that changed.
    pub fn wanted(&mut self) -> Option<Wanted> {
        let (told, map) = (&self.told, self.tiles.map());
        let data = self.names.missing().filter(|_| self.visible);
        let front = self.sheet_of(self.front());
        if told.art.iter().zip(self.art.iter()).all(|((_, told), (_, art))| told.version == art.version)
            && told.front == front
            && told.zip.0 == self.zip.0
            && told.labels.version == self.names.request.version
            && told.pin_art.version == self.pins.request.version
            && Arc::ptr_eq(&told.pins, self.pins.changes())
            && told.paper == self.paper.request
            && told.data == data
            && told.map == map
            && told.tiles == self.tiles.asked()
            && told.received == self.received
            && told.me == self.me
            && told.keep.version == self.keep.version
        {
            return None;
        }
        self.told = Wanted {
            art: self.art.clone(),
            front,
            zip: self.zip,
            labels: self.names.request.clone(),
            pin_art: self.pins.request.clone(),
            pins: self.pins.changes().clone(),
            paper: self.paper.request,
            map,
            me: self.me,
            keep: self.keep.clone(),
            data,
            tiles: self.tiles.asked().to_vec(),
            received: self.received,
        };
        Some(self.told.clone())
    }

    /// Where the buttons are. True when that changed, and only then `to` is written. It keeps its memory, as exits move in every
    /// frame of a pan.
    pub fn hits(&mut self, to: &mut Hits) -> bool {
        let changed = self.hits != self.told_hits;
        if changed {
            self.told_hits.clone_from(&self.hits);
            to.clone_from(&self.hits);
        }
        changed
    }

    /// Asks for the pictures of the newest themes, as the player arranged them, if they are not the ones that were asked for last.
    /// `lost`: there are none, or they are for another screen, so nothing shows until the new ones are there.
    fn ask_for_art(&mut self, lost: bool) {
        let Some(files) = &self.files else { return };
        if lost {
            self.worn = files.worn.clone();
            (self.sheets, self.coming, self.drawn) = (PerWidget::default(), PerWidget::default(), [None; 2]);
            self.names.forget();
            self.pins.draw_again(true);
            self.find_places();
        }
        let Some(files) = &self.files else { return };
        let words = &files.words.with_key(self.behaviour.open);
        let minimap = self.arranged(Widget::Minimap, &files.worn[Widget::Minimap]);
        let compass = self.arranged(Widget::Compass, &files.worn[Widget::Compass]);
        let Some(layout) = Layout::new(&minimap, self.screen) else { return };
        let shows_compass = self.behaviour.compass;
        let mut all = Widget::ALL.map(|widget| {
            let Worn { theme, pictures, .. } = &files.worn[widget];
            match widget {
                Widget::Minimap => layout.art(&minimap, words, &self.marks.pictures, *pictures),
                Widget::Fullmap => ArtRequest {
                    widget,
                    files: *pictures,
                    css: theme.css(),
                    items: sheet::items(widget, theme, words, layout.scale, &self.marks.pictures),
                    ..Default::default()
                },
                Widget::Compass if shows_compass => ArtRequest {
                    widget,
                    files: *pictures,
                    css: compass.css(),
                    items: sheet::items(widget, &compass, words, layout.scale, &[]),
                    ..Default::default()
                },
                Widget::Compass => ArtRequest { widget, ..Default::default() },
            }
        });
        for art in &all {
            self.items[art.widget].clone_from(&art.items);
        }
        // Most players have one theme for both that show the maps, and then nothing is drawn or kept twice.
        let [minimap, full, _] = &mut all;
        let joined = minimap.join(full);
        let flips = std::mem::replace(&mut self.joined[0], joined) != joined;
        if lost {
            self.joined[1] = joined;
        }
        for mut art in all {
            let widget = art.widget;
            art.version = self.art[widget].version;
            let off = widget == Widget::Compass && !shows_compass;
            let missing = lost || flips && Widget::MAPS.contains(&widget);
            // One that is off asks for nothing, but once more after it was on, which makes its texture small.
            if if off { !self.art[widget].items.is_empty() } else { missing || art != *self.art[widget] } {
                art.version += 1;
                self.art[widget] = Arc::new(art);
                // Older ones, or those of a sheet that nobody wants any more.
                self.coming[widget] = Coming::default();
                if widget == Widget::Minimap {
                    self.asked = layout.drawn().map(Some);
                }
            }
            // Nothing waits for those pictures.
            if off {
                self.uploaded[widget] = self.art[widget].version;
            }
        }
    }
}

/// What a change of the settings goes by: how all is now.
struct Now<'a> {
    behaviour: &'a Behaviour,
    minimap: &'a Theme,
    compass: &'a Theme,
    /// Which theme the minimap has.
    of: Choice,
}

/// The next multiple of `step`.
fn stepped(size: f32, step: f32, larger: bool, sizes: RangeInclusive<f32>) -> f32 {
    let steps = size / step;
    let next = if larger { (steps + 0.01).floor() + 1.0 } else { (steps - 0.01).ceil() - 1.0 };
    (next * step).clamp(*sizes.start(), *sizes.end())
}

/// What there is to move.
fn desk<'a>(b: &Behaviour, layout: &'a Option<Layout>, strip: &'a Option<Strip>) -> Desk<'a> {
    Desk { minimap: layout.as_ref().filter(|_| b.minimap), compass: strip.as_ref().filter(|_| b.compass) }
}

/// The one that is nearest to the mouse, as with a click. Of two that are as near the first.
fn nearest(tips: [Option<Tip>; 3], mouse: Option<[f32; 2]>) -> Option<Tip> {
    let far = |t: &Tip| mouse.map_or(0.0, |m| (t.at[0] - m[0]).hypot(t.at[1] - m[1]));
    tips.into_iter().flatten().min_by(|a, b| far(a).total_cmp(&far(b)))
}

/// The name of a pack, with that of its package only when another one has the same.
fn shown_name(pack: &Pack, all: &[Pack]) -> String {
    let twice = all.iter().filter(|p| p.name.is(&pack.name)).count() > 1;
    if twice { format!("{}/{}", pack.package.text(), pack.name.text()) } else { pack.name.text() }
}

fn listed(packs: &[Pack]) -> String {
    packs.iter().map(|p| shown_name(p, packs)).collect::<Vec<_>>().join(", ")
}

/// Tracking ends when the dot of the tracked one shows. From then on that has the ring of name watch, and nobody else.
fn hand_over(scan: &mut Scan, dots: &mut Dots, scene: &Scene, clock: f64, holds: impl Fn([f32; 2]) -> bool) {
    let sight = Sight { scene, dots, clock, half: 0.0, here: true, ends: true };
    if let Some(one) = scan.met(&sight, holds) {
        scan.arrive(clock);
        dots.follow(one);
    }
}

/// The name and the level of one that a scan has found, above the dot.
fn say_who(p: &mut Pictures, theme: &Theme, scale: f32, dot: f32, tip: Tip) {
    let (name, mut digits) = (tip.name.as_str(), [0; 10]);
    let level = if tip.level > 0 { written(tip.level.into(), &mut digits) } else { "" };
    let gap = |a: &str, b: &str| if a.is_empty() || b.is_empty() { 0.0 } else { 7.0 * scale };
    let word = if level.is_empty() { 0.0 } else { p.entry_width(Word::Level) + 3.0 * scale };
    let (named, all) = (p.written(name), p.written(name) + gap(name, level) + word + p.written(level));
    if all <= 0.0 {
        return;
    }
    let ([start, base], quiet) = (say_box(p, theme, scale, dot, tip.at, all), faint(WHITE, 0.8));
    let ink = theme.colour(Tint::Text).premultiplied();
    p.write(name, [start, base], ink);
    if !level.is_empty() {
        let start = start + named + gap(name, level);
        p.entry(Word::Level, [start, base], quiet);
        p.write(level, [start + word, base], faint(ink, 0.8));
    }
}

/// The box for a text this wide, above something at `at` whose edge is `from` there. Returns where the text starts.
fn say_box(p: &mut Pictures, theme: &Theme, scale: f32, from: f32, at: [f32; 2], width: f32) -> [f32; 2] {
    let half = [width / 2.0 + 11.0 * scale, 15.0 * scale].map(f32::round);
    let away = from + half[1];
    let (clip, edge) = (p.clip, half[0] + 4.0 * scale);
    let x = at[0].min(clip.x + clip.w - edge).max(clip.x + edge);
    let y = at[1] + if at[1] - away - half[1] > clip.y { -away } else { away };
    let [x, y] = [x, y].map(f32::round);
    p.stretch(Icon::Tip, Rect { x: x - half[0], y: y - half[1], w: 2.0 * half[0], h: 2.0 * half[1] }, false, WHITE);
    [x - width / 2.0, y + theme.text.size.menu * scale * 0.35]
}

fn look(map: MapId, paper: bool, view: &View, reach: Reach) -> Look {
    Look { map, at: view.at.map(|v| v / pack::UNITS), across: view.pixels_per_unit * pack::UNITS, reach, paper }
}

fn heading(now: &Snapshot) -> f32 {
    if now.heading.is_finite() { now.heading % std::f32::consts::TAU } else { 0.0 }
}

/// Where the camera looks, or the player while nobody knows that.
fn camera(now: &Snapshot) -> f32 {
    now.camera.filter(|c| c.is_finite()).map_or(heading(now), |c| c % std::f32::consts::TAU)
}

/// Each cell of the map from its own tile or a coarser one. False when there was none yet.
fn draw_tiles(list: &mut DrawList, clip: Rect, tiles: &Tiles, view: &View, mask: Option<Rect>) -> bool {
    let (side, before) = (pack::UNITS / (1u32 << tiles.level) as f32, list.vertices.len());
    for cell in &tiles.cells {
        if let Some((tex, part)) = tiles.picture(*cell) {
            let units = Rect { x: f32::from(cell.x) * side, y: f32::from(cell.y) * side, w: side, h: side };
            let corners = units.corners().map(|c| view.place(c));
            quad(list, clip, corners, Paint { tex, part, color: WHITE, mask });
        }
    }
    list.vertices.len() > before
}
