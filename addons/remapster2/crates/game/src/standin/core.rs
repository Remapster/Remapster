//! STAND-IN for `rm_core::Core` and `rm_raster::Worker`: a turning test picture from made-up tiles, one button, and a full map
//! that is one colour with a mark at the mouse, and a menu with one choice that is another. The stand-in game in tests/standin knows this picture.
use rm_core::{
    draw::{Argb, Batch, DrawList, Pixels, Rect, Tex, Upload, Vertex, WHITE},
    input::{Area, Button, Full, Hits, Typed},
    packets::Order,
    scan::Heard,
    state::{Action, Cell, Chord, Crowd, Hold, Key, Moving, Name, Snapshot, World},
    widget::{PerWidget, Widget},
    work::{ArtRequest, Done, MapId, TILE, TileKey, Wanted},
};
use rm_raster as _;
use std::{collections::VecDeque, path::PathBuf, sync::Arc};

const SHEET: Tex = Tex::Sheet(Widget::Minimap);
const VIEW: Rect = Rect { x: 60.0, y: 60.0, w: 260.0, h: 260.0 };
/// As large as its picture, so that every pixel shows one of the picture's own.
const BUTTON: Rect = Rect { x: 400.0, y: 60.0, w: 64.0, h: 64.0 };
/// The stand-in for the compass, where the stand-in game has its interface.
const OVER: Rect = Rect { x: 184.0, y: 200.0, w: 12.0, h: 12.0 };
const TILES: u8 = 4;
/// The full map: over all of the above.
const FULL: Rect = Rect { x: 40.0, y: 40.0, w: 430.0, h: 430.0 };
/// Its menu, from where it was opened, and the choice in it.
const MENU: Rect = Rect { x: 0.0, y: 10.0, w: 80.0, h: 60.0 };
const CHOICE: Rect = Rect { x: 0.0, y: 10.0, w: 80.0, h: 30.0 };
/// It is drawn in this many batches, as many as the tiles of a 4K screen, and then as this many small squares a side in one
/// batch, more than all names of a map take.
const FULL_BATCHES: u32 = 104;
const FULL_SQUARES: u16 = 60;

#[derive(Clone)]
pub struct Folders {
    pub maps: PathBuf,
    pub themes: PathBuf,
    pub settings: PathBuf,
}

pub struct Core {
    pub command: &'static str,
    art: Arc<ArtRequest>,
    missing: Vec<TileKey>,
    received: u64,
    changed: bool,
    pending: VecDeque<Upload>,
    ready: bool,
    shown: bool,
    visible: bool,
    zoomed: bool,
    turn: bool,
    on_top: bool,
    compass: bool,
    hides: bool,
    /// Another number for each request for the full map's picture; it is there or it is not.
    labels: Arc<ArtRequest>,
    labels_there: bool,
    full: Full,
    held: bool,
    types: bool,
    menu: Option<[f32; 2]>,
    hits: Hits,
    told_hits: Hits,
    frames: u32,
}

fn key(n: u32) -> TileKey {
    TileKey {
        map: MapId { zone: 1, map: 0 },
        level: 1,
        x: (n % u32::from(TILES)) as u8,
        y: (n / 4 % 7) as u8,
        look: 0,
        route: false,
    }
}

