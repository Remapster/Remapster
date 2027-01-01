//! Which tiles a view needs, which are there, and what stands in for one that is missing.
use crate::{
    draw::{Pixels, Rect, Tex, Upload, length},
    pack::UNITS,
    work::{LEVELS, MapId, TILE, TILE_MAP, TileKey},
};

/// Map pixels per screen pixel, at least; at most twice that. A level is kept until it is `SLACK` past these, so that it does not
/// flip back and forth. Thin lines of a much finer level would shimmer in a view that turns. One that stands still can have
/// it sharper: so much that a whole map on a screen 720 high, the smallest that is common, is not drawn from level 0.
const SHARP: f32 = 0.7;
const SHARP_STILL: f32 = 0.835;
const SLACK: f32 = 1.01;
/// This whole level of the current map is kept, as is level 0: a sharp enough stand-in anywhere.
const KEPT: u8 = 2;
const KEPT_TILES: usize = 1 + (1 << (2 * KEPT));
/// Tiles uploaded in one frame.
const UPLOADS: usize = 1;
/// So many finished ones may wait for that before no more are asked for.
const WAITING: usize = 4;

/// What a view shows of a map.
#[derive(Clone, Copy, Debug)]
pub struct Viewed {
    pub map: MapId,
    /// The middle of the view, 0 to 1 across the map. May be outside.
    pub at: [f32; 2],
    /// The width of the whole map on the screen in pixels.
    pub across: f32,
    pub reach: Reach,
    /// As in `TileKey`.
    pub look: u32,
    pub route: bool,
}

/// How far from its middle a view shows anything, in pixels.
#[derive(Clone, Copy, Debug)]
pub enum Reach {
    /// Every way as far, so that turning needs no other tiles.
    Round(f32),
    /// Half the width and height of a view that never turns.
    Box([f32; 2]),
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
struct Slot {
    tile: Option<TileKey>,
    /// The last frame that needed it.
    used: u64,
}

#[derive(Default)]
pub struct Tiles {
    places: Vec<Slot>,
    frame: u64,
    map: Option<MapId>,
    look: u32,
    route: bool,
    /// It is the minimap that shows them.
    at_home: bool,
    /// The level the view is drawn from, and its cells that the view shows, nearest first.
    pub level: u8,
    pub cells: Vec<Cell>,
    kept: Vec<Cell>,
    /// What the minimap showed last. Its tiles stay while the full map is open, so that closing that shows them at once.
    home: Vec<TileKey>,
    /// Finished, but not uploaded yet.
    waiting: Vec<(TileKey, Pixels)>,
    /// What is missing, most important first.
    wanted: Vec<TileKey>,
}

impl Reach {
    fn sharp(self) -> f32 {
        match self {
            Self::Round(_) => SHARP,
            Self::Box(_) => SHARP_STILL,
        }
    }

    /// How many tiles the view can touch at most, however it lies on them.
    fn touched(self) -> usize {
        let half = match self {
            Self::Round(r) => [r; 2],
            Self::Box(half) => half,
        };
        let sharpest = 2.0 * self.sharp() * SLACK;
        half.map(|half| (2.0 * half * sharpest / TILE_MAP as f32) as usize + 2).iter().product()
    }
}

impl Tiles {
    /// Sets the number of textures: enough for the larger of the minimap and the full map, for what the minimap showed before the
    /// other opened and for what is always kept, and a quarter more so that a step back finds its tiles. That is 66 MB at
    /// 1080p and 158 MB at 4K.
    pub fn resize(&mut self, minimap: Reach, full: Reach) {
        let home = minimap.touched();
        let seen = full.touched().max(home);
        self.places.resize(seen + seen / 4 + home + 1 + UPLOADS + KEPT_TILES, Slot::default());
    }

    /// Every texture is gone. What waits for its upload is not.
    pub fn forget_places(&mut self) {
        self.places.fill(Slot::default());
    }

    /// The map whose tiles are wanted.
    pub fn map(&self) -> Option<MapId> {
        self.map
    }

