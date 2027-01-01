//! The pictures of the markers that are PNG files. They are drawn pixel for pixel, at their own size or at half of it,
//! unless a theme gives them another one.
use png::{ColorType, Decoder, Limits, Transformations};
use resvg::tiny_skia::{FilterQuality, PixmapMut, PixmapPaint, PixmapRef, Transform};
use rm_core::draw::Pixels;
use std::io::Cursor;

/// The largest file, in bytes. More than the largest picture takes that is not compressed at all.
pub const LIMIT: usize = 64 << 10;
/// The largest side, in pixels.
const SIDE: u32 = 96;
/// A picture with a longer side than this is made for half its size.
const LARGE: u32 = 48;

pub fn is_png(file: &[u8]) -> bool {
    file.starts_with(b"\x89PNG")
}

/// `scale`: 1 is pixel for pixel.
pub fn draw(png: &[u8], whole: bool, scale: f32) -> Result<Pixels, String> {
    let picture = read(png)?;
    let halved = !whole && picture.w.max(picture.h) > LARGE;
    if scale != 1.0 {
        let share = if halved { scale / 2.0 } else { scale };
        return resized(picture, share);
    }
    Ok(if halved { half(&picture) } else { picture })
}

/// In another size, smooth and with whole sides.
fn resized(mut picture: Pixels, share: f32) -> Result<Pixels, String> {
    let side = |side: u32| ((side as f32 * share).round() as u32).max(1);
    let (w, h) = (side(picture.w), side(picture.h));
    // The filter looks at the nearest pixels alone, so what gets much smaller is halved first.
    while 2 * w.max(h) <= picture.w.max(picture.h) {
        picture = half(&picture);
    }
    let from = PixmapRef::from_bytes(&picture.data, picture.w, picture.h).ok_or("no picture")?;
    let mut data = vec![0; (w * h * 4) as usize];
    let mut to = PixmapMut::from_bytes(&mut data, w, h).ok_or("no picture")?;
    let paint = PixmapPaint { quality: FilterQuality::Bicubic, ..Default::default() };
    let by = Transform::from_scale(w as f32 / picture.w as f32, h as f32 / picture.h as f32);
    to.draw_pixmap(0, 0, from, &paint, by, None);
    Ok(Pixels { w, h, data })
}

/// Its colours are multiplied by their alpha, as in every picture that is drawn. The mistake is told to who made the file.
pub fn read(png: &[u8]) -> Result<Pixels, String> {
    let cannot = |_| "The map cannot read this picture. It has to be a PNG.".to_string();
    let mut decoder = Decoder::new_with_limits(Cursor::new(png), Limits { bytes: 1 << 20 });
    decoder.set_transformations(Transformations::normalize_to_color8() | Transformations::ALPHA);
    let mut reader = decoder.read_info().map_err(cannot)?;
    let (w, h) = (reader.info().width, reader.info().height);
    if w > SIDE || h > SIDE {
        return Err(format!("This picture has {w} by {h} pixels. One of a marker has at most {SIDE} by {SIDE}."));
    }
    let mut data = vec![0; (SIDE * SIDE * 4) as usize];
    let frame = reader.next_frame(&mut data).map_err(cannot)?;
    data.truncate(frame.buffer_size());
    let data = match frame.color_type {
        ColorType::Rgba => data.as_chunks().0.iter().flat_map(|p| pixel(*p)).collect(),
        ColorType::GrayscaleAlpha => data.as_chunks().0.iter().flat_map(|[c, a]| pixel([*c, *c, *c, *a])).collect(),
        other => return Err(format!("The map cannot read a PNG of the kind {other:?}.")),
    };
    Ok(Pixels { w, h, data })
}

/// From red, green, blue and alpha to what `Pixels` has.
pub fn pixel([r, g, b, a]: [u8; 4]) -> [u8; 4] {
    let times = |c: u8| ((u32::from(c) * u32::from(a) + 127) / 255) as u8;
    [times(b), times(g), times(r), a]
}

/// Each pixel is the mean of four. Past an odd side there is nothing.
pub fn half(from: &Pixels) -> Pixels {
    let (w, h) = (from.w.div_ceil(2), from.h.div_ceil(2));
    let at = |x: u32, y: u32, c: u32| {
        let inside = x < from.w && y < from.h;
        if inside { u32::from(from.data[((y * from.w + x) * 4 + c) as usize]) } else { 0 }
    };
    let mean = |x: u32, y: u32, c: u32| {
        let sum: u32 = [(0, 0), (1, 0), (0, 1), (1, 1)].iter().map(|(i, j)| at(2 * x + i, 2 * y + j, c)).sum();
        ((sum + 2) / 4) as u8
    };
    let pixels = (0..h).flat_map(|y| (0..w).flat_map(move |x| (0..4).map(move |c| (x, y, c))));
    Pixels { w, h, data: pixels.map(|(x, y, c)| mean(x, y, c)).collect() }
}

