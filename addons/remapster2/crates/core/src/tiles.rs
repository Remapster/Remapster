//! Which tiles a view needs, which are there, and what stands in for one that is missing.
use crate::{
    draw::{Pixels, Rect, Tex, Upload},
    work::{LEVELS, MapId, TILE, TILE_MAP, TileKey},
};

/// Map pixels per screen pixel. A level is kept until it is `SLACK` past these, so that it does not flip back and forth.
const SHARP: f32 = 0.7;
const SLACK: f32 = 1.05;
const SHARPEST: f32 = 2.0 * SHARP * SLACK;
/// This whole level of the current map is kept, as is level 0: a sharp enough stand-in anywhere.
const KEPT: u8 = 2;
const KEPT_TILES: usize = 1 + (1 << (2 * KEPT));
/// Tiles uploaded in one frame.
const UPLOADS: usize = 1;

/// What a view shows of a map.
#[derive(Clone, Copy, Debug)]
pub struct Look {
    pub map: MapId,
    /// The middle of the view, 0 to 1 across the map. May be outside.
    pub at: [f32; 2],
    /// The width of the whole map on the screen in pixels.
    pub across: f32,
    /// How far from its middle the view shows anything, in pixels. A circle, so that turning needs no other tiles.
    pub reach: f32,
}

/// A tile's place at some level, `far` tiles from the middle of the view.
#[derive(Clone, Copy, Debug)]
pub struct Cell {
    pub x: u8,
    pub y: u8,
    far: f32,
}

/// One texture.
#[derive(Clone, Default)]
struct Place {
    tile: Option<TileKey>,
    /// The last frame that needed it.
    used: u64,
}

#[derive(Default)]
pub struct Tiles {
    places: Vec<Place>,
    frame: u64,
    map: Option<MapId>,
    /// The level the view is drawn from, and its cells that the view shows, nearest first.
    pub level: u8,
    pub cells: Vec<Cell>,
    kept: Vec<Cell>,
    /// Finished, but not uploaded yet.
    waiting: Vec<(TileKey, Pixels)>,
    /// Most important first.
    pub wanted: Vec<TileKey>,
}

/// How many tiles a rectangle can touch at most, however it lies on them.
fn touched(w: f32, h: f32) -> usize {
    let side = |pixels: f32| (pixels * SHARPEST / TILE_MAP as f32) as usize + 2;
    side(w) * side(h)
}

impl Tiles {
    /// Sets the number of textures: enough for a map view as large as the screen or, turned, as large as `reach` says, for what
    /// is always kept, and a quarter more so that a step back finds its tiles. That is 60 MB at 1080p and 147 MB at 4K.
    pub fn resize(&mut self, screen: [f32; 2], reach: f32) {
        let seen = touched(screen[0], screen[1]).max(touched(2.0 * reach, 2.0 * reach));
        self.places.resize(seen + seen / 4 + UPLOADS + KEPT_TILES, Place::default());
    }

    /// Every texture is gone. What waits for its upload is not.
    pub fn forget_places(&mut self) {
        self.places.fill(Place::default());
    }

    /// The map whose tiles are wanted.
    pub fn map(&self) -> Option<MapId> {
        self.map
    }

    /// No map: nothing is needed.
    pub fn stop(&mut self) {
        self.map = None;
        self.cells.clear();
        self.waiting.clear();
        self.wanted.clear();
    }

    /// A finished tile. One that nobody wants any more, such as one of the last floor, is dropped.
    pub fn done(&mut self, tile: TileKey, pixels: Pixels) {
        if let Some(i) = self.wanted.iter().position(|w| *w == tile) {
            self.wanted.remove(i);
            self.waiting.push((tile, pixels));
        }
    }

