//! Where everything of the minimap is on a screen of one size, and the pictures that have to be drawn for it.
use crate::{
    draw::{Rect, length},
    input::Area,
    parts::{Edge, Part, Place, Shape, Spot},
    scale::Scale,
    sheet,
    theme::{self, Theme},
    widget::Widget,
    words::Words,
    work::ArtRequest,
};

/// The largest side of a texture that every graphics card takes. The view with its border stays inside it.
const LARGEST: f32 = 2048.0;

pub struct Layout {
    pub screen: Rect,
    /// The square around the view. Its sides are even, so its middle is on a whole pixel.
    pub view: Rect,
    /// How far from its middle the view shows anything.
    pub reach: f32,
    /// Pixels per pixel of a screen 1080 high, in the size that the player has chosen.
    pub scale: f32,
    /// The same without that size: for the map, and for how far the view is from the edges of the screen.
    pub screen_scale: f32,
    /// What sits on it, but for the north marker, which moves.
    pub items: Vec<Item>,
    /// The size of the north marker, if there is one.
    pub north: Option<f32>,
    pub shape: Shape,
    /// How far the border goes beyond the view.
    around: f32,
    radius: f32,
    gap: f32,
    marks: f32,
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Item {
    pub part: Part,
    pub middle: [f32; 2],
    pub half: [f32; 2],
    /// Of its corners.
    pub round: f32,
}

impl Item {
    pub fn area(&self) -> Area {
        Area { middle: self.middle, half: self.half, round: self.round >= self.half[0] }
    }
}

/// A picture of the mask or of the border, and the view that it was drawn for. It is stretched for another one until the new
/// picture is there.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Drawn {
    side: f32,
    view: f32,
    around: f32,
}

impl Drawn {
    pub fn over(&self, view: Rect) -> Rect {
        let grown = view.w / self.view;
        let (away, side) = (self.around * grown, self.side * grown);
        Rect { x: view.x - away, y: view.y - away, w: side, h: side }
    }
}

impl Layout {
    /// `None` for a screen that is none. `size`: that of the interface, in percent.
    pub fn new(theme: &Theme, screen: [u32; 2], size: f32) -> Option<Self> {
        if !screen.iter().all(|s| (1..=16384).contains(s)) {
            return None;
        }
        let [w, h] = screen.map(|s| s as f32);
        let (of, m, border) = (Scale::new(h, size), &theme.place, &theme.border.size);
        let scale = of.ui();
        let around = (border.around * scale).ceil().min(LARGEST / 4.0);
        let size = even((m.size * scale).min(LARGEST - 2.0 * around)).max(2.0);
        // A larger one grows away from its corner, and no farther than to the other side of the screen.
        let far = |offset: f32, screen: f32| (offset * of.screen).min((screen - size - around).max(around));
        let x = along(m.corner.x, w, size, far(m.offset[0], w));
        let y = along(m.corner.y, h, size, far(m.offset[1], h));
        let mut layout = Self {
            screen: Rect { x: 0.0, y: 0.0, w, h },
            view: Rect { x, y, w: size, h: size },
            reach: if m.shape == Shape::Circle { size / 2.0 } else { size * std::f32::consts::FRAC_1_SQRT_2 },
            scale,
            screen_scale: of.screen,
            items: Vec::new(),
            north: theme.spot(Part::North).map(|_| even(theme.sizes.north * scale)),
            shape: m.shape,
            around,
            radius: border.radius * scale,
            gap: border.gap * scale,
            marks: border.marks * scale,
        };
        for (_, part) in Part::ALL {
            let spot = theme.spot(part).filter(|_| part != Part::North);
            layout.items.extend(spot.map(|spot| layout.item(part, spot, theme)));
        }
        Some(layout)
    }

    pub fn item(&self, part: Part, spot: Spot, theme: &Theme) -> Item {
        let (sizes, scale) = (&theme.sizes, self.scale);
        let (size, round) = match part {
            Part::Position | Part::Clock | Part::Day => {
                let wide = theme.text.size.position * scale * sizes.pill;
                ([wide, wide * sizes.pill_high], wide * sizes.pill_high / 2.0)
            }
            Part::Weather => ([even(sizes.weather * scale); 2], even(sizes.weather * scale) / 2.0),
            _ => ([even(sizes.buttons * scale); 2], even(sizes.buttons * scale) / 2.0),
        };
        let [x, y] = self.spot(spot.at, size);
        let middle = [x + spot.shift[0] * scale, y + spot.shift[1] * scale].map(f32::round);
        Item { part, middle, half: size.map(|s| s / 2.0), round }
    }

