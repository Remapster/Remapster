//! The eight looks of the game's own windows, from the player's own files, which are only read. Each has a pattern and the pieces of a
//! frame. Nothing of them is in the addon. What is missing or strange is an error here, and then the theme's own pictures stay.
use crate::guarded;
use rm_core::{draw::Pixels, read::Colour};
use std::sync::{Arc, OnceLock};

/// The file of a look has 11 KB. A mod with larger pictures may have more.
pub const LIMIT: usize = 1 << 20;
/// How the game counts: the pattern is so wide, and so is each piece of the frame.
pub const PATTERN: usize = 128;
pub const PIECE: usize = 32;
/// A window has so much of the picture with the corners in each of its own, and so much of the pieces between them.
const CORNER: usize = 24;
const EDGE: usize = 5;
const FRAME: usize = 2 * CORNER + PIECE;

/// Where the bytes of a look come from, by its number from 1 to 8.
pub type Source = fn(u8) -> Option<Vec<u8>>;

static SOURCE: OnceLock<Source> = OnceLock::new();

/// Before anything is read. Without it there is none.
pub fn read_with(source: Source) {
    _ = SOURCE.set(source);
}

/// The look with this number, if it can be read.
pub fn of(number: u8) -> Option<Arc<Skin>> {
    let source = SOURCE.get().filter(|_| (1..=8).contains(&number))?;
    let file = source(number).filter(|file| file.len() <= LIMIT)?;
    guarded(|| read(&file)).ok().map(Arc::new)
}

#[derive(PartialEq)]
pub struct Skin {
    pub pattern: Pixels,
    /// The corners at the outside, and between them a piece of each edge, to be repeated. What has a colour and no alpha is light,
    /// which is added to what is below.
    pub frame: Pixels,
    /// What the pattern is multiplied with, at the top of a window and at the bottom, and the same for one that lets the game shine
    /// through. A window of ours never does, as it lies over a map.
    pub ground: [Colour; 2],
    pub bar: [Colour; 2],
}

/// The chunks of a file: what each is and what it has.
fn chunks(file: &[u8]) -> impl Iterator<Item = (u32, &[u8])> {
    let mut left = file;
    std::iter::from_fn(move || {
        let head = left.get(4..8)?;
        let about = u32::from_le_bytes(head.try_into().ok()?);
        let size = ((about >> 7) & 0x7_FFFF) as usize * 16;
        let chunk = left.get(16..size)?;
        left = &left[size..];
        Some((about & 0x7F, chunk))
    })
}