    /// Finds out what the view needs, uploads what has come, and leaves in `wanted` what is still missing.
    pub fn look(&mut self, look: Look, uploads: &mut Vec<Upload>) {
        self.frame += 1;
        self.map = Some(look.map);
        self.level = level(look.across, self.level);
        cells_near(&mut self.cells, self.level, look, look.reach);
        cells_near(&mut self.kept, KEPT, look, f32::INFINITY);

        // What this frame could show is used before a new tile takes a place, so that none of it is thrown out.
        for p in &mut self.places {
            if p.tile.is_some_and(|t| t.map == look.map && (t.level == 0 || t.level == KEPT)) {
                p.used = self.frame;
            }
        }
        for i in 0..self.cells.len() {
            if let Some((place, _)) = self.find(self.cells[i]) {
                self.places[place].used = self.frame;
            }
        }

        let (level, cells) = (self.level, &self.cells);
        self.waiting.retain(|(t, _)| {
            let seen = || t.level == level && cells.iter().any(|c| (c.x, c.y) == (t.x, t.y));
            t.map == look.map && (t.level == 0 || t.level == KEPT || seen())
        });
        while uploads.len() < UPLOADS && !self.waiting.is_empty() {
            let oldest =
                self.places.iter_mut().enumerate().filter(|(_, p)| p.used < self.frame).min_by_key(|(_, p)| p.used);
            let Some((i, place)) = oldest else { break };
            let (tile, pixels) = self.waiting.remove(0);
            *place = Place { tile: Some(tile), used: self.frame };
            uploads.push(Upload { to: Tex::Tile(i as u16), pixels });
        }

        self.wanted.clear();
        let whole = Cell { x: 0, y: 0, far: 0.0 };
        self.want(0, whole);
        for i in 0..self.kept.len() {
            self.want(KEPT, self.kept[i]);
        }
        if self.level != 0 && self.level != KEPT {
            for i in 0..self.cells.len() {
                self.want(self.level, self.cells[i]);
            }
        }
    }

    fn want(&mut self, level: u8, c: Cell) {
        let Some(map) = self.map else { return };
        let tile = TileKey { map, level, x: c.x, y: c.y };
        if self.place_of(tile).is_none() && !self.waiting.iter().any(|(t, _)| *t == tile) {
            self.wanted.push(tile);
        }
    }

    fn place_of(&self, tile: TileKey) -> Option<usize> {
        self.places.iter().position(|p| p.tile == Some(tile))
    }

    /// The place that shows a cell of the current level, and which part of it: the tile itself, or the sharpest coarser one.
    fn find(&self, c: Cell) -> Option<(usize, Rect)> {
        let map = self.map?;
        (0..=self.level).find_map(|up| {
            let place = self.place_of(TileKey { map, level: self.level - up, x: c.x >> up, y: c.y >> up })?;
            // The cell's share of the coarser tile, inside the border of one pixel.
            let share = TILE_MAP as f32 / (1u32 << up) as f32;
            let start = |n: u8| (1.0 + (n & ((1u16 << up) - 1) as u8) as f32 * share) / TILE as f32;
            let side = share / TILE as f32;
            Some((place, Rect { x: start(c.x), y: start(c.y), w: side, h: side }))
        })
    }

    pub fn picture(&self, c: Cell) -> Option<(Tex, Rect)> {
        self.find(c).map(|(place, part)| (Tex::Tile(place as u16), part))
    }
}

/// The first level that is sharp enough, unless the one in use still will do.
fn level(across: f32, now: u8) -> u8 {
    let sharp = |level: u8| (TILE_MAP << level) as f32 / across;
    if (SHARP / SLACK..=SHARPEST).contains(&sharp(now)) {
        return now;
    }
    (0..LEVELS).find(|l| sharp(*l) >= SHARP).unwrap_or(LEVELS - 1)
}

/// Fills `cells` with those of a level less than `reach` screen pixels from the middle of the view, nearest first.
fn cells_near(cells: &mut Vec<Cell>, level: u8, look: Look, reach: f32) {
    cells.clear();
    let side = 1i32 << level;
    let [ax, ay] = look.at.map(|v| v * side as f32);
    let reach = reach / look.across * side as f32;
    // A number too large for i32 becomes the nearest one there is.
    let range = |a: f32| ((a - reach).floor() as i32).max(0)..=((a + reach).floor() as i32).min(side - 1);
    let away = |a: f32, n: i32| (n as f32 - a).max(a - (n + 1) as f32).max(0.0);
    for y in range(ay) {
        for x in range(ax) {
            let far = away(ax, x).hypot(away(ay, y));
            if far < reach {
                cells.push(Cell { x: x as u8, y: y as u8, far });
            }
        }
    }
    cells.sort_unstable_by(|a, b| a.far.total_cmp(&b.far).then((a.y, a.x).cmp(&(b.y, b.x))));
}