impl Core {
    pub fn new() -> Core {
        let mut core = Core {
            command: "",
            art: Arc::default(),
            missing: vec![],
            received: 0,
            changed: false,
            pending: VecDeque::new(),
            ready: false,
            shown: true,
            visible: false,
            zoomed: false,
            turn: true,
            on_top: false,
            compass: false,
            hides: false,
            labels: Arc::default(),
            labels_there: false,
            full: Full::Hidden,
            held: false,
            types: false,
            menu: None,
            hits: Hits::default(),
            told_hits: Hits::default(),
            frames: 0,
        };
        core.device_lost();
        core
    }
    pub fn device_lost(&mut self) {
        self.art = Arc::new(ArtRequest { version: self.art.version + 1, ..Default::default() });
        self.missing = (0..u32::from(TILES)).map(key).collect();
        self.pending.clear();
        (self.ready, self.changed) = (false, true);
        self.ask_for_labels();
    }
    fn ask_for_labels(&mut self) {
        self.labels_there = false;
        if self.full != Full::Hidden {
            self.labels = Arc::new(ArtRequest { version: self.labels.version + 1, ..Default::default() });
            self.changed = true;
        }
    }
    pub fn chat(&mut self) -> Option<String> {
        None
    }
    fn full_shows(&self, s: &Snapshot) -> bool {
        let open = self.full == Full::Pinned || (self.full == Full::Open && !s.menu_open);
        self.ready && self.shown && s.visible && open
    }
    pub fn on_top(&self, s: &Snapshot) -> bool {
        if self.full_shows(s) { !s.menu_open } else { self.on_top }
    }
    pub fn hides_compass(&self) -> bool {
        self.hides
    }
    pub fn can_hide_compass(&mut self, can: bool) {
        crate::standin::note_can_hide(can);
    }
    pub fn needs_camera(&self) -> bool {
        self.compass
    }
    pub fn act(&mut self, a: Action) {
        crate::standin::note_action(a);
        let menu = self.menu.take();
        self.types = a == Action::Back;
        match a {
            Action::OpenMenu(at) if self.full != Full::Hidden => self.menu = Some(at),
            Action::Escape if menu.is_none() && self.full == Full::Open => self.full = Full::Hidden,
            Action::ToggleFull if !(self.visible && self.shown) => {}
            Action::ToggleFull if self.full == Full::Hidden => {
                self.full = Full::Open;
                self.ask_for_labels();
            }
            Action::ToggleFull | Action::CloseFull => self.full = Full::Hidden,
            Action::TogglePin if self.full != Full::Hidden => {
                self.full = if self.full == Full::Open { Full::Pinned } else { Full::Open };
            }
            Action::Hold(..) => self.held = true,
            Action::Drop(_) => self.held = false,
            Action::ToggleWidget(_) => self.compass = !self.compass,
            Action::ToggleHideCompass => self.hides = !self.hides,
            Action::OnTop(on) => self.on_top = on,
            Action::Show(on) => self.shown = on,
            Action::ZoomIn => self.zoomed = true,
            Action::ZoomOut => self.zoomed = false,
            Action::Turn(_) => self.turn = !self.turn,
            _ => {}
        }
    }
    /// `rmap back` in the stand-in game begins to type.
    pub fn types(&self) -> bool {
        self.types && self.visible
    }
    pub fn cannot_type(&mut self) {
        self.types = false;
    }
    pub fn typed(&mut self, typed: Typed) {
        self.types &= !matches!(typed, Typed::Enter | Typed::Escape);
        crate::standin::note_typed(&format!("{typed:?} "));
    }
    pub fn paste(&mut self, text: &str) {
        crate::standin::note_typed(&format!("Pasted({text}) "));
    }
    pub fn map_at(&self, _zone: u16, said: Option<u8>, _at: World) -> Option<u8> {
        said
    }
    pub fn crowd(&mut self, crowd: &Crowd) {
        crate::standin::note_crowd(crowd);
    }
    pub fn games_windows(&mut self, _at: Option<&[Rect]>) {}