pub fn read(file: &[u8]) -> Result<Skin, String> {
    let picture = |name: &str| {
        let is_it = |(kind, c): &(u32, &[u8])| {
            *kind == 0x20 && c.get(9..17).is_some_and(|n| n.trim_ascii_end() == name.as_bytes())
        };
        let (_, chunk) = chunks(file).find(is_it).ok_or(format!("it has no picture {name}"))?;
        unpacked(chunk).ok_or(format!("its picture {name} is of a kind that the map does not know"))
    };
    let [corners, across, upright] = ["corner", "hfr1", "vfr1"].map(picture);
    let [corners, across, upright] = [corners?, across?, upright?].map(|p| scaled(&p, PIECE as u32, false));
    let pieces = chunks(file).find(|(kind, _)| *kind == 0x31).and_then(|(_, c)| c.get(83..)?.get(..10 * 62));
    let pieces = pieces.ok_or("it does not say how a frame is put together")?;
    let mut frame = Pixels { w: FRAME as u32, h: FRAME as u32, data: vec![0; 4 * FRAME * FRAME] };
    let pieces = pieces.as_chunks::<62>().0;
    // The first one is the ground that shines through. Then come the corners and edges, row by row, and at the end the other ground.
    for (n, piece) in pieces.iter().enumerate().take(9).skip(1) {
        let (column, row) = [(1, 1), (0, 0), (1, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2)][n];
        let (starts, sizes) = ([0, CORNER, CORNER + PIECE], [CORNER, PIECE, CORNER]);
        let (from, w, h) = match (column, row) {
            (1, _) => (&across, PIECE, EDGE),
            (_, 1) => (&upright, EDGE, PIECE),
            _ => (&corners, CORNER, CORNER),
        };
        let left = starts[column] + if column == 2 { sizes[2] - w } else { 0 };
        let top = starts[row] + if row == 2 { sizes[2] - h } else { 0 };
        let start = [21, 23].map(|at| usize::from(u16::from_le_bytes([piece[at], piece[at + 1]])));
        // A light one is added to the ground, and the others lie on it.
        let added = (piece[42], piece[44]) == (1, 2);
        for y in 0..h {
            for x in 0..w {
                let at = ((start[1] + y) % PIECE * PIECE + (start[0] + x) % PIECE) * 4;
                let there = &from.data[at..at + 4];
                let (across, down) = ((x as f32 + 0.5) / w as f32, (y as f32 + 0.5) / h as f32);
                let mixed = |n: usize| {
                    let corner = |c: usize| f32::from(piece[26 + 4 * c + n]);
                    (corner(0) * (1.0 - across) + corner(1) * across) * (1.0 - down)
                        + (corner(2) * (1.0 - across) + corner(3) * across) * down
                };
                let strength = if added { mixed(3) * 3.0 / 256.0 } else { (mixed(3) / 64.0).min(1.0) };
                let to = ((top + y) * FRAME + left + x) * 4;
                for (n, of) in [(0, 2), (1, 1), (2, 0)] {
                    frame.data[to + n] = (f32::from(there[n]) * mixed(of) / 127.0 * strength).min(255.0) as u8;
                }
                frame.data[to + 3] = if added { 0 } else { (f32::from(there[3]) * strength) as u8 };
            }
        }
    }
    let colour = |piece: usize, corner: usize| {
        let [r, g, b, a] = [0, 1, 2, 3].map(|n| u32::from(pieces[piece][26 + 4 * corner + n]));
        Colour([r * 2 + 1, g * 2 + 1, b * 2 + 1, a * 4].map(|c| c.min(255) as u8))
    };
    let ground = [colour(9, 0), colour(9, 2)].map(|Colour([r, g, b, _])| Colour([r, g, b, 255]));
    Ok(Skin { pattern: picture("newtex")?, frame, ground, bar: [colour(0, 0), colour(0, 2)] })
}

/// A picture of the game: its name, its size, its kind and then blocks of 4 by 4 pixels.
fn unpacked(chunk: &[u8]) -> Option<Pixels> {
    let number = |at: usize| Some(u32::from_le_bytes(chunk.get(at..at + 4)?.try_into().ok()?));
    let [w, h] = [number(0x15)?, number(0x19)?];
    if ![w, h].iter().all(|s| s.is_power_of_two() && (8..=1024).contains(s)) {
        return None;
    }
    let (block, colours) = match chunk.get(0x39..0x3D)? {
        b"1TXD" => (8, 0),
        b"3TXD" => (16, 8),
        _ => return None,
    };
    let blocks = chunk.get(0x45..)?.get(..(w * h / 16) as usize * block)?;
    let mut data = vec![0; (w * h * 4) as usize];
    for (n, b) in blocks.chunks_exact(block).enumerate() {
        let short = |at: usize| u16::from_le_bytes([b[colours + at], b[colours + at + 1]]);
        let rgb = |c: u16| {
            [(c >> 11) << 3 | c >> 13, (c >> 5 & 63) << 2 | c >> 9 & 3, (c & 31) << 3 | c >> 2 & 7].map(u32::from)
        };
        let (a, z) = (short(0), short(2));
        let (first, last) = (rgb(a), rgb(z));
        let mix = |one: u32, two: u32| [0, 1, 2].map(|n| (first[n] * one + last[n] * two) / (one + two));
        let four = a > z || colours > 0;
        let table = if four { [first, last, mix(2, 1), mix(1, 2)] } else { [first, last, mix(1, 1), [0; 3]] };
        for i in 0..16 {
            let which = usize::from(b[colours + 4 + i / 4] >> (2 * (i % 4)) & 3);
            // The game's own full strength is half of what we have.
            let alpha = match colours {
                0 => {
                    if four || which < 3 {
                        255
                    } else {
                        0
                    }
                }
                _ => (u32::from(b[i / 2] >> (4 * (i % 2)) & 15) * 34).min(255),
            };
            let (x, y) = (n % (w as usize / 4) * 4 + i % 4, n / (w as usize / 4) * 4 + i / 4);
            let [r, g, b] = table[which].map(|c| (c * alpha / 255) as u8);
            data[(y * w as usize + x) * 4..][..4].copy_from_slice(&[b, g, r, alpha as u8]);
        }
    }
    Some(Pixels { w, h, data })
}

