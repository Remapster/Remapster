//! What the addon does, without the game: no unsafe code, no Windows, no files, no threads.
//!
//! Contracts between the parts: `state` (launcher to core), `draw` (core to renderer), `work` (core to the tile thread and
//! back), `pack` (the map pack) and `swap` (how values cross threads). `input` runs on the launcher's thread, the rest on the
//! game's drawing thread, behind `Core`.
#![forbid(unsafe_code)]

mod dots;
pub mod draw;
mod full;
pub mod input;
pub mod labels;
mod layout;
mod marks;
mod menu;
mod names;
pub mod pack;
mod paint;
mod sheet;
mod skin;
pub mod state;
pub mod swap;
mod tiles;
pub mod view;
mod window;
pub mod work;
mod zones;

use dots::{Dots, Scene};
use draw::{DrawList, Rect, Tex, Upload, WHITE};
use full::{Full, Pointer};
use input::{Area, Button, Hits};
use layout::Layout;
use marks::Marks;
use menu::{Menu, Thing};
use names::Names;
use paint::{Paint, quad};
use sheet::{Icon, Pictures, Sheet};
use skin::Skin;
use state::{Action, Chord, Crowd, Layers, Snapshot, ViewKind};
use std::{collections::BTreeSet, sync::Arc};
use tiles::{Look, Reach, Tiles};
use view::{View, Zoom};
use window::{Content, Window};
use work::{ArtRequest, Done, MapId, Wanted};
use zones::Floor;

pub struct Core {
    skin: Skin,
    index: Arc<pack::Index>,
    /// Maps that turned out not to be drawable.
    broken: BTreeSet<MapId>,
    floor: Floor,
    /// The minimap's.
    zoom: Zoom,
    full: Full,
    /// The menu of a right click on the full map.
    menu: Option<Menu>,
    /// The last frame of the full map had tiles, and with them names and dots.
    map_drawn: bool,
    /// The map turns with the player.
    turns: bool,
    locked: bool,
    show: bool,
    on_top: bool,
    clock: f64,
    /// Of the last snapshot.
    menu_open: bool,
    visible: bool,
    dots: Dots,
    marks: Marks,
    /// Of the minimap and of the full map, as `ViewKind` counts them.
    layers: [Layers; 2],

    screen: [u32; 2],
    layout: Option<Layout>,
    window: Option<Window>,
    css: String,
    art: Arc<ArtRequest>,
    /// There when all pictures of `art` are uploaded or about to be.
    sheet: Option<Sheet>,
    /// The pictures of `art` that are finished but not uploaded yet, one for each frame, and then their sheet.
    art_uploads: Vec<Upload>,
    next_sheet: Option<Sheet>,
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
    /// Takes the text of `data/skin.toml`. An error is one line for the chat and names the line of the file.
    pub fn new(skin: &str) -> Result<Self, String> {
        let skin = Skin::parse(skin)?;
        Ok(Self {
            index: Arc::default(),
            broken: BTreeSet::new(),
            floor: Floor::default(),
            zoom: Zoom::new(skin.zoom),
            full: Full::default(),
            menu: None,
            map_drawn: false,
            turns: skin.minimap.turns,
            locked: true,
            show: true,
            on_top: false,
            clock: 0.0,
            menu_open: false,
            visible: false,
            dots: Dots::default(),
            marks: Marks::default(),
            layers: [skin.layers.minimap, skin.layers.full],
            screen: [0; 2],
            layout: None,
            window: None,
            css: skin.css(),
            art: Arc::default(),
            sheet: None,
            art_uploads: Vec::new(),
            next_sheet: None,
            names: Names::default(),
            tiles: Tiles::default(),
            lost: false,
            received: 0,
            told: Wanted::default(),
            told_hits: Hits::default(),
            hits: Hits::default(),
            skin,
        })
    }

    /// Takes what the tile thread finished.
    pub fn done(&mut self, done: Done) {
        match done {
            Done::Index(index) => {
                self.index = index;
                self.broken.clear();
                self.marks = Marks::new(&self.index);
                // With the pictures of its markers.
                self.ask_for_art();
            }
            Done::Art { version, sheet, places, mask, frame } => {
                // An older one is for another screen size or for textures that are gone.
                if version == self.art.version {
                    let size = [sheet.w as f32, sheet.h as f32];
                    self.next_sheet = Some(Sheet { tex: Tex::Sheet, size, places });
                    self.art_uploads.extend(
                        [(Tex::Frame, frame), (Tex::Mask, mask), (Tex::Sheet, sheet)]
                            .map(|(to, pixels)| Upload { to, pixels }),
                    );
                }
            }
            Done::Tile { key, pixels } => {
                self.received += 1;
                self.tiles.done(key, pixels);
            }
            Done::Labels { version, sheet, places } => self.names.drawn(version, sheet, places),
            Done::Data(map, data) => self.names.data(map, data),
            Done::NoMap(map) => {
                self.broken.insert(map);
            }
        }
    }

