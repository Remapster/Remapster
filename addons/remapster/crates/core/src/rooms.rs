//! Which rooms of a floor of Nyzul Isle can be reached, as far as anybody knows. Each floor there is a part of a map, and its doors
//! stand in another way each time: all of them stay as they are until the player is taken to the next floor.
//!
//! An area is the floor between doors, see `pack::Areas`. It shows in full once the player was in it, once an enemy was seen in it, as
//! those stand only where players get, and when doors that are open join it to such an area. It shows faintly when it lies behind a door
//! of which nobody knows yet whether it is open. Else it is hidden. What has shown stays until the next floor.
//!
//! After the jump to that one the game still tells of the floor before for 2 to 3 seconds. So what it told last before the jump is old, and
//! what it tells first right after. Old things count for nothing until the game drops them, tells otherwise of them, or still has them
//! after 8 seconds: then they are of the new floor. In an event the addon reads nothing, and nothing is learned from that.
use crate::{
    draw::{Argb, Rect, WHITE, length},
    moving::On,
    pack::{self, Areas, Index, Map, Set},
    paint::{Paint, quad},
    paper::{Paper, darkens},
    sheet::{Pictures, Sheet, faint},
    state::{self, Cell, Crowd, Door, Group, Kind, Someone, World},
    theme::{Theme, Tint},
    window::GRID_LINE,
    work::MapId,
};
use std::iter::repeat;

/// Nobody walks so many yalms from one frame to the next: the player was taken to another floor.
const JUMP: f32 = 20.0;
/// What the game tells in so many seconds after that is of the floor before. The new one comes after 2 to 3.
const SETTLES: f64 = 1.5;
/// And what it still tells unchanged after so many is of the new one. Both go on in an event, as the game does.
const STAYS: f64 = 8.0;
/// An enemy with the number of an old one that is so many yalms from there is another one.
const APART: f32 = 15.0;
/// The game tells of a door from 44 yalms on. One so near of which it says nothing for so many seconds means that the doors cannot be read:
/// then the whole map shows, as a room that is there must not stay hidden.
const NEAR: f32 = 20.0;
const WAITS: f64 = 6.0;
/// Who is beyond every area for so many seconds stands where the drawing has no room, and sees the whole map. A step along a wall can
/// lead out of it for less.
const ASTRAY: f64 = 1.0;

#[derive(Default)]
pub struct Rooms {
    zone: u16,
    /// Where the player was last, and when they came to this floor: `None` for the first one.
    at: Option<World>,
    came: Option<f64>,
    /// The doors of this floor, each with whether its way is free, in the order in which they were seen. One that is open stays so.
    doors: Vec<(Door, bool)>,
    /// The doors and the enemies that the game told of last.
    told_doors: Vec<(Door, bool)>,
    told: Vec<(u16, World)>,
    /// Those that are of the floor before, as far as anybody knows.
    old_doors: Vec<(Door, bool)>,
    old: Vec<(u16, World)>,
    /// The game is read. In an event it is not, and then the lists are empty and say nothing.
    reads: bool,
    /// An open door closed: the game does that only when it ends a floor.
    over: bool,
    /// The doors of the newest frame without the old ones, and all that were seen before.
    given: state::Moving,
    /// Of the newest list of those around the player.
    list: Option<u32>,
    /// The map that the sets are about.
    of: Option<MapId>,
    /// Where the player or an enemy was.
    proven: Set,
    seen: Seen,
    changed: bool,
    /// Since when the player is beyond every area.
    beyond: Option<f64>,
    astray: bool,
    /// Since when a door is near that the game does not know.
    lacks: Option<f64>,
    /// The doors of this floor cannot be read.
    lost: bool,
}

/// The areas of a map that show.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Seen {
    pub full: Set,
    pub faint: Set,
}

impl Seen {
    /// How strong a part of the map is that belongs to these areas.
    fn strength(&self, of: Set) -> f32 {
        if of & self.full != 0 {
            1.0
        } else if of & self.faint != 0 {
            FAINT
        } else {
            0.0
        }
    }
}

