//! Puts turned quads on the draw list, cut on the CPU, so that no triangle leaves its view or the screen.
use crate::{
    draw::{Argb, Batch, DrawList, Rect, Tex, Vertex},
    sheet::faint,
};

#[derive(Clone, Copy, Default)]
struct Point {
    x: f32,
    y: f32,
    u: f32,
    v: f32,
}

impl Rect {
    /// The part both have; `w` or `h` is 0 when there is none.
    pub fn and(self, o: Rect) -> Rect {
        let (x, y) = (self.x.max(o.x), self.y.max(o.y));
        let (right, bottom) = ((self.x + self.w).min(o.x + o.w), (self.y + self.h).min(o.y + o.h));
        Rect { x, y, w: (right - x).max(0.0), h: (bottom - y).max(0.0) }
    }

    pub fn middle(self) -> [f32; 2] {
        [self.x + self.w / 2.0, self.y + self.h / 2.0]
    }

    /// From the top left corner, clockwise.
    pub fn corners(self) -> [[f32; 2]; 4] {
        let (right, bottom) = (self.x + self.w, self.y + self.h);
        [[self.x, self.y], [right, self.y], [right, bottom], [self.x, bottom]]
    }
}

/// What a quad shows: a texture, the part of it (0 to 1), a colour over it, and a mask laid over a part of the screen.
#[derive(Clone, Copy)]
pub struct Paint {
    pub tex: Tex,
    pub part: Rect,
    pub color: Argb,
    pub mask: Option<Rect>,
}

/// Draws the part of a quad that is inside `clip`. The corners go around it, in the order of `Rect::corners`.
pub fn quad(list: &mut DrawList, clip: Rect, corners: [[f32; 2]; 4], paint: Paint) {
    let part = paint.part.corners();
    let points: [_; 4] =
        std::array::from_fn(|n| Point { x: corners[n][0], y: corners[n][1], u: part[n][0], v: part[n][1] });
    push(list, clip, &points, (paint.tex, paint.mask), |p| (p.u, p.v, paint.color));
}

/// The same in a plain colour, which is so strong at each corner, 0 to 1. The picture shows only the place where `paint.part` begins.
pub fn shaded(list: &mut DrawList, clip: Rect, corners: [[f32; 2]; 4], strong: [f32; 4], paint: Paint) {
    // What a corner has of the texture says here how strong it is, so that a cut corner gets what is between.
    let points: [_; 4] = std::array::from_fn(|n| Point { x: corners[n][0], y: corners[n][1], u: strong[n], v: 0.0 });
    let Rect { x, y, .. } = paint.part;
    // A piece that comes to a point is one triangle and not two.
    let points = if corners[0] == corners[3] { &points[..3] } else { &points };
    push(list, clip, points, (paint.tex, paint.mask), |p| (x, y, faint(paint.color, p.u)));
}

/// `look`: the place on the texture and the colour of a corner.
fn push(
    list: &mut DrawList,
    clip: Rect,
    points: &[Point],
    (tex, mask): (Tex, Option<Rect>),
    look: impl Fn(&Point) -> (f32, f32, Argb),
) {
    if !(clip.w > 0.0 && clip.h > 0.0) {
        return;
    }
    // Three or four corners, and each of the four sides adds at most one.
    let mut shape = [Point::default(); 8];
    let mut n = points.len();
    shape[..n].copy_from_slice(points);
    let (right, bottom) = (clip.x + clip.w, clip.y + clip.h);
    n = cut(&mut shape, n, |p| p.x - clip.x);
    n = cut(&mut shape, n, |p| right - p.x);
    n = cut(&mut shape, n, |p| p.y - clip.y);
    n = cut(&mut shape, n, |p| bottom - p.y);
    if n < 3 {
        return;
    }
    let first = list.vertices.len() as u32;
    for i in 1..n - 1 {
        for p in [shape[0], shape[i], shape[i + 1]] {
            // Rounding may leave a cut corner a hair outside.
            let (x, y) = (p.x.min(right).max(clip.x), p.y.min(bottom).max(clip.y));
            let (u, v, color) = look(&p);
            list.vertices.push(Vertex { x, y, u, v, color });
        }
    }
    let count = list.vertices.len() as u32 - first;
    match list.batches.last_mut() {
        Some(b) if b.tex == tex && b.mask == mask => b.count += count,
        _ => list.batches.push(Batch { tex, mask, first, count }),
    }
}

/// A text inside SVG.
pub fn escaped(text: &str) -> String {
    text.replace('&', "&amp;").replace('<', "&lt;").replace('"', "&quot;")
}

