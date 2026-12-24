//! What the addon does, without the game: no unsafe code, no Windows, no files, no threads.
//!
//! Contracts between the parts: `state` (launcher to core), `draw` (core to renderer), `work` (core to the tile thread and
//! back), `pack` (the map pack) and `swap` (how values cross threads). `input` runs on the launcher's thread, the rest on the
//! game's drawing thread, behind `Core`.
#![forbid(unsafe_code)]

pub mod draw;
pub mod input;
#[expect(dead_code, reason = "the full map comes next")]
mod labels;
mod layout;
pub mod pack;
mod paint;
mod skin;
pub mod state;
pub mod swap;
mod tiles;
mod view;
pub mod work;
mod zones;

use draw::{DrawList, Rect, Tex, Upload, WHITE};
use input::{Area, Button, Hits};
use layout::{COLUMNS, Icon, Layout, ROWS};
use paint::{Paint, quad};
use skin::Skin;
use state::{Action, Chord, Key, Snapshot};
use std::{collections::BTreeSet, sync::Arc};
use tiles::{Look, Tiles};
use view::{View, Zoom};
use work::{ArtRequest, Done, MapId, Place, Wanted};
use zones::Floor;

/// The sheet's size and where each picture is on it.
struct Sheet {
    size: [f32; 2],
    places: Vec<Place>,
}

pub struct Core {
    skin: Skin,
    index: Arc<pack::Index>,
    /// Maps that turned out not to be drawable.
    broken: BTreeSet<MapId>,
    floor: Floor,
    zoom: Zoom,
    /// The map turns with the player.
    turns: bool,
    locked: bool,
    show: bool,
    on_top: bool,
    clock: f64,

    screen: [u32; 2],
    layout: Option<Layout>,
    art: Arc<ArtRequest>,
    /// There when the pictures of `art` are uploaded or about to be.
    sheet: Option<Sheet>,
    art_uploads: Vec<Upload>,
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
            turns: skin.minimap.turns,
            locked: true,
            show: true,
            on_top: false,
            clock: 0.0,
            screen: [0; 2],
            layout: None,
            art: Arc::default(),
            sheet: None,
            art_uploads: Vec::new(),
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
            }
            Done::Art { version, sheet, places, mask, frame } => {
                // An older one is for another screen size or for textures that are gone.
                if version == self.art.version {
                    self.sheet = Some(Sheet { size: [sheet.w as f32, sheet.h as f32], places });
                    self.art_uploads.extend(
                        [(Tex::Sheet, sheet), (Tex::Mask, mask), (Tex::Frame, frame)]
                            .map(|(to, pixels)| Upload { to, pixels }),
                    );
                }
            }
            Done::Tile { key, pixels } => {
                self.received += 1;
                self.tiles.done(key, pixels);
            }
            Done::Labels { .. } | Done::Data(..) => {}
            Done::NoMap(map) => {
                self.broken.insert(map);
            }
        }
    }

    pub fn act(&mut self, action: Action) {
        match action {
            Action::ZoomIn => self.zoom.step(true),
            Action::ZoomOut => self.zoom.step(false),
            Action::ToggleRotate => self.turns = !self.turns,
            Action::ToggleLock => self.locked = !self.locked,
            Action::Show(show) => self.show = show,
            Action::OnTop(on) => self.on_top = on,
            _ => {}
        }
    }

    /// Whether the next frame's list belongs over everything the game draws, or under its menus. The renderer asks before `frame`.
    pub fn on_top(&self) -> bool {
        self.on_top
    }

    /// Opens and closes the full map.
    pub fn full_key(&self) -> Option<Chord> {
        Some(Chord { ctrl: false, alt: true, shift: false, key: Key::Letter(b'M') })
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
        let zoom = self.zoom.after(passed);

        if screen != self.screen {
            self.screen = screen;
            self.layout = Layout::new(&self.skin, screen);
            if let Some(l) = &self.layout {
                self.tiles.resize([l.screen.w, l.screen.h], l.reach);
            }
            self.ask_for_art();
        }
        if std::mem::take(&mut self.lost) {
            self.tiles.forget_places();
            self.ask_for_art();
        }
        list.uploads.append(&mut self.art_uploads);

        if !now.visible {
            return;
        }
        let in_index = |id: MapId| self.index.zones.get(&id.zone)?.maps.get(&id.map);
        self.floor.see(now, |id| in_index(id).is_some());
        let shown = self.floor.id().filter(|id| !self.broken.contains(id));
        let map = shown.and_then(|id| Some((id, in_index(id)?)));
        let (Some(layout), Some((id, map))) = (&self.layout, map) else {
            self.tiles.stop();
            return;
        };
        let at = map.units(now.at);
        // Farther than any map reaches, or no number at all.
        if !at.iter().all(|v| v.abs() < 1e5) || !self.show {
            return;
        }

        let heading = if now.heading.is_finite() { now.heading % std::f32::consts::TAU } else { 0.0 };
        let (turn, arrow) = if self.turns { (-heading, 0.0) } else { (0.0, heading) };
        let view = View::new(at, layout.view.middle(), zoom * layout.scale, turn);
        let look = Look {
            map: id,
            at: at.map(|v| v / pack::UNITS),
            across: view.pixels_per_unit * pack::UNITS,
            reach: layout.reach,
        };
        self.tiles.look(look, &mut list.uploads);
        // Without the mask there is no telling where the map ends.
        let Some(sheet) = &self.sheet else { return };

        let paper = self.skin.colours.paper.premultiplied();
        draw_map(list, layout, &self.tiles, &view, paper);
        let mut picture = Pictures { list, screen: layout.screen, sheet };
        picture.icon(Icon::Arrow, view.middle, arrow);
        let whole = Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 };
        let frame = Paint { tex: Tex::Frame, part: whole, color: WHITE, mask: None };
        quad(picture.list, layout.screen, layout.frame.corners(), frame);
        let north = layout.north_spot(turn);
        picture.icon(Icon::NorthPoint, north, turn);
        picture.icon(Icon::North, north, 0.0);
        for (does, middle) in &layout.buttons {
            let icon = match does {
                Action::ZoomIn => Icon::ZoomIn,
                Action::ZoomOut => Icon::ZoomOut,
                _ if self.locked => Icon::Lock,
                _ => Icon::Unlocked,
            };
            picture.icon(icon, *middle, 0.0);
            let area = Area { middle: *middle, half: [layout.button / 2.0; 2], round: true };
            self.hits.buttons.push(Button { does: *does, area });
        }
        if let (Some(middle), Some([column, row])) = (layout.position, zones::cell(map, now.at)) {
            picture.icon(Icon::Pill, middle, 0.0);
            picture.position(middle, self.skin.sizes.text * layout.scale, [COLUMNS + column, ROWS + row]);
        }
        self.hits.ours = (!self.locked).then(|| layout.map_area());
    }

    /// What the tile thread should do, when that changed.
    pub fn wanted(&mut self) -> Option<Wanted> {
        let (told, map) = (&mut self.told, self.tiles.map());
        if told.art.version == self.art.version
            && told.map == map
            && told.tiles == self.tiles.wanted
            && told.received == self.received
        {
            return None;
        }
        *told = Wanted {
            art: self.art.clone(),
            map,
            tiles: self.tiles.wanted.clone(),
            received: self.received,
            ..Default::default()
        };
        Some(told.clone())
    }

    /// Where the buttons are, when that changed.
    pub fn hits(&mut self) -> Option<Hits> {
        if self.hits == self.told_hits {
            return None;
        }
        self.told_hits.clone_from(&self.hits);
        Some(self.hits.clone())
    }

    /// The pictures for this layout are not there: a new version of the request, so that the tile thread draws them again.
    fn ask_for_art(&mut self) {
        self.sheet = None;
        self.art_uploads.clear();
        let version = self.art.version + 1;
        if let Some(l) = &self.layout {
            self.art = Arc::new(l.art(&self.skin, version));
        }
    }
}

