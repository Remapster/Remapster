//! The tile thread's work: reads the map pack and draws tiles, icons and text.
#![forbid(unsafe_code)]
use resvg::usvg::{FontdbResolver, Tree};
use rm_core::{
    draw::Pixels,
    pack::Index,
    work::{Done, LEVELS, MapId, TILE, TILE_MAP, TileKey, Wanted},
};
use std::{
    collections::{BTreeMap, VecDeque},
    panic::{AssertUnwindSafe, catch_unwind},
    path::PathBuf,
    sync::Arc,
};

mod art;
mod pack;
mod svg;

/// Free memory that must be there before a piece of work, in one block. Rust ends the program when memory runs out, so this
/// has to be asked before. Drawing a tile takes a few MB.
const SPARE_MEMORY: usize = 32 << 20;

pub struct Folders {
    /// The map pack.
    pub maps: PathBuf,
    /// Our `data` folder, for `fonts` and `icons`.
    pub data: PathBuf,
}

pub struct Worker {
    folders: Folders,
    fonts: FontdbResolver,
    index: Option<Arc<Index>>,
    /// The version of the art that was drawn last.
    art: u32,
    /// The same for the names.
    labels: u32,
    /// The map whose data was sent last, while it is still wanted.
    data: Option<MapId>,
    /// Maps that were read once: whether they can be drawn.
    good: BTreeMap<MapId, bool>,
    /// The map that is being drawn, by its file.
    map: Option<(String, Tree)>,
    /// How many tiles were handed out, and those the core had not received yet, oldest first.
    sent: u64,
    on_the_way: VecDeque<TileKey>,
}

impl Worker {
    pub fn new(folders: Folders) -> Self {
        Self {
            fonts: svg::fonts(&folders.data.join("fonts")),
            folders,
            index: None,
            art: 0,
            labels: 0,
            data: None,
            good: BTreeMap::new(),
            map: None,
            sent: 0,
            on_the_way: VecDeque::new(),
        }
    }

    /// Does the most important piece of work. `None`: nothing to do, or no memory for it now; ask again later. The caller must
    /// deliver every `Done`, as a tile counts as on its way until the core has counted it. Needs a stack of 512 KB.
    pub fn step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if Vec::<u8>::new().try_reserve_exact(SPARE_MEMORY).is_err() {
            return None;
        }
        let Some(index) = self.index.clone() else {
            let index = Arc::new(guarded(|| pack::index(&self.folders.maps)).unwrap_or_default());
            self.index = Some(index.clone());
            return Some(Done::Index(index));
        };
        if wanted.art.version != self.art {
            self.art = wanted.art.version;
            return Some(art::draw(&wanted.art, &self.folders.data, &self.fonts));
        }
        // A small file, and the names cannot be asked for without it.
        if wanted.data != self.data {
            self.data = wanted.data;
            if let Some(map) = wanted.data {
                let read = file(&index, map).map(|file| guarded(|| pack::data(&self.folders.maps, file)));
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
        // The map itself comes first, however coarse, then its names, then what makes it sharper.
        if wanted.labels.version != self.labels && next.is_none_or(|key| key.level > 0) {
            self.labels = wanted.labels.version;
            if self.labels != 0 {
                return Some(art::labels(&wanted.labels, &self.folders.data, &self.fonts));
            }
        }
        let key = *next?;
        if let Some(bad) = self.load(&index, key.map) {
            return Some(bad);
        }
        let (_, tree) = self.map.as_ref()?;
        match guarded(|| Ok(tile(tree, key, spare()))) {
            Ok(pixels) => {
                self.sent += 1;
                self.on_the_way.push_back(key);
                Some(Done::Tile { key, pixels })
            }
            Err(_) => Some(self.bad(key.map)),
        }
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
            let Ok(tree) = read else { return Some(self.bad(map)) };
            self.map = Some((file.into(), tree));
        }
        self.good.insert(map, true);
        None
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
                let one = tile(tree, TileKey { map, level, x: middle - 1 + x, y: middle - 1 + y }, Vec::new());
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
