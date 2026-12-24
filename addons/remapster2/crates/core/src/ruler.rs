//! The strips along the edges of the full map, with the letters of its columns and the numbers of its rows.
//!
//! They lie around the map's cells, and where the window ends before those, at the window's edge. So nothing jumps between the
//! two while the map is moved and zoomed.
use crate::{
    draw::{Argb, Rect, WHITE},
    places::Places,
    sheet::{Pictures, faint},
    skin::{Skin, Tint},
    state::Cell,
    view::View,
};

/// Between a letter and the end of what can be seen of its cell, on a screen 1080 high.
const PAD: f32 = 3.0;

/// How they look on a screen of one size, in pixels.
#[derive(Clone, Copy, Debug)]
pub struct Style {
    /// Left, top, right and bottom; 0 for a side without one.
    pub widths: [f32; 4],
    line: f32,
    letters: f32,
    pad: f32,
    strip: Argb,
    rule: Argb,
    /// Of the mouse's cell and the player's.
    marks: [Argb; 2],
}

/// Where they are in one frame.
#[derive(Clone, Copy, Debug)]
pub struct Ruler {
    /// Around the map's cells, on the sides that have a strip, whether the window shows that or not.
    around: Rect,
    /// What the window shows of that, and what is left of it for the map.
    outer: Rect,
    inner: Rect,
    /// Where the first cell begins, and the size of each.
    first: [f32; 2],
    cell: f32,
}

impl Style {
    pub fn new(places: &Places, skin: &Skin, scale: f32) -> Self {
        let (r, ink) = (&skin.ruler, skin.colour(Tint::OnRuler).premultiplied());
        let width = (r.width * scale).round();
        Self {
            widths: places.full.ruler.map(|on| if on { width } else { 0.0 }),
            line: if r.line > 0.0 { (r.line * scale).round().max(1.0) } else { 0.0 },
            letters: r.letters * scale,
            pad: PAD * scale,
            strip: skin.colour(Tint::Ruler).premultiplied(),
            rule: faint(ink, r.rule),
            marks: [faint(ink, r.mouse), faint(skin.colour(Tint::Arrow).premultiplied(), r.you)],
        }
    }

    /// `map`: the window's part with the map. The view is not turned.
    pub fn over(&self, map: Rect, view: &View) -> Ruler {
        let first = view.place([Cell::START; 2]);
        let cell = Cell::SIDE * view.pixels_per_unit;
        let [left, top] = first.map(f32::round);
        let [right, bottom] = first.map(|v| (v + cell * Cell::GRID as f32).round());
        let [l, t, r, b] = self.widths;
        let around = Rect { x: left - l, y: top - t, w: right - left + l + r, h: bottom - top + t + b };
        let outer = around.and(map);
        let inner =
            Rect { x: outer.x + l, y: outer.y + t, w: (outer.w - l - r).max(0.0), h: (outer.h - t - b).max(0.0) };
        Ruler { around, outer, inner, first, cell }
    }
}

impl Ruler {
    /// Left, top, right and bottom. The ones above and below have the corners. A side without one has an empty one.
    pub fn strips(&self) -> [Rect; 4] {
        let (o, i) = (self.outer, self.inner);
        let (right, bottom) = (i.x + i.w, i.y + i.h);
        [
            Rect { x: o.x, y: i.y, w: i.x - o.x, h: i.h },
            Rect { h: i.y - o.y, ..o },
            Rect { x: right, y: i.y, w: o.x + o.w - right, h: i.h },
            Rect { y: bottom, h: o.y + o.h - bottom, ..o },
        ]
    }

    /// `marks`: the cells of the mouse and of the player.
    pub fn draw(&self, p: &mut Pictures, style: &Style, marks: [Option<Cell>; 2]) {
        let strips = self.strips();
        if self.inner.w <= 0.0 || self.inner.h <= 0.0 {
            return;
        }
        for (n, strip) in strips.into_iter().enumerate().filter(|(_, strip)| strip.w > 0.0 && strip.h > 0.0) {
            p.fill(strip, style.strip);
            // Those above and below have the columns.
            let across = n % 2 == 1;
            let i = usize::from(!across);
            let (from, to) = if across {
                (self.inner.x, self.inner.x + self.inner.w)
            } else {
                (self.inner.y, self.inner.y + self.inner.h)
            };
            let part = |a: f32, b: f32| {
                let (a, b) = (a.max(from), b.min(to));
                if across { Rect { x: a, w: b - a, ..strip } } else { Rect { y: a, h: b - a, ..strip } }
            };
            for (cell, color) in marks.into_iter().zip(style.marks) {
                let Some(cell) = cell else { continue };
                let start = self.first[i] + self.cell * f32::from(if across { cell.column } else { cell.row });
                let mark = part(start, start + self.cell);
                if mark.w > 0.0 && mark.h > 0.0 {
                    p.fill(mark, color);
                }
            }
            let mut p = Pictures { list: p.list, clip: part(from, to), sheet: p.sheet };
            for cell in 0..Cell::GRID {
                let start = self.first[i] + self.cell * cell as f32;
                let end = start + self.cell;
                if end <= from || start >= to {
                    continue;
                }
                let half = p.heading_half(across, cell, style.letters)[i] + style.pad;
                let mut middle = strip.middle();
                middle[i] = stay((start + end) / 2.0, [from, to], [start, end], half);
                p.heading(across, cell, middle, style.letters, WHITE);
            }
        }
        self.lines(p, style);
    }