/// Keeps the side of a convex shape where `inside` is not negative, and returns how many corners it has then.
fn cut(shape: &mut [Point; 8], n: usize, inside: impl Fn(&Point) -> f32) -> usize {
    // Most of them need no cut, and the copy below costs more than all the rest.
    if shape[..n].iter().all(|p| inside(p) >= 0.0) {
        return n;
    }
    let old = *shape;
    let mut kept = 0;
    // Rounding could make a shape that is almost a line cross a side more than twice; what has no room is not missed.
    let mut keep = |p| {
        if let Some(place) = shape.get_mut(kept) {
            *place = p;
            kept += 1;
        }
    };
    for i in 0..n {
        let (a, b) = (old[i], old[(i + 1) % n]);
        let (da, db) = (inside(&a), inside(&b));
        if da >= 0.0 {
            keep(a);
        }
        if (da >= 0.0) != (db >= 0.0) {
            // Always from the inner corner, so that two quads with a common edge get the very same point.
            let (p, q, t) = if da >= 0.0 { (a, b, da / (da - db)) } else { (b, a, db / (db - da)) };
            let mix = |p: f32, q: f32| p + (q - p) * t;
            keep(Point { x: mix(p.x, q.x), y: mix(p.y, q.y), u: mix(p.u, q.u), v: mix(p.v, q.v) });
        }
    }
    kept
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{draw::WHITE, widget::Widget};

    const CLIP: Rect = Rect { x: 10.0, y: 20.0, w: 100.0, h: 50.0 };
    const PAINT: Paint = Paint {
        tex: Tex::Sheet(Widget::Minimap),
        part: Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 },
        color: WHITE,
        mask: None,
    };

    /// A square of 80 around a point, turned.
    fn turned(at: [f32; 2], angle: f32) -> [[f32; 2]; 4] {
        let (s, c) = angle.sin_cos();
        [[-40.0, -40.0], [40.0, -40.0], [40.0, 40.0], [-40.0, 40.0]]
            .map(|[x, y]| [at[0] + x * c - y * s, at[1] + x * s + y * c])
    }

    fn area(l: &DrawList) -> f32 {
        l.vertices
            .chunks(3)
            .map(|t| ((t[1].x - t[0].x) * (t[2].y - t[0].y) - (t[2].x - t[0].x) * (t[1].y - t[0].y)).abs() / 2.0)
            .sum()
    }

    #[test]
    fn what_is_left_is_inside_and_shows_the_same_part_of_the_texture() {
        for i in 0..5000 {
            let (at, angle) = ([(i % 170) as f32 - 20.0, (i % 113) as f32 - 10.0], i as f32 * 0.37);
            let mut l = DrawList::default();
            quad(&mut l, CLIP, turned(at, angle), PAINT);
            let (s, c) = angle.sin_cos();
            for v in &l.vertices {
                assert!((10.0..=110.0).contains(&v.x) && (20.0..=70.0).contains(&v.y), "{v:?}");
                let (x, y) = (v.x - at[0], v.y - at[1]);
                let (u, w) = ((x * c + y * s) / 80.0 + 0.5, (y * c - x * s) / 80.0 + 0.5);
                assert!((u - v.u).abs() < 1e-3 && (w - v.v).abs() < 1e-3, "{v:?} should show {u}, {w}");
            }
        }
    }

    #[test]
    fn nothing_is_lost_and_nothing_is_added() {
        let mut l = DrawList::default();
        quad(&mut l, CLIP, turned([60.0, 45.0], 0.0), PAINT);
        assert!((area(&l) - 80.0 * 50.0).abs() < 0.1);
        // Larger than the clip on every side: all of the clip is covered, however it is turned.
        for i in 0..100 {
            l.clear();
            quad(
                &mut l,
                CLIP,
                turned([60.0, 45.0], i as f32 * 0.1).map(|[x, y]| [60.0 + (x - 60.0) * 3.0, 45.0 + (y - 45.0) * 3.0]),
                PAINT,
            );
            assert!((area(&l) - 5000.0).abs() < 0.5, "{}", area(&l));
        }
        l.clear();
        quad(&mut l, CLIP, turned([500.0, 45.0], 0.3), PAINT);
        quad(&mut l, Rect::default(), turned([0.0, 0.0], 0.0), PAINT);
        assert!(l.vertices.is_empty() && l.batches.is_empty());
    }

    /// Strongest at the left, nothing at the right, and cut in between.
    #[test]
    fn a_cut_shade_is_as_strong_as_it_was_there() {
        let mut l = DrawList::default();
        let to = Rect { x: -90.0, y: 30.0, w: 200.0, h: 10.0 };
        shaded(&mut l, CLIP, to.corners(), [1.0, 0.0, 0.0, 1.0], PAINT);
        assert!(!l.vertices.is_empty());
        for v in &l.vertices {
            assert!((10.0..=110.0).contains(&v.x) && (v.u, v.v) == (0.0, 0.0), "{v:?}");
            assert_eq!(v.color, faint(WHITE, (110.0 - v.x) / 200.0));
        }
    }

    #[test]
    fn one_batch_for_neighbours_with_the_same_texture() {
        let mut l = DrawList::default();
        for (tex, mask) in [
            (Tex::Tile(1), None),
            (Tex::Tile(1), None),
            (Tex::Tile(1), Some(CLIP)),
            (Tex::Sheet(Widget::Minimap), None),
        ] {
            quad(&mut l, CLIP, CLIP.corners(), Paint { tex, mask, ..PAINT });
        }
        assert_eq!(l.batches.iter().map(|b| (b.first, b.count)).collect::<Vec<_>>(), [(0, 12), (12, 6), (18, 6)]);
    }
}
