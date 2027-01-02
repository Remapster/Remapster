//! What the core tells the renderer: uploads first, then textured triangles in order. The renderer knows nothing else.
//!
//! Screen positions are back-buffer pixels: x right, y down, pixel (0, 0) covers 0..1. The renderer applies Direct3D's half
//! pixel. All pixels and colours are premultiplied, and there is one blend: source + (1 - source alpha) * destination.
//! Nothing has to be clipped: the core never sends a triangle that leaves its view or the screen.

use crate::widget::Widget;
use serde::Deserialize;
use std::ops::Range;

/// A colour as 0xAARRGGBB, premultiplied. Multiplies the texture.
pub type Argb = u32;
pub const WHITE: Argb = 0xFFFF_FFFF;

/// How long the way is that goes so far to the side and so far down. Not `f32::hypot`, which calls Microsoft's C runtime: the one that
/// GitHub links takes 130 ns for it, an older one 7, and the minimap needs hundreds of them in a frame. The result is the same, as an
/// f64 has room for the squares of any f32.
pub fn length(x: f32, y: f32) -> f32 {
    let (x, y) = (f64::from(x), f64::from(y));
    (x * x + y * y).sqrt() as f32
}

/// In the map pack it is a list of the four.
#[derive(Clone, Copy, Debug, Default, Deserialize, PartialEq)]
#[serde(from = "[f32; 4]")]
pub struct Rect {
    pub x: f32,
    pub y: f32,
    pub w: f32,
    pub h: f32,
}

impl From<[f32; 4]> for Rect {
    fn from([x, y, w, h]: [f32; 4]) -> Self {
        Self { x, y, w, h }
    }
}

impl Rect {
    /// The part both have; `w` or `h` is 0 when there is none.
    pub fn and(self, o: Rect) -> Rect {
        let (x, y) = (self.x.max(o.x), self.y.max(o.y));
        let (right, bottom) = ((self.x + self.w).min(o.x + o.w), (self.y + self.h).min(o.y + o.h));
        Rect { x, y, w: (right - x).max(0.0), h: (bottom - y).max(0.0) }
    }

    /// With its left and upper edge, without the others.
    pub fn has(self, [x, y]: [f32; 2]) -> bool {
        (self.x..self.x + self.w).contains(&x) && (self.y..self.y + self.h).contains(&y)
    }

    pub fn middle(self) -> [f32; 2] {
        [self.x + self.w / 2.0, self.y + self.h / 2.0]
    }

    /// From the top left corner, clockwise.
    pub fn corners(self) -> [[f32; 2]; 4] {
        let (right, bottom) = (self.x + self.w, self.y + self.h);
        [[self.x, self.y], [right, self.y], [right, bottom], [self.x, bottom]]
    }

    pub fn moved(self, [x, y]: [f32; 2]) -> Self {
        Self { x: self.x + x, y: self.y + y, ..self }
    }

    /// Larger by this much on every side, or smaller.
    pub fn grown(self, by: f32) -> Self {
        self.inside([-by; 4])
    }

    /// What is left inside these distances from the left, top, right and bottom.
    pub fn inside(self, [left, top, right, bottom]: [f32; 4]) -> Self {
        let (w, h) = (self.w - left - right, self.h - top - bottom);
        Self { x: self.x + left, y: self.y + top, w: w.max(0.0), h: h.max(0.0) }
    }
}

/// A place for one texture. A tile place is used again for other tiles; `Tile` numbers are 0 to `Core`'s tile limit.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub enum Tex {
    Tile(u16),
    /// Icons and text of a widget, all in one.
    Sheet(Widget),
    /// The names on the full map, and what goes with them.
    Labels,
    /// The symbols of the pins that show, and what lies around the letters of their names.
    Pins,
    /// What moves on the map: ships, the platforms of lifts and their arrows.
    Moving,
    /// The shape of a map view: white, premultiplied, so its alpha cuts the map.
    Mask,
    /// The border around a map view.
    Frame,
    /// The paper of the maps without a map, in four tiles: it goes on mirrored beyond a map.
    Paper(u8),
}