    /// The middle of something of this size at a place of the view. On the rim of a circle it sits on the line; on a square,
    /// and in the corners and edges of any view, just inside.
    pub fn spot(&self, place: Place, size: [f32; 2]) -> [f32; 2] {
        match place {
            Place::Rim(angle) => self.on_rim((angle % 360.0).to_radians(), size),
            Place::Edge(Edge { x, y }) => {
                let ([cx, cy], room) = (self.view.middle(), self.room(size));
                [cx + f32::from(x) * room[0], cy + f32::from(y) * room[1]].map(f32::round)
            }
        }
    }

    /// From the middle of the view, how far the middle of something of this size can be to each side.
    fn room(&self, size: [f32; 2]) -> [f32; 2] {
        size.map(|s| ((self.view.w - s) / 2.0 - self.gap).max(0.0))
    }

    /// `angle` in radians here.
    fn on_rim(&self, angle: f32, size: [f32; 2]) -> [f32; 2] {
        let ([cx, cy], room, (x, y)) = (self.view.middle(), self.room(size), (angle.sin(), -angle.cos()));
        let far = match self.shape {
            Shape::Circle => self.view.w / 2.0,
            // To the first side that way. One of the two is always finite.
            Shape::Square => (room[0] / x.abs()).min(room[1] / y.abs()),
        };
        [(cx + x * far).round(), (cy + y * far).round()]
    }

    /// Where the north marker of this size goes: on the rim, and where something else is in its way, farther in along the same
    /// line. So it is always seen, always in the right direction, and it slides around them as the map turns.
    pub fn north_spot(&self, angle: f32, size: f32) -> [f32; 2] {
        let ([cx, cy], [x, y]) = (self.view.middle(), self.on_rim(angle, [size; 2]));
        self.free_spot(angle, length(x - cx, y - cy), size, None)
    }

    /// Where the mark goes of somebody who is farther away that way: just inside the rim, clear of all that sits on it.
    pub fn edge_spot(&self, angle: f32, size: f32, north: Option<[f32; 2]>) -> [f32; 2] {
        let (x, y) = (angle.sin().abs(), angle.cos().abs());
        let half = (self.view.w / 2.0 - size / 2.0 - self.marks).max(0.0);
        let far = if self.shape == Shape::Circle { half } else { (half / x).min(half / y) };
        self.free_spot(angle, far, size, north)
    }

    /// Whether something with this half shows whole at a place of the screen.
    pub fn holds(&self, at: [f32; 2], half: f32) -> bool {
        let ([cx, cy], room) = (self.view.middle(), self.view.w / 2.0 - half);
        let [x, y] = [at[0] - cx, at[1] - cy];
        if self.shape == Shape::Circle { length(x, y) <= room } else { x.abs().max(y.abs()) <= room }
    }

    /// The place this far from the middle, or as far as something of this size gets that way before anything is in its way.
    fn free_spot(&self, angle: f32, most: f32, size: f32, north: Option<[f32; 2]>) -> [f32; 2] {
        let ([cx, cy], (dx, dy)) = (self.view.middle(), (angle.sin(), -angle.cos()));
        let away = size / 2.0 + 2.0 * self.scale;
        let mut far = most;
        let mut keep_off = |middle: [f32; 2], half: [f32; 2], round: f32| {
            // It is as good as a point when what is in its way is larger by its half: here a box with round corners. The line
            // from the middle reaches it where it first comes this near.
            let near = |r: f32| {
                let x = ((dx * r + cx - middle[0]).abs() - (half[0] - round)).max(0.0);
                let y = ((dy * r + cy - middle[1]).abs() - (half[1] - round)).max(0.0);
                length(x, y) < round + away
            };
            // In steps of a pixel, from the middle out, up to the rim.
            if let Some(r) = (0..=most as u32).map(|r| r as f32).find(|r| near(*r)) {
                far = far.min(r);
            }
        };
        for item in &self.items {
            keep_off(item.middle, item.half, item.round);
        }
        if let (Some(middle), Some(size)) = (north, self.north) {
            keep_off(middle, [size / 2.0; 2], size / 2.0);
        }
        [cx + dx * far, cy + dy * far].map(f32::round)
    }