    pub fn moving(&mut self, now: &Moving) {
        crate::standin::note_moving(now);
    }
    pub fn hear(&mut self, heard: &Heard) {
        crate::standin::note_heard(heard);
    }
    pub fn scanned(&mut self, ago: f64) {
        crate::standin::note_scanned(ago);
    }
    pub fn name(&mut self, name: impl Fn(u16) -> Option<Name>) {
        crate::standin::note_names([1, 21, 24].map(name));
    }
    pub fn order(&mut self) -> Option<Order> {
        crate::standin::order()
    }
    pub fn done(&mut self, done: Done) {
        match done {
            Done::Art { version, sheet, around: Some([mask, frame]), .. } if version == self.art.version => {
                for (to, pixels) in [(SHEET, sheet), (Tex::Mask, mask), (Tex::Frame, frame)] {
                    self.pending.push_back(Upload { to, pixels });
                }
            }
            Done::Labels { version, sheet, .. } if version == self.labels.version => {
                self.pending.push_back(Upload { to: Tex::Labels, pixels: sheet });
                self.labels_there = true;
            }
            Done::Tile { key, pixels } => {
                self.received += 1;
                self.missing.retain(|k| *k != key);
                self.pending.push_back(Upload { to: Tex::Tile(key.x.into()), pixels });
                self.changed = true;
            }
            _ => {}
        }
    }
    pub fn wanted(&mut self) -> Option<Wanted> {
        std::mem::take(&mut self.changed).then(|| Wanted {
            art: PerWidget::new(|w| if w == Widget::Minimap { self.art.clone() } else { Default::default() }),
            labels: self.labels.clone(),
            tiles: self.missing.clone(),
            received: self.received,
            ..Default::default()
        })
    }
    pub fn hits(&mut self, to: &mut Hits) -> bool {
        let changed = self.hits != self.told_hits;
        if changed {
            self.told_hits.clone_from(&self.hits);
            to.clone_from(&self.hits);
        }
        changed
    }
    pub fn frame(&mut self, seconds: f64, _screen: [u32; 2], s: &Snapshot, list: &mut DrawList) {
        list.clear();
        self.hits.clear();
        self.hits.opens = Some(Chord { ctrl: false, alt: true, shift: false, key: Key::Letter(b'M') });
        self.visible = s.visible;
        self.ready |= list.uploads.is_empty() && self.pending.is_empty() && self.missing.is_empty();
        self.frames += 1;
        if self.ready && self.turn && self.frames.is_multiple_of(40) {
            self.missing.push(key(self.frames / 40)); // another tile now and then, as when the player walks
            self.changed = true;
        }
        list.uploads.extend(self.pending.drain(..self.pending.len().min(2)));
        let shows = self.ready && self.shown && s.visible;
        if !shows {
            return;
        }
        self.hits.toggles = self.full_shows(s) || !s.menu_open;
        if self.full_shows(s) {
            let there = self.labels_there && self.pending.is_empty();
            self.full_map(if there { Tex::Labels } else { SHEET }, s.mouse, list);
            return;
        }
        let area = area(BUTTON);
        self.hits.buttons.push(Button { does: Action::ZoomIn, area });
        self.hits.ours = Some(area);
        let turn = if self.turn { seconds as f32 * 0.6 } else { 0.0 };
        for n in 0..TILES {
            let (w, h) = (VIEW.w / 2.0, VIEW.h / 2.0);
            let at = Rect { x: VIEW.x + f32::from(n % 2) * w, y: VIEW.y + f32::from(n / 2) * h, w, h };
            quad(list, Tex::Tile(n.into()), Some(VIEW), at, turn + s.heading, WHITE);
        }
        quad(list, Tex::Frame, None, VIEW, 0.0, WHITE);
        if self.compass {
            quad(list, SHEET, None, OVER, 0.0, 0xFF00_FF00);
            list.over = list.batches.len() - 1..list.batches.len();
        }
        quad(list, SHEET, None, BUTTON, 0.0, if self.zoomed { 0xFFFF_0000 } else { WHITE });
    }

    fn full_map(&mut self, tex: Tex, mouse: Option<[f32; 2]>, list: &mut DrawList) {
        self.hits.holds.push((Hold::Map, area(FULL)));
        (self.hits.ours, self.hits.full) = (Some(area(FULL)), self.full);
        let moved = |r: Rect, [x, y]: [f32; 2]| Rect { x: r.x + x, y: r.y + y, ..r };
        if let Some(at) = self.menu {
            self.hits.menu = Some(area(moved(MENU, at)));
            let does = Action::Copy(Cell { column: 7, row: 7 });
            self.hits.choices.push(Button { does, area: area(moved(CHOICE, at)) });
        }
        for _ in 0..FULL_BATCHES {
            quad(list, tex, None, FULL, 0.0, WHITE);
        }
        let first = list.vertices.len() as u32;
        let side = FULL.w / f32::from(FULL_SQUARES);
        for n in 0..FULL_SQUARES * FULL_SQUARES {
            let (x, y) = (f32::from(n % FULL_SQUARES), f32::from(n / FULL_SQUARES));
            quad(list, tex, None, Rect { x: FULL.x + x * side, y: FULL.y + y * side, w: side, h: side }, 0.0, WHITE);
        }
        // All of them in one batch.
        list.batches.truncate(FULL_BATCHES as usize);
        list.batches.push(Batch { tex, mask: None, first, count: list.vertices.len() as u32 - first });
        if let Some([x, y]) = mouse.filter(|m| area(FULL).has(*m)) {
            let color = if self.held { 0xFFFF_0000 } else { WHITE };
            quad(list, SHEET, None, Rect { x: x - 6.0, y: y - 6.0, w: 12.0, h: 12.0 }, 0.0, color);
        }
        if let Some(at) = self.menu {
            quad(list, SHEET, None, moved(MENU, at), 0.0, 0xFF00_FF00);
        }
    }
}

