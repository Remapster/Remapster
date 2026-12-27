//! The old paper of a tone, or the picture that a theme has in its place, which is laid over a finished tile. So it is part of the tile: it turns and zooms with the map, and the
//! game's thread has nothing to do with it.
use crate::{Folders, pack};
use rm_core::{
    draw::Pixels,
    map_look::{MapLook, MapTint, Sheet},
    read::Colour,
    work::{TILE, TILE_MAP},
};
use zune_jpeg::{
    JpegDecoder,
    zune_core::{bytestream::ZCursor, colorspace::ColorSpace, options::DecoderOptions},
};

/// The width and height of the picture, and of the smaller one for the coarsest tile, which is half as sharp.
const SIDE: usize = 1024;
const SMALL: usize = SIDE / 2;
/// The old papers have at least this much of red, green and blue in their plain colour, so that the numbers below stay small.
const DARKEST: u8 = 64;
/// What 1 is, for how many times as light as the plain colour the paper is somewhere.
const ONE: u32 = 1 << 12;
/// Of the file of a picture.
pub const LIMIT: usize = 2 << 20;

pub struct Paper {
    /// Blue, green, red and 255, as `Pixels`.
    large: Vec<u8>,
    small: Vec<u8>,
    way: Way,
}

/// How a picture changes the colours of a tile. The numbers are for blue, green, red and alpha.
enum Way {
    /// The old papers: every colour gets as much lighter or darker as the paper is than its plain colour. Each number makes a colour of the
    /// picture, times 256, the share of the plain colour, by `ONE`.
    Old([u32; 4]),
    /// The picture of a theme, which can have any colours. Where it is darker than its middle colour it is as above, and where it is
    /// lighter every colour goes as far towards white as the picture does. So a map whose paper has the middle colour shows it as it is.
    Own { middle: [u32; 4], darker: [u32; 4], lighter: [u32; 4] },
}

/// Two neighbours of a pixel of the tile on the picture, and how much of the second there is, of 256.
#[derive(Clone, Copy)]
struct Between {
    first: usize,
    second: usize,
    more: u32,
}

impl Paper {
    pub fn read(folders: &Folders, sheet: &Sheet) -> Result<Self, String> {
        match sheet {
            Sheet::Old(tone) => {
                let Colour([r, g, b, _]) = MapLook::ours(*tone).colour(MapTint::Paper);
                if [r, g, b].iter().any(|c| *c < DARKEST) {
                    return Err("its colour is too dark".into());
                }
                let share = [b, g, r, 255].map(|c| (ONE << 8) / u32::from(c));
                Ok(Self::with(&decoded(&pack::paper(&folders.maps, tone.name())?)?, Way::Old(share)))
            }
            Sheet::Own(picture) => {
                let rgb = decoded(&picture.data)?;
                let [r, g, b] = middle(&rgb);
                let middle = [b, g, r, 255].map(u32::from);
                let darker = middle.map(|c| (ONE << 8) / c.max(1));
                let lighter = middle.map(|c| (ONE << 8) / (255 - c).max(1));
                Ok(Self::with(&rgb, Way::Own { middle: middle.map(|c| c << 8), darker, lighter }))
            }
        }
    }

    fn with(rgb: &[u8], way: Way) -> Self {
        let large: Vec<u8> = rgb.as_chunks::<3>().0.iter().flat_map(|[r, g, b]| [*b, *g, *r, 255]).collect();
        let mut small = Vec::with_capacity(SMALL * SMALL * 4);
        for y in 0..SMALL {
            for x in 0..SMALL {
                let at = |i: usize, n: usize| u32::from(large[((2 * y + i / 2) * SIDE + 2 * x + i % 2) * 4 + n]);
                small.extend([0, 1, 2, 3].map(|n| ((at(0, n) + at(1, n) + at(2, n) + at(3, n) + 2) / 4) as u8));
            }
        }
        Self { large, small, way }
    }

    /// For where there is no tile: a tile of a map with nothing on it but this colour, as `Done::Paper` says.
    pub fn part(&self, [r, g, b]: [u8; 3], part: u8, mut data: Vec<u8>) -> Pixels {
        data.clear();
        data.extend(std::iter::repeat_n([b, g, r, 255], (TILE * TILE) as usize).flatten());
        let mut tile = Pixels { w: TILE, h: TILE, data };
        self.lay([1, part % 2, part / 2], &mut tile);
        tile
    }

