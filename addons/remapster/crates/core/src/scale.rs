//! How large everything is on a screen. This is the only place that works it out: the minimap, the compass and the full map with its
//! windows take it from here.
use std::ops::RangeInclusive;

/// How large the interface can be, in percent.
pub const SIZES: RangeInclusive<f32> = 50.0..=150.0;
/// From one size to the next in the settings.
pub const STEP: f32 = 5.0;
/// Below this many pixels per pixel of a screen 1080 high nobody can read the smallest text. It is what a screen 720 high has at 100
/// percent.
const READABLE: f32 = 2.0 / 3.0;

#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Scale {
    /// Pixels per pixel of a screen 1080 high. The maps go by it, with all that is a part of them, and so does how far something is from
    /// the edges of the screen.
    pub screen: f32,
    /// What the player makes of that for everything else: 1 is 100 percent.
    pub size: f32,
}

impl Scale {
    /// `high`: the height of the screen. `percent`: the size of the interface, as `fitting` gives it.
    pub fn new(high: f32, percent: f32) -> Self {
        Self { screen: high / 1080.0, size: percent / 100.0 }
    }

    /// Pixels per pixel of a screen 1080 high for all that is no part of a map.
    pub fn ui(self) -> f32 {
        self.screen * self.size
    }
}

/// The smallest size that can be read on a screen this high. It never makes anything larger than 100 percent.
pub fn least(high: f32) -> f32 {
    let percent = 100.0 * READABLE / (high / 1080.0);
    ((percent / STEP - 0.01).ceil() * STEP).clamp(*SIZES.start(), 100.0)
}

/// What becomes of the size that a player has chosen, which may be for another screen.
pub fn fitting(percent: f32, high: f32) -> f32 {
    percent.max(least(high))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_smallest_size_can_be_read_on_every_screen() {
        let all = [600, 720, 900, 1080, 1200, 1440, 2160, 16384].map(|high| least(high as f32));
        assert_eq!(all, [100.0, 100.0, 80.0, 70.0, 60.0, 50.0, 50.0, 50.0]);
        for high in 1..=4320 {
            let high = high as f32;
            let least = Scale::new(high, fitting(*SIZES.start(), high));
            assert!(least.size == 1.0 || least.ui() > READABLE - 1e-3, "{high}: {least:?}");
        }
        assert_eq!([50.0, 75.0, 150.0].map(|percent| fitting(percent, 1080.0)), [70.0, 75.0, 150.0]);
    }
}
