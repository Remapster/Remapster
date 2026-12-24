//! Where everything is on a screen of one size, and the pictures that have to be drawn for it.
use crate::{
    draw::Rect,
    input::Area,
    skin::{self, Shape, Skin},
    state::Action,
    work::{Art, ArtRequest},
    zones::GRID,
};

/// The pictures of the sheet, in the order of the request. The texts come after them: `COLUMNS`, then `ROWS`.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Icon {
    ZoomIn,
    ZoomOut,
    Lock,
    Unlocked,
    Arrow,
    North,
    /// Turns around the north marker and points outward.
    NorthPoint,
    /// Lies under the position.
    Pill,
}
/// "(A-" and so on.
pub const COLUMNS: usize = Icon::Pill as usize + 1;
/// "1)" and so on.
pub const ROWS: usize = COLUMNS + GRID;

/// The border's farthest reach from the view's edge, with its shadow.
const RIM: f32 = 8.0;
/// The largest side of a texture that every graphics card takes. The view with its border stays inside it.
const LARGEST: f32 = 2048.0;

pub struct Layout {
    pub screen: Rect,
    /// The square around the view. Its sides are even, so its middle is on a whole pixel.
    pub view: Rect,
    /// How far from its middle the view shows anything.
    pub reach: f32,
    /// Pixels per pixel of a screen 1080 high.
    pub scale: f32,
    /// Where the two pictures of whole documents go; both are larger than the view.
    pub mask: Rect,
    pub frame: Rect,
    /// Buttons with the middle of each.
    pub buttons: Vec<(Action, [f32; 2])>,
    pub button: f32,
    pub north: f32,
    pub position: Option<[f32; 2]>,
    /// The width of what lies under the position.
    pill: f32,
    shape: Shape,
    radius: f32,
}

impl Layout {
    /// `None` for a screen that is none.
    pub fn new(skin: &Skin, screen: [u32; 2]) -> Option<Self> {
        if !screen.iter().all(|s| (1..=16384).contains(s)) {
            return None;
        }
        let [w, h] = screen.map(|s| s as f32);
        let (scale, m) = (h / 1080.0, &skin.minimap);
        let rim = (RIM * scale).ceil();
        let size = even((m.size * scale).min(LARGEST - 2.0 * rim));
        let along = |edge: i8, screen: f32, offset: f32| {
            let offset = offset * scale;
            match edge {
                -1 => offset,
                0 => (screen - size) / 2.0 + offset,
                _ => screen - size - offset,
            }
            .round()
        };
        let (x, y) = (along(m.corner.x, w, m.offset[0]), along(m.corner.y, h, m.offset[1]));
        let view = Rect { x, y, w: size, h: size };
        let mut layout = Self {
            screen: Rect { x: 0.0, y: 0.0, w, h },
            view,
            reach: if m.shape == Shape::Circle { size / 2.0 } else { size * std::f32::consts::FRAC_1_SQRT_2 },
            scale,
            mask: square(x, y, size),
            frame: square(x - rim, y - rim, size + 2.0 * rim),
            buttons: Vec::new(),
            button: even(skin.sizes.buttons * scale),
            north: even(skin.sizes.north * scale),
            position: None,
            pill: skin.sizes.text * scale * PILL,
            shape: m.shape,
            radius: m.radius * scale,
        };
        let places = &skin.places;
        for (action, place) in
            [(Action::ZoomIn, places.zoom_in), (Action::ZoomOut, places.zoom_out), (Action::ToggleLock, places.lock)]
        {
            layout.buttons.extend(place.map(|p| (action, layout.spot(p, [layout.button; 2]))));
        }
        let pill = [layout.pill, layout.pill * PILL_HEIGHT];
        layout.position = places.position.map(|p| layout.spot(p, pill));
        Some(layout)
    }

    /// The middle of something of this size at a place of the view. On the rim of a circle it sits on the line; on a square,
    /// and in the corners and edges of any view, just inside.
    pub fn spot(&self, place: skin::Place, size: [f32; 2]) -> [f32; 2] {
        let [cx, cy] = self.view.middle();
        let gap = 6.0 * self.scale;
        let room = size.map(|s| ((self.view.w - s) / 2.0 - gap).max(0.0));
        let [x, y] = match place {
            skin::Place::Edge(e) => [f32::from(e.x) * room[0], f32::from(e.y) * room[1]],
            skin::Place::Rim(angle) => {
                let (x, y) = (angle.sin(), -angle.cos());
                let far = match self.shape {
                    Shape::Circle => self.view.w / 2.0,
                    // To the first side that way. One of the two is always finite.
                    Shape::Square => (room[0] / x.abs()).min(room[1] / y.abs()),
                };
                [x * far, y * far]
            }
        };
        [(cx + x).round(), (cy + y).round()]
    }