    /// Lays it over a tile, as `Way` says.
    pub fn lay(&self, [level, x, y]: [u8; 3], tile: &mut Pixels) {
        let (picture, side) = if level == 0 { (&self.small, SMALL) } else { (&self.large, SIDE) };
        let [across, down] = [x, y].map(|n| between(n, level, side));
        // Of the picture's row between two others, only what the tile needs, in 256ths.
        let (from, to) = (across[0].first, across[across.len() - 1].second);
        let mut row = vec![[0u32; 4]; to - from + 1];
        for (pixels, y) in tile.data.as_chunks_mut::<{ TILE as usize * 4 }>().0.iter_mut().zip(down) {
            let line = |y: usize| picture[(y * side + from) * 4..=(y * side + to) * 4 + 3].as_chunks::<4>().0;
            for ((row, a), b) in row.iter_mut().zip(line(y.first)).zip(line(y.second)) {
                for n in 0..4 {
                    row[n] = u32::from(a[n]) * (256 - y.more) + u32::from(b[n]) * y.more;
                }
                if let Way::Old(share) = &self.way {
                    // The share of the plain colour already, as each of these serves many pixels. By `ONE` times 256.
                    (0..4).for_each(|n| row[n] = (row[n] * share[n]) >> 8);
                }
            }
            for (pixel, x) in pixels.as_chunks_mut::<4>().0.iter_mut().zip(&across) {
                let (a, b, most) = (row[x.first - from], row[x.second - from], u32::from(pixel[3]));
                for n in 0..3 {
                    let (seen, now) = (a[n] * (256 - x.more) + b[n] * x.more, u32::from(pixel[n]));
                    let new = match &self.way {
                        Way::Old(_) => (now * (seen >> 16) + ONE / 2) / ONE,
                        Way::Own { middle, darker, lighter } => {
                            let seen = seen >> 8;
                            if seen <= middle[n] {
                                (now * ((seen * darker[n]) >> 16) + ONE / 2) / ONE
                            } else {
                                let share = ((seen - middle[n]) * lighter[n]) >> 16;
                                now + (most.saturating_sub(now) * share + ONE / 2) / ONE
                            }
                        }
                    };
                    pixel[n] = new.min(most) as u8;
                }
            }
        }
    }
}

/// The colours of a picture, red first. What is as large as it should not be is never unpacked.
fn decoded(file: &[u8]) -> Result<Vec<u8>, String> {
    let options = DecoderOptions::default().jpeg_set_out_colorspace(ColorSpace::RGB);
    let mut decoder = JpegDecoder::new_with_options(ZCursor::new(file), options);
    decoder.decode_headers().map_err(|_| "it is no JPEG, or damaged")?;
    match decoder.dimensions() {
        Some((SIDE, SIDE)) => {}
        Some((w, h)) => return Err(format!("it has {w} by {h}")),
        None => return Err("it is damaged".into()),
    }
    let rgb = decoder.decode().map_err(|_| "it is damaged")?;
    if rgb.len() == SIDE * SIDE * 3 { Ok(rgb) } else { Err("it has other colours than red, green and blue".into()) }
}

fn middle(rgb: &[u8]) -> [u8; 3] {
    let mut sums = [0u64; 3];
    rgb.as_chunks::<3>().0.iter().for_each(|pixel| (0..3).for_each(|n| sums[n] += u64::from(pixel[n])));
    let all = (rgb.len() as u64 / 3).max(1);
    sums.map(|sum| ((sum + all / 2) / all) as u8)
}

/// The middle colour of the picture of a theme, or what is wrong with it.
pub fn check(file: &[u8]) -> Result<Colour, String> {
    let wrong = |why: String| {
        format!("The map needs a JPEG of exactly {SIDE} by {SIDE} pixels here, and cannot use this file: {why}.")
    };
    let [r, g, b] = middle(&decoded(file).map_err(wrong)?);
    Ok(Colour([r, g, b, 0xFF]))
}

