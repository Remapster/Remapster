//! From the map to the screen: the zoom, and which way is up.
/// One step of the zoom: two of them double it.
const STEP: f32 = std::f32::consts::SQRT_2;
/// How fast the zoom gets to where it was sent, per second: after a quarter of one it is there.
pub const SPEED: f32 = 18.0;

#[derive(Clone, Copy, Debug, PartialEq)]
struct Limits {
    min: f32,
    max: f32,
}

#[derive(Debug)]
pub struct Zoom {
    limits: Limits,
    now: f32,
    target: f32,
}

impl Default for Zoom {
    fn default() -> Self {
        Self::new(1.0, 1.0, 1.0)
    }
}

impl Zoom {
    pub fn new(min: f32, max: f32, start: f32) -> Self {
        Self { limits: Limits { min, max }, now: start, target: start }
    }

    pub fn step(&mut self, closer: bool) {
        let to = if closer { self.target * STEP } else { self.target / STEP };
        self.target = to.clamp(self.limits.min, self.limits.max);
    }

    /// Other limits. All the way out stays all the way out.
    pub fn limit(&mut self, min: f32, max: f32) {
        if (min, max) == (self.limits.min, self.limits.max) {
            return;
        }
        let out = self.target <= self.limits.min;
        (self.limits.min, self.limits.max) = (min, max);
        if out {
            self.fit();
        } else {
            self.jump(self.target);
        }
    }

    /// Is there at once.
    pub fn jump(&mut self, to: f32) {
        self.target = to.clamp(self.limits.min, self.limits.max);
        self.now = self.target;
    }

    /// All the way out, at once.
    fn fit(&mut self) {
        self.jump(self.limits.min);
    }

    /// As it was in the last frame.
    pub fn now(&self) -> f32 {
        self.now
    }

    pub fn target(&self) -> f32 {
        self.target
    }

    /// Where it is between its limits, 0 to 1. Each doubling is as long as the next.
    pub fn share(&self) -> f32 {
        let all = (self.limits.max / self.limits.min).ln();
        if all > 0.0 { ((self.now / self.limits.min).ln() / all).clamp(0.0, 1.0) } else { 0.0 }
    }

    pub fn jump_to_share(&mut self, share: f32) {
        self.jump(self.limits.min * (self.limits.max / self.limits.min).powf(share.clamp(0.0, 1.0)));
    }

    /// Pixels per map unit on a screen 1080 high, after this many seconds more. It arrives exactly and then stays.
    pub fn advance(&mut self, seconds: f32) -> f32 {
        self.now = self.target + (self.now - self.target) * (-SPEED * seconds).exp();
        if (self.now / self.target - 1.0).abs() < 0.002 {
            self.now = self.target;
        }
        self.now
    }
}

/// Puts map units on the screen.
#[derive(Clone, Copy, Debug)]
pub struct View {
    /// This place of the map, in map units, is at this place of the screen.
    pub at: [f32; 2],
    pub middle: [f32; 2],
    pub pixels_per_unit: f32,
    sin: f32,
    cos: f32,
}

impl View {
    /// `turn`: how far the map is turned, clockwise in radians.
    pub fn new(at: [f32; 2], middle: [f32; 2], pixels_per_unit: f32, turn: f32) -> Self {
        let (sin, cos) = turn.sin_cos();
        Self { at, middle, pixels_per_unit, sin, cos }
    }

    /// How far the map is turned, clockwise in radians.
    pub fn turn(&self) -> f32 {
        self.sin.atan2(self.cos)
    }

    pub fn place(&self, units: [f32; 2]) -> [f32; 2] {
        let [x, y] = [units[0] - self.at[0], units[1] - self.at[1]].map(|v| v * self.pixels_per_unit);
        [self.middle[0] + x * self.cos - y * self.sin, self.middle[1] + x * self.sin + y * self.cos]
    }

    /// The map units at a place of the screen.
    pub fn units(&self, place: [f32; 2]) -> [f32; 2] {
        let [x, y] = [place[0] - self.middle[0], place[1] - self.middle[1]].map(|v| v / self.pixels_per_unit);
        [self.at[0] + x * self.cos + y * self.sin, self.at[1] + y * self.cos - x * self.sin]
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_zoom_stays_in_its_limits_arrives_and_stays() {
        let mut z = Zoom::new(1.0, 8.0, 2.0);
        assert_eq!(z.advance(1.0), 2.0);
        z.step(true);
        let on_the_way = z.advance(0.02);
        assert!(2.0 < on_the_way && on_the_way < 2.8, "{on_the_way}");
        for _ in 0..40 {
            z.advance(0.016);
        }
        assert_eq!(z.advance(0.016), z.advance(0.0));
        for (closer, end) in [(true, 8.0), (false, 1.0)] {
            (0..50).for_each(|_| z.step(closer));
            assert_eq!(z.advance(10.0), end);
        }
    }

    #[test]
    fn new_limits_keep_the_zoom_or_all_of_the_map() {
        let mut z = Zoom::new(1.0, 16.0, 1.0);
        z.limit(2.0, 16.0);
        assert_eq!((z.now(), z.share()), (2.0, 0.0));
        z.jump_to_share(2.0 / 3.0);
        assert!((z.now() - 8.0).abs() < 1e-4 && (z.share() - 2.0 / 3.0).abs() < 1e-5);
        z.jump(8.0);
        z.limit(1.0, 16.0);
        assert_eq!(z.now(), 8.0);
        z.limit(1.0, 4.0);
        assert_eq!((z.now(), z.share()), (4.0, 1.0));
    }

    #[test]
    fn there_and_back() {
        let v = View::new([100.0, 200.0], [50.0, 60.0], 2.0, 0.7);
        let [x, y] = v.units(v.place([110.0, 170.0]));
        assert!((x - 110.0).abs() < 1e-3 && (y - 170.0).abs() < 1e-3, "{x} {y}");
    }

    #[test]
    fn turns_clockwise_about_the_middle() {
        let place = |turn: f32, units| View::new([100.0, 200.0], [50.0, 60.0], 2.0, turn).place(units).map(f32::round);
        assert_eq!(place(0.0, [110.0, 200.0]), [70.0, 60.0]);
        assert_eq!(place(1.0, [100.0, 200.0]), [50.0, 60.0]);
        assert_eq!(place(std::f32::consts::FRAC_PI_2, [110.0, 200.0]), [50.0, 80.0]);
    }
}
