//! The place and the size of the full map while it is not maximized: a window that the player moves by its header and resizes at its
//! edges and corners. It only works out where the window is; `window` draws it, and the core keeps what comes out as a setting.
use crate::{
    draw::Rect,
    edit::{Body, moved, placed},
    full::STILL,
    minimap::along,
    parts::{Edge, FAR},
    settings::Stand,
};
use std::ops::RangeInclusive;

/// What a file can say, on a screen 1080 high. How small it gets on the screen depends on the theme.
pub const WIDTHS: RangeInclusive<f32> = 100.0..=8000.0;
pub const HEIGHTS: RangeInclusive<f32> = 100.0..=2000.0;
/// Until the player changes it.
const START: [f32; 2] = [1000.0, 720.0];

/// Where such a window can be on a screen.
#[derive(Clone, Copy, Debug)]
pub struct Frame {
    pub screen: Rect,
    /// Pixels per pixel of a screen 1080 high.
    pub scale: f32,
    pub least: [f32; 2],
    /// As large as the maximized one, so that no size needs more tiles than that.
    pub most: [f32; 2],
}

/// Where the window is until somebody moves it.
pub fn first() -> Stand {
    Stand { place: Some(Default::default()), size: Some(START[0]), high: Some(START[1]) }
}

/// The mouse holds the window.
#[derive(Clone, Copy, Debug)]
pub struct Held {
    /// The sides that go with the mouse, or 0 and 0 for all of it.
    pub side: Edge,
    from: [f32; 2],
    /// The snapshot from before the press: where it says the mouse is does not count.
    number: u32,
    /// The window as it was.
    before: Rect,
    /// The mouse went `STILL` far: until then it is a click.
    moved: bool,
    /// And as it is now.
    pub stand: Stand,
}

impl Frame {
    /// Always all of it on the screen, whatever a file says and however large the screen was before.
    pub fn rect(&self, stand: &Stand) -> Rect {
        let sizes = [stand.size.unwrap_or(START[0]), stand.high.unwrap_or(START[1])];
        let size = |i: usize| (sizes[i] * self.scale).max(self.least[i]).min(self.most[i]).round();
        let (w, h, screen) = (size(0), size(1), self.screen);
        let (at, offset) = stand.place.unwrap_or_default();
        let x = along(at.x, screen.w, w, offset[0] * self.scale).min(screen.w - w).max(0.0);
        let y = along(at.y, screen.h, h, offset[1] * self.scale).min(screen.h - h).max(0.0);
        Rect { x, y, w, h }
    }

    /// The settings that give this window.
    fn stand(&self, r: Rect) -> Stand {
        let units = |pixels: f32, sizes: &RangeInclusive<f32>| {
            Some(((pixels / self.scale * 10.0).round() / 10.0).clamp(*sizes.start(), *sizes.end()))
        };
        let (edge, offset) = placed(r, &self.body(r));
        let place = Some((edge, offset.map(|far| far.clamp(-FAR, FAR))));
        Stand { place, size: units(r.w, &WIDTHS), high: units(r.h, &HEIGHTS) }
    }

    fn body(&self, view: Rect) -> Body {
        Body { view, screen: self.screen, scale: self.scale, screen_scale: self.scale, around: 0.0 }
    }

    /// The other sides stay where they are. It ends at the edges of the screen.
    fn pulled(&self, r: Rect, side: Edge, by: [f32; 2]) -> Rect {
        let one = |i: usize, side: i8, from: f32, size: f32, screen: f32| {
            let most = |room: f32| room.min(self.most[i]).max(self.least[i]);
            match side {
                0 => (from, size),
                1 => (from, (size + by[i]).max(self.least[i]).min(most(screen - from)).round()),
                _ => {
                    let new = (size - by[i]).max(self.least[i]).min(most(from + size)).round();
                    (from + size - new, new)
                }
            }
        };
        let (x, w) = one(0, side.x, r.x, r.w, self.screen.w);
        let (y, h) = one(1, side.y, r.y, r.h, self.screen.h);
        Rect { x, y, w, h }
    }
}

impl Held {
    /// `None` when the mouse is nowhere. `stand`: that of the window `before`.
    pub fn new(side: Edge, from: [f32; 2], number: u32, before: Rect, stand: Stand) -> Option<Self> {
        from.iter().all(|v| v.is_finite()).then_some(Self { side, from, number, before, moved: false, stand })
    }

    /// The mouse is here: says whether the window is another one now. `number`: of the snapshot that says so, if one does.
    pub fn drag(&mut self, at: [f32; 2], number: Option<u32>, frame: &Frame) -> bool {
        let by = [at[0] - self.from[0], at[1] - self.from[1]];
        if number == Some(self.number) || !by.iter().all(|v| v.is_finite()) {
            return false;
        }
        // A click changes nothing, not even by a line of the screen nearby or the rounding of the settings.
        self.moved |= by[0].abs().max(by[1].abs()) >= STILL * frame.scale;
        if !self.moved || frame.rect(&self.stand) == self.at(by, frame) {
            return false;
        }
        self.stand = frame.stand(self.at(by, frame));
        true
    }