    /// Towards the map, and where the strips end while the window shows more than the map's cells.
    fn lines(&self, p: &mut Pictures, style: &Style) {
        let (width, [l, t, r, b]) = (style.line, style.widths);
        if width <= 0.0 {
            return;
        }
        // Around the inner rectangle, and just inside the outer one.
        let more = |on: f32| if on > 0.0 { width } else { 0.0 };
        let i = self.inner;
        let edge = Rect { x: i.x - more(l), y: i.y - more(t), w: i.w + more(l) + more(r), h: i.h + more(t) + more(b) };
        for (r, clip) in [(edge, self.outer), (self.around, self.outer)] {
            let mut p = Pictures { list: p.list, clip: clip.and(p.clip), sheet: p.sheet };
            let (right, bottom) = (r.x + r.w, r.y + r.h);
            // The upright ones leave the corners to the others.
            let (y, h) = (r.y + more(t), r.h - more(t) - more(b));
            for (on, line) in [
                (l, Rect { w: width, y, h, ..r }),
                (t, Rect { h: width, ..r }),
                (style.widths[2], Rect { x: right - width, w: width, y, h }),
                (b, Rect { y: bottom - width, h: width, ..r }),
            ] {
                if on > 0.0 {
                    p.fill(line, style.rule);
                }
            }
        }
    }
}

/// Where a letter goes that wants to be at `middle`: into what can be seen (`from`, `to`) as long as its cell has room for it
/// there, and then out with the cell's end.
fn stay(middle: f32, [from, to]: [f32; 2], [start, end]: [f32; 2], half: f32) -> f32 {
    let seen = middle.max(from + half).min(to - half);
    if end - start < 2.0 * half { middle } else { seen.max(start + half).min(end - half) }
}

#[cfg(test)]
mod tests {
    use super::*;

    const MAP: Rect = Rect { x: 100.0, y: 60.0, w: 1500.0, h: 900.0 };

    fn over(at: [f32; 2], zoom: f32) -> Ruler {
        Style::new(&Places::standard(), &Skin::paper(), 1.0).over(MAP, &View::new(at, MAP.middle(), zoom, 0.0))
    }

    #[test]
    fn a_letter_stays_in_its_cell_and_in_sight() {
        let stay = |start: f32| stay(start + 50.0, [0.0, 1000.0], [start, start + 100.0], 10.0);
        assert_eq!(stay(300.0), 350.0, "all of the cell shows");
        assert_eq!(stay(0.0), 50.0);
        assert_eq!(stay(-60.0), 10.0, "at the edge, as long as there is room");
        assert_eq!(stay(-80.0), 10.0);
        assert_eq!(stay(-90.0), 0.0, "and out with its cell");
        assert_eq!([stay(960.0), stay(980.0), stay(990.0)], [990.0, 990.0, 1000.0]);
    }

    #[test]
    fn they_lie_around_the_cells_or_at_the_windows_edge() {
        // All of the sheet, as far out as the zoom goes: the cells begin 16 units inside it.
        let zoom = MAP.h / 512.0;
        let whole = over([256.0; 2], zoom);
        assert_eq!(whole.outer, whole.around);
        assert_eq!(whole.inner.x, whole.first[0].round());
        let near = over([256.0; 2], 4.0);
        assert_eq!(near.outer, MAP);
        let corner = over([20.0, 20.0], 4.0);
        assert_eq!([corner.outer.x, corner.outer.y], [corner.around.x, corner.around.y]);
        assert_eq!(corner.outer.x + corner.outer.w, MAP.x + MAP.w);
    }

    #[test]
    fn nothing_jumps_while_it_is_zoomed_or_dragged() {
        let edges = |r: &Ruler| [r.outer.x, r.outer.y, r.outer.x + r.outer.w, r.outer.y + r.outer.h];
        let (mut zoomed, mut dragged) = (over([200.0, 220.0], 1.7), over([0.0; 2], 3.0));
        for n in 1..=4000 {
            let n = n as f32;
            for (before, now, most) in [
                (&mut zoomed, over([200.0, 220.0], 1.7 + n * 0.0005), 1.5),
                (&mut dragged, over([n * 0.128; 2], 3.0), 1.5),
            ] {
                for (a, b) in edges(before).into_iter().zip(edges(&now)) {
                    assert!((a - b).abs() <= most, "{before:?} {now:?}");
                }
                assert!(now.strips().iter().all(|s| s.and(MAP) == *s), "{now:?}");
                *before = now;
            }
        }
    }
}
