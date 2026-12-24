//! Which map to show, and where a place on it is.
use crate::{state::Snapshot, work::MapId};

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
    pub fn see(&mut self, s: &Snapshot) {
        if self.zone != Some(s.zone) {
            *self = Self { zone: Some(s.zone), map: s.map, change: None };
        } else if s.map == self.map {
            self.change = None;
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

/// The column (0 is A) and row (0 is 1) of a place in map units, `None` outside the grid: 15 by 15 cells of 32 units, the first
/// at 16, as the maps draw it (docs/mapgen/SPEC-v1.md).
pub fn cell(units: [f32; 2]) -> Option<[usize; 2]> {
    let [x, y] = units.map(|v| (v - 16.0) / 32.0);
    let inside = |v: f32| (0.0..GRID as f32).contains(&v);
    (inside(x) && inside(y)).then_some([x as usize, y as usize])
}
/// Cells across the map.
pub const GRID: usize = 15;

#[cfg(test)]
mod tests {
    use super::*;

    fn see(f: &mut Floor, number: u32, zone: u16, map: Option<u8>) -> Option<(u16, u8)> {
        f.see(&Snapshot { number, zone, map, ..Default::default() });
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
    fn a_new_zone_counts_at_once() {
        let mut f = Floor::default();
        see(&mut f, 1, 9, Some(0));
        see(&mut f, 2, 9, Some(1));
        assert_eq!(see(&mut f, 3, 10, Some(1)), Some((10, 1)));
        assert_eq!(see(&mut f, 4, 11, None), None);
    }

    #[test]
    fn cells_are_those_of_the_drawn_grid() {
        assert_eq!(cell([16.0, 16.0]), Some([0, 0]));
        assert_eq!(cell([256.0, 256.0]), Some([7, 7])); // H-8, the middle
        assert_eq!(cell([47.9, 48.0]), Some([0, 1]));
        assert_eq!(cell([495.9, 495.9]), Some([14, 14]));
        for out in [[15.9, 100.0], [100.0, 496.0], [f32::NAN, 100.0], [f32::INFINITY, 1.0], [-1e30, 1.0]] {
            assert_eq!(cell(out), None, "{out:?}");
        }
    }
}
