//! Draws what moves on a map as it stands in the game, over the finished map, which has every way open.
use crate::{
    draw::{DrawList, Rect, WHITE, length},
    map_look::Tone,
    moving_art::{MovingArt, Part, Sizes, enlarge},
    pack::{Map, MapData, Mover, MoverKind, ShipKind},
    paint::{Paint, quad},
    rooms::Seen,
    sheet::faint,
    state::{self, Cell, Door, Lift, Ship},
    theme::Theme,
    tiles::Tiles,
    view::View,
    widget::Widget,
    work::MapId,
};
use std::f32::consts::{FRAC_PI_4, PI};

/// A door or lift that the game does not know any more keeps its last state for so many seconds, so that one at the edge of what it
/// knows does not flicker.
const KEPT: f64 = 1.0;
/// So many seconds after its state a bridge begins to move.
const BRIDGE_WAITS: f64 = 0.45;
/// The hole under a bridge is so many pixels of the map wider on both sides, as the lines beside it end softly.
const SOFT: f32 = 1.5;
/// A platform is solid within `SOLID` yalms of the ground that counts, and from `FAINT` on it has only this share of its strength.
const SOLID: f32 = 2.0;
const FAINT: f32 = 5.0;
const SHARE: f32 = 0.35;
/// A gate is at least this thick, in map units and in pixels on a screen 1080 high.
const THICK: f32 = 1.7;
const THICK_LEAST: f32 = 3.0;
/// One thinner than this, in pixels on a screen 1080 high, has no room for its colour between its edges, so it is a plain line.
const THICK_FAR: f32 = 6.0;
/// What is left of a gate whose way is free.
const LEFT: f32 = 0.2;
/// Gas is at least this wide, in pixels on a screen 1080 high.
const GAS_LEAST: f32 = 18.0;
/// Gas narrower than this, in pixels on a screen 1080 high, has pictures with fewer and bolder lines.
const GAS_FAR: f32 = 40.0;
/// So many seconds it takes to come and to go.
const GAS_SPREADS: f32 = 1.0;
/// So many seconds a gate or gas changes over between what the game says of it and the mark for one that nobody knows.
const FADES: f64 = 0.3;
/// More dashes than this on one side of a gate become longer ones.
const DASHES: f32 = 40.0;
/// The mark for a gate that nobody knows is at least so long and thick where rooms are hidden behind it, in pixels on a screen 1080 high.
const MARK: [f32; 2] = [26.0, 9.0];
/// How large the arrow of a lift is beside its platform.
const ARROW: f32 = 0.6;
/// And at least, in pixels on a screen 1080 high.
const ARROW_LEAST: f32 = 8.0;

#[derive(Default)]
pub struct Moving {
    /// What moves on the minimap's map. It is remembered while the full map shows others.
    of: Option<MapId>,
    all: Vec<Mover>,
    kind: Option<ShipKind>,
    zone: u16,
    /// Of the last look at the doors.
    clock: f64,
    /// By name.
    doors: Vec<Known>,
    /// Each with when the game knew it last.
    lifts: Vec<(Lift, f64)>,
    ships: Vec<Ship>,
    pub art: MovingArt,
}

struct Known {
    door: Door,
    free: bool,
    /// When that changed. The first state counts as an old one, as nobody knows when it began.
    since: f64,
    /// When the game knew it last.
    seen: f64,
    /// How strong it is against the mark for one that nobody knows.
    sure: f32,
}

/// Where to draw: a view of the map whose tiles these are.
pub struct On<'a> {
    pub list: &'a mut DrawList,
    pub clip: Rect,
    pub view: &'a View,
    pub map: &'a Map,
    pub tiles: &'a Tiles,
    pub mask: Option<Rect>,
    /// How high the player is, on this map. `None`: they are on another one.
    pub height: Option<f32>,
    /// Pixels per pixel of a screen 1080 high. All of this is a part of the map, so the size of the interface does not count.
    pub scale: f32,
    /// What shows of the map while some of its rooms are hidden.
    pub seen: Option<Seen>,
}

impl Moving {
    /// The player is on another floor, where each door stands in its own way.
    pub fn forget(&mut self) {
        self.doors.clear();
    }

    /// The player is on this map.
    pub fn see(&mut self, map: MapId, data: &MapData) {
        if self.of != Some(map) {
            (self.of, self.all, self.kind) = (Some(map), data.moving.clone(), data.ships);
        }
    }

