//! STAND-IN for `rm_core::Core`, `rm_core::input` and `rm_raster::Worker`: a turning test picture from made-up tiles, and one
//! button. The stand-in game in tests/standin knows this picture.
use rm_core::{
    draw::{Argb, Batch, DrawList, Pixels, Rect, Tex, Upload, Vertex, WHITE},
    state::{Action, Snapshot},
    work::{ArtRequest, Done, MapId, TILE, TileKey, Wanted},
};
use rm_raster as _;
use std::{collections::VecDeque, path::PathBuf, sync::Arc};

const VIEW: Rect = Rect { x: 60.0, y: 60.0, w: 260.0, h: 260.0 };
/// As large as its picture, so that every pixel shows one of the picture's own.
const BUTTON: Rect = Rect { x: 400.0, y: 60.0, w: 64.0, h: 64.0 };
const TILES: u8 = 4;

#[derive(Clone)]
pub struct Folders {
    pub maps: PathBuf,
    pub data: PathBuf,
}

#[derive(Clone, Copy, Default)]
pub struct Hits {
    button: Option<Rect>,
}
#[derive(Clone, Copy)]
pub struct MouseEvent {
    pub kind: MouseKind,
    pub at: [f32; 2],
}
#[derive(Clone, Copy, PartialEq)]
pub enum MouseKind {
    Move,
    LeftDown,
    LeftUp,
    Wheel(i32),
    Other,
}
pub struct Answer {
    pub used: bool,
    pub action: Option<Action>,
}
#[derive(Default)]
pub struct Mouse {
    pressed: bool,
}
impl Mouse {
    pub fn event(&mut self, hits: &Hits, e: MouseEvent) -> Answer {
        let on =
            hits.button.is_some_and(|b| (b.x..b.x + b.w).contains(&e.at[0]) && (b.y..b.y + b.h).contains(&e.at[1]));
        match e.kind {
            MouseKind::LeftDown => {
                self.pressed = on;
                Answer { used: on, action: None }
            }
            MouseKind::LeftUp if std::mem::take(&mut self.pressed) => {
                Answer { used: true, action: on.then_some(Action::ZoomIn) }
            }
            MouseKind::Wheel(n) => Answer { used: on, action: (on && n > 0).then_some(Action::ZoomIn) },
            _ => Answer { used: false, action: None },
        }
    }
}

pub struct Core {
    art: Arc<ArtRequest>,
    missing: Vec<TileKey>,
    received: u64,
    changed: bool,
    pending: VecDeque<Upload>,
    ready: bool,
    shown: bool,
    zoomed: bool,
    turn: bool,
    hits: Option<bool>,
    frames: u32,
}

fn key(n: u32) -> TileKey {
    TileKey { map: MapId { zone: 1, map: 0 }, level: 1, x: (n % u32::from(TILES)) as u8, y: (n / 4 % 7) as u8 }
}

impl Core {
    pub fn new(_skin: &str) -> Result<Core, String> {
        let mut core = Core {
            art: Arc::default(),
            missing: vec![],
            received: 0,
            changed: false,
            pending: VecDeque::new(),
            ready: false,
            shown: true,
            zoomed: false,
            turn: true,
            hits: None,
            frames: 0,
        };
        core.device_lost();
        Ok(core)
    }
    pub fn device_lost(&mut self) {
        self.art = Arc::new(ArtRequest { version: self.art.version + 1, ..Default::default() });
        self.missing = (0..u32::from(TILES)).map(key).collect();
        self.pending.clear();
        (self.ready, self.changed) = (false, true);
    }
    pub fn act(&mut self, a: Action) {
        match a {
            Action::Show(on) => self.shown = on,
            Action::ZoomIn => self.zoomed = true,
            Action::ZoomOut => self.zoomed = false,
            Action::ToggleRotate => self.turn = !self.turn,
            Action::ToggleLock | Action::OnTop(_) => {}
        }
    }
    pub fn done(&mut self, done: Done) {
        match done {
            Done::Art { version, sheet, mask, frame, .. } if version == self.art.version => {
                for (to, pixels) in [(Tex::Sheet, sheet), (Tex::Mask, mask), (Tex::Frame, frame)] {
                    self.pending.push_back(Upload { to, pixels });
                }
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
            art: self.art.clone(),
            map: None,
            tiles: self.missing.clone(),
            received: self.received,
        })
    }
    pub fn hits(&mut self) -> Option<Hits> {
        self.hits.take().map(|there| Hits { button: there.then_some(BUTTON) })
    }
    pub fn frame(&mut self, seconds: f64, _screen: [u32; 2], s: &Snapshot, list: &mut DrawList) {
        list.clear();
        let was = self.ready && self.shown && s.visible;
        self.ready |= list.uploads.is_empty() && self.pending.is_empty() && self.missing.is_empty();
        let shows = self.ready && self.shown && s.visible;
        if shows != was || self.frames == 0 {
            self.hits = Some(shows);
        }
        self.frames += 1;
        if self.ready && self.turn && self.frames.is_multiple_of(40) {
            self.missing.push(key(self.frames / 40)); // another tile now and then, as when the player walks
            self.changed = true;
        }
        list.uploads.extend(self.pending.drain(..self.pending.len().min(2)));
        if !shows {
            return;
        }
        let turn = if self.turn { seconds as f32 * 0.6 } else { 0.0 };
        for n in 0..TILES {
            let (w, h) = (VIEW.w / 2.0, VIEW.h / 2.0);
            let at = Rect { x: VIEW.x + f32::from(n % 2) * w, y: VIEW.y + f32::from(n / 2) * h, w, h };
            quad(list, Tex::Tile(n.into()), Some(VIEW), at, turn + s.heading, WHITE);
        }
        quad(list, Tex::Frame, None, VIEW, 0.0, WHITE);
        quad(list, Tex::Sheet, None, BUTTON, 0.0, if self.zoomed { 0xFFFF_0000 } else { WHITE });
    }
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
    sent: u64,
}
impl Worker {
    pub fn new(folders: Folders) -> Self {
        let _ = folders.maps;
        Self { art: 0, sent: 0 }
    }
    pub fn step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if wanted.art.version != self.art {
            self.art = wanted.art.version;
            let far = |x: u32, y: u32| (x as f32 - 127.5).hypot(y as f32 - 127.5);
            return Some(Done::Art {
                version: self.art,
                sheet: picture(vec![], 64, |x, y| if x == 10 || y == 50 { 0xFF00_0000 } else { WHITE }),
                places: vec![],
                mask: picture(vec![], 256, |x, y| ((127.0 - far(x, y)).clamp(0.0, 1.0) * 255.0) as u32 * 0x0101_0101),
                frame: picture(vec![], 256, |x, y| if (122.0..127.0).contains(&far(x, y)) { 0xFF40_2A14 } else { 0 }),
            });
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
