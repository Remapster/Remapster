//! The tile thread's work: reads the map pack and draws tiles, icons and text.
#![forbid(unsafe_code)]
use files::Files;
use look::Look;
use paper::Paper;
use pins::PinFile;
use resvg::usvg::{FontdbResolver, Tree};
use rm_core::{
    draw::Pixels,
    pack::Index,
    widget::{PerWidget, Widget},
    work::{ArtRequest, Done, LEVELS, MapId, PAPER_PARTS, PaperRequest, TILE, TILE_MAP, TileKey, Wanted},
};
use std::{
    collections::{BTreeMap, BTreeSet, VecDeque},
    panic::{AssertUnwindSafe, catch_unwind},
    path::PathBuf,
    sync::Arc,
    time::Duration,
};

mod art;
mod files;
mod font;
mod look;
mod marker;
mod pack;
mod package;
mod paper;
mod pins;
mod ship;
mod svg;
mod themes;
mod whole;
pub mod zip;

/// Free memory that must be there before a piece of work, in one block. Rust ends the program when memory runs out, so this
/// has to be asked before. Drawing a tile takes a few MB.
const SPARE_MEMORY: usize = 32 << 20;

#[derive(Clone)]
pub struct Folders {
    /// The map pack.
    pub maps: PathBuf,
    /// The theme packages of the players. An update never touches this one, nor the next.
    pub themes: PathBuf,
    /// The players' settings.
    pub settings: PathBuf,
}

pub struct Worker {
    folders: Folders,
    files: Files,
    pins: PinFile,
    /// Pictures and papers that somebody was told about: there are none.
    missing: BTreeSet<String>,
    /// Chat has said that files of the maps are damaged.
    told_damaged: bool,
    out: VecDeque<Done>,
    index: Option<Arc<Index>>,
    /// The version of the art that was drawn last.
    art: PerWidget<u32>,
    /// The maps have a look of their own, which no theme changes.
    fonts: FontdbResolver,
    /// The same for the names.
    labels: u32,
    /// And for the pins.
    pin_art: u32,
    /// The map whose data was sent last, while it is still wanted.
    data: Option<MapId>,
    /// Maps that were read once: whether they can be drawn.
    good: BTreeMap<MapId, bool>,
    /// The map that is being drawn, by its file.
    map: Option<(String, Tree)>,
    /// The paper of the last tone that was needed. `None` when it cannot be read: then its tiles are flat.
    paper: Option<(String, Option<Paper>)>,
    /// The version of the paper that was sent last, and which part of it comes next.
    papered: (u32, u8),
    /// How many tiles were handed out, and those the core had not received yet, oldest first.
    sent: u64,
    on_the_way: VecDeque<TileKey>,
}

impl Worker {
    pub fn new(folders: Folders) -> Self {
        Self {
            files: Files::new(folders.themes.clone(), folders.settings.clone()),
            pins: PinFile::new(folders.settings.clone()),
            folders,
            missing: BTreeSet::new(),
            told_damaged: false,
            out: VecDeque::new(),
            index: None,
            art: PerWidget::default(),
            fonts: look::compose(Widget::Fullmap, None).1.fonts,
            labels: 0,
            pin_art: 0,
            data: None,
            good: BTreeMap::new(),
            map: None,
            paper: None,
            papered: (0, PAPER_PARTS),
            sent: 0,
            on_the_way: VecDeque::new(),
        }
    }

