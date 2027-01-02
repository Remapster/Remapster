//! Which map to show, and where a place on it is.
use crate::{
    pack::Map,
    state::{Cell, World},
    work::MapId,
};

/// Seconds that nobody is in the air for.
const JUMP: f64 = 2.0;

/// The zone and the game's number of the map that the player is on.
#[derive(Clone, Copy, Debug, Default)]
pub struct Floor {
    zone: Option<u16>,
    map: Option<u8>,
    /// Another number of the map, and the snapshot that said so first, and when.
    change: Option<(Option<u8>, u32, f64)>,
}

impl Floor {
    /// A new zone counts at once. A new map in the same zone counts when a second snapshot says it too, so a number that is wrong
    /// in a single one does not show.
    ///
    /// The game says 0 for map 0, but also when there is no floor within reach, as during a jump. When the pack has no
    /// map 0 for the zone, it is taken for the second, and the map that is shown stays. `has` says `None` when nobody knows. Then
    /// it is map 0 if it stays that for longer than a jump.
    pub fn see(&mut self, clock: f64, number: u32, zone: u16, map: Option<u8>, has: impl Fn(MapId) -> Option<bool>) {
        let has = |map: Option<u8>| map.map_or(Some(false), |map| has(MapId { zone, map }));
        let there = |map| has(map) == Some(true);
        let wait = if map == Some(0) && has(map).is_none() && self.map.is_some() { JUMP } else { 0.0 };
        if self.zone != Some(zone) {
            *self = Self { zone: Some(zone), map, change: None };
        } else if map == self.map {
            self.change = None;
        } else if map == Some(0) && !there(map) && there(self.map) {
            // Says nothing about the floor, also nothing against a change that was seen once.
        } else {
            match self.change {
                Some((new, first, since)) if new == map => {
                    if first != number && clock - since >= wait {
                        (self.map, self.change) = (map, None);
                    }
                }
                _ => self.change = Some((map, number, clock)),
            }
        }
    }

    pub fn id(&self) -> Option<MapId> {
        Some(MapId { zone: self.zone?, map: self.map? })
    }
}

/// The cell of a place in the world, `None` outside the grid. Rounded in the game's own way, towards zero after adding a half, so that this is always the cell that it writes for
/// `<pos>`. The lines on the map are at most a unit off that.
pub fn cell(map: &Map, at: World) -> Option<Cell> {
    let round = |v: f32| (map.scale * v + 0.5).trunc();
    Cell::of([round(at.east) - map.off_x, -round(at.north) - map.off_y])
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Zone 20 has the maps 1 and 2 only, nobody knows about zone 100, the others have every map. Ten snapshots a second.
    fn see(f: &mut Floor, number: u32, zone: u16, map: Option<u8>) -> Option<(u16, u8)> {
        let has = |m: MapId| (m.zone != 100).then(|| m.zone != 20 || [1, 2].contains(&m.map));
        f.see(f64::from(number) / 10.0, number, zone, map, has);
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
    fn a_jump_keeps_the_map_where_nobody_knows_of_a_map_0() {
        let mut f = Floor::default();
        assert_eq!(see(&mut f, 1, 100, Some(0)), Some((100, 0)));
        see(&mut f, 2, 100, Some(1));
        assert_eq!(see(&mut f, 3, 100, Some(1)), Some((100, 1)));
        assert!((4..=20).all(|n| see(&mut f, n, 100, Some(0)) == Some((100, 1))), "a jump");
        assert_eq!(see(&mut f, 21, 100, Some(1)), Some((100, 1)));
        assert!((22..42).all(|n| see(&mut f, n, 100, Some(0)) == Some((100, 1))));
        assert_eq!(see(&mut f, 43, 100, Some(0)), Some((100, 0)), "really there");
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
        let map = |scale, off_x, off_y| Map {
            areas: Default::default(),
            route: false,
            file: String::new(),
            name: None,
            number: None,
            scale,
            off_x,
            off_y,
            drawn: None,
        };
        let cell = |map: &Map, at| cell(map, at).map(|c| [c.column, c.row]);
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