    /// How far the border goes beyond the view.
    pub fn around(&self) -> f32 {
        self.around
    }

    pub fn map_area(&self) -> Area {
        Area { middle: self.view.middle(), half: [self.view.w / 2.0; 2], round: self.shape == Shape::Circle }
    }

    /// The pictures of the mask and of the border that `art` asks for.
    pub fn drawn(&self) -> [Drawn; 2] {
        [0.0, self.around].map(|around| {
            let side = (self.view.w + 2.0 * around) as u32;
            Drawn { side: side.next_power_of_two() as f32, view: self.view.w, around }
        })
    }

    /// `scale`: the one that this was made with. `marks`: the pictures of the markers. `files`: see `ArtRequest`.
    pub fn art(&self, theme: &Theme, words: &Words, scale: Scale, marks: &[String], files: u32) -> ArtRequest {
        let [mask, frame] = self.drawn();
        let picture = &theme.border.picture;
        ArtRequest {
            widget: Widget::Minimap,
            files,
            css: theme.css(),
            map_css: theme.map_css(),
            items: sheet::items(Widget::Minimap, theme, words, scale, marks),
            mask: document(mask.side, &self.outline(mask.around, 0.0, r##"fill="#fff""##)),
            frame: document(frame.side, &self.rim(theme)),
            over_frame: (!picture.is_empty()).then(|| (picture.clone(), (self.view.w + 2.0 * self.around) as u32)),
            ..Default::default()
        }
    }

    fn rim(&self, theme: &Theme) -> String {
        let line = |line: &theme::Line| {
            let (width, colour) = (line.width * self.scale, line.colour.name());
            let style =
                format!(r#"class="stroke-{colour}" fill="none" stroke-width="{width}" opacity="{}""#, line.strength);
            self.outline(self.around, line.inside * self.scale, &style)
        };
        theme.border.lines.iter().map(line).collect()
    }

    /// The view's outline, `inside` its edge, in a picture that begins `around` outside of it.
    fn outline(&self, around: f32, inside: f32, style: &str) -> String {
        let middle = around + self.view.w / 2.0;
        let half = (self.view.w / 2.0 - inside).max(0.0);
        match self.shape {
            Shape::Circle => format!(r#"<circle cx="{middle}" cy="{middle}" r="{half}" {style}/>"#),
            Shape::Square => format!(
                r#"<rect x="{from}" y="{from}" width="{side}" height="{side}" rx="{}" {style}/>"#,
                (self.radius - inside).max(0.0),
                from = middle - half,
                side = 2.0 * half,
            ),
        }
    }
}

fn document(side: f32, content: &str) -> String {
    let ns = "http://www.w3.org/2000/svg";
    format!(r#"<svg xmlns="{ns}" width="{side}" height="{side}" viewBox="0 0 {side} {side}">{content}</svg>"#)
}

/// Where something begins that is this far away from an edge of the screen: from the first one, the middle or the last one.
pub fn along(edge: i8, screen: f32, size: f32, offset: f32) -> f32 {
    match edge {
        -1 => offset,
        0 => (screen - size) / 2.0 + offset,
        _ => screen - size - offset,
    }
    .round()
}

/// So that its middle is on a whole pixel.
pub fn even(size: f32) -> f32 {
    (size / 2.0).round() * 2.0
}

#[cfg(test)]
mod tests {
    use super::*;

    fn layout(changes: &[(&str, &str)], screen: [u32; 2]) -> Layout {
        let ours = include_str!("../../../themes/paper/paper/minimap/theme.toml").to_string();
        let text = changes.iter().fold(ours, |s, (a, b)| {
            assert!(s.contains(a), "{a}");
            s.replace(a, b)
        });
        let mut theme = Theme::ours(Widget::Minimap);
        assert_eq!(theme.read(&text, Some(Widget::Minimap)).0, []);
        Layout::new(&theme, screen, 100.0).unwrap()
    }

    #[test]
    fn sizes_and_offsets_grow_with_the_screen() {
        let at = |corner: &str, screen| layout(&[("\"top-right\"", corner)], screen).view;
        assert_eq!(at("\"top-right\"", [1920, 1080]), Rect { x: 1920.0 - 260.0 - 28.0, y: 88.0, w: 260.0, h: 260.0 });
        assert_eq!(at("\"top-right\"", [3840, 2160]), Rect { x: 3840.0 - 520.0 - 56.0, y: 176.0, w: 520.0, h: 520.0 });
        assert_eq!(at("\"bottom-left\"", [1920, 1080]), Rect { x: 28.0, y: 1080.0 - 260.0 - 88.0, w: 260.0, h: 260.0 });
        assert_eq!(at("\"left\"", [1920, 1080]).y, 410.0 + 88.0);
    }

    #[test]
    fn places_on_the_rim_and_in_the_corners() {
        let spot = |shape: &str, place: &str| {
            let l = layout(&[("\"circle\"", shape), ("lock = 135", place)], [1920, 1080]);
            let ([x, y], [cx, cy]) = (l.items[2].middle, l.view.middle());
            [x - cx, y - cy]
        };
        // A circle of radius 130; a square whose buttons stay 6 pixels inside: 130 - 15 - 6.
        assert_eq!(spot("\"circle\"", "lock = 90"), [130.0, 0.0]);
        assert_eq!(spot("\"circle\"", "lock = 135"), [92.0, 92.0]);
        assert_eq!(spot("\"circle\"", "lock = -45"), [-92.0, -92.0]);
        assert_eq!(spot("\"circle\"", "lock = \"bottom-left\""), [-109.0, 109.0]);
        assert_eq!(spot("\"square\"", "lock = 135"), [109.0, 109.0]);
        assert_eq!(spot("\"square\"", "lock = 180"), [0.0, 109.0]);
        assert_eq!(spot("\"square\"", "lock = \"right\""), [109.0, 0.0]);
        // Moved from there, on a screen twice as large.
        let moved = |scale: u32| {
            layout(&[("lock = 135", "lock = { at = 90, shift = [-10, 4] }")], [1920 * scale, 1080 * scale])
        };
        assert_eq!([1, 2].map(|scale| moved(scale).items[2].middle[1] - moved(scale).view.middle()[1]), [4.0, 8.0]);
        assert_eq!(layout(&[("lock = 135", "lock = false")], [1920, 1080]).items.len(), 5);
    }

    #[test]
    fn the_north_marker_is_never_behind_anything_and_moves_smoothly() {
        for shape in ["\"circle\"", "\"square\""] {
            for screen in [[1920, 1080], [3840, 2160]] {
                let l = layout(&[("\"circle\"", shape)], screen);
                let (size, [cx, cy]) = (l.north.unwrap(), l.view.middle());
                let n = size / 2.0;
                let mut before = l.north_spot(-0.01, size);
                for step in 0..3600 {
                    let angle = (step as f32 / 10.0).to_radians();
                    let at = l.north_spot(angle, size);
                    for b in &l.items[..5] {
                        let far = (at[0] - b.middle[0]).hypot(at[1] - b.middle[1]);
                        assert!(far >= n + b.half[0], "{shape} {step}");
                    }
                    let p = l.items[5];
                    assert_eq!(p.part, Part::Position);
                    let (x, y) = ((at[0] - p.middle[0]).abs() - p.half[0], (at[1] - p.middle[1]).abs() - p.half[1]);
                    assert!(x.max(0.0).hypot(y.max(0.0)) >= n - 5.0 * l.scale, "{shape} {step}: behind the position");
                    // Still that way from the middle, and no jump.
                    let (x, y) = (at[0] - cx, at[1] - cy);
                    assert!((x * angle.cos() + y * angle.sin()).abs() < 1.5, "{shape} {step}");
                    let jump = (at[0] - before[0]).hypot(at[1] - before[1]);
                    assert!(jump < 17.0 * l.scale, "{shape} {step}: a jump of {jump}");
                    before = at;
                }
            }
        }
    }

    #[test]
    fn documents_have_sides_that_are_powers_of_two_and_cover_the_view() {
        for screen in [[1920, 1080], [640, 480], [3840, 2160], [1, 1], [16384, 16384]] {
            let l = layout(&[("size = 260", "size = 600")], screen);
            for r in l.drawn().map(|d| d.over(l.view)) {
                assert!((r.w as u32).is_power_of_two() && r.w == r.h && r.w <= 2048.0);
                assert!(r.x <= l.view.x && r.x + r.w >= l.view.x + l.view.w, "{r:?}");
            }
        }
        for screen in [[0, 1080], [1920, 0], [u32::MAX, u32::MAX]] {
            assert!(Layout::new(&Theme::ours(Widget::Minimap), screen, 100.0).is_none());
        }
    }
}