    /// Does the most important piece of work. `None`: nothing to do, or no memory for it now; ask again later. The caller must
    /// deliver every `Done`, as a tile counts as on its way until the core has counted it. Needs a stack of 512 KB.
    pub fn step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if Vec::<u8>::new().try_reserve_exact(SPARE_MEMORY).is_err() {
            return self.step_short(wanted);
        }
        // A file of a new theme and a tile in turn, so that the map goes on meanwhile.
        let worked = self.files.themes.step();
        self.other_step(wanted, spare).or_else(|| worked.then_some(Done::More))
    }

    fn other_step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if let Some(done) = self.out.pop_front().or_else(|| self.files.step(wanted)) {
            return Some(done);
        }
        let Some(index) = self.index.clone() else {
            let index = Arc::new(guarded(|| pack::index(&self.folders.maps)).unwrap_or_else(|why| {
                self.damaged("index", &why);
                Index::default()
            }));
            self.index = Some(index.clone());
            return Some(Done::Index(index));
        };
        if let Some(done) = self.pins.step(&wanted.pins, &index.names) {
            return Some(done);
        }
        let mut widgets = Widget::ALL;
        widgets.sort_by_key(|widget| *widget != wanted.front);
        for widget in widgets {
            let art = &wanted.art[widget];
            if art.version != self.art[widget] {
                self.art[widget] = art.version;
                return Some(self.drawn(art, art::draw));
            }
        }
        // Small, and somebody who chooses a symbol waits for it.
        if wanted.pin_art.version != self.pin_art {
            self.pin_art = wanted.pin_art.version;
            return Some(self.drawn(&wanted.pin_art, art::pins));
        }
        // A small file, and the names cannot be asked for without it.
        if wanted.data != self.data {
            self.data = wanted.data;
            if let Some(map) = wanted.data {
                let read = |file| guarded(|| pack::data(&self.folders.maps, file)).map_err(|why| (file, why));
                let read = file(&index, map).map(read);
                if let Some(Err((file, why))) = &read {
                    self.damaged(file, why);
                }
                return Some(Done::Data(map, Arc::new(read.and_then(Result::ok).unwrap_or_default())));
            }
        }
        while self.on_the_way.len() as u64 > self.sent.saturating_sub(wanted.received) {
            self.on_the_way.pop_front();
        }

        // So that a map that cannot be drawn is known even before one of its tiles is wanted.
        if let Some(map) = wanted.map
            && !self.good.contains_key(&map)
            && let Some(bad) = self.load(&index, map)
        {
            return Some(bad);
        }
        let next = wanted
            .tiles
            .iter()
            .find(|key| self.good.get(&key.map) != Some(&false) && valid(key) && !self.on_the_way.contains(key));
        // The map itself comes first, however coarse, then the paper around it and its names, then what makes it sharper.
        let coarse_is_there = next.is_none_or(|key| key.level > 0);
        let PaperRequest { version, tone } = wanted.paper;
        if version != self.papered.0 {
            self.papered = (version, 0);
        }
        let part = self.papered.1;
        if part < PAPER_PARTS && coarse_is_there {
            self.papered.1 += 1;
            if let Some(tone) = tone
                && let Some(paper) = self.paper(&index, tone.as_str())
            {
                return Some(Done::Paper { version, part, pixels: paper.part(part, spare()) });
            }
        }
        if wanted.labels.version != self.labels && coarse_is_there {
            self.labels = wanted.labels.version;
            if self.labels != 0 {
                return Some(self.drawn(&wanted.labels, art::labels));
            }
        }
        let key = *next?;
        if let Some(bad) = self.load(&index, key.map) {
            return Some(bad);
        }
        if key.paper
            && let Some(tone) = index.tone(key.map.zone).map(|(name, _)| name)
        {
            self.paper(&index, tone.as_str());
        }
        let (_, tree) = self.map.as_ref()?;
        let paper = self.paper.as_ref().and_then(|(_, paper)| paper.as_ref()).filter(|_| key.paper);
        let drawn = guarded(|| {
            let mut pixels = tile(tree, key, spare());
            paper.inspect(|paper| paper.lay([key.level, key.x, key.y], &mut pixels));
            Ok(pixels)
        });
        match drawn {
            Ok(pixels) => {
                self.sent += 1;
                self.on_the_way.push_back(key);
                Some(Done::Tile { key, pixels })
            }
            Err(_) => Some(self.bad(key.map)),
        }
    }

    /// In place of `step` when the game is short of memory: the players' pins are still written, and nothing else is done.
    pub fn step_short(&mut self, wanted: &Wanted) -> Option<Done> {
        let none = BTreeMap::new();
        self.pins.step(&wanted.pins, self.index.as_ref().map_or(&none, |index| &index.names))
    }

    /// The last step of a session: writes the settings and the pins that are not written yet.
    pub fn finish(&mut self, wanted: &Wanted) {
        self.files.finish(wanted);
        let none = BTreeMap::new();
        self.pins.finish(&wanted.pins, self.index.as_ref().map_or(&none, |index| &index.names));
    }

    /// For tests: how often it looks at the files.
    pub fn look_every(&mut self, every: Duration) {
        self.files.look_every(every);
        self.pins.look_every(every);
    }

    /// Draws with the theme of the widget that it is for, and tells once about each picture that is not there.
    fn drawn(&mut self, art: &ArtRequest, draw: fn(&ArtRequest, &Look) -> (Done, Vec<String>)) -> Done {
        let (done, missing) = draw(art, self.files.look_of(art.widget));
        for name in missing {
            if self.missing.insert(name.clone()) {
                let of = art.widget.called();
                self.out
                    .push_back(Done::Say(format!("The theme of the {of} needs a picture {name} in its folder icons.")));
            }
        }
        done
    }

    /// Makes `map` the current one, unless it cannot be drawn.
    fn load(&mut self, index: &Index, map: MapId) -> Option<Done> {
        let Some(file) = file(index, map) else { return Some(self.bad(map)) };
        if self.map.as_ref().is_none_or(|(current, _)| current != file) {
            // First, so that two maps are never in memory together.
            self.map = None;
            let read = guarded(|| {
                let tree = svg::parse(&pack::svg(&self.folders.maps, file)?, "", &self.fonts)?;
                if tree.size().width() != tree.size().height() {
                    return Err("not square".into());
                }
                Ok(tree)
            });
            let tree = match read {
                Ok(tree) => tree,
                Err(why) => {
                    self.damaged(file, &why);
                    return Some(self.bad(map));
                }
            };
            self.map = Some((file.into(), tree));
        }
        self.good.insert(map, true);
        None
    }

    /// The paper of a tone, read if it is not the last one. When that does not go, the log says so, once.
    fn paper(&mut self, index: &Index, tone: &str) -> Option<&Paper> {
        if self.paper.as_ref().is_none_or(|(name, _)| name != tone) {
            // First, so that two are never in memory together.
            self.paper = None;
            let read = guarded(|| {
                let about = index.tones.get(tone).ok_or("not in the index")?;
                let [r, g, b, _] = about.paper.0;
                Paper::read(&self.folders, tone, [r, g, b])
            });
            if let Err(why) = &read
                && self.missing.insert(format!("paper of {tone}"))
            {
                // Players send us the log, and their name may be in the folder.
                let why = why.replace(&self.folders.maps.display().to_string(), "maps");
                self.out.push_back(Done::Log(format!("The paper \"{tone}\" of the maps is flat: {why}")));
            }
            self.paper = Some((tone.into(), read.ok()));
        }
        self.paper.as_ref()?.1.as_ref()
    }

    /// A file of the map pack cannot be used, most often as somebody unpacked only a part of the zip or into the wrong folder. Without
    /// this it looks like a zone that has no map yet. Chat hears of it once, and the log of each file.
    fn damaged(&mut self, file: &str, why: &str) {
        if !std::mem::replace(&mut self.told_damaged, true) {
            let says = "Files of the maps are missing, damaged or of another version. Close the game and unpack the whole zip of the \
                        addon again.";
            self.out.push_back(Done::Say(says.into()));
        }
        // Players send us the log, and their name may be in the folder.
        let why = why.replace(&self.folders.maps.display().to_string(), "maps");
        self.out.push_back(Done::Log(format!("The file \"{file}\" of the maps cannot be used: {why}")));
    }

    fn bad(&mut self, map: MapId) -> Done {
        self.good.insert(map, false);
        self.map = None;
        Done::NoMap(map)
    }
}