impl Rooms {
    /// In a zone without areas. Keeps what it has room for.
    pub fn leave(&mut self) {
        if self.zone != 0 {
            *self = Self::default();
        }
    }

    fn enter(&mut self, zone: u16) {
        if self.zone != zone {
            *self = Self { zone, ..Self::default() };
        }
    }

    /// The player is on another floor: all starts anew, and what the game tells of now is old.
    fn forget(&mut self, clock: f64) {
        self.came = Some(clock);
        self.doors.clear();
        self.old_doors.clone_from(&self.told_doors);
        self.old.clone_from(&self.told);
        (self.proven, self.changed, self.lacks, self.lost, self.over) = (0, true, None, false, false);
    }

    /// Seconds on this floor.
    fn age(&self, clock: f64) -> f64 {
        self.came.map_or(f64::INFINITY, |came| clock - came)
    }

    /// The doors that the game knows now. Gives those of this floor, with all that it told before: that is how they stand until the
    /// next one.
    pub fn hear(&mut self, clock: f64, now: &state::Moving) -> &state::Moving {
        self.enter(now.zone);
        if self.reads {
            self.learn(self.age(clock), &now.doors);
        }
        self.given.zone = now.zone;
        self.given.doors.clone_from(&self.doors);
        self.given.lifts.clone_from(&now.lifts);
        self.given.ships.clone_from(&now.ships);
        &self.given
    }

    fn learn(&mut self, age: f64, now: &[(Door, bool)]) {
        self.told_doors.clear();
        self.told_doors.extend_from_slice(now);
        if age < SETTLES {
            for one in now {
                self.old_doors.retain(|(door, _)| *door != one.0);
                self.old_doors.push(*one);
            }
            return;
        }
        let count = self.old_doors.len();
        self.old_doors.retain(|old| age < STAYS && now.contains(old));
        self.changed |= self.old_doors.len() != count;
        for &(door, free) in now {
            if self.old_doors.iter().any(|(old, _)| *old == door) {
                continue;
            }
            match self.doors.iter_mut().find(|(d, _)| *d == door) {
                Some((_, known)) if *known == free => {}
                Some((_, known)) if free => (*known, self.changed) = (true, true),
                Some(_) => self.over = true,
                None => {
                    self.doors.push((door, free));
                    self.changed = true;
                }
            }
        }
    }

    /// Those around the player, when there is a new list. `of` and `map`: the one that the player is on, and `on` says whether somebody is on that.
    pub fn look(&mut self, clock: f64, crowd: &Crowd, of: MapId, map: &Map, on: impl Fn(&Someone) -> bool) {
        if !self.reads || self.list == Some(crowd.number) || self.zone != crowd.zone || self.of != Some(of) {
            return;
        }
        self.list = Some(crowd.number);
        let age = self.age(clock);
        let all = || crowd.who.iter().filter(|s| s.kind == Kind::Monster && s.group == Group::None);
        self.told.clear();
        self.told.extend(all().map(|s| (s.index, s.at)));
        if age < SETTLES {
            for one in &self.told {
                self.old.retain(|(index, _)| *index != one.0);
                self.old.push(*one);
            }
            return;
        }
        self.old.retain(|(index, at)| age < STAYS && all().any(|s| s.index == *index && far(s.at, *at) < APART));
        for one in all().filter(|s| self.old.iter().all(|(index, _)| *index != s.index)) {
            // In a doorway, or at a wall that parts two areas, nobody can tell which of them it is in.
            let area = map.place(one.at).map_or(0, |at| map.areas.at(at));
            if area.count_ones() == 1 && area & self.proven == 0 && on(one) {
                self.proven |= area;
                self.changed = true;
            }
        }
    }