/// Where the pixels of a tile are along one side of a picture `side` wide.
fn between(tile: u8, level: u8, side: usize) -> Vec<Between> {
    let whole = f64::from(TILE_MAP << level);
    let start = f64::from(u32::from(tile) * TILE_MAP) - 1.0;
    let last = (side - 1) as f64;
    (0..TILE)
        .map(|n| {
            let at = ((start + f64::from(n) + 0.5) / whole * side as f64 - 0.5).clamp(0.0, last);
            let first = at.floor();
            Between {
                first: first as usize,
                second: (first + 1.0).min(last) as usize,
                more: ((at - first) * 256.0).round() as u32,
            }
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;

    /// The plain colour is 200, 160, 100. The picture has it on the left and 1.2 times as much on the right.
    fn paper() -> Paper {
        let at = |x: usize, side: usize| if x < side / 2 { [100, 160, 200, 255] } else { [120, 192, 240, 255] };
        let of = |side: usize| (0..side * side).flat_map(|i| at(i % side, side)).collect();
        Paper { large: of(SIDE), small: of(SMALL), way: Way::Old([100, 160, 200, 255].map(|c| (ONE << 8) / c)) }
    }

    fn laid(level: u8, x: u8, color: [u8; 4]) -> Pixels {
        let mut tile = Pixels { w: TILE, h: TILE, data: color.repeat((TILE * TILE) as usize) };
        paper().lay([level, x, 0], &mut tile);
        tile
    }

    #[test]
    fn a_tile_gets_as_light_as_the_paper_is_there() {
        let color = [50, 100, 250, 255];
        for (level, x, first, last) in [(0, 0, 1.0, 1.2), (1, 0, 1.0, 1.0), (1, 1, 1.2, 1.2), (6, 30, 1.0, 1.0)] {
            let p = laid(level, x, color);
            for (i, share) in [(5, first), (500, last)] {
                let got = &p.data[(7 * TILE as usize + i) * 4..][..4];
                let want = [0, 1, 2].map(|n| (f64::from(color[n]) * share).min(255.0));
                assert!(
                    (0..3).all(|n| (f64::from(got[n]) - want[n]).abs() <= 1.0),
                    "{level} {i}: {got:?}, not {want:?}"
                );
                assert_eq!(got[3], 255);
            }
        }
        // Never more than its alpha, or it would shine.
        assert_eq!(laid(1, 1, [60, 60, 60, 60]).data[..4], [60; 4]);
    }

    /// On the paper that has its middle colour a picture looks as it is, whatever its colours are.
    #[test]
    fn a_picture_of_a_theme_is_seen_as_it_is() {
        for sides in [[[0, 40, 90], [30, 60, 110]], [[0, 0, 0], [0, 0, 255]], [[255, 250, 0], [255, 0, 0]]] {
            let rgb: Vec<u8> = (0..SIDE * SIDE).flat_map(|i| sides[usize::from(i % SIDE >= SIDE / 2)]).collect();
            let [r, g, b] = middle(&rgb);
            assert!(
                (0..3)
                    .all(|n| [r, g, b][n].abs_diff(((u16::from(sides[0][n]) + u16::from(sides[1][n])) / 2) as u8) <= 1)
            );
            let middle = [b, g, r, 255].map(u32::from);
            let way = Way::Own {
                middle: middle.map(|c| c << 8),
                darker: middle.map(|c| (ONE << 8) / c.max(1)),
                lighter: middle.map(|c| (ONE << 8) / (255 - c).max(1)),
            };
            let picture = Paper::with(&rgb, way);
            for (part, side) in sides.into_iter().enumerate() {
                let seen = picture.part([r, g, b], part as u8, Vec::new()).data;
                let got = &seen[(100 * TILE as usize + 300) * 4..][..4];
                assert!((0..3).all(|n| got[2 - n].abs_diff(side[n]) <= 2) && got[3] == 255, "{got:?} for {side:?}");
            }
        }
    }

    #[test]
    fn neighbours_agree_on_the_pixels_that_both_have() {
        for level in 1..6 {
            let [a, b] = [0, 1].map(|n| between(n, level, SIDE));
            for (a, b) in a[510..].iter().zip(&b[..2]) {
                assert_eq!((a.first, a.second, a.more), (b.first, b.second, b.more));
            }
        }
    }
}
