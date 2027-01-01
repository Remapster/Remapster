//! Finds the zoom from which on each name shows, and how far from its place it is, so that no two ever touch.
use super::{Free, Item, Labels, NEARBY, Reach, faded};
use crate::{
    draw::{Rect, WHITE, length},
    state::Layers,
};
use std::sync::atomic::{AtomicU32, Ordering::Relaxed};

/// How much of what is below it the glow of a name hides that has to lie on a wall.
const GLOW_ON_WALL: f32 = 1.0;

/// The rest are pixels on a screen 1080 high. Left free between two names, and between a name and the leader of another. More than the 1 that rounding can take away.
const GAP: f32 = 3.0;
/// Two pictures of markers may lie over each other by this share of the smaller side.
pub const PICTURES_MEET: f32 = 0.25;

/// The distance between a place and its name on a map that is drawn much larger, at the least. Only where that would hide the
/// name behind others it is another one, by the next of these factors. Of the first few, which are all near, the name takes the one
/// where it lies on a wall the least.
pub(super) const NEAR: f32 = 90.0;

/// The least between the tip of an exit's arrow and its name.
pub(super) const CLEAR: f32 = 5.0;
/// Half the angle of an arrow's head, in radians.
const HEAD: f32 = 0.36;
const FARTHER: [f32; 7] = [1.0, 1.25, 1.5, 0.75, 2.2, 3.3, f32::INFINITY];

/// So many zooms from the map's opening on are looked at for walls. Nobody sees what happens between two of them.
const ZOOMS: u8 = 24;
/// And up to this one, in pixels for a map unit on a screen 1080 high. Closer, a name covers so little of the map that it hardly
/// matters where it lies.
const WALLS_UNTIL: f32 = 16.0;

/// For `Labels::version`.
static NEXT: AtomicU32 = AtomicU32::new(1);

impl Labels {
    /// Shows these layers and no others.
    pub fn show(&mut self, layers: Layers) {
        if self.layers != layers {
            self.layers = layers;
            self.start_over();
            self.place_some(usize::MAX);
        }
    }

    pub(super) fn start_over(&mut self) {
        self.placed = 0;
        self.version = NEXT.fetch_add(1, Relaxed);
        for item in &mut self.items {
            let shows = item.drawn && item.layer.is_none_or(|l| self.layers.has(l));
            item.from = if shows { 0.0 } else { f32::INFINITY };
        }
    }

    /// Room for a name of the player's at `of`: which of these places around that is the best, and the zoom from which on it shows
    /// there. Those of the map itself come before it, and then what `free` has.
    pub fn room(&self, free: &mut Free, of: [f32; 2], around: [Rect; 4]) -> (usize, f32) {
        let (gap, mut best) = (GAP * self.scale.ui(), (0, f32::INFINITY));
        for (way, covers) in around.into_iter().enumerate() {
            let item = Item { covers, own: true, ..Item::new(of) };
            let from = item.shows_from(&self.items, gap).max(item.shows_from(&free.items, gap));
            if from < best.1 {
                best = (way, from);
            }
            // When the map opens it is there.
            if from <= self.opening {
                break;
            }
        }
        if best.1 < f32::INFINITY {
            free.items.push(Item { covers: around[best.0], from: best.1, own: true, ..Item::new(of) });
        }
        best
    }