/// In another size, with the neighbours mixed. `wraps`: beyond an edge it goes on at the other one, as a pattern does.
pub fn scaled(from: &Pixels, side: u32, wraps: bool) -> Pixels {
    if (from.w, from.h) == (side, side) {
        return from.clone();
    }
    let along = |n: u32, of: u32| {
        let at = (n as f32 + 0.5) * of as f32 / side as f32 - 0.5;
        let first = at.floor();
        let place = |v: i32| if wraps { v.rem_euclid(of as i32) } else { v.clamp(0, of as i32 - 1) } as usize;
        (place(first as i32), place(first as i32 + 1), at - first)
    };
    let mut data = Vec::with_capacity((side * side * 4) as usize);
    for y in 0..side {
        let (top, bottom, down) = along(y, from.h);
        for x in 0..side {
            let (left, right, across) = along(x, from.w);
            for n in 0..4 {
                let at = |x: usize, y: usize| f32::from(from.data[(y * from.w as usize + x) * 4 + n]);
                let row = |y: usize| at(left, y) * (1.0 - across) + at(right, y) * across;
                data.push((row(top) * (1.0 - down) + row(bottom) * down).round() as u8);
            }
        }
    }
    Pixels { w: side, h: side, data }
}

#[cfg(test)]
#[path = "../../../tests/window.rs"]
mod window;

#[cfg(test)]
mod tests {
    use super::{window::file, *};

    #[test]
    fn a_look_is_read() {
        let skin = read(&file()).unwrap();
        assert_eq!((skin.pattern.w, skin.frame.w), (128, 80));
        assert_eq!(skin.pattern.data[..4], [0, 0, 255, 255]);
        assert_eq!(skin.pattern.data[16 * 4..][..4], [0, 255, 0, 255]);
        assert_eq!(skin.pattern.data[(3 * 128 + 3) * 4..][..4], [0; 4], "see-through");
        assert_eq!(skin.frame.data[..4], [0, 0, 255, 255], "a corner");
        assert_eq!((skin.ground[0].0, skin.bar[1].0), ([255; 4], [255; 4]));
        assert_eq!(skin.frame.data[(40 * 80 + 40) * 4..][..4], [0; 4], "nothing in the middle");
    }

    /// Whatever is in the file, it is an error or a look, and never the end of the thread.
    #[test]
    fn a_strange_file_is_an_error() {
        let whole = file();
        for end in (0..whole.len()).step_by(7) {
            assert!(read(&whole[..end]).is_err(), "{end}");
        }
        let mut seed = 1u32;
        for _ in 0..2_000 {
            let mut bad = whole.clone();
            for _ in 0..4 {
                seed = seed.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
                // Most of what decides anything is at the start of a chunk.
                let at = [0, 8288, 8288 + 608, whole.len() - 720][seed as usize >> 8 & 3] + (seed as usize >> 10) % 100;
                bad[at.min(whole.len() - 1)] = (seed >> 24) as u8;
            }
            _ = read(&bad);
        }
    }
}
