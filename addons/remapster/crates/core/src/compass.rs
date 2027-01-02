//! The compass: a bar with the directions that the camera looks in, and with those who are around the player.
//!
//! The rule at the top of `dots` holds here too: whoever is on the compass shows on the map that the player is on, but for the one
//! that a widescan tracks, which somebody has asked for. Its switches of the layers do not count here, as this shows only a few kinds:
//! monsters, the party and the player's own pet.
use crate::{
    behaviour::Behaviour,
    dots::Dots,
    draw::{Rect, WHITE, length},
    minimap::{along, even},
    scale::Scale,
    scan::{Scan, Tip, Tracked},
    sheet::{Icon, Pictures, faint},
    state::{Kind, Name, Snapshot},
    theme::Theme,
    work::MapId,
};
use std::f32::consts::{FRAC_PI_2, PI, TAU};

/// This many yalms above or below the player is the end of the way up or down.
const HEIGHT: f32 = 10.0;
/// From here on, in yalms, nobody gets smaller.
const FAR: f32 = 50.0;
/// Towards the ends things fade within this angle, so that nothing comes or goes at once.
const FADE: f32 = 0.07;
/// One short line for each of these: 15 degrees.
const TICK: f32 = PI / 12.0;
/// Of the way up and down, for those with a mark, which needs more room.
const MARKED: f32 = 0.45;
/// How much larger the ring of a watched name is when the crosshair of a tracked one is there too, which is as large.
const OUTER: f32 = 1.28;
/// How near the mouse has to come to something, on a screen 1080 high.
const NEAR: f32 = 4.0;
/// How fast it fades when a menu opens, per second.
const QUIET: f32 = 12.0;

/// Where the compass is on a screen of one size.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Strip {
    pub all: Rect,
    pub screen: Rect,
    /// Pixels per pixel of a screen 1080 high, in the size that the player has chosen.
    pub scale: f32,
    /// The same without that size: for how far it is from the edges of the screen.
    pub screen_scale: f32,
    /// From the middle to where things are that lie exactly at the player's side.
    reach: f32,
}

impl Strip {
    /// `None` for a screen that is none. `size`: that of the interface, in percent.
    pub fn new(theme: &Theme, screen: [u32; 2], size: f32) -> Option<Self> {
        if !screen.iter().all(|s| (1..=16384).contains(s)) {
            return None;
        }
        let [w, h] = screen.map(|s| s as f32);
        let (of, place) = (Scale::new(h, size), &theme.place);
        let scale = of.ui();
        let size = [even(place.width * scale), even(place.height * scale)].map(|s| s.max(2.0));
        let (wide, high) = (size[0].min(w), size[1].min(h));
        // Always all of it on the screen, whatever a file says.
        let x = along(place.corner.x, w, wide, place.offset[0] * of.screen).clamp(0.0, w - wide);
        let y = along(place.corner.y, h, high, place.offset[1] * of.screen).clamp(0.0, h - high);
        let reach = (wide / 2.0 - theme.bar.ends * scale).max(wide / 4.0);
        let screen = Rect { x: 0.0, y: 0.0, w, h };
        Some(Self { all: Rect { x, y, w: wide, h: high }, screen, scale, screen_scale: of.screen, reach })
    }
}

/// Somebody on the compass.
#[derive(Clone, Copy)]
struct One {
    tip: Tip,
    look: Icon,
    size: f32,
    /// In yalms.
    far: f32,
    strength: f32,
    target: bool,
    watched: bool,
    tracked: bool,
    /// At an end, as they are farther to that side: -1 or 1.
    end: f32,
}

impl One {
    fn marked(&self) -> bool {
        self.target || self.watched || self.tracked
    }
}

#[derive(Default)]
pub struct Compass {
    /// From the bottom to the top.
    all: Vec<One>,
    /// The one that is tracked, when its dot shows here and would do so without that.
    met: Option<(u16, Name)>,
    /// How strong it is, less while the game has a menu open.
    strength: Option<f32>,
}

/// What one frame of the compass is about.
pub struct Around<'a> {
    pub now: &'a Snapshot,
    /// Where the camera looks.
    pub camera: f32,
    /// The map that the player is on.
    pub map: Option<MapId>,
    pub dots: &'a Dots,
    pub scan: &'a Scan,
    pub clock: f64,
    pub behaviour: &'a Behaviour,
}

/// Within half a turn to each side.
fn wrapped(angle: f32) -> f32 {
    let angle = angle.rem_euclid(TAU);
    if angle > PI { angle - TAU } else { angle }
}

