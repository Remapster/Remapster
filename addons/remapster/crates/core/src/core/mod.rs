//! The addon as a whole: what comes in, one frame, and what goes out to the tile thread and the launcher.
mod act;
mod apply;
mod fullmap;
mod themes;
mod widgets;

use crate::{
    behaviour::{Behaviour, Turning},
    board::Board,
    compass::{Compass, Strip},
    dots::{Dots, Scene},
    draw::{DrawList, Rect, WHITE},
    edit::Edit,
    frame,
    full::Full,
    input::Hits,
    list::List,
    map_look::{Numbers, Tone},
    marks::Marks,
    menu::Menu,
    minimap::Layout,
    moving::Moving,
    names::{self, Names},
    open::Open,
    pack,
    packets::Order,
    paint::{Paint, quad},
    panel::{self, Panel},
    paper::Paper,
    pin_window,
    rooms::{Rooms, Seen},
    scale::Scale,
    scan::{Heard, Ready, Scan, Sight},
    settings::{Choice, Settings},
    sheet::Pictures,
    sheets::Sheets,
    state::{self, Crowd, Name, Snapshot, World},
    theme::Theme,
    tiles::{Reach, Tiles, Viewed},
    view::{View, Zoom},
    widget::{PerWidget, Widget},
    window::Window,
    work::{Done, Files, Keep, MapId, Wanted},
    zones::Floor,
};
use std::{collections::BTreeSet, sync::Arc};

/// More than any screen.
const EVERYWHERE: Rect = Rect { x: -1e6, y: -1e6, w: 2e6, h: 2e6 };
/// The width of the line around what a widescan reached, on a screen 1080 high.
const RANGE_LINE: f32 = 2.5;

#[derive(Default)]
pub struct Core {
    /// What the files say, but for the settings. `None`: they were not read yet, and nothing shows.
    files: Option<Files>,
    /// Whose pins each of the two that show the maps has.
    pins_of: PerWidget<Widget>,
    /// `Sheets::worn` with what the player changed, in the colours of the map that shows: what everything is drawn with.
    themes: PerWidget<Theme>,
    /// Of the map that shows.
    tone: Tone,
    /// The numbers of the looks that its tiles have in each widget.
    looks: PerWidget<u32>,
    numbers: Numbers,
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
    chat: Option<String>,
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
    /// The list of a part of the title. While it is open no menu is.
    list: Option<List>,
    /// How many menus and lists were opened.
    opened: u32,
    open: Open,
    /// The last frame of the full map had tiles, and with them names and dots.
    map_drawn: bool,
    hidden: bool,
    /// How strong the minimap is, and whether that is all of it.
    strength: f32,
    clock: f64,
    /// Of the last snapshot.
    menu_open: bool,
    /// Where the windows of the game are while it has a menu open.
    games: Vec<Rect>,
    visible: bool,
    number: u32,
    target: Option<u16>,
    dots: Dots,
    marks: Marks,
    moving: Moving,
    rooms: Rooms,
    scan: Scan,
    pins: Board,
    /// Of the last snapshot: the game would open its own widescan here.
    can_scan: bool,
    /// And how its own windows look.
    game_window: u8,

    screen: [u32; 2],
    layout: Option<Layout>,
    window: Option<Window>,
    /// The mouse moves or resizes it.
    held: Option<frame::Held>,
    strip: Option<Strip>,
    compass: Compass,
    sheets: Sheets,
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

impl Core {
    /// It shows nothing before `Done::Files`.
    pub fn new() -> Self {
        Self { strength: 1.0, command: "rmap", games: vec![EVERYWHERE], ..Self::default() }
    }