    /// Where the north marker goes: on the rim, and where a button or the position is in its way, farther in along the same
    /// line. So it is always seen, always in the right direction, and it slides around them as the map turns.
    pub fn north_spot(&self, angle: f32) -> [f32; 2] {
        let [cx, cy] = self.view.middle();
        let [x, y] = self.spot(skin::Place::Rim(angle), [self.north; 2]);
        let (rim, (dx, dy)) = ((x - cx).hypot(y - cy), (angle.sin(), -angle.cos()));
        let away = self.north / 2.0 + 2.0 * self.scale;
        let mut far = rim;
        let mut keep_off = |middle: [f32; 2], half: [f32; 2], round: f32| {
            // The marker is as good as a point when what is in its way is larger by the marker's half: here a box with round
            // corners. The line from the middle reaches it where it first comes this near.
            let near = |r: f32| {
                let x = ((dx * r + cx - middle[0]).abs() - (half[0] - round)).max(0.0);
                let y = ((dy * r + cy - middle[1]).abs() - (half[1] - round)).max(0.0);
                x.hypot(y) < round + away
            };
            // In steps of a pixel, from the middle out, up to the rim.
            if let Some(r) = (0..=rim as u32).map(|r| r as f32).find(|r| near(*r)) {
                far = far.min(r);
            }
        };
        for (_, middle) in &self.buttons {
            keep_off(*middle, [self.button / 2.0; 2], self.button / 2.0);
        }
        if let Some(middle) = self.position {
            let half = [self.pill / 2.0, self.pill * PILL_HEIGHT / 2.0];
            keep_off(middle, half, half[1]);
        }
        [cx + dx * far, cy + dy * far].map(f32::round)
    }

    pub fn map_area(&self) -> Area {
        Area { middle: self.view.middle(), half: [self.view.w / 2.0; 2], round: self.shape == Shape::Circle }
    }