    /// Where the player is, in each frame, and on which map as soon as that is known. `reads`: what comes next of doors and enemies is read
    /// from the game. True when the player was taken to another floor.
    pub fn walk(&mut self, clock: f64, zone: u16, at: World, home: Option<(MapId, &Map)>, reads: bool) -> bool {
        self.enter(zone);
        let last = self.at.replace(at);
        let left = self.over || last.is_some_and(|last| far(last, at) > JUMP);
        if left {
            self.forget(clock);
        }
        // A door is not missing in the time in which none is read.
        self.changed |= self.reads != reads;
        self.reads = reads;
        let Some((of, map)) = home else { return left };
        if map.areas.doors.is_empty() {
            self.of = None;
            return left;
        }
        let other = self.of != Some(of);
        if other {
            (self.of, self.list, self.proven, self.changed) = (Some(of), None, 0, true);
        }
        if self.changed || last != Some(at) {
            self.stand(clock, at, map);
        }
        self.astray = self.beyond.is_some_and(|since| self.proven == 0 || clock - since > ASTRAY);
        self.lost |= self.lacks.is_some_and(|since| clock - since > WAITS);
        if std::mem::take(&mut self.changed) {
            self.seen = self.reach(&map.areas);
        }
        left
    }

    fn stand(&mut self, clock: f64, at: World, map: &Map) {
        let Some(place) = map.place(at) else { return };
        let here = map.areas.at(place);
        self.beyond = if here == 0 { self.beyond.or(Some(clock)) } else { None };
        // Who is in a doorway comes from one side of it, and nobody knows yet whether they go on.
        if here & self.proven == 0 && here != 0 {
            self.proven |= here;
            self.changed = true;
        }
        let near = |door: [f32; 2]| length(door[0] - place[0], door[1] - place[1]) < NEAR * map.scale;
        let told = |of: Door| self.doors.iter().chain(&self.old_doors).any(|(door, _)| *door == of);
        let lacks = map.areas.doors.iter().any(|d| near(d.at) && !told(d.door));
        self.lacks = if lacks && self.reads { self.lacks.or(Some(clock)) } else { None };
    }

    fn reach(&self, areas: &Areas) -> Seen {
        let stands = |door: Door| self.doors.iter().find(|(d, _)| *d == door).map(|(_, free)| *free);
        let mut full = self.proven;
        loop {
            let before = full;
            for d in areas.doors.iter().filter(|d| stands(d.door) == Some(true)) {
                full |= if d.sides() & full != 0 { d.sides() } else { 0 };
            }
            if full == before {
                break;
            }
        }
        let behind = areas.doors.iter().filter(|d| d.sides() & full != 0 && stands(d.door).is_none());
        Seen { full, faint: behind.fold(0, |all, d| all | d.sides()) & !full }
    }

    /// What shows of a map. `None`: all of it, as of every map that the player is not on.
    pub fn of(&self, map: MapId) -> Option<Seen> {
        (self.of == Some(map) && !self.lost && !self.astray).then_some(self.seen)
    }
}

/// How much of a faint room is left: enough to see that there is one, and how large.
const FAINT: f32 = 0.3;

/// The paper of the maps, for where a room is hidden. The tiles have it in them, with the grid over it.
pub struct Ground<'a> {
    /// The old paper. `None`: it is a plain colour.
    pub paper: Option<&'a Paper>,
    pub flat: Argb,
    pub grid: Argb,
    /// It has the picture of a plain colour.
    pub sheet: &'a Sheet,
    /// How strong the whole map will be. From 1 on the paper is under the tiles already.
    pub faded: f32,
}

