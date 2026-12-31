//! A square picture, and PNG files.
use crate::{Result, map::LARGEST};
use std::io::{BufRead, Seek, Write};

pub struct Picture {
    pub size: u32,
    /// Red, green, blue, alpha of each px, top row first.
    pub rgba: Vec<u8>,
}

/// How far two pictures are apart, in steps of 255: on average, and at most.
pub struct Apart {
    pub mean: f64,
    pub most: u8,
}

impl Picture {
    pub fn read(png: impl BufRead + Seek) -> Result<Self> {
        let mut decoder = png::Decoder::new(png);
        decoder.set_transformations(png::Transformations::normalize_to_color8() | png::Transformations::ALPHA);
        let mut reader = decoder.read_info().map_err(|e| e.to_string())?;
        let (w, h) = reader.info().size();
        if w != h {
            return Err(format!("it is {w} by {h} px; a map is a square"));
        }
        let mut raw = vec![0; reader.output_buffer_size().ok_or("it is too large")?];
        let info = reader.next_frame(&mut raw).map_err(|e| e.to_string())?;
        raw.truncate(info.buffer_size());
        let rgba = match info.color_type {
            png::ColorType::Rgba => raw,
            png::ColorType::GrayscaleAlpha => {
                raw.as_chunks::<2>().0.iter().flat_map(|p| [p[0], p[0], p[0], p[1]]).collect()
            }
            other => return Err(format!("its colours are {other:?}, which mapdat does not know")),
        };
        Ok(Picture { size: w, rgba })
    }

    pub fn write(&self, to: impl Write) -> Result<()> {
        let mut e = png::Encoder::new(to, self.size, self.size);
        e.set_color(png::ColorType::Rgba);
        e.set_depth(png::BitDepth::Eight);
        e.write_header().and_then(|mut w| w.write_image_data(&self.rgba)).map_err(|e| e.to_string())
    }

    /// The largest size that a map can have and the picture fills.
    pub fn fitting(&self) -> u32 {
        (1 << self.size.max(1).ilog2()).min(LARGEST)
    }

    /// The picture in a smaller size: each px is the average of all that it covers.
    pub fn smaller(self, size: u32) -> Result<Self> {
        if size == self.size {
            return Ok(self);
        }
        if size > self.size {
            return Err(format!("it has {} px, fewer than {size}; enlarge it in a program for pictures", self.size));
        }
        let (from, to, step) = (self.size as usize, size as usize, f64::from(self.size) / f64::from(size));
        // what px of the old picture lie under each of the new one, and how much of them
        let cover: Vec<Vec<(usize, f64)>> = (0..to)
            .map(|i| {
                let (a, b) = (i as f64 * step, (i + 1) as f64 * step);
                (a as usize..(b.ceil() as usize).min(from))
                    .map(|k| (k, (k as f64 + 1.).min(b) - (k as f64).max(a)))
                    .collect()
            })
            .collect();
        let mut rgba = Vec::with_capacity(to * to * 4);
        for down in &cover {
            for right in &cover {
                let (mut sum, mut area) = ([0.; 4], 0.);
                for &(y, h) in down {
                    for &(x, w) in right {
                        let p = &self.rgba[(y * from + x) * 4..][..4];
                        let seen = f64::from(p[3]) * h * w;
                        (0..3).for_each(|c| sum[c] += f64::from(p[c]) * seen);
                        sum[3] += seen;
                        area += h * w;
                    }
                }
                let colour = |c: usize| if sum[3] > 0. { (sum[c] / sum[3]).round() as u8 } else { 0 };
                rgba.extend([colour(0), colour(1), colour(2), (sum[3] / area).round() as u8]);
            }
        }
        Ok(Picture { size, rgba })
    }

    /// Compares what one sees: colours count as much as they are opaque.
    pub fn apart(&self, other: &Picture) -> Apart {
        assert_eq!(self.size, other.size);
        let (mut sum, mut most) = (0u64, 0);
        for (a, b) in self.rgba.as_chunks::<4>().0.iter().zip(other.rgba.as_chunks::<4>().0) {
            for c in 0..4 {
                let v = |p: &[u8]| if c == 3 { i32::from(p[3]) } else { i32::from(p[c]) * i32::from(p[3]) / 255 };
                let d = (v(a) - v(b)).unsigned_abs() as u8;
                sum += u64::from(d);
                most = most.max(d);
            }
        }
        Apart { mean: sum as f64 / self.rgba.len() as f64, most }
    }
}