#[cfg(test)]
mod tests {
    use super::*;

    const MAP: MapId = MapId { zone: 9, map: 0 };
    const SCREEN: [f32; 2] = [1920.0, 1080.0];

    fn look(at: [f32; 2], across: f32) -> Look {
        Look { map: MAP, at, across, reach: 200.0 }
    }

    /// Frames in which everything wanted comes and is uploaded, until nothing is wanted.
    fn settle(t: &mut Tiles, l: Look) {
        for _ in 0..200 {
            t.look(l, &mut Vec::new());
            if t.wanted.is_empty() && t.waiting.is_empty() {
                return;
            }
            for w in t.wanted.clone() {
                t.done(w, Pixels::default());
            }
        }
        panic!("still wanted: {:?}", t.wanted);
    }

    #[test]
    fn the_level_is_sharp_enough_and_does_not_flip() {
        for i in 0..2000 {
            let across = 300.0 * 1.003f32.powi(i);
            let l = level(across, 0);
            let sharp = (TILE_MAP << l) as f32 / across;
            assert!(l == LEVELS - 1 || sharp >= SHARP / SLACK, "{across}: {sharp}");
            assert!(l == 0 || sharp <= SHARPEST, "{across}: {sharp}");
        }
        // At the change from one level to the next, a hair more or less changes nothing.
        let edge = 1020.0 / SHARP;
        let up = level(edge * 1.06, 1);
        assert_eq!(up, 2);
        assert_eq!(level(edge * 0.99, up), 2);
        assert_eq!(level(edge * 1.01, 1), 1);
    }

    #[test]
    fn wants_the_whole_map_first_then_the_kept_level_then_the_view() {
        let mut t = Tiles::default();
        t.resize(SCREEN, 200.0);
        t.look(look([0.3, 0.6], 8000.0), &mut Vec::new());
        assert_eq!(t.level, 4);
        let levels: Vec<_> = t.wanted.iter().map(|w| w.level).collect();
        assert_eq!(levels[..18], [vec![0], vec![2; 16], vec![4]].concat());
        assert!(levels[18..].iter().all(|l| *l == 4));
        assert_eq!(t.wanted[1], TileKey { map: MAP, level: 2, x: 1, y: 2 });
        // 0.3 * 16 = 4.8, 0.6 * 16 = 9.6, and 200 pixels are 0.4 tiles.
        let view: Vec<_> = t.wanted[17..].iter().map(|w| (w.x, w.y)).collect();
        assert_eq!(view, [(4, 9), (5, 9), (4, 10)]);
    }

    #[test]
    fn one_upload_a_frame_and_none_while_one_is_left_over() {
        let mut t = Tiles::default();
        t.resize(SCREEN, 200.0);
        let (l, mut uploads) = (look([0.5, 0.5], 4000.0), Vec::new());
        t.look(l, &mut uploads);
        for w in t.wanted.clone() {
            t.done(w, Pixels::default());
        }
        t.look(l, &mut uploads);
        t.look(l, &mut uploads);
        assert_eq!(uploads.len(), 1, "the first is left over");
        let first = uploads.remove(0);
        t.look(l, &mut uploads);
        assert_eq!(uploads.len(), 1);
        assert!(uploads[0].to != first.to);
    }

    #[test]
    fn a_coarser_tile_stands_in_until_the_right_one_comes() {
        let mut t = Tiles::default();
        t.resize(SCREEN, 200.0);
        let l = look([0.7, 0.2], 16000.0);
        t.look(l, &mut Vec::new());
        assert_eq!((t.level, t.picture(t.cells[0])), (5, None));
        let show = |t: &mut Tiles, level: u8| {
            let c = t.cells[0];
            let up = 5 - level;
            t.done(TileKey { map: MAP, level, x: c.x >> up, y: c.y >> up }, Pixels::default());
            t.look(l, &mut Vec::new());
            t.picture(t.cells[0]).unwrap().1
        };
        // Cell 22, 6 of 32: at level 2 it is in tile 2, 0 and there 6/8 across and 6/8 down.
        assert_eq!((t.cells[0].x, t.cells[0].y), (22, 6));
        let near = |r: Rect, x: f32, y: f32, w: f32| {
            let want = [1.0 + 510.0 * x, 1.0 + 510.0 * y, 510.0 * w, 510.0 * w].map(|v| v / 512.0);
            assert!([r.x, r.y, r.w, r.h].iter().zip(want).all(|(a, b)| (a - b).abs() < 1e-6), "{r:?} is not {want:?}");
        };
        near(show(&mut t, 0), 22.0 / 32.0, 6.0 / 32.0, 1.0 / 32.0);
        near(show(&mut t, 2), 0.75, 0.75, 0.125);
        near(show(&mut t, 5), 0.0, 0.0, 1.0);
    }