    fn at(&self, by: [f32; 2], frame: &Frame) -> Rect {
        if self.side == Edge::default() {
            moved(self.before, by, &frame.body(self.before))
        } else {
            frame.pulled(self.before, self.side, by)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const SCREENS: [[f32; 2]; 6] =
        [[1920.0, 1080.0], [1280.0, 720.0], [3840.0, 2160.0], [3440.0, 1440.0], [1024.0, 768.0], [1080.0, 1920.0]];
    const SIDES: [(i8, i8); 8] = [(-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0)];

    fn frame([w, h]: [f32; 2]) -> Frame {
        let scale = h / 1080.0;
        let most = [w - 86.0 * scale, h - 86.0 * scale];
        let least = [(560.0 * scale).min(most[0]), 550.0 * scale];
        Frame { screen: Rect { x: 0.0, y: 0.0, w, h }, scale, least, most }
    }

    fn drag(f: &Frame, stand: Stand, (x, y): (i8, i8), by: [f32; 2]) -> Stand {
        let mut held = Held::new(Edge { x, y }, [500.0; 2], 1, f.rect(&stand), stand).unwrap();
        let to = [500.0 + by[0], 500.0 + by[1]];
        assert!(!held.drag(to, Some(1), f), "a snapshot from before the press");
        held.drag(to, Some(2), f);
        held.stand
    }

    fn check(f: &Frame, r: Rect) {
        assert!(r.and(f.screen) == r, "{r:?} leaves {:?}", f.screen);
        assert!(r.w >= f.least[0].floor() && r.h >= f.least[1].floor(), "{r:?} is smaller than {:?}", f.least);
        assert!(r.w <= f.most[0].ceil() && r.h <= f.most[1].ceil(), "{r:?} is larger than {:?}", f.most);
    }

    #[test]
    fn it_goes_where_it_is_dragged_and_stays_on_the_screen() {
        for f in SCREENS.map(frame) {
            let start = f.rect(&Stand::default());
            check(&f, start);
            assert!((start.middle()[0] - f.screen.middle()[0]).abs() <= 1.0, "it starts in the middle");
            for by in [[-40.0, 30.0], [33.0, -25.0], [-9e4, 9e4], [9e4, -9e4], [0.0, 0.0]] {
                let r = f.rect(&drag(&f, Stand::default(), (0, 0), by));
                check(&f, r);
                assert_eq!([r.w, r.h], [start.w, start.h]);
            }
        }
        let f = frame(SCREENS[0]);
        let (a, b) = (f.rect(&Stand::default()), f.rect(&drag(&f, Stand::default(), (0, 0), [-123.0, 77.0])));
        assert_eq!([b.x - a.x, b.y - a.y], [-123.0, 77.0]);
    }

    #[test]
    fn a_side_goes_with_the_mouse_and_the_others_stay() {
        for f in SCREENS.map(frame) {
            for (x, y) in SIDES {
                for by in [-9e4, -61.0, -7.0, 0.0, 13.0, 90.0, 9e4] {
                    let from = f.rect(&Stand::default());
                    let to = f.rect(&drag(&f, Stand::default(), (x, y), [by, by]));
                    check(&f, to);
                    let ends = |r: Rect| [r.x, r.x + r.w, r.y, r.y + r.h];
                    for (n, moves) in [x == -1, x == 1, y == -1, y == 1].into_iter().enumerate() {
                        let far = ends(to)[n] - ends(from)[n];
                        assert!(moves || far.abs() <= 1.0, "{x} {y} {by}: side {n} moved by {far}");
                    }
                }
            }
        }
        // Exactly with the mouse, where there is room.
        let f = frame(SCREENS[0]);
        let (a, b) = (f.rect(&Stand::default()), f.rect(&drag(&f, Stand::default(), (-1, 1), [-50.0, 31.0])));
        assert_eq!([b.x - a.x, b.w - a.w, b.y - a.y, b.h - a.h], [-50.0, 50.0, 0.0, 31.0]);
    }

    /// Whatever screen the window comes from, it can be reached on every other one, and is as before on the first.
    #[test]
    fn it_stays_on_the_screen_when_that_changes() {
        for from in SCREENS.map(frame) {
            for by in [[-9e4, 9e4], [9e4, -9e4], [9e4, 9e4], [-31.0, 12.0]] {
                let stand = drag(&from, drag(&from, Stand::default(), (1, 1), [9e4, 40.0]), (0, 0), by);
                let there = from.rect(&stand);
                SCREENS.map(frame).iter().for_each(|to| check(to, to.rect(&stand)));
                assert_eq!(from.rect(&stand), there);
            }
        }
        let wrong = Stand { place: Some((Edge { x: 1, y: 1 }, [-FAR, FAR])), size: Some(8000.0), high: Some(100.0) };
        SCREENS.map(frame).iter().for_each(|f| check(f, f.rect(&wrong)));
    }

    #[test]
    fn numbers_that_make_no_sense_change_nothing() {
        let (f, start) = (frame(SCREENS[0]), Stand::default());
        for bad in [f32::NAN, f32::INFINITY, f32::NEG_INFINITY] {
            assert_eq!(drag(&f, start, (0, 0), [bad, 1.0]), start);
            assert!(Held::new(Edge::default(), [1.0, bad], 1, f.rect(&start), start).is_none());
        }
        assert_eq!(drag(&f, start, (1, 1), [0.0; 2]), start, "a click");
    }

    /// Though a line of the screen is near enough for one that is dragged to jump to it.
    #[test]
    fn a_click_moves_nothing() {
        let f = frame(SCREENS[0]);
        let near = drag(&f, Stand::default(), (1, 0), [10.0, 0.0]);
        for by in [[0.0; 2], [2.0, -2.0]] {
            assert_eq!(drag(&f, near, (0, 0), by), near);
        }
        assert_ne!(f.rect(&drag(&f, near, (0, 0), [3.0, 0.0])), f.rect(&near));
    }
}
