//! Which map to show, and where a place on it is.
use crate::{
    pack::Map,
    state::{Snapshot, World},
    work::MapId,
};

/// The zone and the game's number of the map the player is on.
#[derive(Debug, Default)]
pub struct Floor {
    zone: Option<u16>,
    map: Option<u8>,
    /// Another number of the map, and the snapshot that said so first.
    change: Option<(Option<u8>, u32)>,
}

impl Floor {
    /// A new zone counts at once. A new map in the same zone counts when a second snapshot says it too: the game gives a wrong
    /// number now and then for a moment.
    ///
    /// The game says 0 for map 0, but also when there is no floor within reach, as during a jump. When the pack has no
    /// map 0 for the zone, it is taken for the second, and the map that is shown stays.
    pub fn see(&mut self, s: &Snapshot, in_index: impl Fn(MapId) -> bool) {
        let there = |map: Option<u8>| map.is_some_and(|map| in_index(MapId { zone: s.zone, map }));
        if self.zone != Some(s.zone) {
            *self = Self { zone: Some(s.zone), map: s.map, change: None };
        } else if s.map == self.map {
            self.change = None;
        } else if s.map == Some(0) && !there(s.map) && there(self.map) {
            // Says nothing about the floor, also nothing against a change that was seen once.
        } else {
            match self.change {
                Some((map, first)) if map == s.map => {
                    if first != s.number {
                        (self.map, self.change) = (s.map, None);
                    }
                }
                _ => self.change = Some((s.map, s.number)),
            }
        }
    }

    pub fn id(&self) -> Option<MapId> {
        Some(MapId { zone: self.zone?, map: self.map? })
    }
}

/// The column (0 is A) and row (0 is 1) of a place on a map, `None` outside the grid: 15 by 15 cells of 32 units, the first at
/// 16. Rounded in the game's own way, towards zero after adding a half, so that this is always the cell that it writes for
/// `<pos>`. The lines on the map are at most a unit off that.
pub fn cell(map: &Map, at: World) -> Option<[usize; 2]> {
    let round = |v: f32| (map.scale * v + 0.5).trunc();
    let [x, y] = [round(at.east) - map.off_x, -round(at.north) - map.off_y].map(|v| (v - 16.0) / 32.0);
    let inside = |v: f32| (0.0..GRID as f32).contains(&v);
    (inside(x) && inside(y)).then_some([x as usize, y as usize])
}
/// Cells across the map.
pub const GRID: usize = 15;

#[cfg(test)]
mod tests {
    use super::*;

    /// Zone 20 has the maps 1 and 2 only, the others have every map.
    fn see(f: &mut Floor, number: u32, zone: u16, map: Option<u8>) -> Option<(u16, u8)> {
        let in_index = |m: MapId| m.zone != 20 || [1, 2].contains(&m.map);
        f.see(&Snapshot { number, zone, map, ..Default::default() }, in_index);
        f.id().map(|m| (m.zone, m.map))
    }

    #[test]
    fn a_new_map_counts_when_two_snapshots_say_it() {
        let mut f = Floor::default();
        assert_eq!(see(&mut f, 1, 9, Some(0)), Some((9, 0)));
        assert_eq!(see(&mut f, 2, 9, Some(1)), Some((9, 0)));
        assert_eq!(see(&mut f, 2, 9, Some(1)), Some((9, 0)), "the same snapshot, drawn twice");
        assert_eq!(see(&mut f, 3, 9, Some(1)), Some((9, 1)));
        // One wrong number, then the right one again: the count starts over.
        assert_eq!(see(&mut f, 4, 9, Some(2)), Some((9, 1)));
        assert_eq!(see(&mut f, 5, 9, Some(1)), Some((9, 1)));
        assert_eq!(see(&mut f, 6, 9, Some(2)), Some((9, 1)));
        // Two different wrong numbers do not add up.
        assert_eq!(see(&mut f, 7, 9, Some(3)), Some((9, 1)));
        // No map is a change like any other.
        assert_eq!(see(&mut f, 8, 9, None), Some((9, 1)));
        assert_eq!(see(&mut f, 9, 9, None), None);
    }

    #[test]
    fn a_jump_keeps_the_map_in_a_zone_without_a_map_0() {
        let mut f = Floor::default();
        see(&mut f, 1, 20, Some(1));
        for n in 2..9 {
            assert_eq!(see(&mut f, n, 20, Some(0)), Some((20, 1)));
        }
        // Down on another floor, with a second jump before it is seen again.
        see(&mut f, 9, 20, Some(2));
        see(&mut f, 10, 20, Some(0));
        assert_eq!(see(&mut f, 11, 20, Some(2)), Some((20, 2)));
        // A floor whose map is not drawn yet is a floor all the same.
        see(&mut f, 12, 20, Some(3));
        assert_eq!(see(&mut f, 13, 20, Some(3)), Some((20, 3)));
        // Where there is a map 0, 0 means that one; and in a new zone nothing is shown yet that could stay.
        see(&mut f, 14, 9, Some(1));
        see(&mut f, 15, 9, Some(0));
        assert_eq!(see(&mut f, 16, 9, Some(0)), Some((9, 0)));
        assert_eq!(see(&mut f, 17, 20, Some(0)), Some((20, 0)));
    }

    #[test]
    fn a_new_zone_counts_at_once() {
        let mut f = Floor::default();
        see(&mut f, 1, 9, Some(0));
        see(&mut f, 2, 9, Some(1));
        assert_eq!(see(&mut f, 3, 10, Some(1)), Some((10, 1)));
        assert_eq!(see(&mut f, 4, 11, None), None);
    }

    #[test]
    fn cells_are_those_that_the_game_writes() {
        let map = |scale, off_x, off_y| Map { file: String::new(), name: None, scale, off_x, off_y, drawn: None };
        let world = |east, north| World { east, north, height: 0.0 };
        // What `<pos>` gave in the game on both sides of the borders: in Lower Jeuno and in Castle Oztroja.
        let (jeuno, oztroja) = (map(0.8, -288.0, -208.0), map(0.4, -288.0, -256.0));
        for (map, east, north, want) in [
            (&jeuno, 0.0, -40.62, [8, 6]),
            (&jeuno, 0.0, -40.68, [8, 7]),
            (&jeuno, 0.0, 0.2, [8, 6]),
            (&jeuno, 19.3, -60.0, [8, 7]),
            (&jeuno, 19.45, -60.0, [9, 7]),
            (&jeuno, -20.7, -60.0, [8, 7]),
            (&oztroja, -119.95, -41.2, [7, 7]),
            (&oztroja, -119.95, -41.5, [7, 8]),
        ] {
            assert_eq!(cell(map, world(east, north)), Some(want), "{east} {north}");
        }
        let plain = map(1.0, 0.0, 0.0);
        assert_eq!(cell(&plain, world(16.0, -17.0)), Some([0, 0]));
        assert_eq!(cell(&plain, world(495.0, -495.0)), Some([14, 14]));
        for out in [[15.0, -100.0], [100.0, -496.6], [f32::NAN, -100.0], [f32::INFINITY, -20.0], [-1e30, -20.0]] {
            assert_eq!(cell(&plain, world(out[0], out[1])), None, "{out:?}");
        }
    }
}