    #[test]
    fn a_tile_of_another_floor_is_dropped() {
        let mut t = Tiles::default();
        t.resize(SCREEN, 200.0);
        t.look(look([0.5, 0.5], 4000.0), &mut Vec::new());
        let old = t.wanted[0];
        t.done(old, Pixels::default());
        let other = Look { map: MapId { zone: 9, map: 1 }, ..look([0.5, 0.5], 4000.0) };
        let mut uploads = Vec::new();
        t.look(other, &mut uploads);
        t.done(TileKey { x: 1, level: 2, ..old }, Pixels::default());
        t.look(other, &mut uploads);
        assert!(uploads.is_empty() && t.waiting.is_empty());
        assert!(t.wanted.iter().all(|w| w.map == other.map));
    }

    #[test]
    fn what_the_view_shows_always_has_a_place_and_the_oldest_goes_first() {
        // The largest view a skin allows, at the sharpest, all over the map.
        for (screen, reach) in [([1920.0, 1080.0], 425.0), ([640.0, 480.0], 189.0), ([3840.0, 2160.0], 849.0)] {
            let mut t = Tiles::default();
            t.resize(screen, reach);
            let places = t.places.len();
            for i in 0..60 {
                let f = i as f32;
                let at = [0.5 + 0.45 * (f * 0.7).sin(), 0.5 + 0.45 * (f * 1.1).cos()];
                let l = Look { map: MAP, at, across: 4000.0 * 1.09f32.powi(i % 30), reach };
                settle(&mut t, l);
                for c in &t.cells {
                    let tile = TileKey { map: MAP, level: t.level, x: c.x, y: c.y };
                    assert!(t.place_of(tile).is_some(), "{tile:?} is missing at {l:?}");
                }
                let kept = t.places.iter().filter(|p| p.tile.is_some_and(|t| t.level == 0 || t.level == KEPT));
                assert_eq!(kept.count(), KEPT_TILES);
            }
            assert_eq!(t.places.len(), places);
        }
    }

    #[test]
    fn nothing_the_view_shows_is_thrown_out_even_when_places_run_short() {
        let mut t = Tiles::default();
        t.resize(SCREEN, 200.0);
        // Room for what is kept and one more, but the view needs several.
        t.places.truncate(KEPT_TILES + 1);
        let mut there: Vec<TileKey> = vec![];
        for i in 0..400 {
            // A while on each spot; from one to the next, some tiles stay in view.
            let l = look([0.2 + (i / 40) as f32 * 0.02, 0.5], 4000.0);
            t.look(l, &mut Vec::new());
            for tile in there {
                let seen = t.cells.iter().any(|c| (t.level, c.x, c.y) == (tile.level, tile.x, tile.y));
                assert!(
                    !seen && tile.level != 0 && tile.level != KEPT || t.place_of(tile).is_some(),
                    "{tile:?} is gone"
                );
            }
            there = t.places.iter().filter_map(|p| p.tile).collect();
            if let Some(w) = t.wanted.get(i % t.wanted.len().max(1)).copied() {
                t.done(w, Pixels::default());
            }
        }
        assert_eq!(there.len(), KEPT_TILES + 1);
    }

    #[test]
    fn the_number_of_textures_fits_the_budget() {
        let count = |screen| {
            let mut t = Tiles::default();
            t.resize(screen, 200.0);
            t.places.len()
        };
        assert_eq!((count([1920.0, 1080.0]), count([3840.0, 2160.0])), (61, 148));
    }
}
