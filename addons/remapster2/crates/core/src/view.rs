//! From the map to the screen: the zoom, and which way is up.
use crate::skin;

/// One step of the zoom: two of them double it.
const STEP: f32 = std::f32::consts::SQRT_2;
/// How fast the zoom gets to where it was sent, per second: after a quarter of one it is there.
const SPEED: f32 = 18.0;

#[derive(Debug)]
pub struct Zoom {
    limits: skin::Zoom,
    now: f32,
    target: f32,
}

impl Zoom {
    pub fn new(limits: skin::Zoom) -> Self {
        Self { limits, now: limits.start, target: limits.start }
    }

    pub fn step(&mut self, closer: bool) {
        let to = if closer { self.target * STEP } else { self.target / STEP };
        self.target = to.clamp(self.limits.min, self.limits.max);
    }

    /// Pixels per map unit on a screen 1080 high, after this many seconds more. It arrives exactly and then stays.
    pub fn after(&mut self, seconds: f32) -> f32 {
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

    pub fn place(&self, units: [f32; 2]) -> [f32; 2] {
        let [x, y] = [units[0] - self.at[0], units[1] - self.at[1]].map(|v| v * self.pixels_per_unit);
        [self.middle[0] + x * self.cos - y * self.sin, self.middle[1] + x * self.sin + y * self.cos]
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_zoom_stays_in_its_limits_arrives_and_stays() {
        let mut z = Zoom::new(skin::Zoom { min: 1.0, max: 8.0, start: 2.0 });
        assert_eq!(z.after(1.0), 2.0);
        z.step(true);
        let on_the_way = z.after(0.02);
        assert!(2.0 < on_the_way && on_the_way < 2.8, "{on_the_way}");
        for _ in 0..40 {
            z.after(0.016);
        }
        assert_eq!(z.after(0.016), z.after(0.0));
        for (closer, end) in [(true, 8.0), (false, 1.0)] {
            (0..50).for_each(|_| z.step(closer));
            assert_eq!(z.after(10.0), end);
        }
    }

    #[test]
    fn turns_clockwise_about_the_middle() {
        let place = |turn: f32, units| View::new([100.0, 200.0], [50.0, 60.0], 2.0, turn).place(units).map(f32::round);
        assert_eq!(place(0.0, [110.0, 200.0]), [70.0, 60.0]);
        assert_eq!(place(1.0, [100.0, 200.0]), [50.0, 60.0]);
        assert_eq!(place(std::f32::consts::FRAC_PI_2, [110.0, 200.0]), [50.0, 80.0]);
    }
}