#[cfg(test)]
mod tests {
    use super::*;
    use png::{BitDepth, Encoder};

    fn file(w: u32, h: u32, color: ColorType, depth: BitDepth, data: &[u8]) -> Vec<u8> {
        let mut file = Vec::new();
        let mut encoder = Encoder::new(&mut file, w, h);
        encoder.set_color(color);
        encoder.set_depth(depth);
        encoder.write_header().unwrap().write_image_data(data).unwrap();
        file
    }

    #[test]
    fn every_kind_of_png_is_blue_green_red_alpha() {
        let pixel = |color, depth, data: &[u8]| read(&file(1, 1, color, depth, data)).unwrap().data;
        assert_eq!(pixel(ColorType::Rgba, BitDepth::Eight, &[255, 100, 0, 128]), [0, 50, 128, 128]);
        assert_eq!(pixel(ColorType::Rgba, BitDepth::Sixteen, &[255, 255, 100, 0, 0, 0, 128, 0]), [0, 50, 128, 128]);
        assert_eq!(pixel(ColorType::Rgb, BitDepth::Eight, &[1, 2, 3]), [3, 2, 1, 255]);
        assert_eq!(pixel(ColorType::GrayscaleAlpha, BitDepth::Eight, &[200, 255]), [200, 200, 200, 255]);
        assert_eq!(pixel(ColorType::Grayscale, BitDepth::One, &[0x80]), [255; 4]);
    }

    /// The colour of a pixel that nobody sees does not run into its neighbours.
    #[test]
    fn half_the_size_is_the_mean_of_four() {
        let side = LARGE + 1;
        let data: Vec<u8> = (0..side * side)
            .flat_map(|n| if (n % side).is_multiple_of(2) { [255, 0, 0, 255] } else { [0, 255, 0, 0] })
            .collect();
        let png = file(side, side, ColorType::Rgba, BitDepth::Eight, &data);
        let small = draw(&png, false, 1.0).unwrap();
        assert_eq!((small.w, small.h), (25, 25));
        assert_eq!(small.data[..4], [0, 0, 128, 128]);
        assert_eq!(small.data[small.data.len() - 4..], [0, 0, 64, 64], "nothing is past the last pixel");
        assert_eq!(draw(&png, true, 1.0).unwrap().w, side);
        // One that is not large is never made smaller.
        let png = file(LARGE, 1, ColorType::Rgba, BitDepth::Eight, &[9; 4 * LARGE as usize]);
        assert_eq!(draw(&png, false, 1.0).unwrap(), draw(&png, true, 1.0).unwrap());
    }

    #[test]
    fn it_can_have_another_size() {
        let of =
            |w: u32, h: u32| file(w, h, ColorType::Rgba, BitDepth::Eight, &[9, 100, 200, 255].repeat((w * h) as usize));
        for (w, h, whole, scale, size) in [
            (40, 20, true, 1.5, [60, 30]),
            (40, 20, false, 0.5, [20, 10]),
            (96, 80, true, 2.0, [192, 160]),
            (96, 80, false, 2.0, [96, 80]),
            (96, 80, false, 0.5, [24, 20]),
            (96, 1, false, 0.5, [24, 1]),
        ] {
            let drawn = draw(&of(w, h), whole, scale).unwrap();
            assert_eq!([drawn.w, drawn.h], size);
            let middle = drawn.data.as_chunks::<4>().0[(drawn.h / 2 * drawn.w + drawn.w / 2) as usize];
            assert!(h == 1 || middle.iter().zip([200, 100, 9, 255]).all(|(a, b)| a.abs_diff(b) <= 1), "{middle:?}");
        }
    }

    #[test]
    fn what_is_too_large_or_damaged_is_refused() {
        let of = |w: u32, h: u32| file(w, h, ColorType::Rgba, BitDepth::Eight, &vec![7; (w * h * 4) as usize]);
        assert!(read(&of(SIDE, SIDE)).is_ok());
        assert!(read(&of(SIDE + 1, 1)).unwrap_err().contains("97 by 1 pixels"));
        // It says that it is huge, and is refused before anything is unpacked.
        let mut huge = of(1, 1);
        huge[16..24].copy_from_slice(&[0, 1, 0, 0, 0, 1, 0, 0]);
        assert!(read(&huge).is_err());
        let good = of(40, 40);
        for end in 0..good.len() - 12 {
            assert!(read(&good[..end]).is_err(), "cut at {end}");
        }
        for at in 0..good.len() {
            for bit in 0..8 {
                let mut bad = good.clone();
                bad[at] ^= 1 << bit;
                _ = read(&bad); // whatever it says, it comes back
            }
        }
    }
}