    /// Finds the zoom from which on each shows, for so many of the next ones. Says whether that was all.
    pub fn place_some(&mut self, many: usize) -> bool {
        // Of two that would overlap when both are shown, the later one waits until the zoom is past that. One that is shown
        // stays while the map gets larger, so a later one never makes room for an earlier one: it waits from the start.
        let gap = GAP * self.scale.ui();
        let end = self.placed.saturating_add(many).min(self.items.len());
        for i in std::mem::replace(&mut self.placed, end)..end {
            let (before, rest) = self.items.split_at_mut(i);
            let item = &mut rest[0];
            if item.from == f32::INFINITY {
                continue;
            }
            // The best place where it shows when the map opens, or as soon after that as it can. It stays the same at every zoom, so
            // that the name never jumps. This takes long, so it ends with the first that none can beat.
            let reaches = FARTHER.map(|farther| item.reach_of(farther, self.opening, self.scale.ui()));
            let zooms = [self.opening, WALLS_UNTIL * self.scale.screen];
            let (mut from, mut best) = ([f32::INFINITY; FARTHER.len()], None);
            for (way, reach) in reaches.into_iter().enumerate() {
                if way >= NEARBY && best.is_some() {
                    break;
                }
                item.reach = reach;
                from[way] = item.shows_from(before, gap);
                if from[way] <= self.opening {
                    let on = item.on_walls(way, &self.walls, reach, zooms);
                    if best.is_none_or(|(least, _)| on < least) {
                        best = Some((on, way));
                    }
                    if on == 0 {
                        break;
                    }
                }
            }
            let way = best.map_or_else(
                || {
                    let soonest = from.into_iter().fold(f32::INFINITY, f32::min);
                    let right = |way: &usize| from[*way] == soonest;
                    let near = (0..NEARBY).filter(right);
                    let near = near.min_by_key(|way| item.on_walls(*way, &self.walls, reaches[*way], zooms));
                    near.or_else(|| (NEARBY..FARTHER.len()).find(right)).unwrap_or(FARTHER.len() - 1)
                },
                |(_, way)| way,
            );
            (item.reach, item.from) = (reaches[way], from[way]);
            // Farther away nobody looked, and the glow does no harm where there is no wall.
            let on_wall = way >= NEARBY || item.on_walls[way] != Some(0);
            let glow = faded(WHITE, if on_wall { GLOW_ON_WALL } else { self.look.sizes.strength });
            item.sprites[..item.glows].iter_mut().for_each(|s| s.color = glow);
        }
        end == self.items.len()
    }
}

impl Item {
    /// The smallest zoom from which on it does not touch any of those that come before it.
    fn shows_from(&self, before: &[Self], gap: f32) -> f32 {
        let shown = before.iter().filter(|o| o.from < f32::INFINITY);
        shown.map(|o| (o, self.apart_from(o, gap))).filter(|(o, until)| o.from < *until).fold(0.0, |f, (_, u)| f.max(u))
    }

    /// `farther`: one of `FARTHER`.
    fn reach_of(&self, farther: f32, opening: f32, scale: f32) -> Reach {
        if self.arrow.is_none() {
            return Reach::new(self.away, opening, NEAR * scale * farther);
        }
        // Always as far from the tip, and never nearer than where it is clear of it.
        let far = self.clear * farther.clamp(1.0, 6.0);
        Reach { to: [0.0; 2], near: far / length(self.away[0], self.away[1]).max(f32::MIN_POSITIVE) }
    }

    /// How far it has to be from the tip of its arrow, the way it is on the composed map, so that what it covers does not touch the
    /// arrow: at least as far as when the map opens.
    pub(super) fn clear_of(&self, [start, tip]: [[f32; 2]; 2], opening: f32, gap: f32) -> f32 {
        let far = length(self.away[0], self.away[1]);
        let c = self.covers;
        // The arrow gets larger with the map, so all behind the tip counts, as wide as its head.
        let back = (start[1] - tip[1]).atan2(start[0] - tip[0]);
        let touches = |d: &f32| {
            let [x, y] = self.away.map(|v| v / far * d);
            let over = Rect { x: x + c.x - gap, y: y + c.y - gap, w: c.w + 2.0 * gap, h: c.h + 2.0 * gap };
            [-HEAD, 0.0, HEAD].iter().any(|turn| {
                let (sin, cos) = (back + turn).sin_cos();
                crosses([[0.0; 2], [cos * 4000.0, sin * 4000.0]], over)
            })
        };
        // Where it cannot get clear, as when it is behind the tip, it stays where the map has it.
        let first = far * opening;
        (0..400).map(|n| first + n as f32).find(|d| !touches(d)).unwrap_or(first)
    }

    /// The same for one of `FARTHER`, looked at once. Those that are not near are not looked at.
    fn on_walls(&mut self, way: usize, walls: &[Vec<[f32; 2]>], reach: Reach, zooms: [f32; 2]) -> u8 {
        let known = self.on_walls.get(way).copied().unwrap_or(Some(0));
        known.unwrap_or_else(|| {
            // It takes up the most of the map at the first of the zooms.
            let on = self.lies_on(&nearest(walls, self.of, self.farthest(self.over(reach, zooms[0]))), reach, zooms);
            self.on_walls[way] = Some(on);
            on
        })
    }

    /// At how many of the `ZOOMS` between these two it lies on one of these lines, which come as `nearest` gives them.
    fn lies_on(&self, walls: &[(f32, [[f32; 2]; 2])], reach: Reach, [from, to]: [f32; 2]) -> u8 {
        let on = |n: &u8| {
            let zoom = from * (to / from).powf(f32::from(*n) / f32::from(ZOOMS - 1));
            let over = self.over(reach, zoom);
            let far = self.farthest(over);
            walls.iter().take_while(|w| w.0 <= far).any(|w| crosses(w.1, over))
        };
        (0..ZOOMS).filter(on).count() as u8
    }