    /// Takes what the tile thread finished.
    pub fn done(&mut self, done: Done) {
        match done {
            Done::Files(files) => self.files(*files),
            Done::More | Done::Say(_) | Done::Console(_) | Done::Log(_) => {}
            Done::Paper { version, part, pixels } => self.paper.drawn(version, part, pixels),
            Done::Index(index) => {
                (self.index, self.indexed) = (index, true);
                self.broken.clear();
                self.list = None;
                self.marks = Marks::new(&self.index);
                // With the pictures of its markers.
                self.ask_for_art(true);
            }
            Done::Art { widget, version, sheet, places, left_out, around } => {
                if !self.sheets.drawn(widget, version, sheet, &places, left_out, around) {
                    self.ask_for_art(false);
                }
            }
            Done::Tile { key, pixels } => {
                self.received += 1;
                self.tiles.done(key, pixels);
            }
            Done::Labels { version, sheet, places } => self.names.drawn(version, sheet, places),
            Done::PinArt { version, sheet, places } => self.pins.drawn(version, sheet, places),
            Done::MovingArt { version, sheet, places } => self.moving.art.drawn(version, sheet, places),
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
        self.dots.take(crowd, |s| index.map_at(crowd.zone, s.map, s.at), |id| index.has(id));
        if let Some(home) = self.home().filter(|home| home.zone == crowd.zone && self.index.has_areas(home.zone)) {
            let (index, map) = (&self.index, &self.index.zones[&home.zone].maps[&home.map]);
            let on = |s: &state::Someone| index.map_at(home.zone, s.map, s.at) == Some(home.map);
            self.rooms.look(self.clock, crowd, home, map, on);
        }
    }

    /// How the doors near the player stand, before each frame.
    pub fn moving(&mut self, now: &state::Moving) {
        let now = if self.index.has_areas(now.zone) { self.rooms.hear(self.clock, now) } else { now };
        self.moving.take(self.clock, now);
    }

    /// The map that somebody is on, from the game's own number and their place. See `Index::map_at`.
    pub fn map_at(&self, zone: u16, said: Option<u8>, at: World) -> Option<u8> {
        self.index.map_at(zone, said, at)
    }

    /// A packet about a widescan or tracking.
    pub fn hear(&mut self, heard: &Heard) {
        // Also in a zone without a map here: the compass shows who is tracked.
        self.scan.hear(self.clock, heard, self.floor.id());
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

    /// Tells a new player once how to go on, as there is nothing to see of all this.
    fn greet(&mut self, zone: u16) {
        if !self.greets || !self.indexed || !self.known() || self.chat.is_some() {
            return;
        }
        self.greets = false;
        let command = self.command;
        let opens = self.behaviour.open.map_or_else(|| format!("{command} full"), |key| key.shown());
        // Without a pack there is another line in chat.
        let none = self.index.format != 0 && self.index.zones.get(&zone).is_none_or(|zone| zone.maps.is_empty());
        let start = if none { "This zone has no map yet. " } else { "" };
        self.chat = Some(format!(
            "{start}{opens} opens the full map, and a right click on it a menu with pins and settings. {command} lists the commands."
        ));
    }

    /// A line for the player, once.
    pub fn chat(&mut self) -> Option<String> {
        self.chat.take()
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
        let maps = || self.index.maps_of(zone).into_iter().flat_map(|(_, ids)| ids).map(|map| MapId { zone, map });
        self.home().filter(|home| home.zone == zone).or_else(|| maps().find(|id| self.can_draw(*id)))
    }

    /// Whether the minimap or the compass shows, as far as the full map does not lie over them.
    fn any_stays(&self) -> bool {
        self.shows(Widget::Minimap) || self.shows(Widget::Compass)
    }

    /// Whether a widget shows, as far as nothing lies over it: as the player has it, but a tab of the settings shows its own one alone.
    fn shows(&self, widget: Widget) -> bool {
        self.shows_under(widget, self.menu_open)
    }

    fn shows_under(&self, widget: Widget, menu_open: bool) -> bool {
        if let Some(only) = self.open.only() {
            return widget == only;
        }
        let on = match widget {
            Widget::Minimap => self.behaviour.minimap,
            Widget::Fullmap => self.full.visible(menu_open),
            Widget::Compass => self.behaviour.compass,
        };
        on || self.open.edit().is_some_and(|edit| edit.of == Some(widget))
    }

    /// Whether the next frame does something with `Snapshot::camera`. Asked before `frame`.
    pub fn needs_camera(&self) -> bool {
        let b = &self.behaviour;
        let on_minimap = self.shows(Widget::Minimap) && (b.cone || b.turns == Turning::Camera);
        !self.hidden && (self.shows(Widget::Compass) || on_minimap || b.cone && self.shows(Widget::Fullmap))
    }

    /// Whether the full map has a place now, as far as the last snapshot says.
    fn can_show(&self) -> bool {
        self.visible && !self.hidden && self.window.is_some()
    }

    /// Whether the full map is what shows now.
    fn full_visible(&self) -> bool {
        self.can_show() && self.shows(Widget::Fullmap)
    }

    /// Whether the next frame's list belongs over everything the game draws, or under its menus. The renderer asks before `frame`,
    /// with the snapshot that `frame` will get. The full map lies over all of it, but under a menu that is open.
    pub fn on_top(&self, now: &Snapshot) -> bool {
        let shows = now.visible && !self.hidden && self.known() && self.window.is_some();
        if shows && self.shows_under(Widget::Fullmap, now.menu_open) {
            return !now.menu_open;
        }
        let ours = !self.open.is_none() || self.menu.is_some();
        self.behaviour.over || ours && !now.menu_open
    }

    /// Where the windows of the game are, before each frame in which it has a menu open. `None`: nobody knows. Then they may be anywhere,
    /// and the game gets every click on what lies under them.
    pub fn games_windows(&mut self, at: Option<&[Rect]>) {
        self.games.clear();
        self.games.extend_from_slice(at.unwrap_or(&[EVERYWHERE]));
    }

    /// Something of ours moves with the mouse until the button is up.
    fn holds(&self) -> bool {
        self.grabs()
            || self.list.as_ref().is_some_and(List::holding)
            || self.open.edit().is_some_and(Edit::holding)
            || self.pins.window.as_ref().is_some_and(|w| w.held.is_some())
    }

    /// The same on the full map: its map, its zoom or its window.
    fn grabs(&self) -> bool {
        self.full.holding() || self.held.is_some()
    }

    /// Every texture is gone: asks for all of it again.
    pub fn device_lost(&mut self) {
        self.lost = true;
    }

    /// Fills the list for one frame. `seconds` is any clock that goes forward.
    pub fn frame(&mut self, seconds: f64, screen: [u32; 2], now: &Snapshot, list: &mut DrawList) {
        list.clear();
        let on_top = self.on_top(now);
        let over_games = self.hits.over_games;
        self.hits.clear();
        self.hits.menu_number = self.opened;
        if now.menu_open && !on_top {
            self.hits.games.extend_from_slice(&self.games);
        }
        // Nothing here lights up under a window of the game. What of ours lies over that is where it was in the last frame.
        self.hits.over_games = over_games;
        let mouse = now.mouse.filter(|at| self.holds() || !self.hits.covered(*at));
        self.hits.over_games = Default::default();
        // After a pause the zoom goes on from where it was.
        let passed = (seconds - self.clock).clamp(0.0, 0.1);
        let passed = if passed.is_nan() { 0.0 } else { passed as f32 };
        self.clock = seconds;

        if screen != self.screen {
            self.screen = screen;
            (self.menu, self.list, self.held) = (None, None, None);
            self.open.edit_mut().into_iter().for_each(Edit::drop);
            self.open.panel_mut().into_iter().for_each(Panel::forget);
            self.pins.window.iter_mut().for_each(pin_window::PinWindow::forget);
            self.ask_for_art(true);
        }
        if std::mem::take(&mut self.lost) {
            self.tiles.forget_places();
            self.paper.lose();
            self.ask_for_art(true);
        }
        self.upload_art(mouse, &mut list.uploads);
        // The map itself comes first, however coarse. Each of these waits for a frame without another upload.
        if !self.tiles.has_first() {
            self.names.upload(&mut list.uploads, self.behaviour.layers.full);
            self.pins.upload(&mut list.uploads);
            self.moving.art.upload(&mut list.uploads);
            self.paper.upload(&mut list.uploads);
        }

        if !now.me.is_empty() {
            self.turn_to(now.me);
        }
        let now = &Snapshot { visible: now.visible && self.known(), mouse, ..*now };
        (self.visible, self.menu_open, self.number) = (now.visible, now.menu_open, now.number);
        if now.visible {
            self.full.wait(passed, now.menu_open);
            self.greet(now.zone);
        }
        self.target = now.target;
        self.dots.advance(passed, now);
        self.can_scan = now.can_scan;
        if now.game_window > 0 {
            self.game_window = now.game_window;
        }
        self.scan.advance(self.clock, now.visible.then_some(now.zone));
        if now.visible {
            let index = &self.index;
            let map = index.map_at(now.zone, now.map, now.at);
            self.floor.see(self.clock, now.number, now.zone, map, |id| index.has(id));
        }
        self.find_rooms(now);
        self.close_what_ended(now);
        // The compass has pictures only while it shows, and a tab of the settings can change that.
        if self.shows(Widget::Compass) == self.sheets.asked[Widget::Compass].items.is_empty() {
            self.ask_for_art(false);
        }
        self.hits.opens = self.behaviour.open;
        // In a menu the key may be the game's. A fallen player has one open all the time, in which there is nothing to type.
        let has_key = !now.menu_open || now.fallen || self.full_visible();
        self.hits.toggles = !self.types() && self.can_show() && has_key;
        if self.full_visible() {
            self.full_map(passed, now, list);
        } else {
            self.full.hide();
            self.end_hold();
            if now.visible && !self.hidden {
                if let Some(at) = now.mouse {
                    self.drag(at, Some(now.number));
                }
                if self.shows(Widget::Minimap) {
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
                if self.open.is_none() && self.menu.is_none() {
                    list.over = from..list.batches.len();
                }
                self.over_widgets(now, list);
            } else {
                self.tiles.stop();
            }
        }
        self.settings_panel(now, list);
    }

    /// Also while nothing shows: what was seen on this floor counts later.
    fn find_rooms(&mut self, now: &Snapshot) {
        if !self.index.has_areas(now.zone) {
            return self.rooms.leave();
        }
        let home = self.home().filter(|home| home.zone == now.zone);
        let home = home.map(|id| (id, &self.index.zones[&id.zone].maps[&id.map]));
        if self.rooms.walk(self.clock, now.zone, now.at, home, now.visible) {
            self.moving.forget();
        }
    }

    /// What shows of this map while some of its rooms are hidden.
    fn seen_of(&self, map: MapId) -> Option<Seen> {
        self.rooms.of(map).filter(|_| self.behaviour.rooms)
    }

    /// The menu, the panel and the edit mode end with what they are for. So nothing keeps the mouse that nobody can see.
    fn close_what_ended(&mut self, now: &Snapshot) {
        let shows = now.visible && !self.hidden;
        // First the settings: with them goes the full map that only their tab shows, and what is open on it.
        self.open.close_what_ended(shows, self.full_visible(), now.menu_open);
        let full = self.full_visible();
        let game_menu = now.menu_open && !self.full.pinned() && self.open.only() != Some(Widget::Fullmap);
        if !shows || game_menu || self.menu.as_ref().is_some_and(|m| m.map.is_some() != full) {
            self.menu = None;
        }
        if !shows || game_menu || !full {
            self.list = None;
        }
        // The window of a pin is on the full map, and what the game asks for comes before it. A menu that was open first does not.
        self.pins.window.take_if(|window| {
            window.free |= !now.menu_open;
            !full || now.menu_open && window.free
        });
    }

    fn front(&self) -> Widget {
        if self.full_visible() { Widget::Fullmap } else { Widget::Minimap }
    }

    fn settings_panel(&mut self, now: &Snapshot, list: &mut DrawList) {
        let shows = self.shows(Widget::Minimap) && !self.full_visible();
        if self.open.panel().is_none() {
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
        let (compass, interface) = ([place.width, place.height], self.size());
        let (behaviour, can_hide) = (&self.behaviour, !self.cannot_hide);
        let what = panel::PanelState { behaviour, interface, minimap, compass, names, one, can_hide };
        let sheet = &self.sheets.ready[Widget::Fullmap];
        let (Some(panel), Some(layout), Some(sheet)) = (self.open.panel_mut(), &self.layout, sheet) else { return };
        let scale = Scale::new(layout.screen.h, self.sheets.sizes[Widget::Fullmap]).ui();
        let mut p = Pictures { list, clip: layout.screen, sheet };
        let (screen, over) = ([scale, layout.screen.w, layout.screen.h], (layout.view, shows));
        panel.draw(&mut p, &self.themes[Widget::Fullmap], &what, screen, over, now.mouse, &mut self.hits);
        self.hits.closes = true;
    }

    fn want_names(&mut self, subject: names::Subject, full: bool) {
        let Some(files) = &self.files else { return };
        let Some(letters) = &self.sheets.ready[Widget::Fullmap] else { return };
        // While it is resized the names stay as they are, and what has no room is cut off.
        let room = self.window.as_ref().map_or(f32::INFINITY, |window| window.title().1.w);
        let room = if self.held.is_some() { self.names.room() } else { room };
        // Those in the title are drawn before the full map opens, so always in its look.
        let theme = &self.themes[Widget::Fullmap];
        let tone = self.sheets.worn[Widget::Fullmap].drawn_in(self.tone);
        let scale = Scale::new(self.screen[1] as f32, self.sheets.sizes[Widget::Fullmap]);
        self.names.want(subject, full, &self.index, scale, theme, tone, &files.words, letters, room);
    }

    /// What the tile thread should do, when that changed.
    pub fn wanted(&mut self) -> Option<Wanted> {
        let (told, map) = (&self.told, self.tiles.map());
        let data = self.names.missing().filter(|_| self.visible);
        let front = self.sheets.of(self.front());
        if told.art.iter().zip(self.sheets.asked.iter()).all(|((_, told), (_, art))| told.version == art.version)
            && told.front == front
            && told.zip.0 == self.zip.0
            && told.labels.version == self.names.asked.version
            && told.pin_art.version == self.pins.asked.version
            && told.moving_art.version == self.moving.art.asked.version
            && Arc::ptr_eq(&told.pins, self.pins.changes())
            && told.paper == self.paper.asked
            && Arc::ptr_eq(&told.looks, &self.numbers.known)
            && told.data == data
            && told.map == map
            && told.tiles == self.tiles.asked()
            && told.received == self.received
            && told.me == self.me
            && told.game_window == self.game_window
            && told.keep.version == self.keep.version
        {
            return None;
        }
        self.told = Wanted {
            art: self.sheets.asked.clone(),
            front,
            zip: self.zip,
            labels: self.names.asked.clone(),
            pin_art: self.pins.asked.clone(),
            moving_art: self.moving.art.asked.clone(),
            pins: self.pins.changes().clone(),
            looks: self.numbers.known.clone(),
            paper: self.paper.asked,
            map,
            me: self.me,
            game_window: self.game_window,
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
}

/// Tracking ends when the dot of the tracked one shows. From then on that has the ring of name watch, and nobody else.
fn hand_over(scan: &mut Scan, dots: &mut Dots, scene: &Scene, clock: f64, holds: impl Fn([f32; 2]) -> bool) {
    let sight = Sight { scene, dots, clock, half: 0.0, here: true, ends: true };
    if let Some(one) = scan.met(&sight, holds) {
        scan.arrive(clock);
        dots.follow(one);
    }
}

/// `route`: whether the hand-drawn way of the map shows.
fn viewed(map: MapId, look: u32, route: bool, view: &View, reach: Reach) -> Viewed {
    let (at, across) = (view.at.map(|v| v / pack::UNITS), view.pixels_per_unit * pack::UNITS);
    Viewed { map, at, across, reach, look, route }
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