fn file(index: &Index, map: MapId) -> Option<&str> {
    Some(&index.zones.get(&map.zone)?.maps.get(&map.map)?.file)
}

fn valid(key: &TileKey) -> bool {
    key.level < LEVELS && u32::from(key.x.max(key.y)) < 1 << key.level
}

fn tile(tree: &Tree, key: TileKey, data: Vec<u8>) -> Pixels {
    let scale = (TILE_MAP << key.level) as f32 / tree.size().width();
    let from = [key.x, key.y].map(|n| i32::from(n) * TILE_MAP as i32 - 1);
    svg::draw(tree, [scale; 2], from, TILE, TILE, data)
}

/// A panic in the libraries costs one map and not the thread. What was half done is dropped by the caller.
fn guarded<T>(work: impl FnOnce() -> Result<T, String>) -> Result<T, String> {
    catch_unwind(AssertUnwindSafe(work)).unwrap_or_else(|_| Err("panic".into()))
}

#[cfg(test)]
mod tests {
    use super::*;
    use resvg::usvg::FontdbResolver;

    /// How two pictures differ: the largest step of a colour, and the share of pixels with a step above 4 of 255.
    fn compare(a: impl Iterator<Item = u8>, b: impl Iterator<Item = u8>) -> (u8, f64) {
        let steps: Vec<u8> = a.zip(b).map(|(a, b)| a.abs_diff(b)).collect();
        let (pixels, _) = steps.as_chunks::<4>();
        let off = pixels.iter().filter(|p| p.iter().any(|d| *d > 4)).count();
        (steps.iter().copied().max().unwrap(), off as f64 / pixels.len() as f64)
    }