    /// What it covers at this zoom, in map units.
    fn over(&self, reach: Reach, zoom: f32) -> Rect {
        let at = [0, 1].map(|i| self.of[i] + self.away[i] * reach.at(zoom) / zoom);
        let c = self.covers;
        Rect { x: at[0] + c.x / zoom, y: at[1] + c.y / zoom, w: c.w / zoom, h: c.h / zoom }
    }

    /// From its place to the corner of this box that is the farthest away.
    fn farthest(&self, over: Rect) -> f32 {
        over.corners().map(|[x, y]| length(x - self.of[0], y - self.of[1])).into_iter().fold(0.0, f32::max)
    }

    /// The zoom from which on the two do not touch any more, 0 when they never do, infinity when they always will.
    fn apart_from(&self, other: &Self, gap: f32) -> f32 {
        // Between two of these zooms both move in a straight line.
        let ([a, b], [c, d]) = (self.reach.to, other.reach.to);
        let mut turns = [0.0, a, b, c, d, f32::INFINITY];
        turns.sort_by(f32::total_cmp);
        turns.windows(2).rev().map(|t| self.touches_within(other, gap, [t[0], t[1]])).find(|z| *z > 0.0).unwrap_or(0.0)
    }

    /// The least that has to be free between the two. The pictures of markers are large, and one can be told when a part of it is
    /// hidden, so two of them may lie over each other a little. A text has to be whole.
    fn gap_to(&self, other: &Self, gap: f32) -> f32 {
        if self.stands.or(other.stands).is_none() || self.is_text() || other.is_text() {
            return gap;
        }
        let ([a, b], share) = ([self, other].map(|i| i.covers.w.min(i.covers.h)), PICTURES_MEET);
        -(a.min(b) * share).round()
    }

    /// The last zoom of these at which the two touch, 0 when there is none.
    fn touches_within(&self, other: &Self, gap: f32, within: [f32; 2]) -> f32 {
        if within[0] >= within[1] {
            return 0.0;
        }
        let mut until = boxes_touch(self, other, self.gap_to(other, gap), within);
        for (line, name) in [(self, other), (other, self)] {
            // A line may end under an icon, or pass there: it names the very lift that the icon stands for.
            if let Some(leader) = line.leader.as_ref().filter(|_| name.is_text()) {
                for s in leader.points.windows(2) {
                    until = until.max(line_touches(line, [s[0], s[1]], name, gap / 2.0, within));
                }
            }
        }
        until
    }

    /// Where something is that is `away` from its place, at the zooms from this one to the next turn: z times the first, plus
    /// the second.
    fn moves(&self, away: [f32; 2], from: f32) -> [[f32; 2]; 2] {
        let [slope, start] = self.reach.line(from);
        [[0, 1].map(|i| self.of[i] + away[i] * slope), away.map(|v| v * start)]
    }
}

impl Reach {
    /// At every zoom as many as everywhere.
    pub(super) const ALL: Self = Self { to: [f32::INFINITY; 2], near: 0.0 };

    /// For a name that is `away` from its place, on a map that opens at this zoom. In the end there are `pixels` between them.
    fn new(away: [f32; 2], opening: f32, pixels: f32) -> Self {
        let near = pixels / length(away[0], away[1]);
        if !near.is_finite() {
            Self::ALL
        } else if near >= opening {
            Self { to: [near; 2], near }
        } else {
            Self { to: [opening, 2.0 * opening], near }
        }
    }

    pub(super) fn at(&self, zoom: f32) -> f32 {
        let [slope, start] = self.line(zoom);
        slope * zoom + start
    }

    /// `[a, b]`: at this zoom z, and from there to the next turn, it is a * z + b.
    fn line(&self, zoom: f32) -> [f32; 2] {
        let [from, to] = self.to;
        if zoom < from {
            [1.0, 0.0]
        } else if zoom < to {
            let slope = (self.near - from) / (to - from);
            [slope, from - slope * from]
        } else {
            [0.0, self.near]
        }
    }
}