/// Draws the tiles of a map without its hidden rooms. Only what shows comes from a tile, and nothing is drawn anew for it. What is beyond
/// all rooms is the paper and its grid: in the smaller tiles the lines of a hidden room reach a little out of it. The pieces meet without
/// a gap and do not overlap, as a pixel drawn twice would be seen in a minimap that fades.
pub fn draw(on: &mut On, seen: Seen, ground: &Ground) {
    let areas = &on.map.areas;
    let all = || areas.parts.iter().flat_map(|p| p.boxes.iter().zip(repeat(seen.strength(p.of))));
    if ground.faded < 1.0 {
        // So all of the map is as see-through as the rest, whatever the share of the tile in it.
        for (of, strong) in all().filter(|(_, strong)| *strong < 1.0) {
            if on.shows(of.middle(), length(of.w, of.h)) {
                ground.paper(on, *of, (1.0 - strong) / (1.0 - strong * ground.faded));
            }
        }
    }
    ground.grid(on);
    let side = pack::UNITS / f32::from(1u16 << on.tiles.level);
    for (of, strong) in all().filter(|(_, strong)| *strong > 0.0) {
        if !on.shows(of.middle(), length(of.w, of.h)) {
            continue;
        }
        for cell in &on.tiles.cells {
            let tile = Rect { x: f32::from(cell.x) * side, y: f32::from(cell.y) * side, w: side, h: side };
            let piece = tile.and(*of);
            if piece.w <= 0.0 || piece.h <= 0.0 {
                continue;
            }
            let Some((tex, part)) = on.tiles.picture(*cell) else { continue };
            let share = part.w / side;
            let [x, y] = [part.x + (piece.x - tile.x) * share, part.y + (piece.y - tile.y) * share];
            let part = Rect { x, y, w: piece.w * share, h: piece.h * share };
            let corners = piece.corners().map(|c| on.view.place(c));
            quad(on.list, on.clip, corners, Paint { tex, part, color: faint(WHITE, strong), mask: on.mask });
        }
    }
}

impl<'a> Ground<'a> {
    pub fn new(paper: Option<&'a Paper>, theme: &Theme, sheet: &'a Sheet, faded: f32) -> Self {
        let paper = paper.filter(|p| p.is_ready());
        let [flat, grid] = [Tint::Paper, Tint::Grid].map(|tint| theme.colour(tint).premultiplied());
        let grid = if paper.is_some() { darkens(flat, grid) } else { grid };
        Self { paper, flat, grid, sheet, faded }
    }

    fn paper(&self, on: &mut On, of: Rect, strong: f32) {
        match self.paper {
            Some(paper) => paper.piece(on.list, on.clip, on.view, on.mask, of, strong),
            None => self.plain(on, of.corners(), [strong; 4], self.flat),
        }
    }

    fn plain(&self, on: &mut On, corners: [[f32; 2]; 4], strong: [f32; 4], color: Argb) {
        let corners = corners.map(|c| on.view.place(c));
        Pictures { list: on.list, clip: on.clip, sheet: self.sheet }.shaded(corners, strong, color, on.mask);
    }

    /// The grid of the whole sheet, where the tiles have theirs.
    fn grid(&self, on: &mut On) {
        let pixels = GRID_LINE * on.view.pixels_per_unit;
        // One thinner than a pixel is a paler one of a pixel. Its sides are soft, as those in a tile.
        let (half, strong) = (pixels.max(1.0) / on.view.pixels_per_unit, pixels.min(1.0));
        let corners = on.clip.corners().map(|c| on.view.units(c));
        let ends = |n: usize| {
            let all = corners.iter().map(|c| c[n]);
            let (from, to) = (all.clone().fold(pack::UNITS, f32::min), all.fold(0.0, f32::max));
            (from.max(0.0), to.min(pack::UNITS))
        };
        let (across, down) = (ends(0), ends(1));
        for line in (0..=Cell::GRID).map(|n| Cell::START + n as f32 * Cell::SIDE) {
            for (a, b, sides) in [(line - half, line, [0.0, strong]), (line, line + half, [strong, 0.0])] {
                let strong = [sides[0], sides[1], sides[1], sides[0]];
                if b > across.0 && a < across.1 {
                    self.plain(on, [[a, down.0], [b, down.0], [b, down.1], [a, down.1]], strong, self.grid);
                }
                if b > down.0 && a < down.1 {
                    self.plain(on, [[across.0, a], [across.0, b], [across.1, b], [across.1, a]], strong, self.grid);
                }
            }
        }
    }
}

impl Index {
    /// Whether a zone has maps whose rooms show only once they can be reached.
    pub fn has_areas(&self, zone: u16) -> bool {
        self.zones.get(&zone).is_some_and(|z| z.maps.values().any(|map| !map.areas.doors.is_empty()))
    }
}

fn far(a: World, b: World) -> f32 {
    length(a.east - b.east, a.north - b.north)
}