    /// The four tiles around the middle of the map against one picture of the same place, borders included. Tiles that all
    /// look like the one picture agree with each other, so filtering shows no seam.
    fn seams(tree: &Tree, level: u8) -> (u8, f64) {
        let (side, middle) = (2 * TILE_MAP + 2, 1u8 << (level - 1));
        let scale = (TILE_MAP << level) as f32 / tree.size().width();
        let from = (i32::from(middle) - 1) * TILE_MAP as i32 - 1;
        let whole = svg::draw(tree, [scale; 2], [from; 2], side, side, Vec::new());
        let map = MapId { zone: 0, map: 0 };
        [(0, 0), (1, 0), (0, 1), (1, 1)]
            .map(|(x, y)| {
                let one =
                    tile(tree, TileKey { map, level, x: middle - 1 + x, y: middle - 1 + y, paper: false }, Vec::new());
                let row = |i: u32| {
                    let start = (((u32::from(y) * TILE_MAP + i) * side + u32::from(x) * TILE_MAP) * 4) as usize;
                    &whole.data[start..start + (TILE * 4) as usize]
                };
                compare(one.data.iter().copied(), (0..TILE).flat_map(row).copied())
            })
            .into_iter()
            .fold((0, 0.0), |worst, one| (worst.0.max(one.0), worst.1.max(one.1)))
    }

    #[test]
    fn tiles_look_like_one_large_picture() {
        let wave = |a: f32| {
            (0..=64).map(|i| format!("L{},{} ", i * 8, 256.0 + a * (i as f32 * 0.7).sin())).collect::<String>()
        };
        let svg = format!(
            "<svg xmlns='http://www.w3.org/2000/svg' width='2048' height='2048' viewBox='0 0 512 512'>\
             <clipPath id='c'><path d='M0,512 {0} L512,512 Z'/></clipPath><rect width='512' height='512' fill='#edd08e'/>\
             <path shape-rendering='crispEdges' opacity='.8' clip-path='url(#c)' fill='#8f8c62' d='M0,512 {1} L512,512 Z'/>\
             <g fill='none' stroke='#432206' stroke-width='.75'><path d='M0,256 {0}'/>\
             <path stroke-dasharray='1.25 .75' d='M0,250 {1}'/><path d='M10,10 C500,20 20,500 500,500'/></g></svg>",
            wave(60.0),
            wave(90.0)
        );
        let tree = svg::parse(svg.as_bytes(), "", &FontdbResolver::default()).unwrap();
        for level in [1, 3, 5] {
            let (step, share) = seams(&tree, level);
            assert!(share < 0.0005, "level {level}: {:.3}% differ, by up to {step}", share * 100.0);
        }
    }
}