    /// Everybody near the player, when there is a new list.
    pub fn crowd(&mut self, crowd: &Crowd) {
        let index = &self.index;
        self.dots.take(crowd, |id| index.zones.get(&id.zone).is_some_and(|z| z.maps.contains_key(&id.map)));
    }

    pub fn act(&mut self, action: Action) {
        let in_front = self.full_visible();
        // Whatever somebody asks for closes the menu.
        let menu = self.menu.take();
        match action {
            Action::OpenMenu(at) => self.menu = self.menu_at(at),
            Action::CloseMenu | Action::Copy(_) => {}
            Action::Escape if menu.is_none() && !self.full.pinned() => self.full.close(),
            Action::Escape => {}
            Action::Details => self.menu = menu.and_then(Menu::details),
            Action::CentreOn(units) => self.full.centre_on(units),
            Action::ZoomIn | Action::ZoomOut if in_front => self.full.zoom(action == Action::ZoomIn),
            Action::ZoomIn | Action::ZoomOut => self.zoom.step(action == Action::ZoomIn),
            Action::ZoomAt { closer, at } => self.full.zoom_at(closer, at),
            Action::ToggleRotate => self.turns = !self.turns,
            Action::ToggleLock => self.locked = !self.locked,
            Action::Show(show) => self.show = show,
            Action::OnTop(on) => self.on_top = on,
            // Nothing opens for later while everything hides.
            Action::ToggleFull if self.can_show() => self.full.toggle(),
            Action::ToggleFull => {}
            Action::CloseFull => self.full.close(),
            Action::TogglePin => self.full.toggle_pin(),
            Action::Centre => self.full.centre(),
            Action::Back => self.full.back(),
            Action::Go(map) => self.full.go(Some(map).filter(|m| self.can_draw(*m)), self.home()),
            Action::GoZone(zone) => self.full.go(self.first_map(zone), self.home()),
            Action::ToggleLayer(view, layer) => self.layers[view as usize].toggle(layer),
            Action::Watch(name, on) => self.dots.watch(name, on),
            Action::Hold(hold, at) => {
                if let Some(window) = &self.window {
                    self.full.hold(hold, at, window);
                }
            }
            Action::Drop(at) => {
                if let Some(window) = &self.window {
                    self.full.drop(at, window);
                }
            }
        }
    }

