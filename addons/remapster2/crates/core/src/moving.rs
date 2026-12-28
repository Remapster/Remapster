//! Draws what moves on a map as it stands in the game, over the finished map, which has every way open.
use crate::{
    draw::{DrawList, Rect, WHITE},
    pack::{MapData, Mover, MoverKind},
    paint::{Paint, quad},
    state::{self, Cell, Door},
    tiles::Tiles,
    view::View,
    work::MapId,
};
use std::f32::consts::FRAC_PI_4;

/// A door that the game does not know any more keeps its last state for so many seconds, so that one at the edge of what it
/// knows does not flicker.
const KEPT: f64 = 1.0;
/// So many seconds after its state a bridge begins to move.
const BRIDGE_WAITS: f64 = 0.45;
/// The hole under a bridge is so many pixels of the map wider on both sides, as the lines beside it end softly.
const SOFT: f32 = 1.5;

#[derive(Default)]
pub struct Moving {
    /// What moves on the minimap's map. It is remembered while the full map shows others.
    of: Option<MapId>,
    all: Vec<Mover>,
    zone: u16,
    /// By name.
    doors: Vec<Known>,
}

struct Known {
    door: Door,
    free: bool,
    /// When that changed. The first state counts as an old one, as nobody knows when it began.
    since: f64,
    seen: f64,
}

/// Where to draw: a view of the map whose tiles these are.
pub struct On<'a> {
    pub list: &'a mut DrawList,
    pub clip: Rect,
    pub view: &'a View,
    pub tiles: &'a Tiles,
    pub mask: Option<Rect>,
}

impl Moving {
    /// The player is on this map.
    pub fn see(&mut self, map: MapId, data: &MapData) {
        if self.of != Some(map) {
            (self.of, self.all) = (Some(map), data.moving.clone());
        }
    }

    pub fn take(&mut self, clock: f64, now: &state::Moving) {
        if self.zone != now.zone {
            self.zone = now.zone;
            self.doors.clear();
        }
        for &(door, free) in &now.doors {
            match self.doors.binary_search_by_key(&door, |d| d.door) {
                Ok(i) => {
                    let known = &mut self.doors[i];
                    if known.free != free {
                        (known.free, known.since) = (free, clock);
                    }
                    known.seen = clock;
                }
                Err(i) => self.doors.insert(i, Known { door, free, since: f64::NEG_INFINITY, seen: clock }),
            }
        }
        self.doors.retain(|d| clock - d.seen <= KEPT);
    }

    /// `data`: that of the map, for one that is not the minimap's.
    pub fn draw(&self, mut on: On, map: MapId, data: Option<&MapData>, clock: f64) {
        if map.zone != self.zone {
            return;
        }
        let all = if self.of == Some(map) { &self.all } else { data.map_or(&[][..], |data| &data.moving) };
        for one in all {
            let Ok(i) = self.doors.binary_search_by_key(&one.door, |d| d.door) else { continue };
            let MoverKind::Bridge { under, arm } = one.kind;
            let closed = self.doors[i].closed(clock - BRIDGE_WAITS, one.seconds);
            if closed > 0.0 && on.shows(one) {
                on.bridge(one, under, arm * (1.0 - (closed * FRAC_PI_4).cos()));
            }
        }
    }
}

impl Known {
    /// How far the way is closed, 0 to 1. It gets there evenly.
    fn closed(&self, clock: f64, seconds: f32) -> f32 {
        let done = ((clock - self.since) / f64::from(seconds)).clamp(0.0, 1.0) as f32;
        if self.free { 1.0 - done } else { done }
    }
}

impl On<'_> {
    fn shows(&self, one: &Mover) -> bool {
        let far = one.size[0].hypot(one.size[1]) / 2.0 * self.view.pixels_per_unit;
        let ([x, y], c) = (self.view.place(one.at), self.clip.grown(far));
        (c.x..=c.x + c.w).contains(&x) && (c.y..=c.y + c.h).contains(&y)
    }

    /// Draws a part of the map, in map units, at another place of it.
    fn piece(&mut self, of: Rect, to: impl Fn([f32; 2]) -> [f32; 2]) {
        for (piece, tex, part) in self.tiles.pieces(of) {
            let corners = piece.corners().map(|c| self.view.place(to(c)));
            quad(self.list, self.clip, corners, Paint { tex, part, color: WHITE, mask: self.mask });
        }
    }

    /// The halves are the map's own picture, each drawn back towards its end. `by`: how far, in map units.
    fn bridge(&mut self, one: &Mover, under: [f32; 2], by: f32) {
        let ([x, y], [w, h]) = (one.at, one.size);
        let [right, down] = under.map(|cells| cells * Cell::SIDE);
        let whole = Rect { x: x - w / 2.0, y: y - h / 2.0, w, h };
        let along = usize::from(h > w);
        let soft = SOFT * self.tiles.pixel();
        let [beside, before] = if along == 0 { [0.0, soft] } else { [soft, 0.0] };
        let hole = whole.inside([-beside, -before, -beside, -before]).moved([right, down]);
        self.piece(hole, |[x, y]| [x - right, y - down]);
        let half = one.size[along] / 2.0;
        let left = (1.0 - by / half).max(0.0);
        for end in [one.at[along] - half, one.at[along] + half] {
            let mut of = whole;
            let start = end.min(one.at[along]);
            if along == 0 {
                (of.x, of.w) = (start, half)
            } else {
                (of.y, of.h) = (start, half)
            }
            self.piece(of, |mut at| {
                at[along] = end + (at[along] - end) * left;
                at
            });
        }
    }
}