/// Pixels for the renderer or a picture: rows from the top without gaps, 4 bytes each in the order B, G, R, A, premultiplied.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Pixels {
    pub w: u32,
    pub h: u32,
    pub data: Vec<u8>,
}

/// Fill a whole texture. The renderer makes it when it does not have it yet or when its size changed. Sides are powers of two.
#[derive(Clone, Debug)]
pub struct Upload {
    pub to: Tex,
    pub pixels: Pixels,
}

#[derive(Clone, Copy, Debug, PartialEq)]
#[repr(C)]
pub struct Vertex {
    pub x: f32,
    pub y: f32,
    pub u: f32,
    pub v: f32,
    pub color: Argb,
}

/// Triangles drawn with one texture, three vertices each, in either direction (no culling).
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Batch {
    pub tex: Tex,
    /// Cut by `Tex::Mask`, laid over this part of the screen: the mask's texture coordinates come from the screen position.
    pub mask: Option<Rect>,
    /// Into `DrawList::vertices`.
    pub first: u32,
    pub count: u32,
}

/// Kept and refilled every frame, so that a quiet frame allocates nothing. Always the same one: see `uploads`.
#[derive(Clone, Debug, Default)]
pub struct DrawList {
    /// The renderer takes each one out when it is in its texture. The core believes that whatever is gone is there, and leaves
    /// the rest in the list, first in line for the next frame.
    pub uploads: Vec<Upload>,
    pub vertices: Vec<Vertex>,
    pub batches: Vec<Batch>,
    /// Those of the batches that belong over everything the game draws, wherever the rest of this list does. So they come in the
    /// same order, but maybe later in the frame.
    pub over: Range<usize>,
}

impl DrawList {
    /// Makes room for the next frame. The uploads stay: they are not done yet.
    pub fn clear(&mut self) {
        self.vertices.clear();
        self.batches.clear();
        self.over = 0..0;
    }

    /// All from this vertex on belongs over everything the game draws. What was drawn just before with the same texture may be in one
    /// batch with it, which has to end there then.
    pub fn over_from(&mut self, vertex: usize) {
        let vertex = vertex as u32;
        let mut n = self.batches.partition_point(|b| b.first + b.count <= vertex);
        if let Some(b) = self.batches.get_mut(n).filter(|b| b.first < vertex) {
            let rest = Batch { first: vertex, count: b.first + b.count - vertex, ..*b };
            b.count = vertex - b.first;
            n += 1;
            self.batches.insert(n, rest);
        }
        self.over = n..self.batches.len();
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_length_is_what_hypot_says() {
        let all = [0.0, -0.0, f32::from_bits(1), f32::MIN_POSITIVE, 1e-20, 0.1, -3.0, 4.0, 511.7, 1e20, f32::MAX];
        for (x, y) in all.into_iter().flat_map(|x| all.map(|y| (x, y))) {
            assert_eq!(length(x, y), x.hypot(y), "{x} {y}");
        }
    }

    #[test]
    fn a_part_begins_at_any_vertex() {
        let batch = |first, count| Batch { tex: Tex::Pins, mask: None, first, count };
        let mut list = DrawList::default();
        list.over_from(0);
        assert_eq!(list.over, 0..0);
        for (from, batches, over) in [
            (0, vec![batch(0, 6), batch(6, 12)], 0..2),
            (6, vec![batch(0, 6), batch(6, 12)], 1..2),
            (12, vec![batch(0, 6), batch(6, 6), batch(12, 6)], 2..3),
            (18, vec![batch(0, 6), batch(6, 12)], 2..2),
        ] {
            list.batches = vec![batch(0, 6), batch(6, 12)];
            list.over_from(from);
            assert_eq!((&list.batches, &list.over), (&batches, &over), "{from}");
        }
    }
}