    /// What the tile thread should draw. Nothing while enough waits for its upload: each is 1 MB of the game's memory, and at a low
    /// frame rate they come faster than they go. Those that are on their way are still welcome.
    pub fn asked(&self) -> &[TileKey] {
        if self.waiting.len() < WAITING { &self.wanted } else { &[] }
    }

    /// Whether the tile with the whole map waits for its upload.
    pub fn has_first(&self) -> bool {
        self.waiting.iter().any(|(tile, _)| tile.level == 0)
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

    /// `look` for the minimap.
    pub fn look_home(&mut self, look: Viewed, uploads: &mut Vec<Upload>) {
        self.home.clear();
        self.at_home = true;
        self.show(look, uploads);
        let key = |level: u8, x: u8, y: u8| TileKey { map: look.map, level, x, y, look: look.look, route: look.route };
        self.home.push(key(0, 0, 0));
        self.home.extend(self.cells.iter().map(|c| key(self.level, c.x, c.y)));
    }

    /// `look` for the full map.
    pub fn look(&mut self, look: Viewed, uploads: &mut Vec<Upload>) {
        self.at_home = false;
        self.show(look, uploads);
    }

    /// Finds out what the view needs, uploads what has come, and leaves in `wanted` what is still missing.
    fn show(&mut self, look: Viewed, uploads: &mut Vec<Upload>) {
        self.frame += 1;
        (self.map, self.look, self.route) = (Some(look.map), look.look, look.route);
        let of_map = |t: &TileKey| (t.map, t.look, t.route) == (look.map, look.look, look.route);
        self.level = level(look.across, self.level, look.reach.sharp());
        cells_near(&mut self.cells, self.level, look, look.reach);
        cells_near(&mut self.kept, KEPT, look, Reach::Round(f32::INFINITY));

        // What this frame could show is used before a new tile takes a place, so that none of it is thrown out.
        for p in &mut self.places {
            if p.tile.is_some_and(|t| of_map(&t) && (t.level == 0 || t.level == KEPT) || self.home.contains(&t)) {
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
            of_map(t) && (t.level == 0 || t.level == KEPT || seen())
        });
        while uploads.len() < UPLOADS && !self.waiting.is_empty() {
            let oldest =
                self.places.iter_mut().enumerate().filter(|(_, p)| p.used < self.frame).min_by_key(|(_, p)| p.used);
            let Some((i, place)) = oldest else { break };
            let (tile, pixels) = self.waiting.remove(0);
            *place = Slot { tile: Some(tile), used: self.frame };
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
        let tile = TileKey { map, level, x: c.x, y: c.y, look: self.look, route: self.route };
        if self.place_of(tile).is_none() && !self.waiting.iter().any(|(t, _)| *t == tile) {
            self.wanted.push(tile);
        }
    }

    fn place_of(&self, tile: TileKey) -> Option<usize> {
        self.places.iter().position(|p| p.tile == Some(tile))
    }

    /// The place that shows a cell of the current level, and which part of it: the tile itself, or the sharpest coarser one.
    /// Until there is one, those with the hand-drawn way stand in for those without it and the other way round, so that its switch
    /// never empties the view. Not on the minimap, which never shows that way.
    fn find(&self, c: Cell) -> Option<(usize, Rect)> {
        self.find_with(c, self.route).or_else(|| self.find_with(c, !self.route).filter(|_| !self.at_home))
    }

    fn find_with(&self, c: Cell, route: bool) -> Option<(usize, Rect)> {
        let map = self.map?;
        (0..=self.level).find_map(|up| {
            let level = self.level - up;
            let place = self.place_of(TileKey { map, level, x: c.x >> up, y: c.y >> up, look: self.look, route })?;
            // The cell's share of the coarser tile, inside the border of one pixel.
            let share = TILE_MAP as f32 / (1u32 << up) as f32;
            let start = |n: u8| (1.0 + (n & ((1u16 << up) - 1) as u8) as f32 * share) / TILE as f32;
            let side = share / TILE as f32;
            Some((place, Rect { x: start(c.x), y: start(c.y), w: side, h: side }))
        })
    }

    /// How large a pixel of the current level is, in map units.
    pub fn pixel(&self) -> f32 {
        UNITS / (TILE_MAP << self.level) as f32
    }

    /// The pictures that a part of the map, in map units, has at the current level: each with the piece that it shows. Also where the
    /// view does not reach.
    pub fn pieces(&self, of: Rect) -> impl Iterator<Item = (Rect, Tex, Rect)> {
        let last = (1u8 << self.level) - 1;
        let side = UNITS / f32::from(last + 1);
        // A number too large for u8 becomes the nearest one there is.
        let range = move |from: f32, long: f32| (from / side) as u8..=((from + long) / side) as u8;
        let cells = range(of.y, of.h).flat_map(move |y| range(of.x, of.w).map(move |x| Cell { x, y, far: 0.0 }));
        cells.filter(move |c| c.x <= last && c.y <= last).filter_map(move |c| {
            let (tex, part) = self.picture(c)?;
            let cell = Rect { x: f32::from(c.x) * side, y: f32::from(c.y) * side, w: side, h: side };
            let (piece, share) = (cell.and(of), part.w / side);
            let [x, y] = [part.x + (piece.x - cell.x) * share, part.y + (piece.y - cell.y) * share];
            let part = Rect { x, y, w: piece.w * share, h: piece.h * share };
            (piece.w > 0.0 && piece.h > 0.0).then_some((piece, tex, part))
        })
    }

    pub fn picture(&self, c: Cell) -> Option<(Tex, Rect)> {
        self.find(c).map(|(place, part)| (Tex::Tile(place as u16), part))
    }
}

/// The first level that is sharp enough, unless the one in use still will do.
fn level(across: f32, now: u8, least: f32) -> u8 {
    let sharp = |level: u8| (TILE_MAP << level) as f32 / across;
    if (least / SLACK..=2.0 * least * SLACK).contains(&sharp(now)) {
        return now;
    }
    (0..LEVELS).find(|l| sharp(*l) >= least).unwrap_or(LEVELS - 1)
}

/// Fills `cells` with those of a level that are within `reach` of the middle of the view, nearest first.
fn cells_near(cells: &mut Vec<Cell>, level: u8, look: Viewed, reach: Reach) {
    cells.clear();
    let side = 1i32 << level;
    let [ax, ay] = look.at.map(|v| v * side as f32);
    let ([wide, high], round) = match reach {
        Reach::Round(r) => ([r; 2], r),
        Reach::Box(half) => (half, f32::INFINITY),
    };
    let [wide, high, round] = [wide, high, round].map(|r| r / look.across * side as f32);
    // A number too large for i32 becomes the nearest one there is.
    let range = |a: f32, reach: f32| ((a - reach).floor() as i32).max(0)..=((a + reach).floor() as i32).min(side - 1);
    let away = |a: f32, n: i32| (n as f32 - a).max(a - (n + 1) as f32).max(0.0);
    for y in range(ay, high) {
        for x in range(ax, wide) {
            let far = length(away(ax, x), away(ay, y));
            if far < round {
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

    fn look(at: [f32; 2], across: f32) -> Viewed {
        Viewed { map: MAP, at, across, reach: Reach::Round(200.0), look: 1, route: false }
    }

    /// Frames in which everything wanted comes and is uploaded, until nothing is wanted.
    fn settle(t: &mut Tiles, l: Viewed) {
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
        for i in 0..4000 {
            let across = 300.0 * 1.003f32.powi(i / 2);
            let least = [SHARP, SHARP_STILL][i as usize % 2];
            let l = level(across, 0, least);
            let sharp = (TILE_MAP << l) as f32 / across;
            assert!(l == LEVELS - 1 || sharp >= least / SLACK, "{across}: {sharp}");
            assert!(l == 0 || sharp <= 2.0 * least * SLACK, "{across}: {sharp}");
        }
        // At the change from one level to the next, a hair more or less changes nothing.
        let edge = 1020.0 / SHARP;
        let up = level(edge * 1.02, 1, SHARP);
        assert_eq!(up, 2);
        assert_eq!(level(edge * 0.995, up, SHARP), 2);
        assert_eq!(level(edge * 1.005, 1, SHARP), 1);
    }

    #[test]
    fn wants_the_whole_map_first_then_the_kept_level_then_the_view() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        t.look(look([0.3, 0.6], 8000.0), &mut Vec::new());
        assert_eq!(t.level, 4);
        let levels: Vec<_> = t.wanted.iter().map(|w| w.level).collect();
        assert_eq!(levels[..18], [vec![0], vec![2; 16], vec![4]].concat());
        assert!(levels[18..].iter().all(|l| *l == 4));
        assert_eq!(t.wanted[1], TileKey { map: MAP, level: 2, x: 1, y: 2, look: 1, route: false });
        // 0.3 * 16 = 4.8, 0.6 * 16 = 9.6, and 200 pixels are 0.4 tiles.
        let view: Vec<_> = t.wanted[17..].iter().map(|w| (w.x, w.y)).collect();
        assert_eq!(view, [(4, 9), (5, 9), (4, 10)]);
    }

    #[test]
    fn a_part_of_the_map_comes_from_all_tiles_that_it_touches() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        settle(&mut t, look([0.3, 0.6], 8000.0));
        assert_eq!(t.level, 4);
        // Where on the map a place of a texture is.
        let shows = |t: &Tiles, tex: Tex, [u, v]: [f32; 2]| {
            let Tex::Tile(place) = tex else { panic!() };
            let tile = t.places[usize::from(place)].tile.unwrap();
            let side = UNITS / (1u32 << tile.level) as f32;
            let at = |n: u8, uv: f32| (f32::from(n) + (uv * TILE as f32 - 1.0) / TILE_MAP as f32) * side;
            (tile.level, [at(tile.x, u), at(tile.y, v)])
        };
        // Over the border between two tiles that are there, at 160, and one that only level 2 has.
        for (of, levels) in [
            (Rect { x: 150.0, y: 300.0, w: 20.0, h: 15.0 }, vec![4, 4]),
            (Rect { x: 125.0, y: 300.0, w: 10.0, h: 15.0 }, vec![2, 4]),
            (Rect { x: 400.0, y: 20.0, w: 10.0, h: 5.0 }, vec![2]),
            // Beyond the edge of the map.
            (Rect { x: 500.0, y: -20.0, w: 40.0, h: 25.0 }, vec![2]),
            (Rect { x: 600.0, y: 0.0, w: 40.0, h: 25.0 }, vec![]),
        ] {
            let (mut found, mut area) = (Vec::new(), 0.0);
            for (piece, tex, part) in t.pieces(of) {
                for (at, uv) in piece.corners().into_iter().zip(part.corners()) {
                    let (_, there) = shows(&t, tex, uv);
                    assert!((there[0] - at[0]).hypot(there[1] - at[1]) < 0.01, "{at:?} shows {there:?}");
                }
                found.push(shows(&t, tex, [part.x, part.y]).0);
                area += piece.w * piece.h;
            }
            assert_eq!(found, levels, "{of:?}");
            let on_map = of.and(Rect { x: 0.0, y: 0.0, w: UNITS, h: UNITS });
            assert!((area - on_map.w * on_map.h).abs() < 0.01, "{of:?}: {area}");
        }
    }

    #[test]
    fn one_upload_a_frame_and_none_while_one_is_left_over() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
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

    /// At 30 frames a second the tile thread can finish four in a frame, and only one of them goes up.
    #[test]
    fn finished_tiles_do_not_pile_up_and_none_is_drawn_twice() {
        let mut t = Tiles::default();
        let full = Reach::Box([1766.0, 932.0]);
        t.resize(Reach::Round(260.0), full);
        let (l, mut drawn, mut most) = (Viewed { reach: full, ..look([0.5, 0.5], 8000.0) }, vec![], 0);
        for _ in 0..200 {
            t.look(l, &mut Vec::new());
            // What was asked for in the last frame still comes.
            let asked: Vec<_> = t.asked().iter().take(4).copied().collect();
            for tile in asked {
                drawn.push(tile);
                t.done(tile, Pixels::default());
            }
            most = most.max(t.waiting.len());
        }
        assert!(t.wanted.is_empty() && t.waiting.is_empty(), "{} are missing", t.wanted.len());
        assert!(drawn.len() > 40 && most < WAITING + 4, "{} drawn, {most} waited", drawn.len());
        drawn.sort_by_key(|t| (t.level, t.x, t.y));
        let all = drawn.len();
        drawn.dedup();
        assert_eq!(drawn.len(), all);
    }

    #[test]
    fn a_tile_on_its_way_is_taken_while_no_more_are_asked_for() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        t.look(look([0.5, 0.5], 4000.0), &mut Vec::new());
        let all = t.asked().to_vec();
        all[..WAITING].iter().for_each(|tile| t.done(*tile, Pixels::default()));
        assert!(t.asked().is_empty());
        t.done(all[WAITING], Pixels::default());
        assert_eq!(t.waiting.len(), WAITING + 1);
    }

    #[test]
    fn a_coarser_tile_stands_in_until_the_right_one_comes() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        let l = look([0.7, 0.2], 16000.0);
        t.look(l, &mut Vec::new());
        assert_eq!((t.level, t.picture(t.cells[0])), (5, None));
        let show = |t: &mut Tiles, level: u8| {
            let c = t.cells[0];
            let up = 5 - level;
            t.done(TileKey { map: MAP, level, x: c.x >> up, y: c.y >> up, look: 1, route: false }, Pixels::default());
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
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        t.look(look([0.5, 0.5], 4000.0), &mut Vec::new());
        let old = t.wanted[0];
        t.done(old, Pixels::default());
        let other = Viewed { map: MapId { zone: 9, map: 1 }, ..look([0.5, 0.5], 4000.0) };
        let mut uploads = Vec::new();
        t.look(other, &mut uploads);
        t.done(TileKey { x: 1, level: 2, ..old }, Pixels::default());
        t.look(other, &mut uploads);
        assert!(uploads.is_empty() && t.waiting.is_empty());
        assert!(t.wanted.iter().all(|w| w.map == other.map));
    }

    #[test]
    fn tiles_on_paper_and_on_a_flat_colour_are_never_mixed() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        let on = look([0.5, 0.5], 4000.0);
        settle(&mut t, on);
        let flat = Viewed { look: 2, ..on };
        t.look(flat, &mut Vec::new());
        assert!(t.cells.iter().all(|c| t.picture(*c).is_none()) && t.wanted.iter().all(|w| w.look == 2));
        // One that was still on its way.
        t.done(TileKey { look: 1, ..t.wanted[0] }, Pixels::default());
        assert!(t.waiting.is_empty());
        settle(&mut t, flat);
        assert!(t.cells.iter().all(|c| t.picture(*c).is_some()));
    }

    #[test]
    fn the_switch_of_the_way_never_empties_the_view() {
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        let without = look([0.5, 0.5], 4000.0);
        settle(&mut t, without);
        let on = Viewed { route: true, ..without };
        t.look(on, &mut Vec::new());
        assert!(t.wanted.iter().all(|w| w.route) && t.cells.iter().all(|c| t.picture(*c).is_some()));
        // The first of its own takes the place of all of the others.
        t.done(t.wanted[0], Pixels::default());
        t.look(on, &mut Vec::new());
        let shows = |t: &Tiles, c: &Cell| t.places[t.find(*c).unwrap().0].tile.unwrap();
        assert!(t.cells.iter().all(|c| (shows(&t, c).route, shows(&t, c).level) == (true, 0)));
        settle(&mut t, on);
        assert!(t.cells.iter().all(|c| (shows(&t, c).route, shows(&t, c).level) == (true, t.level)));
        // The minimap has no use for them.
        let mut t = Tiles::default();
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
        settle(&mut t, on);
        t.look_home(without, &mut Vec::new());
        assert!(t.wanted.iter().all(|w| !w.route) && t.cells.iter().all(|c| t.picture(*c).is_none()));
    }

    #[test]
    fn what_the_view_shows_always_has_a_place_and_the_oldest_goes_first() {
        // The largest view a theme allows, at the sharpest, all over the map.
        for (screen, reach) in [([1920.0, 1080.0], 425.0), ([640.0, 480.0], 189.0), ([3840.0, 2160.0], 849.0)] {
            let mut t = Tiles::default();
            let all = Reach::Box(screen.map(|s| s / 2.0));
            t.resize(Reach::Round(reach), all);
            let places = t.places.len();
            for i in 0..60 {
                let f = i as f32;
                let at = [0.5 + 0.45 * (f * 0.7).sin(), 0.5 + 0.45 * (f * 1.1).cos()];
                let reach = if i % 2 == 0 { Reach::Round(reach) } else { all };
                let l = Viewed { map: MAP, at, across: 4000.0 * 1.09f32.powi(i % 30), reach, look: 1, route: false };
                settle(&mut t, l);
                for c in &t.cells {
                    let tile = TileKey { map: MAP, level: t.level, x: c.x, y: c.y, look: 1, route: false };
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
        t.resize(Reach::Round(200.0), Reach::Box(SCREEN.map(|s| s / 2.0)));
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
    fn a_box_needs_the_tiles_it_touches_and_no_others() {
        let l = Viewed { reach: Reach::Box([600.0, 100.0]), ..look([0.5, 0.5], 4080.0) };
        let mut cells = vec![];
        cells_near(&mut cells, 3, l, l.reach);
        // 600 pixels are 1.18 tiles either way from the corner of four, 100 are 0.2.
        let mut seen: Vec<_> = cells.iter().map(|c| (c.y, c.x)).collect();
        seen.sort();
        assert_eq!(seen, [(3, 2), (3, 3), (3, 4), (3, 5), (4, 2), (4, 3), (4, 4), (4, 5)]);
    }

    /// The full map of another zone, dragged all over, and then the minimap again: not one frame of it is blurred.
    #[test]
    fn the_minimap_finds_its_tiles_after_the_full_map() {
        let (full, round) = (Reach::Box([883.0, 466.0]), Reach::Round(130.0));
        let mut t = Tiles::default();
        t.resize(round, full);
        let home = Viewed { reach: round, ..look([0.3, 0.6], 1024.0) };
        for _ in 0..200 {
            t.look_home(home, &mut Vec::new());
            t.wanted.clone().into_iter().for_each(|w| t.done(w, Pixels::default()));
        }
        assert!(t.wanted.is_empty());
        for i in 0..60 {
            let at = [0.5 + 0.4 * (i as f32).sin(), 0.5 + 0.4 * (i as f32 * 1.7).cos()];
            settle(
                &mut t,
                Viewed { map: MapId { zone: 10, map: 0 }, at, across: 6000.0, reach: full, look: 1, route: false },
            );
        }
        t.look_home(home, &mut Vec::new());
        assert_eq!(t.level, 1);
        for c in &t.cells {
            assert!(t.place_of(TileKey { map: MAP, level: 1, x: c.x, y: c.y, look: 1, route: false }).is_some());
        }
    }

    #[test]
    fn the_number_of_textures_fits_the_budget() {
        let count = |minimap, full| {
            let mut t = Tiles::default();
            t.resize(Reach::Round(minimap), Reach::Box(full));
            t.places.len()
        };
        // The theme we ship, at 1080p and at 4K.
        assert_eq!((count(130.0, [883.0, 466.0]), count(260.0, [1766.0, 932.0])), (66, 158));
    }
}
