//! The old paper of a tone, or the picture that a theme has in its place, which is laid over a finished tile. So it is part of the
//! tile: it turns and zooms with the map, and the game's thread has nothing to do with it.
use crate::{
    Folders, pack,
    skin::{self, PATTERN},
};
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
/// A step of a colour, by `ONE` and times 256.
const STEP: u32 = ONE << 8;
/// Of the file of a picture.
pub const LIMIT: usize = 2 << 20;
/// Of a progressive one, the times that it goes over all of its pixels. The usual programs make about 10 of it. A file of 2 KB can ask for
/// as many as the decoder allows, and with its 100 that took two seconds.
const SCANS: usize = 20;
/// So many steps away from the colour of the paper, a pixel is part of the map, and the pattern of a game window is not on it.
const FLOOR: u32 = 24;
/// The pattern of a game window differs so much from its middle colour on a map, and no more.
const CALM: f32 = 12.0;

pub struct Paper {
    /// Blue, green, red and 255, as `Pixels`.
    large: Vec<u8>,
    small: Vec<u8>,
    way: Way,
    /// It lies only where there is no floor: on what has the colour of the paper, and less on what is near to it.
    only: bool,
}

/// How a picture changes the colours of a tile. The numbers are for blue, green, red and alpha.
enum Way {
    /// The old papers: every colour gets as much lighter or darker as the paper is than its plain colour. Each number makes a colour of the
    /// picture, times 256, the share of the plain colour, by `ONE`.
    Old([u32; 4]),
    /// The picture of a theme, which can have any colours: every colour goes as many steps towards black or white as the picture does
    /// from its middle colour, times what `weight` says. So a map whose paper has the middle colour shows it as it is. `middle` is
    /// times 256, and the others are by `ONE`, for each strength that a colour of the tile can have.
    Own { middle: [u32; 3], darker: Box<[[u32; 256]; 3]>, lighter: Box<[[u32; 256]; 3]> },
}

impl Way {
    fn own([r, g, b]: [u8; 3]) -> Self {
        let bgr = [b, g, r];
        let table = |of: &dyn Fn(u8, u8) -> f32| {
            Box::new(bgr.map(|middle| std::array::from_fn(|now| (of(now as u8, middle) * ONE as f32).round() as u32)))
        };
        let (darker, lighter) = (table(&weight), table(&|now, middle| weight(255 - now, 255 - middle)));
        Self::Own { middle: bgr.map(|c| u32::from(c) << 8), darker, lighter }
    }
}

/// How many steps darker a colour gets for each step that the picture is darker than its middle colour. None for black, one for the
/// middle colour itself, and as a share of it between them. A dark picture has few steps that are large shares, so beyond its
/// middle colour it is never more than two, or they would black out the floors.
fn weight(now: u8, middle: u8) -> f32 {
    let (now, middle) = (f32::from(now), f32::from(middle));
    if now <= middle {
        now / middle.max(1.0)
    } else {
        (now / middle.max(1.0)).min(1.0 + (now - middle) / (255.0 - middle))
    }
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
            Sheet::Game(number) => {
                let skin = skin::of(*number).ok_or("the game's file cannot be read")?;
                let (pattern, side) = (skin::scaled(&skin.pattern, PATTERN as u32, true), PATTERN);
                let mut rgb: Vec<u8> = (0..SIDE * SIDE)
                    .flat_map(|n| {
                        let at = ((n / SIDE % side) * side + n % SIDE % side) * 4;
                        [pattern.data[at + 2], pattern.data[at + 1], pattern.data[at]]
                    })
                    .collect();
                // Nobody could read a name on one with strong light and dark in it.
                let middle = middle(&rgb);
                let apart = |(n, c): (usize, &u8)| (f32::from(*c) - f32::from(middle[n % 3])).powi(2);
                let spread = (rgb.iter().enumerate().map(apart).sum::<f32>() / rgb.len() as f32).sqrt();
                let share = (CALM / spread.max(1.0)).min(1.0);
                for (n, c) in rgb.iter_mut().enumerate() {
                    let of = f32::from(middle[n % 3]);
                    let apart = (f32::from(*c) - of) * share;
                    // The names are light, so what is light under them counts more.
                    *c = (of + if apart > 0.0 { apart * 0.6 } else { apart }).round() as u8;
                }
                Ok(Self { only: true, ..Self::with(&rgb, Way::own(middle)) })
            }
            Sheet::Own(picture) => {
                let rgb = decoded(&picture.data)?;
                Ok(Self::with(&rgb, Way::own(middle(&rgb))))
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
        Self { large, small, way, only: false }
    }

    /// For where there is no tile: a tile of a map with nothing on it but this colour, as `Done::Paper` says.
    pub fn part(&self, [r, g, b]: [u8; 3], part: u8, mut data: Vec<u8>) -> Pixels {
        data.clear();
        data.extend(std::iter::repeat_n([b, g, r, 255], (TILE * TILE) as usize).flatten());
        let mut tile = Pixels { w: TILE, h: TILE, data };
        self.lay([1, part % 2, part / 2], [r, g, b], &mut tile);
        tile
    }

    /// Lays it over a tile, as `Way` says. `ground`: the colour of the map's own paper.
    pub fn lay(&self, [level, x, y]: [u8; 3], [red, green, blue]: [u8; 3], tile: &mut Pixels) {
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
                let far = |n: usize| pixel[n].abs_diff([blue, green, red][n]);
                let other = if self.only { u32::from(far(0).max(far(1)).max(far(2))) * 256 / FLOOR } else { 0 };
                if other >= 256 {
                    continue;
                }
                let (a, b, most) = (row[x.first - from], row[x.second - from], u32::from(pixel[3]));
                for n in 0..3 {
                    let (seen, now) = (a[n] * (256 - x.more) + b[n] * x.more, u32::from(pixel[n]));
                    let new = match &self.way {
                        Way::Old(_) => (now * (seen >> 16) + ONE / 2) / ONE,
                        Way::Own { middle, darker, lighter } => {
                            let seen = seen >> 8;
                            if seen <= middle[n] {
                                let less = (middle[n] - seen) * darker[n][now as usize];
                                now.saturating_sub((less + STEP / 2) / STEP)
                            } else {
                                now + ((seen - middle[n]) * lighter[n][now as usize] + STEP / 2) / STEP
                            }
                        }
                    };
                    pixel[n] = ((new.min(most) * (256 - other) + now * other) >> 8) as u8;
                }
            }
        }
    }
}

