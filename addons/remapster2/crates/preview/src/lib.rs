//! Paints a draw list the way Direct3D 8 does, slowly and without a graphics card, so that pictures of the addon can be made
//! and tested anywhere.
#![forbid(unsafe_code)]
use rm_core::draw::{Batch, DrawList, Pixels, Rect, Tex, Vertex};
use std::{collections::HashMap, path::Path};

/// Graphics cards round corners to this part of a pixel, so that whether a pixel is inside a triangle is exact.
const STEPS: f32 = 256.0;

/// Holds the textures from one list to the next, as the graphics card does.
#[derive(Default)]
pub struct Painter {
    textures: HashMap<Tex, Pixels>,
}

impl Painter {
    /// An error is a mistake in the draw list, which the real renderer cannot tell anybody about.
    pub fn paint(&mut self, list: &DrawList, target: &mut Pixels) -> Result<(), String> {
        for upload in &list.uploads {
            let p = &upload.pixels;
            if !p.w.is_power_of_two() || !p.h.is_power_of_two() || p.data.len() != p.w as usize * p.h as usize * 4 {
                return Err(format!("{:?} is {} by {} with {} bytes", upload.to, p.w, p.h, p.data.len()));
            }
            self.textures.insert(upload.to, p.clone());
        }
        for batch in &list.batches {
            let vertices = (batch.first as usize..)
                .zip(0..batch.count)
                .map(|(i, _)| list.vertices.get(i).copied())
                .collect::<Option<Vec<_>>>();
            let Some((triangles, [])) = vertices.as_ref().map(|v| v.as_chunks::<3>()) else {
                return Err(format!("{batch:?} is not made of whole triangles of the list"));
            };
            let texture = self.texture(batch, batch.tex)?;
            let mask = batch.mask.map(|part| Ok::<_, String>((part, self.texture(batch, Tex::Mask)?))).transpose()?;
            for triangle in triangles {
                paint(*triangle, texture, mask, target);
            }
        }
        Ok(())
    }

    fn texture(&self, batch: &Batch, tex: Tex) -> Result<&Pixels, String> {
        self.textures.get(&tex).ok_or_else(|| format!("{batch:?} uses {tex:?} before its upload"))
    }
}

fn paint(mut t: [Vertex; 3], texture: &Pixels, mask: Option<(Rect, &Pixels)>, target: &mut Pixels) {
    let place = |v: &Vertex| [(v.x * STEPS).round() as i64, (v.y * STEPS).round() as i64];
    // Twice the area to the left of the line from a to b, positive when p is to its right on the screen, where y goes down.
    let side = |a: [i64; 2], b: [i64; 2], p: [i64; 2]| (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]);
    let mut area = side(place(&t[0]), place(&t[1]), place(&t[2]));
    if area == 0 {
        return;
    }
    if area < 0 {
        t.swap(1, 2);
        area = -area;
    }
    let corners = [place(&t[0]), place(&t[1]), place(&t[2])];
    let edges = [[corners[1], corners[2]], [corners[2], corners[0]], [corners[0], corners[1]]];
    // A pixel centre right on an edge belongs to the triangle that has it as its top or left edge: of two triangles with a
    // common edge, exactly one.
    let least = edges.map(|[a, b]| {
        let (top, left) = (a[1] == b[1] && b[0] > a[0], b[1] < a[1]);
        if top || left { 0 } else { 1 }
    });
    let steps = STEPS as i64;
    let range = |axis: usize, size: u32| {
        let all = corners.map(|c| c[axis].div_euclid(steps));
        (all.iter().min().unwrap()).clamp(&0, &i64::from(size)).to_owned()
            ..(all.iter().max().unwrap() + 1).clamp(0, i64::from(size))
    };
    for y in range(1, target.h) {
        for x in range(0, target.w) {
            let centre = [x * steps + steps / 2, y * steps + steps / 2];
            let inside = edges.map(|[a, b]| side(a, b, centre));
            if inside.iter().zip(least).any(|(s, least)| *s < least) {
                continue;
            }
            let share = inside.map(|s| s as f32 / area as f32);
            let mix = |f: fn(&Vertex) -> f32| t.iter().zip(share).map(|(v, s)| f(v) * s).sum::<f32>();
            let mut source = sample(texture, mix(|v| v.u), mix(|v| v.v));
            let color = [mix(|v| byte(v, 0)), mix(|v| byte(v, 1)), mix(|v| byte(v, 2)), mix(|v| byte(v, 3))];
            for (s, c) in source.iter_mut().zip(color) {
                *s *= c / 255.0;
            }
            if let Some((part, mask)) = mask {
                let (u, v) = ((x as f32 + 0.5 - part.x) / part.w, (y as f32 + 0.5 - part.y) / part.h);
                for (s, m) in source.iter_mut().zip(sample(mask, u, v)) {
                    *s *= m / 255.0;
                }
            }
            let at = (y as usize * target.w as usize + x as usize) * 4;
            let below = &mut target.data[at..at + 4];
            let rest = 1.0 - source[3] / 255.0;
            for (b, s) in below.iter_mut().zip(source) {
                // Colours above their alpha would overflow; the card stops at white too.
                *b = (s + f32::from(*b) * rest).round().min(255.0) as u8;
            }
        }
    }
}