/// The straight pieces of these lines that are at most this far from a place, the nearest first.
fn nearest(lines: &[Vec<[f32; 2]>], of: [f32; 2], most: f32) -> Vec<(f32, [[f32; 2]; 2])> {
    let far = |[a, b]: [[f32; 2]; 2]| {
        let (along, to) = ([b[0] - a[0], b[1] - a[1]], [of[0] - a[0], of[1] - a[1]]);
        let square = along[0].powi(2) + along[1].powi(2);
        let t = ((along[0] * to[0] + along[1] * to[1]) / square.max(f32::MIN_POSITIVE)).clamp(0.0, 1.0);
        length(to[0] - along[0] * t, to[1] - along[1] * t)
    };
    let pieces = lines.iter().flat_map(|line| line.windows(2)).map(|s| [s[0], s[1]]);
    // Most of a map is farther away, so the exact distance is only for what a box around the place touches.
    let near = |[a, b]: &[[f32; 2]; 2]| {
        [0, 1].iter().all(|&i| a[i].min(b[i]) - most <= of[i] && of[i] <= a[i].max(b[i]) + most)
    };
    let mut all: Vec<_> = pieces.filter(near).map(|s| (far(s), s)).filter(|s| s.0 <= most).collect();
    all.sort_unstable_by(|a, b| a.0.total_cmp(&b.0));
    all
}

/// Whether a straight line goes through a box, or is in it.
pub(super) fn crosses([a, b]: [[f32; 2]; 2], r: Rect) -> bool {
    let (mut from, mut to) = (0.0_f32, 1.0_f32);
    for (a, by, low, high) in [(a[0], b[0] - a[0], r.x, r.x + r.w), (a[1], b[1] - a[1], r.y, r.y + r.h)] {
        if by == 0.0 {
            if a < low || a > high {
                return false;
            }
        } else {
            let (one, other) = ((low - a) / by, (high - a) / by);
            (from, to) = (from.max(one.min(other)), to.min(one.max(other)));
        }
    }
    from <= to
}

/// The largest zoom z between these two at which m * z + c > 0 for each [m, c]; 0 when there is none, infinity when it has no
/// end. Places on the map move with the zoom and sizes do not, so whether two things touch is made of such conditions.
fn last([mut from, mut to]: [f32; 2], conditions: impl IntoIterator<Item = [f32; 2]>) -> f32 {
    for [m, c] in conditions {
        if m > 0.0 {
            from = from.max(-c / m);
        } else if m < 0.0 {
            to = to.min(-c / m);
        } else if c <= 0.0 {
            return 0.0;
        }
    }
    if from < to { to } else { 0.0 }
}

fn boxes_touch(a: &Item, b: &Item, gap: f32, within: [f32; 2]) -> f32 {
    let sides = |r: Rect| [[r.x, r.x + r.w], [r.y, r.y + r.h]];
    let (sa, sb) = (sides(a.covers), sides(b.covers));
    let ([ma, ca], [mb, cb]) = (a.moves(a.away, within[0]), b.moves(b.away, within[0]));
    last(
        within,
        [0, 1].into_iter().flat_map(|i| {
            let (m, c) = (mb[i] - ma[i], cb[i] - ca[i]);
            [[m, c + sb[i][1] - sa[i][0] + gap], [-m, -c + sa[i][1] - sb[i][0] + gap]]
        }),
    )
}

/// A line and a box touch when they do seen along x, along y and along the line, whose direction is the same at any zoom. `line` is
/// a piece of the leader of `of`.
fn line_touches(of: &Item, line: [[f32; 2]; 2], name: &Item, gap: f32, within: [f32; 2]) -> f32 {
    let [a, b] = line;
    let (x, y) = (a[1] - b[1], b[0] - a[0]);
    let length = length(x, y).max(f32::MIN_POSITIVE);
    let at = name.moves(name.away, within[0]);
    last(
        within,
        [[1.0, 0.0], [0.0, 1.0], [x / length, y / length]].into_iter().flat_map(|n| {
            let seen = |p: [f32; 2]| p[0] * n[0] + p[1] * n[1];
            // Which end comes first does not change either.
            let ends = if seen(a) <= seen(b) { [a, b] } else { [b, a] };
            let [least, most] = ends.map(|end| of.moves(end, within[0]));
            let corners = name.covers.corners().map(seen);
            let low = corners.into_iter().fold(f32::INFINITY, f32::min);
            let high = corners.into_iter().fold(f32::NEG_INFINITY, f32::max);
            let past = |a: [[f32; 2]; 2], b: [[f32; 2]; 2]| [0, 1].map(|i| seen(a[i]) - seen(b[i]));
            let ([m, c], [n, d]) = (past(most, at), past(at, least));
            [[m, c + gap - low], [n, d + high + gap]]
        }),
    )
}