    /// The menu for what is here on the full map, if that shows and nothing of the window lies over it.
    fn menu_at(&self, at: [f32; 2]) -> Option<Menu> {
        let (id, view) = self.full.shown().filter(|_| self.full_visible())?;
        let window = self.window.as_ref().filter(|w| w.open_map(at))?;
        let layers = self.layers[ViewKind::Full as usize];
        let around = |[x, y]: [f32; 2], side: f32| Rect { x: x - side / 2.0, y: y - side / 2.0, w: side, h: side };

        // The dots lie on top of the rest.
        let map = &self.index.zones.get(&id.zone)?.maps.get(&id.map)?;
        let scene = Scene { view: &view, id, map, layers, target: None, height: 0.0 };
        let dot = self.skin.sizes.dots * window.scale;
        let dot = self.dots.at(&scene, at, dot).filter(|_| self.map_drawn && self.home() == Some(id));
        let found = self.names.labels.at(&view, window.map, at).filter(|_| self.map_drawn);
        let (thing, title, over, place) = if let Some((name, watched, on)) = dot {
            let over = around(on, 2.0 * self.skin.sizes.dots * window.scale);
            (Thing::Dot(name, watched), name.text(), over, view.units(on))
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
        let now = menu::Now { layers, turns: self.turns, locked: self.locked };
        Some(Menu::new(&self.skin, &now, id, thing, title, over, place))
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

    /// Whether the full map has a place now, as far as the last snapshot says.
    fn can_show(&self) -> bool {
        self.visible && self.show && self.window.is_some()
    }

    /// Whether the full map is what shows now.
    fn full_visible(&self) -> bool {
        self.can_show() && self.full.visible(self.menu_open)
    }

    /// Whether the next frame's list belongs over everything the game draws, or under its menus. The renderer asks before `frame`,
    /// with the snapshot that `frame` will get. The full map lies over all of it, but under a menu that is open.
    pub fn on_top(&self, now: &Snapshot) -> bool {
        let full = now.visible && self.show && self.window.is_some() && self.full.visible(now.menu_open);
        if full { !now.menu_open } else { self.on_top }
    }

    /// Opens and closes the full map. `None`: the skin names no key.
    pub fn full_key(&self) -> Option<Chord> {
        self.skin.full.open.map(|keys| keys.0)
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
            self.layout = Layout::new(&self.skin, screen);
            self.window = Window::new(&self.skin, screen);
            self.menu = None;
            if let Some(l) = &self.layout {
                let minimap = Reach::Round(l.reach);
                self.tiles.resize(minimap, self.window.as_ref().map_or(minimap, Window::reach));
            }
            self.ask_for_art();
        }
        if std::mem::take(&mut self.lost) {
            self.tiles.forget_places();
            self.ask_for_art();
        }
        if let Some(upload) = self.art_uploads.pop() {
            list.uploads.push(upload);
        }
        if self.art_uploads.is_empty() {
            self.sheet = self.next_sheet.take().or(self.sheet.take());
        }
        self.names.upload(&mut list.uploads);

        (self.visible, self.menu_open) = (now.visible, now.menu_open);
        self.dots.after(passed, now);
        if now.visible {
            let index = &self.index;
            self.floor.see(now.number, now.zone, now.map, |id| {
                index.zones.get(&id.zone).is_some_and(|z| z.maps.contains_key(&id.map))
            });
        }
        // While a menu hides it, or before it opens, the key would change nothing that can be seen.
        self.hits.toggles = self.can_show() && (!now.menu_open || self.full_visible());
        if self.full_visible() {
            self.full_map(passed, now, list);
        } else {
            self.full.hide();
            self.menu = None;
            if now.visible {
                self.minimap(passed, now, list);
            }
        }
    }

    fn minimap(&mut self, passed: f32, now: &Snapshot, list: &mut DrawList) {
        let zoom = self.zoom.after(passed);
        let (Some(layout), Some(id)) = (&self.layout, self.home()) else {
            self.tiles.stop();
            return;
        };
        self.names.want((id.zone, Some(id.map)), false, &self.index, layout.scale, &self.css);
        let map = &self.index.zones[&id.zone].maps[&id.map];
        let Some(at) = map.place(now.at).filter(|_| self.show) else { return };

        let heading = heading(now);
        let (turn, arrow) = if self.turns { (-heading, 0.0) } else { (0.0, heading) };
        let view = View::new(at, layout.view.middle(), zoom * layout.scale, turn);
        self.tiles.look_home(look(id, &view, Reach::Round(layout.reach)), &mut list.uploads);
        // Without the mask there is no telling where the map ends.
        let Some(sheet) = &self.sheet else { return };

        let whole = Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 };
        let clip = layout.view.and(layout.screen);
        // The mask itself in the paper's colour is a piece of paper of the view's shape.
        let paper = Paint { tex: Tex::Mask, part: whole, color: self.skin.colours.paper.premultiplied(), mask: None };
        quad(list, clip, layout.mask.corners(), paper);
        draw_tiles(list, clip, &self.tiles, &view, Some(layout.mask));
        let mut picture = Pictures { list, clip: layout.screen, sheet };
        let layers = self.layers[ViewKind::Minimap as usize];
        if let Some(data) = self.names.data_of(id) {
            self.marks.see(id, data, &self.index);
        }
        let (dot, mark) = (self.skin.sizes.dots * layout.scale, self.skin.sizes.markers * layout.scale);
        self.marks.draw(&mut picture, &view, id, layers, |at| layout.holds(at, mark / 2.0));
        let scene = Scene { view: &view, id, map, layers, target: now.target, height: now.at.height };
        self.dots.draw(&mut picture, &scene, |at| layout.holds(at, dot / 2.0));
        picture.icon(Icon::Arrow, view.middle, arrow, WHITE);
        let frame = Paint { tex: Tex::Frame, part: whole, color: WHITE, mask: None };
        quad(picture.list, layout.screen, layout.frame.corners(), frame);
        let north = layout.north_spot(turn);
        self.dots.draw_edges(&mut picture, &scene, layout, dot, north);
        picture.icon(Icon::NorthPoint, north, turn, WHITE);
        picture.icon(Icon::North, north, 0.0, WHITE);
        for (does, middle) in &layout.buttons {
            let icon = match does {
                Action::ZoomIn => Icon::ZoomIn,
                Action::ZoomOut => Icon::ZoomOut,
                Action::ToggleFull => Icon::Expand,
                _ if self.locked => Icon::Lock,
                _ => Icon::Unlocked,
            };
            picture.icon(icon, *middle, 0.0, WHITE);
            let area = Area { middle: *middle, half: [layout.button / 2.0; 2], round: true };
            self.hits.buttons.push(Button { does: *does, area });
        }
        if let (Some(middle), Some(cell)) = (layout.position, zones::cell(map, now.at)) {
            picture.icon(Icon::Pill, middle, 0.0, WHITE);
            picture.position(middle, self.skin.sizes.text * layout.scale, cell);
        }
        self.hits.ours = (!self.locked).then(|| layout.map_area());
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
        self.menu.take_if(|menu| shown.is_none_or(|(id, _)| id != menu.map));
        // While it is open nothing but the menu can be clicked.
        let mouse = now.mouse.filter(|_| self.menu.is_none());

        let subject = shown.map_or((now.zone, None), |(id, _)| (id.zone, Some(id.map)));
        self.names.want(subject, true, &self.index, window.scale, &self.css);
        match &shown {
            Some((id, view)) => self.tiles.look(look(*id, view, window.reach()), &mut list.uploads),
            None => self.tiles.stop(),
        }
        let layers = self.layers[ViewKind::Full as usize];
        self.names.labels.show(layers);
        self.map_drawn = false;
        let Some(sheet) = &self.sheet else { return };

        let mut on_map = None;
        let mut picture = Pictures { list, clip: window.map, sheet };
        window.ground(&mut picture);
        // Without the first tile the rest would lie on an empty sheet.
        if let Some((id, view)) = &shown
            && draw_tiles(picture.list, window.map, &self.tiles, view, None)
        {
            self.map_drawn = true;
            window.grid(&mut picture, view);
            window.shade(&mut picture);
            on_map = mouse.filter(|m| !self.full.holding() && window.open_map(*m));
            self.names.labels.draw(list, view, window.map, on_map, &mut self.hits.buttons);
            window.cut(&mut self.hits.buttons);
            let mut picture = Pictures { list, clip: window.map, sheet };
            let here = player.filter(|(home, _)| home == id);
            if let Some(map) = of(*id).filter(|_| here.is_some()) {
                let scene = Scene { view, id: *id, map, layers, target: now.target, height: now.at.height };
                self.dots.draw(&mut picture, &scene, |at| window.near_map(at));
            }
            if let Some((_, Some(at))) = here {
                picture.icon(Icon::Arrow, view.place(at), heading(now), WHITE);
            }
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
        };
        window.draw(list, sheet, &content, &mut self.hits);
        if let (Some((_, view)), Some(mouse)) = (&shown, on_map) {
            self.names.labels.draw_tip(list, view, window.map, mouse);
        }
        let (start, clip) = window.title();
        self.names.draw(list, subject, start, clip, window.scale);
        if let Some(menu) = &self.menu {
            let mut picture = Pictures { list, clip: window.all, sheet };
            menu.draw(&mut picture, &self.skin, window.scale, window.all, now.mouse, &mut self.hits);
        }
    }