/// Of the colour 0xAARRGGBB, in the order of the pixels: blue, green, red, alpha.
fn byte(v: &Vertex, n: u32) -> f32 {
    f32::from((v.color >> (8 * n)) as u8)
}

/// Bilinear, and the edge pixels go on outside the picture. Texel n has its middle at n + 0.5.
fn sample(p: &Pixels, u: f32, v: f32) -> [f32; 4] {
    let (x, y) = (u * p.w as f32 - 0.5, v * p.h as f32 - 0.5);
    let (right, down) = (x - x.floor(), y - y.floor());
    let texel = |dx: f32, dy: f32, n: usize| {
        let at = |v: f32, size: u32| v.clamp(0.0, (size - 1) as f32) as usize;
        f32::from(p.data[(at(y.floor() + dy, p.h) * p.w as usize + at(x.floor() + dx, p.w)) * 4 + n])
    };
    std::array::from_fn(|n| {
        let row = |dy| texel(0.0, dy, n) * (1.0 - right) + texel(1.0, dy, n) * right;
        row(0.0) * (1.0 - down) + row(1.0) * down
    })
}

pub fn write_png(pixels: &Pixels, file: &Path) -> Result<(), String> {
    // PNG wants red, green, blue, alpha, not premultiplied.
    let data = pixels.data.as_chunks::<4>().0.iter().flat_map(|&[b, g, r, a]| {
        let whole = |c: u8| (u32::from(c) * 255 + u32::from(a) / 2).checked_div(a.into()).unwrap_or(0).min(255) as u8;
        [whole(r), whole(g), whole(b), a]
    });
    let out = std::fs::File::create(file).map_err(|e| format!("{}: {e}", file.display()))?;
    let mut png = png::Encoder::new(std::io::BufWriter::new(out), pixels.w, pixels.h);
    png.set_color(png::ColorType::Rgba);
    let mut png = png.write_header().map_err(|e| e.to_string())?;
    png.write_image_data(&data.collect::<Vec<_>>()).map_err(|e| e.to_string())
}

#[cfg(test)]
mod tests {
    use super::*;
    use rm_core::{
        draw::{Upload, WHITE},
        widget::Widget,
    };

    const SHEET: Tex = Tex::Sheet(Widget::Minimap);

    fn vertex(x: f32, y: f32, u: f32, v: f32) -> Vertex {
        Vertex { x, y, u, v, color: WHITE }
    }

    /// Two triangles over a rectangle.
    fn quad(r: Rect) -> Vec<Vertex> {
        let (a, b) = (vertex(r.x, r.y, 0.0, 0.0), vertex(r.x + r.w, r.y, 1.0, 0.0));
        let (c, d) = (vertex(r.x, r.y + r.h, 0.0, 1.0), vertex(r.x + r.w, r.y + r.h, 1.0, 1.0));
        vec![a, b, c, c, b, d]
    }

    fn picture(w: u32, h: u32, color: [u8; 4]) -> Pixels {
        Pixels { w, h, data: color.repeat((w * h) as usize) }
    }

    fn list(texture: Pixels, vertices: Vec<Vertex>) -> DrawList {
        let count = vertices.len() as u32;
        DrawList {
            uploads: vec![Upload { to: SHEET, pixels: texture }],
            vertices,
            batches: vec![Batch { tex: SHEET, mask: None, first: 0, count }],
            over: 0..0,
        }
    }

    fn painted(list: &DrawList, mut on: Pixels) -> Pixels {
        Painter::default().paint(list, &mut on).unwrap();
        on
    }

    fn blue(p: &Pixels) -> Vec<u8> {
        p.data.iter().step_by(4).copied().collect()
    }