/// The paper, then each cell of the map from its own tile or a coarser one.
fn draw_map(list: &mut DrawList, layout: &Layout, tiles: &Tiles, view: &View, paper: draw::Argb) {
    let clip = layout.view.and(layout.screen);
    let whole = Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 };
    // The mask itself in the paper's colour is a piece of paper of the view's shape.
    quad(list, clip, layout.mask.corners(), Paint { tex: Tex::Mask, part: whole, color: paper, mask: None });
    let side = pack::UNITS / (1u32 << tiles.level) as f32;
    for cell in &tiles.cells {
        if let Some((tex, part)) = tiles.picture(*cell) {
            let units = Rect { x: f32::from(cell.x) * side, y: f32::from(cell.y) * side, w: side, h: side };
            let corners = units.corners().map(|c| view.place(c));
            quad(list, clip, corners, Paint { tex, part, color: WHITE, mask: Some(layout.mask) });
        }
    }
}

/// Draws from the sheet, at the size the pictures have there.
struct Pictures<'a> {
    list: &'a mut DrawList,
    screen: Rect,
    sheet: &'a Sheet,
}

impl Pictures<'_> {
    /// `turn`: clockwise, about its middle.
    fn icon(&mut self, icon: Icon, middle: [f32; 2], turn: f32) {
        let p = self.sheet.places[icon as usize];
        let (w, h) = (p.w as f32, p.h as f32);
        let view = View::new([w / 2.0, h / 2.0], middle, 1.0, turn);
        self.put(p, Rect { x: 0.0, y: 0.0, w, h }.corners().map(|c| view.place(c)));
    }

    /// Texts of the sheet one after another, on whole pixels, their middle at `middle`.
    fn position(&mut self, middle: [f32; 2], size: f32, texts: [usize; 2]) {
        let texts = texts.map(|t| self.sheet.places[t]);
        let mut x = (middle[0] - texts.iter().map(|t| t.advance).sum::<f32>() / 2.0).round();
        // Capitals are about 0.7 of the size high.
        let base = (middle[1] + size * 0.35).round();
        for t in texts {
            let at = Rect { x: x + t.dx.round(), y: base + t.dy.round(), w: t.w as f32, h: t.h as f32 };
            self.put(t, at.corners());
            x += t.advance.round();
        }
    }

    fn put(&mut self, p: Place, corners: [[f32; 2]; 4]) {
        if p.w == 0 {
            return; // could not be drawn
        }
        let [w, h] = self.sheet.size;
        let part = Rect { x: p.x as f32 / w, y: p.y as f32 / h, w: p.w as f32 / w, h: p.h as f32 / h };
        quad(self.list, self.screen, corners, Paint { tex: Tex::Sheet, part, color: WHITE, mask: None });
    }
}