impl Compass {
    /// `passed`: seconds since the last frame.
    pub fn draw(&mut self, p: &mut Pictures, theme: &Theme, strip: &Strip, a: &Around, passed: f32) {
        let to = if a.now.menu_open { theme.bar.quiet } else { 1.0 };
        let strength = self.strength.map_or(to, |s| s + (to - s) * (1.0 - (-QUIET * passed).exp()));
        let strength = if (strength - to).abs() < 0.004 { to } else { strength };
        self.strength = Some(strength);

        p.window(Icon::Compass, strip.all, faint(WHITE, strength));
        directions(p, theme, strip, a.camera, strength);
        let notch = [strip.all.middle()[0], (strip.all.y + p.size(Icon::CompassNotch) / 2.0).round()];
        p.icon(Icon::CompassNotch, notch, 0.0, faint(WHITE, strength));

        self.gather(theme, strip, a);
        for one in &self.all {
            one.draw(p, theme, strip, strength);
        }
    }

    /// The one under the mouse. Of several the one on top; beside all of them the nearest to the mouse.
    pub fn at(&self, strip: &Strip, [x, y]: [f32; 2]) -> Option<Tip> {
        let slack = NEAR * strip.scale;
        let Rect { x: left, y: top, w, h } = strip.all;
        if !((left - slack..=left + w + slack).contains(&x) && (top - slack..=top + h + slack).contains(&y)) {
            return None;
        }
        let off = |one: &One| (one.tip.at[0] - x).abs().max((one.tip.at[1] - y).abs()) - one.size / 2.0;
        let named = || self.all.iter().filter(|one| !one.tip.name.is_empty());
        let under = named().rfind(|one| off(one) <= 1.0);
        let beside = || named().filter(|one| off(one) <= slack).min_by(|a, b| off(a).total_cmp(&off(b)));
        under.or_else(beside).map(|one| one.tip)
    }

    /// Whose tracking ends now, for those who have it end in sight.
    pub fn met(&self) -> Option<(u16, Name)> {
        self.met
    }

    fn gather(&mut self, theme: &Theme, strip: &Strip, a: &Around) {
        self.all.clear();
        self.met = None;
        let tracked = a.scan.whom(a.clock);
        let is_it = |index: u16, name| {
            tracked.as_ref().is_some_and(|t| t.index == index && (t.name.is_empty() || t.name == name))
        };
        for dot in a.map.into_iter().flat_map(|map| a.dots.everybody(map)) {
            let tracked = tracked.as_ref().filter(|_| is_it(dot.index, dot.name));
            let look = match dot.look {
                Icon::Monster => Icon::CompassMonster,
                Icon::Member => Icon::CompassMember,
                Icon::Pet => Icon::CompassPet,
                // Somebody has asked for this one.
                _ if tracked.is_some() => Icon::CompassNpc,
                _ => continue,
            };
            let tip = Tip { at: [0.0; 2], name: dot.name, level: tracked.map_or(0, |t| t.level) };
            let marks = [a.now.target == Some(dot.index), dot.ring, tracked.is_some()];
            let one = one(theme, strip, a, tip, look, dot.at, true, marks);
            if one.is_some_and(|one| one.tracked && one.end == 0.0) && look != Icon::CompassNpc {
                self.met = Some((dot.index, dot.name));
            }
            self.all.extend(one);
        }
        // It has no dot, as it is too far away.
        if let Some(Tracked { index, level, name, kind, at, exact }) = tracked
            && !self.all.iter().any(|one| one.tracked)
        {
            let look = if kind == Kind::Monster { Icon::CompassFoundMonster } else { Icon::CompassFoundNpc };
            let marks = [a.now.target == Some(index), false, true];
            self.all.extend(one(theme, strip, a, Tip { at: [0.0; 2], name, level }, look, at, exact, marks));
        }
        self.all.sort_unstable_by(|a, b| a.marked().cmp(&b.marked()).then(b.far.total_cmp(&a.far)));
    }
}