    /// Each layer adds 1, so a pixel painted twice or not at all shows.
    #[test]
    fn shared_edges_are_painted_once() {
        for turn in 0..90 {
            let (sin, cos) = (turn as f32).to_radians().sin_cos();
            // A grid of 4 by 4 cells around the middle, two triangles each, with corners on and off pixel centres.
            let at = |x: f32, y: f32| vertex(16.0 + x * cos - y * sin, 16.0 + x * sin + y * cos, 0.0, 0.0);
            let mut vertices = Vec::new();
            for i in 0..16 {
                let (x, y) = ((i % 4) as f32 * 11.5 - 23.0, (i / 4) as f32 * 11.5 - 23.0);
                let [a, b, c, d] = [at(x, y), at(x + 11.5, y), at(x, y + 11.5), at(x + 11.5, y + 11.5)];
                vertices.extend(if i % 2 == 0 { [a, b, c, c, b, d] } else { [a, b, d, d, a, c] });
            }
            let out = painted(&list(picture(1, 1, [1, 1, 1, 0]), vertices), picture(32, 32, [0; 4]));
            assert_eq!(blue(&out), [1; 32 * 32], "turned by {turn} degrees");
        }
    }

    #[test]
    fn a_pixel_is_covered_when_its_centre_is() {
        let covered = |x, w| {
            let one = list(picture(1, 1, [9; 4]), quad(Rect { x, y: 0.0, w, h: 1.0 }));
            blue(&painted(&one, picture(4, 1, [0; 4]))).iter().map(|b| *b > 0).collect::<Vec<_>>()
        };
        assert_eq!(covered(1.0, 2.0), [false, true, true, false]);
        // Left edges on a centre count, right edges do not.
        assert_eq!(covered(0.5, 2.0), [true, true, false, false]);
        assert_eq!(covered(0.6, 2.0), [false, true, true, false]);
        assert_eq!(covered(-9.0, 99.0), [true; 4]);
    }

    #[test]
    fn a_texture_at_its_own_size_is_copied_and_between_pixels_it_is_mixed() {
        let mut texture = picture(4, 1, [0, 0, 0, 255]);
        for (i, blue) in [10, 20, 40, 80].into_iter().enumerate() {
            texture.data[i * 4] = blue;
        }
        let row = |x| {
            let r = Rect { x, y: 0.0, w: 4.0, h: 1.0 };
            blue(&painted(&list(texture.clone(), quad(r)), picture(4, 1, [0; 4])))
        };
        assert_eq!(row(0.0), [10, 20, 40, 80]);
        assert_eq!(row(-0.25), [13, 25, 50, 80]);
    }

    #[test]
    fn colours_are_multiplied_and_laid_over_what_is_there() {
        // Half see-through red, drawn at half strength over white.
        let mut one = list(picture(1, 1, [0, 0, 128, 128]), quad(Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 }));
        one.vertices.iter_mut().for_each(|v| v.color = 0x8080_8080);
        assert_eq!(painted(&one, picture(1, 1, [255; 4])).data, [191, 191, 255, 255]);
        // Each corner has its own colour.
        one = list(picture(1, 1, [255; 4]), quad(Rect { x: 0.0, y: 0.0, w: 4.0, h: 1.0 }));
        one.vertices.iter_mut().filter(|v| v.x == 0.0).for_each(|v| v.color = 0xFF00_0000);
        assert_eq!(blue(&painted(&one, picture(4, 1, [0; 4]))), [32, 96, 159, 223]);
    }

    #[test]
    fn the_mask_lies_on_the_screen() {
        let mut one = list(picture(1, 1, [200, 200, 200, 255]), quad(Rect { x: 0.0, y: 0.0, w: 4.0, h: 1.0 }));
        one.batches[0].mask = Some(Rect { x: 1.0, y: 0.0, w: 2.0, h: 1.0 });
        assert!(Painter::default().paint(&one, &mut picture(4, 1, [0; 4])).unwrap_err().contains("Mask"));
        let mut mask = picture(2, 1, [255; 4]);
        mask.data[..4].fill(0);
        one.uploads.push(Upload { to: Tex::Mask, pixels: mask });
        assert_eq!(blue(&painted(&one, picture(4, 1, [0; 4]))), [0, 0, 200, 200]);
    }

    #[test]
    fn mistakes_in_the_list_are_told() {
        let good = list(picture(1, 1, [0; 4]), quad(Rect::default()));
        let mut painter = Painter::default();
        let mut refused = |change: fn(&mut DrawList)| {
            let mut bad = good.clone();
            change(&mut bad);
            painter.paint(&bad, &mut picture(1, 1, [0; 4])).is_err()
        };
        assert!(refused(|l| l.uploads[0].pixels.w = 3));
        assert!(refused(|l| l.batches[0].count = 4));
        assert!(refused(|l| l.batches[0].first = 3));
        assert!(refused(|l| l.batches[0].tex = Tex::Frame));
        assert!(!refused(|_| ()));
    }
}
