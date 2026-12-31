//! DXT3 as the maps have it: blocks of 4 by 4 px, top row first, 8 bytes of alpha and 8 of colour.
//!
//! The game counts alpha to 0x80. The 4 bits of a px are 7 or 8 in every map of the game, for that is half of 15.
use std::thread;
use texpresso::{Algorithm, Format, Params};

const OPAQUE: u32 = 8;

pub fn encode(rgba: &[u8], size: usize) -> Vec<u8> {
    let mut out = vec![0; size * size];
    let params = Params { algorithm: Algorithm::ClusterFit, weigh_colour_by_alpha: true, ..Params::default() };
    let threads = thread::available_parallelism().map_or(1, |n| n.get());
    let rows = (size / 4).div_ceil(threads) * 4;
    thread::scope(|s| {
        for (from, to) in rgba.chunks(rows * size * 4).zip(out.chunks_mut(rows * size)) {
            s.spawn(move || {
                Format::Bc2.compress(from, size, from.len() / size / 4, params, to);
                for (i, block) in to.as_chunks_mut::<16>().0.iter_mut().enumerate() {
                    finish(block, |px| {
                        from[((i / (size / 4) * 4 + px / 4) * size + i % (size / 4) * 4 + px % 4) * 4 + 3]
                    });
                }
            });
        }
    });
    out
}

/// The alpha as the game counts it, and the larger of the two colours first, as in all maps of the game.
fn finish(block: &mut [u8], alpha: impl Fn(usize) -> u8) {
    for (i, two) in block[..8].iter_mut().enumerate() {
        let four = |px| ((u32::from(alpha(px)) * OPAQUE + 127) / 255) as u8;
        *two = four(2 * i) | four(2 * i + 1) << 4;
    }
    let colour = |k: usize, b: &[u8]| u16::from_le_bytes([b[k], b[k + 1]]);
    if colour(8, block) < colour(10, block) {
        block.swap(8, 10);
        block.swap(9, 11);
        block[12..].iter_mut().for_each(|b| *b ^= 0x55); // 0 and 1 change places, and so do 2 and 3
    }
}

pub fn decode(data: &[u8], size: usize) -> Vec<u8> {
    let mut out = vec![0; size * size * 4];
    for (i, block) in data.as_chunks::<16>().0.iter().enumerate() {
        let (x, y) = (i % (size / 4) * 4, i / (size / 4) * 4);
        let ends = [u16::from_le_bytes([block[8], block[9]]), u16::from_le_bytes([block[10], block[11]])].map(|c| {
            let (r, g, b) = (u32::from(c >> 11), u32::from(c >> 5 & 63), u32::from(c & 31));
            [r << 3 | r >> 2, g << 2 | g >> 4, b << 3 | b >> 2]
        });
        let which = u32::from_le_bytes([block[12], block[13], block[14], block[15]]);
        for px in 0..16 {
            let at = ((y + px / 4) * size + x + px % 4) * 4;
            let (a, b) = [(3, 0), (0, 3), (2, 1), (1, 2)][(which >> (2 * px) & 3) as usize];
            for c in 0..3 {
                out[at + c] = ((ends[0][c] * a + ends[1][c] * b) / 3) as u8;
            }
            let four = u32::from(block[px / 2] >> (px % 2 * 4) & 15);
            out[at + 3] = if four + 1 >= OPAQUE { 255 } else { (four * 255 / OPAQUE) as u8 };
        }
    }
    out
}