/// `None`: they are not in front of the camera.
#[allow(clippy::too_many_arguments)]
fn one(
    theme: &Theme,
    strip: &Strip,
    a: &Around,
    mut tip: Tip,
    look: Icon,
    at: crate::state::World,
    exact: bool,
    [target, watched, tracked]: [bool; 3],
) -> Option<One> {
    let (bar, b, me) = (&theme.bar, a.behaviour, a.now.at);
    let (east, north) = (at.east - me.east, at.north - me.north);
    let far = length(east, north);
    let to_side = wrapped(east.atan2(north) - a.camera);
    if !far.is_finite() || !to_side.is_finite() {
        return None;
    }
    let dot = theme.sizes.dots * strip.scale;
    let sized = |share: f32| dot * (bar.far + (bar.near - bar.far) * share);
    let mut size = sized(if b.by_distance { (1.0 - far / FAR).max(0.0) } else { 0.5 });
    let marked = target || watched || tracked;
    let [x, y] = strip.all.middle();
    let mut end = 0.0;
    if to_side.abs() > FRAC_PI_2 {
        if !tracked {
            return None;
        }
        (end, size) = (to_side.signum(), sized(0.2));
        // Beside the arrow, which is where the round end begins.
        let beside = (bar.arrow + bar.least) * strip.scale / 2.0 + 2.0 * strip.scale;
        tip.at = [x + end * (strip.all.w / 2.0 - strip.all.h / 2.0 - beside).max(0.0), y];
    } else {
        let up = if b.by_height && exact { ((at.height - me.height) / HEIGHT).clamp(-1.0, 1.0) } else { 0.0 };
        let way = (strip.all.h / 2.0 - bar.edge * strip.scale - 0.4 * size).max(0.0);
        let way = if marked { MARKED * way } else { way };
        tip.at = [x + to_side / FRAC_PI_2 * strip.reach, y - up * way];
    }
    let strength = if tracked { 1.0 } else { fading(to_side) };
    Some(One { tip, look, size, far, strength, target, watched, tracked, end })
}

/// How strong something is that lies this far to the side.
fn fading(to_side: f32) -> f32 {
    ((FRAC_PI_2 - to_side.abs()) / FADE).clamp(0.0, 1.0)
}

/// The letters and the short lines. They move in whole pixels and all at once, so that they are sharp and none shakes.
fn directions(p: &mut Pictures, theme: &Theme, strip: &Strip, camera: f32, strength: f32) {
    let (bar, [x, y]) = (&theme.bar, strip.all.middle());
    let turned = (camera / FRAC_PI_2 * strip.reach).round();
    let (first, last) = (((camera - FRAC_PI_2) / TICK).ceil(), ((camera + FRAC_PI_2) / TICK).floor());
    if !(last - first).is_finite() {
        return;
    }
    let gold = theme.colour(crate::theme::Tint::Gold).premultiplied();
    let half = (bar.tick * strip.scale / 2.0).round();
    for n in first as i32..=last as i32 {
        let angle = n as f32 * TICK;
        let (at, strength) =
            (x + (angle / FRAC_PI_2 * strip.reach).round() - turned, strength * fading(angle - camera));
        match n.rem_euclid(24) as usize {
            n if n.is_multiple_of(3) => {
                let (size, look) =
                    if n.is_multiple_of(6) { (bar.letters, 1.0) } else { (bar.between, bar.between_strength) };
                p.direction(n / 3, [at, y], size * strip.scale, faint(WHITE, strength * look));
            }
            _ => {
                let color = faint(gold, strength * bar.tick_strength);
                p.line(at, bar.tick_width * strip.scale, [y.round() - half, y.round() + half], true, color);
            }
        }
    }
}

impl One {
    fn draw(&self, p: &mut Pictures, theme: &Theme, strip: &Strip, strength: f32) {
        let (at, white) = (self.tip.at, faint(WHITE, strength * self.strength));
        // It is drawn in two sizes, as a picture that is made much smaller loses its lines.
        p.small(self.look, at, self.size, white);
        let around = (self.size * theme.sizes.around).max(theme.bar.least * strip.scale).min(strip.all.h);
        let ring = if self.tracked { (around * OUTER).min(strip.all.h) } else { around };
        for (icon, on, size) in [
            (Icon::CompassWatched, self.watched, ring),
            (Icon::CompassTracked, self.tracked, around),
            (Icon::CompassTarget, self.target, around),
        ] {
            if on {
                p.sized(icon, at, size, 0.0, white);
            }
        }
        if self.end != 0.0 {
            let x = strip.all.middle()[0] + self.end * (strip.all.w - strip.all.h) / 2.0;
            let turn = if self.end < 0.0 { PI } else { 0.0 };
            p.icon(Icon::CompassEnd, [x.round(), at[1]], turn, white);
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn half_a_turn_to_each_side() {
        for (angle, to) in [(0.0, 0.0), (0.1, 0.1), (-0.1, -0.1), (TAU - 0.1, -0.1), (3.0 * PI, PI), (-4.0, TAU - 4.0)]
        {
            assert!((wrapped(angle) - to).abs() < 1e-5, "{angle}: {}", wrapped(angle));
        }
        assert!(wrapped(f32::NAN).is_nan());
    }
}