    /// What the tile thread should do, when that changed.
    pub fn wanted(&mut self) -> Option<Wanted> {
        let (told, map) = (&self.told, self.tiles.map());
        let data = self.names.missing().filter(|_| self.visible);
        if told.art.version == self.art.version
            && told.labels.version == self.names.request.version
            && told.data == data
            && told.map == map
            && told.tiles == self.tiles.wanted
            && told.received == self.received
        {
            return None;
        }
        self.told = Wanted {
            art: self.art.clone(),
            labels: self.names.request.clone(),
            map,
            data,
            tiles: self.tiles.wanted.clone(),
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

    /// The pictures for this layout are not there: a new version of the request, so that the tile thread draws them again.
    fn ask_for_art(&mut self) {
        (self.sheet, self.next_sheet) = (None, None);
        self.art_uploads.clear();
        self.names.forget();
        let version = self.art.version + 1;
        if let Some(l) = &self.layout {
            self.art = Arc::new(l.art(&self.skin, version, &self.marks.pictures));
        }
    }
}

fn look(map: MapId, view: &View, reach: Reach) -> Look {
    Look { map, at: view.at.map(|v| v / pack::UNITS), across: view.pixels_per_unit * pack::UNITS, reach }
}

fn heading(now: &Snapshot) -> f32 {
    if now.heading.is_finite() { now.heading % std::f32::consts::TAU } else { 0.0 }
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