/// The colours of a picture, red first. What is as large as it should not be is never unpacked. Strict, or half a file would be a picture
/// whose other half is grey.
fn decoded(file: &[u8]) -> Result<Vec<u8>, String> {
    let options = DecoderOptions::default()
        .jpeg_set_out_colorspace(ColorSpace::RGB)
        .jpeg_set_max_scans(SCANS)
        .set_strict_mode(true);
    let mut decoder = JpegDecoder::new_with_options(ZCursor::new(file), options);
    decoder.decode_headers().map_err(|_| "it is no JPEG, or damaged")?;
    match decoder.dimensions() {
        Some((SIDE, SIDE)) => {}
        Some((w, h)) => return Err(format!("it has {w} by {h}")),
        None => return Err("it is damaged".into()),
    }
    let rgb = decoder.decode().map_err(|_| "it is damaged, or saved in a way that is not usual")?;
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
        Paper {
            large: of(SIDE),
            small: of(SMALL),
            way: Way::Old([100, 160, 200, 255].map(|c| (ONE << 8) / c)),
            only: false,
        }
    }

    fn laid(level: u8, x: u8, color: [u8; 4]) -> Pixels {
        let mut tile = Pixels { w: TILE, h: TILE, data: color.repeat((TILE * TILE) as usize) };
        paper().lay([level, x, 0], [0; 3], &mut tile);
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
            let picture = Paper::with(&rgb, Way::own([r, g, b]));
            for (part, side) in sides.into_iter().enumerate() {
                let seen = picture.part([r, g, b], part as u8, Vec::new()).data;
                let got = &seen[(100 * TILE as usize + 300) * 4..][..4];
                assert!((0..3).all(|n| got[2 - n].abs_diff(side[n]) <= 2) && got[3] == 255, "{got:?} for {side:?}");
            }
        }
    }

    /// Nor does a white one.
    #[test]
    fn a_dark_picture_does_not_black_out_the_map() {
        for (dark, light) in [([0, 0, 0], [8, 8, 8]), ([2, 4, 9], [12, 14, 19]), ([247, 247, 247], [255, 255, 255])] {
            let rgb: Vec<u8> = (0..SIDE * SIDE).flat_map(|i| if i % SIDE >= SIDE / 8 { dark } else { light }).collect();
            let picture = Paper::with(&rgb, Way::own(middle(&rgb)));
            for floor in [[230, 200, 90], [95, 74, 92], [3, 200, 255], [0, 0, 0]] {
                let seen = picture.part(floor, 0, Vec::new()).data;
                for pixel in seen.as_chunks::<4>().0 {
                    let most = (0..3).map(|n| pixel[2 - n].abs_diff(floor[n])).max().unwrap();
                    assert!(most <= 21, "{floor:?} is {pixel:?} on {dark:?}");
                }
            }
        }
    }

    /// A small file can ask for the work of a hundred pictures, and a program that is not done leaves half of one.
    #[test]
    fn a_picture_that_takes_long_or_is_not_whole_is_refused() {
        let good = include_bytes!("../../../themes/midnight/midnight/pictures/mist.jpg");
        assert!(check(good).is_ok());
        for end in [good.len() / 2, good.len() - 2] {
            assert!(check(&good[..end]).is_err(), "cut at {end}");
        }
        // Progressive, and each of its scans has four bytes for all pixels: the decoder takes zeros for the rest.
        let table = |class: u8| [&[0xFF, 0xC4, 0, 20, class][..], &[1], &[0; 15], &[class >> 4]].concat();
        let scan = |of: &[u8], first: u8, last: u8| {
            let parts: Vec<u8> = of.iter().flat_map(|n| [*n, 0]).collect();
            [&[0xFF, 0xDA, 0, 6 + parts.len() as u8, of.len() as u8][..], &parts, &[first, last, 0], &[0; 4]].concat()
        };
        let of = |scans: usize| {
            let mut file = [&[0xFF, 0xD8, 0xFF, 0xDB, 0, 67, 0][..], &[1; 64]].concat();
            file.extend([0xFF, 0xC2, 0, 17, 8, 4, 0, 4, 0, 3, 1, 0x11, 0, 2, 0x11, 0, 3, 0x11, 0]);
            file.extend([table(0), table(0x10), scan(&[1, 2, 3], 0, 0)].concat());
            (1..scans).for_each(|n| file.extend(scan(&[1 + (n % 3) as u8], 1, 63)));
            file.extend([0xFF, 0xD9]);
            file
        };
        assert!(check(&of(SCANS)).is_ok() && check(&of(SCANS + 1)).is_err());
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