    pub fn art(&self, skin: &Skin, version: u32) -> ArtRequest {
        let icon = |i: Icon| {
            let (name, size) = match i {
                Icon::ZoomIn => ("zoom-in", self.button),
                Icon::ZoomOut => ("zoom-out", self.button),
                Icon::Lock => ("lock", self.button),
                Icon::Unlocked => ("unlocked", self.button),
                Icon::Arrow => ("arrow", even(skin.sizes.arrow * self.scale)),
                Icon::North => ("north", self.north),
                Icon::NorthPoint => ("north-point", self.north),
                Icon::Pill => ("pill", even(skin.sizes.text * self.scale * PILL)),
            };
            Art::Icon { name: name.into(), size: (size as u32).max(1) }
        };
        let text = |text: String| Art::Text {
            text,
            size: (skin.sizes.text * self.scale).max(1.0),
            style: r#"class="fill-text" font-weight="600""#.into(),
        };
        let icons = [
            Icon::ZoomIn,
            Icon::ZoomOut,
            Icon::Lock,
            Icon::Unlocked,
            Icon::Arrow,
            Icon::North,
            Icon::NorthPoint,
            Icon::Pill,
        ];
        let columns = (0..GRID).map(|n| text(format!("({}-", (b'A' + n as u8) as char)));
        let rows = (0..GRID).map(|n| text(format!("{})", n + 1)));
        ArtRequest {
            version,
            css: skin.css(),
            items: icons.map(icon).into_iter().chain(columns).chain(rows).collect(),
            mask: self.document(self.mask, &self.outline(1.0, r##"fill="#fff""##)),
            frame: self.document(self.frame, &self.rim()),
        }
    }

    /// A thin dark line inside a thin gold one, a soft shadow around them and a softer one on the map.
    fn rim(&self) -> String {
        // Distance of the line's middle inside the view's edge, its width, its opacity and its colour.
        [
            (0.0, 15.0, 0.07, "ink"),
            (0.0, 11.0, 0.10, "ink"),
            (0.0, 8.0, 0.14, "ink"),
            (0.0, 5.0, 1.0, "gold"),
            (1.0, 4.0, 1.0, "ink"),
        ]
        .map(|(inside, width, opacity, colour)| {
            let width = width * self.scale;
            let style = format!(r#"class="stroke-{colour}" fill="none" stroke-width="{width}" opacity="{opacity}""#);
            self.outline(inside * self.scale, &style)
        })
        .concat()
    }

    /// The view's outline, some pixels inside its edge, in places of the screen.
    fn outline(&self, inside: f32, style: &str) -> String {
        let (v, [cx, cy]) = (self.view, self.view.middle());
        let half = (v.w / 2.0 - inside).max(0.0);
        match self.shape {
            Shape::Circle => format!(r#"<circle cx="{cx}" cy="{cy}" r="{half}" {style}/>"#),
            Shape::Square => format!(
                r#"<rect x="{}" y="{}" width="{side}" height="{side}" rx="{}" {style}/>"#,
                cx - half,
                cy - half,
                (self.radius - inside).max(0.0),
                side = 2.0 * half,
            ),
        }
    }

    fn document(&self, at: Rect, content: &str) -> String {
        let (Rect { x, y, w, h }, ns) = (at, "http://www.w3.org/2000/svg");
        format!(r#"<svg xmlns="{ns}" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">{content}</svg>"#)
    }
}

/// The pill's width as a multiple of the text's size: room for "(O-15)". Its height is that of the drawing in `pill.svg`.
const PILL: f32 = 4.5;
const PILL_HEIGHT: f32 = 24.4 / 64.0;

fn even(size: f32) -> f32 {
    (size / 2.0).round() * 2.0
}

/// A texture's sides are powers of two, so its place on the screen is a square that is larger than what is on it.
fn square(x: f32, y: f32, needs: f32) -> Rect {
    let side = (needs as u32).next_power_of_two() as f32;
    Rect { x, y, w: side, h: side }
}

#[cfg(test)]
mod tests {
    use super::*;
    const SKIN: &str = include_str!("../../../data/skin.toml");

    fn layout(changes: &[(&str, &str)], screen: [u32; 2]) -> Layout {
        let skin = changes.iter().fold(SKIN.to_string(), |s, (a, b)| {
            assert!(s.contains(a), "{a}");
            s.replace(a, b)
        });
        Layout::new(&Skin::parse(&skin).unwrap(), screen).unwrap()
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
            let ([x, y], [cx, cy]) = (l.buttons[2].1, l.view.middle());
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
        assert_eq!(layout(&[("lock = 135", "")], [1920, 1080]).buttons.len(), 2);
    }

    #[test]
    fn the_north_marker_is_never_behind_anything_and_moves_smoothly() {
        for shape in ["\"circle\"", "\"square\""] {
            for screen in [[1920, 1080], [3840, 2160]] {
                let l = layout(&[("\"circle\"", shape)], screen);
                let (n, [cx, cy]) = (l.north / 2.0, l.view.middle());
                let mut before = l.north_spot(-0.01);
                for step in 0..3600 {
                    let angle = (step as f32 / 10.0).to_radians();
                    let at = l.north_spot(angle);
                    for (_, b) in &l.buttons {
                        assert!((at[0] - b[0]).hypot(at[1] - b[1]) >= n + l.button / 2.0, "{shape} {step}");
                    }
                    let p = l.position.unwrap();
                    let (x, y) =
                        ((at[0] - p[0]).abs() - l.pill / 2.0, (at[1] - p[1]).abs() - l.pill * PILL_HEIGHT / 2.0);
                    assert!(x.max(0.0).hypot(y.max(0.0)) >= n - 5.0 * l.scale, "{shape} {step}: behind the position");
                    // Still that way from the middle, and no jump.
                    let (x, y) = (at[0] - cx, at[1] - cy);
                    assert!((x * angle.cos() + y * angle.sin()).abs() < 1.5, "{shape} {step}");
                    let jump = (at[0] - before[0]).hypot(at[1] - before[1]);
                    assert!(jump < 16.0 * l.scale, "{shape} {step}: a jump of {jump}");
                    before = at;
                }
            }
        }
    }

    #[test]
    fn documents_have_sides_that_are_powers_of_two_and_cover_the_view() {
        for screen in [[1920, 1080], [640, 480], [3840, 2160], [1, 1], [16384, 16384]] {
            let l = layout(&[("size = 260", "size = 600")], screen);
            for r in [l.mask, l.frame] {
                assert!((r.w as u32).is_power_of_two() && r.w == r.h && r.w <= 2048.0);
                assert!(r.x <= l.view.x && r.x + r.w >= l.view.x + l.view.w, "{r:?}");
            }
        }
        for screen in [[0, 1080], [1920, 0], [u32::MAX, u32::MAX]] {
            assert!(Layout::new(&Skin::parse(SKIN).unwrap(), screen).is_none());
        }
    }
}