    pub fn take(&mut self, clock: f64, now: &state::Moving) {
        if self.zone != now.zone {
            self.zone = now.zone;
            self.doors.clear();
            self.lifts.clear();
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
                Err(i) => self.doors.insert(i, Known { door, free, since: f64::NEG_INFINITY, seen: clock, sure: 0.0 }),
            }
        }
        let step = ((clock - std::mem::replace(&mut self.clock, clock)) / FADES) as f32;
        self.doors.retain_mut(|d| {
            d.sure = (d.sure + if d.is_known(clock) { step } else { -step }).clamp(0.0, 1.0);
            d.sure > 0.0 || d.is_known(clock)
        });
        self.lifts.retain(|(l, seen)| clock - seen <= KEPT && now.lifts.iter().all(|n| n.door != l.door));
        self.lifts.extend(now.lifts.iter().map(|l| (*l, clock)));
        self.ships.clone_from(&now.ships);
    }

    /// `data`: that of the map, for one that is not the minimap's. `of`: whose pictures, as for the pins.
    pub fn draw(
        &mut self,
        mut on: On,
        map: MapId,
        data: Option<&MapData>,
        clock: f64,
        of: (Widget, u32, Tone),
        theme: &Theme,
    ) {
        if map.zone != self.zone {
            return;
        }
        let (all, kind) = if self.of == Some(map) {
            (&self.all[..], self.kind)
        } else {
            data.map_or((&[][..], None), |data| (&data.moving, data.ships))
        };
        let mut pictures = false;
        for one in all {
            if !on.shows(one.at, length(one.size[0], one.size[1])) {
                continue;
            }
            match &one.kind {
                &MoverKind::Bridge { under, arm, seconds } => {
                    let Some(known) = known(&self.doors, one.door).filter(|d| d.is_known(self.clock)) else { continue };
                    let closed = known.closed(clock - BRIDGE_WAITS, seconds);
                    if closed > 0.0 {
                        on.bridge(one, under, arm * (1.0 - (closed * FRAC_PI_4).cos()));
                    }
                }
                MoverKind::Lift { turn, floors, round } => {
                    let Some((lift, _)) = self.lifts.iter().find(|(l, _)| l.door == one.door) else { continue };
                    let grounds = on.height.as_ref().map_or(&floors[..], std::slice::from_ref);
                    let away = grounds.iter().map(|g| (g - lift.height).abs()).fold(f32::INFINITY, f32::min);
                    let (at, size) = (on.view.place(one.at), one.size.map(|v| v * on.view.pixels_per_unit));
                    let (part, turn) = (platform(*round), turn + on.view.turn());
                    self.art.draw(&mut on, part, at, size, turn, faint(WHITE, strength(away)));
                    if let Some(up) = lift.rises {
                        let size = arrow(size, on.scale);
                        self.art.draw(&mut on, Part::LiftArrow, at, [size; 2], if up { 0.0 } else { PI }, WHITE);
                    }
                    pictures = true;
                }
                &MoverKind::Gate { turn, seconds } => {
                    let sides = on.map.areas.doors.iter().find(|d| d.door == one.door).map(|d| d.sides());
                    if on.seen.zip(sides).is_some_and(|(seen, sides)| seen.full & sides == 0) {
                        continue;
                    }
                    let long = one.size[0] * on.view.pixels_per_unit;
                    let thick = thickness(one, on.view.pixels_per_unit, on.scale);
                    let view = View::new([0.0; 2], on.view.place(one.at), 1.0, turn + on.view.turn());
                    let far = thick < THICK_FAR * on.scale;
                    let known = known(&self.doors, one.door);
                    let sure = known.map_or(0.0, |d| d.sure);
                    if let Some(known) = known {
                        let closed = known.closed(clock, seconds);
                        let part = if far && closed > 0.0 { Part::GateFar } else { Part::Gate };
                        let long_now = long * (LEFT + (1.0 - LEFT) * closed);
                        let middle = view.place([(long_now - long) / 2.0, 0.0]);
                        let view = View::new([0.0; 2], middle, 1.0, view.turn());
                        self.art.bar(&mut on, part, [long_now, thick], 1, &view, faint(WHITE, sure));
                    }
                    if sure < 1.0 {
                        // Where the rooms behind it depend on it, nobody must miss it. Else the dashes of a plain line lie a little
                        // farther apart, or they would run into each other.
                        let marked = on.seen.is_some() && sides.is_some();
                        let least = if marked { MARK } else { [0.0; 2] }.map(|v| v * on.scale);
                        let (long, thick) = (long.max(least[0]), thick.max(least[1]));
                        let (part, each) = match (marked, far) {
                            (true, _) => (Part::GateUnknownRooms, 0.85 * thick),
                            (_, true) => (Part::GateUnknownFar, 1.25 * thick),
                            (_, false) => (Part::GateUnknown, thick),
                        };
                        let dashes = (long / each).round().clamp(1.0, DASHES) as usize;
                        self.art.bar(&mut on, part, [long, thick], dashes, &view, faint(WHITE, 1.0 - sure));
                    }
                    pictures = true;
                }
                MoverKind::Gas => {
                    let (at, wide) = (on.view.place(one.at), wide(one, on.view.pixels_per_unit, on.scale));
                    let parts = if wide < GAS_FAR * on.scale {
                        [Part::GasFar, Part::GasUnknownFar]
                    } else {
                        [Part::Gas, Part::GasUnknown]
                    };
                    let known = known(&self.doors, one.door);
                    let sure = known.map_or(0.0, |d| d.sure);
                    let there = sure * known.map_or(0.0, |d| d.closed(clock, GAS_SPREADS));
                    for (part, strong) in parts.into_iter().zip([there, 1.0 - sure]) {
                        if strong > 0.0 {
                            self.art.draw(&mut on, part, at, [wide; 2], 0.0, faint(WHITE, strong));
                        }
                    }
                    pictures = true;
                }
            }
        }
        let (mut sizes, pixel) = (Sizes::default(), on.tiles.pixel());
        if pictures {
            // For all that are on the map, so that it does not matter which of them are in view.
            for one in all {
                match one.kind {
                    MoverKind::Bridge { .. } => {}
                    MoverKind::Lift { round, .. } => {
                        let size = one.size.map(|v| v / pixel);
                        enlarge(&mut sizes, platform(round), size[0].max(size[1]));
                        enlarge(&mut sizes, Part::LiftArrow, arrow(size, on.scale));
                    }
                    MoverKind::Gate { .. } => {
                        let thick = thickness(one, 1.0 / pixel, on.scale);
                        enlarge(&mut sizes, Part::Gate, thick);
                        enlarge(&mut sizes, Part::GateUnknown, thick);
                        if on.map.areas.doors.iter().any(|d| d.door == one.door) {
                            enlarge(&mut sizes, Part::GateUnknownRooms, thick.max(MARK[1] * on.scale));
                        }
                        let thin = thick.min(THICK_FAR * on.scale);
                        enlarge(&mut sizes, Part::GateFar, thin);
                        enlarge(&mut sizes, Part::GateUnknownFar, thin);
                    }
                    MoverKind::Gas => {
                        let wide = wide(one, 1.0 / pixel, on.scale);
                        enlarge(&mut sizes, Part::Gas, wide);
                        enlarge(&mut sizes, Part::GasUnknown, wide);
                        let small = wide.min(GAS_FAR * on.scale);
                        enlarge(&mut sizes, Part::GasFar, small);
                        enlarge(&mut sizes, Part::GasUnknownFar, small);
                    }
                }
            }
        }
        if let Some((part, long)) = kind.map(ship) {
            let long = long * on.map.scale;
            for ship in &self.ships {
                let Some(at) = on.map.place(ship.at).filter(|at| on.shows(*at, long)) else { continue };
                enlarge(&mut sizes, part, long / pixel);
                let (at, size) = (on.view.place(at), long * on.view.pixels_per_unit);
                let turn = ship.heading + on.view.turn();
                self.art.draw(&mut on, part, at, [size; 2], turn, WHITE);
            }
        }
        if sizes != Sizes::default() {
            self.art.want(sizes, of, theme);
        }
    }
}

