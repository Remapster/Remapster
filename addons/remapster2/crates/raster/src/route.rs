//! The hand-drawn way that a few maps have: one picture over the whole map, which is laid over a finished tile, as the paper is. So it
//! turns and zooms with the map, and the game's thread has nothing to do with it.
use crate::marker;
use png::{BitDepth, ColorType, Decoder, Limits};
use resvg::tiny_skia::{FilterQuality, PixmapMut, PixmapPaint, PixmapRef, Transform};
use rm_core::{
    draw::Pixels,
    work::{TILE, TILE_MAP},
};
use std::io::Cursor;

/// The width and height of the picture.
const SIDE: u32 = 2048;

/// The rows of the picture that have something, and how many are empty above them.
pub struct Route {
    top: u32,
    /// As it is, and at a half and a quarter of its size. So each level up to 2 has one that is about as sharp as itself.
    sizes: [Pixels; 3],
}

impl Route {
    /// Row by row, as all of it would take 16 MB.
    pub fn read(png: &[u8]) -> Result<Self, String> {
        let cannot = |_| "it is no PNG, or damaged".to_string();
        let mut reader =
            Decoder::new_with_limits(Cursor::new(png), Limits { bytes: 1 << 20 }).read_info().map_err(cannot)?;
        let info = reader.info();
        let is = (info.width, info.height, info.color_type, info.bit_depth, info.interlaced);
        if is != (SIDE, SIDE, ColorType::Rgba, BitDepth::Eight, false) {
            return Err(format!("it is not {SIDE} by {SIDE} pixels of 8 bits with alpha, row by row"));
        }
        let (mut top, mut data, mut end) = (0, Vec::new(), 0);
        while let Some(row) = reader.next_row().map_err(cannot)? {
            let row = row.data().as_chunks::<4>().0;
            let empty = row.iter().all(|p| p[3] == 0);
            if empty && data.is_empty() {
                top += 1;
                continue;
            }
            data.extend(row.iter().flat_map(|p| marker::pixel(*p)));
            if !empty {
                end = data.len();
            }
        }
        data.truncate(end);
        // So that the smaller ones begin with a whole row too.
        let more = top % 4;
        top -= more;
        data.splice(0..0, std::iter::repeat_n(0, (more * SIDE * 4) as usize));
        data.shrink_to_fit();
        let whole = Pixels { w: SIDE, h: data.len() as u32 / (SIDE * 4), data };
        if whole.h == 0 {
            return Err("it is empty".into());
        }
        let half = marker::half(&whole);
        let quarter = marker::half(&half);
        Ok(Self { top, sizes: [whole, half, quarter] })
    }

    pub fn lay(&self, [level, x, y]: [u8; 3], tile: &mut Pixels) {
        let picture = &self.sizes[2 - usize::from(level.min(2))];
        let scale = (TILE_MAP << level) as f32 / picture.w as f32;
        let top = (self.top * picture.w / SIDE) as f32;
        // As a tile is drawn: with a border of one pixel.
        let from = [x, y].map(|n| f32::from(n) * TILE_MAP as f32 - 1.0);
        let by = Transform::from_row(scale, 0.0, 0.0, scale, -from[0], top * scale - from[1]);
        let paint = PixmapPaint { quality: FilterQuality::Bicubic, ..Default::default() };
        if let Some(from) = PixmapRef::from_bytes(&picture.data, picture.w, picture.h)
            && let Some(mut to) = PixmapMut::from_bytes(&mut tile.data, TILE, TILE)
        {
            to.draw_pixmap(0, 0, from, &paint, by, None);
        }
    }
}