fn area(r: Rect) -> Area {
    let half = [r.w / 2.0, r.h / 2.0];
    Area { middle: [r.x + half[0], r.y + half[1]], half, round: false }
}

fn quad(list: &mut DrawList, tex: Tex, mask: Option<Rect>, r: Rect, turn: f32, color: Argb) {
    let first = list.vertices.len() as u32;
    let (sin, cos) = turn.sin_cos();
    let part = if turn == 0.0 { 1.0 } else { 0.7 };
    for (a, b) in [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (0.0, 1.0), (1.0, 0.0), (1.0, 1.0)] {
        let (x, y) = ((a - 0.5) * part, (b - 0.5) * part);
        let (u, v) = (0.5 + x * cos - y * sin, 0.5 + x * sin + y * cos);
        list.vertices.push(Vertex { x: r.x + a * r.w, y: r.y + b * r.h, u, v, color });
    }
    list.batches.push(Batch { tex, mask, first, count: 6 });
}

pub struct Worker {
    art: u32,
    labels: u32,
    sent: u64,
    settings: PathBuf,
    /// The line for the console is sent.
    told: bool,
}
impl Worker {
    pub fn new(folders: Folders) -> Self {
        let _ = (folders.maps, folders.themes);
        Self { art: 0, labels: 0, sent: 0, settings: folders.settings, told: false }
    }
    pub fn step_short(&mut self, _: &Wanted) -> Option<Done> {
        None
    }

    /// Leaves a file behind, for tests/standin/run.sh.
    pub fn finish(&mut self, _wanted: &Wanted) {
        let _ = std::fs::create_dir_all(&self.settings);
        let _ = std::fs::write(self.settings.join("finished"), "");
    }
    pub fn step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if !std::mem::replace(&mut self.told, true) {
            return Some(Done::Console("standin_console".into()));
        }
        if wanted.art[Widget::Minimap].version != self.art {
            self.art = wanted.art[Widget::Minimap].version;
            let far = |x: u32, y: u32| (x as f32 - 127.5).hypot(y as f32 - 127.5);
            return Some(Done::Art {
                widget: Widget::Minimap,
                version: self.art,
                sheet: picture(vec![], 64, |x, y| if x == 10 || y == 50 { 0xFF00_0000 } else { WHITE }),
                places: vec![],
                left_out: Default::default(),
                around: Some([
                    picture(vec![], 256, |x, y| ((127.0 - far(x, y)).clamp(0.0, 1.0) * 255.0) as u32 * 0x0101_0101),
                    picture(vec![], 256, |x, y| if (122.0..127.0).contains(&far(x, y)) { 0xFF40_2A14 } else { 0 }),
                ]),
            });
        }
        if wanted.labels.version != self.labels {
            self.labels = wanted.labels.version;
            let mut sheet = picture(vec![], 1024, |_, _| 0xFF20_60A0);
            sheet.h = 512; // as large as real ones get
            sheet.data.truncate(1024 * 512 * 4);
            return Some(Done::Labels { version: self.labels, sheet, places: vec![] });
        }
        let key = *wanted.tiles.get(usize::try_from(self.sent - wanted.received).ok()?)?;
        self.sent += 1;
        let ground = [0xFFE8_D8B0, 0xFFDC_C89A, 0xFFD0_E0B0, 0xFFB0_D0E0][usize::from(key.x) % 4];
        let pixels = picture(spare(), TILE, |x, y| if x % 64 < 5 || y % 64 < 5 { 0xFF3A_2A1A } else { ground });
        Some(Done::Tile { key, pixels })
    }
}

fn picture(mut data: Vec<u8>, n: u32, f: impl Fn(u32, u32) -> Argb) -> Pixels {
    data.clear();
    data.extend((0..n * n).flat_map(|i| f(i % n, i / n).to_le_bytes()));
    Pixels { w: n, h: n, data }
}