/// The picture, and how many yalms one side of it is.
fn ship(kind: ShipKind) -> (Part, f32) {
    match kind {
        ShipKind::Airship => (Part::Airship, 64.0),
        ShipKind::Ferry => (Part::Ferry, 62.0),
        ShipKind::Manaclipper => (Part::Manaclipper, 48.0),
    }
}

fn platform(round: bool) -> Part {
    if round { Part::RoundPlatform } else { Part::Platform }
}

/// How large the arrow on a platform of this size is.
fn arrow([w, h]: [f32; 2], scale: f32) -> f32 {
    (ARROW * w.min(h)).max(ARROW_LEAST * scale)
}

/// How thick a gate is where a map unit has so many pixels.
fn thickness(gate: &Mover, pixels: f32, scale: f32) -> f32 {
    (gate.size[1].max(THICK) * pixels).max(THICK_LEAST * scale)
}

/// How wide the picture of gas is where a map unit has so many pixels: as the gas itself, so that it covers no more than that.
fn wide(gas: &Mover, pixels: f32, scale: f32) -> f32 {
    (gas.size[0].max(gas.size[1]) * pixels).max(GAS_LEAST * scale)
}

fn known(doors: &[Known], door: Door) -> Option<&Known> {
    doors.binary_search_by_key(&door, |d| d.door).ok().map(|i| &doors[i])
}

impl Known {
    fn is_known(&self, clock: f64) -> bool {
        clock - self.seen <= KEPT
    }

    /// How far the way is closed, 0 to 1. It gets there evenly.
    fn closed(&self, clock: f64, seconds: f32) -> f32 {
        let done = ((clock - self.since) / f64::from(seconds)).clamp(0.0, 1.0) as f32;
        if self.free { 1.0 - done } else { done }
    }
}

/// How strong a platform is that is so many yalms above or below the ground.
fn strength(away: f32) -> f32 {
    1.0 - (1.0 - SHARE) * ((away - SOLID) / (FAINT - SOLID)).clamp(0.0, 1.0)
}

impl On<'_> {
    /// Whether any of what is there can be in view. `across`: how large it is at most, in map units.
    pub fn shows(&self, at: [f32; 2], across: f32) -> bool {
        let ([x, y], c) = (self.view.place(at), self.clip.grown(across / 2.0 * self.view.pixels_per_unit));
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
