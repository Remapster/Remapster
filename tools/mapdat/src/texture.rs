//! The content of a texture's chunk: its kind, its name, a BITMAPINFOHEADER, and the picture.
use crate::picture::Picture;
use crate::{Result, dxt3, palette, u16_at, u32_at};

const INFO: usize = 17; // after the kind and the name
const DATA: usize = INFO + 40; // what comes here depends on the kind

/// How a picture is stored, of the ways that can be read and written here.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Kind {
    Dxt3,
    Palette,
}

impl Kind {
    pub fn name(self) -> &'static str {
        match self {
            Kind::Dxt3 => "dxt3",
            Kind::Palette => "palette",
        }
    }

    fn flag(self) -> u8 {
        match self {
            Kind::Dxt3 => 0xA1,
            Kind::Palette => 0xB1,
        }
    }

    /// What stands between the header and the picture.
    fn lead(self, size: u32) -> Vec<u8> {
        match self {
            Kind::Dxt3 => [*b"3TXD", (size * size).to_le_bytes(), (size * 4).to_le_bytes()].concat(),
            Kind::Palette => 10u32.to_le_bytes().to_vec(),
        }
    }

    fn data_len(self, size: u32) -> usize {
        let pixels = size as usize * size as usize;
        match self {
            Kind::Dxt3 => pixels,
            Kind::Palette => palette::TABLE + pixels,
        }
    }
}

/// What a texture says of itself, of whatever kind it is.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Header {
    /// The first byte: how the picture is stored.
    pub flag: u8,
    pub name: String,
    pub width: u32,
    pub height: u32,
    pub bits: u16,
    /// DXT1, DXT3 and so on, where the first byte says that it is one of them.
    pub dxt: Option<String>,
}

impl Header {
    pub fn read(content: &[u8]) -> Result<Self> {
        if content.len() < DATA + 4 {
            return Err("its texture is cut short".into());
        }
        let half =
            |r: std::ops::Range<usize>| String::from_utf8_lossy(&content[r]).trim_matches([' ', '\0']).to_string();
        let four: Vec<u8> = content[DATA..DATA + 4].iter().rev().copied().collect(); // it is stored from the back
        Ok(Header {
            flag: content[0],
            name: format!("{} {}", half(1..9), half(9..INFO)).trim().to_string(),
            width: u32_at(content, INFO + 4),
            height: u32_at(content, INFO + 8),
            bits: u16_at(content, INFO + 14),
            dxt: (content[0] == 0xA1).then(|| String::from_utf8_lossy(&four).to_string()),
        })
    }

    pub fn kind(&self) -> Option<Kind> {
        match (self.flag, self.dxt.as_deref()) {
            (0xA1, Some("DXT3")) => Some(Kind::Dxt3),
            (0xB1, _) if self.bits == 8 => Some(Kind::Palette),
            _ => None,
        }
    }

    pub fn stored(&self) -> String {
        match (self.kind(), &self.dxt) {
            (Some(k), _) => k.name().into(),
            (_, Some(dxt)) => format!("{dxt:?}, which mapdat cannot read"),
            _ => format!("kind {:02X} with {} bits, which mapdat cannot read", self.flag, self.bits),
        }
    }
}

/// The kind and the size of a texture that can be read: a square, by a power of two.
pub fn readable(content: &[u8]) -> Result<(Kind, u32)> {
    let h = Header::read(content)?;
    let kind = h.kind().ok_or(format!("its texture is {}", h.stored()))?;
    if h.width != h.height || !h.width.is_power_of_two() || !(4..=1 << 14).contains(&h.width) {
        return Err(format!("its texture is {} by {} px, no square by a power of two", h.width, h.height));
    }
    if content.len() < DATA + kind.lead(h.width).len() + kind.data_len(h.width) {
        return Err(format!("its texture has too few bytes for {} px", h.width));
    }
    Ok((kind, h.width))
}

/// The picture, top row first.
pub fn picture(content: &[u8]) -> Result<Picture> {
    let (kind, size) = readable(content)?;
    let data = &content[DATA + kind.lead(size).len()..][..kind.data_len(size)];
    let rgba = match kind {
        Kind::Dxt3 => dxt3::decode(data, size as usize),
        Kind::Palette => palette::decode(data, size as usize),
    };
    Ok(Picture { size, rgba })
}

/// The content for another picture, under the name of the old one.
pub fn with(content: &[u8], picture: &Picture, kind: Kind) -> Vec<u8> {
    let size = picture.size;
    assert!(size.is_power_of_two() && size >= 4);
    let mut new = content[..DATA].to_vec();
    new[0] = kind.flag();
    new[INFO + 4..INFO + 8].copy_from_slice(&size.to_le_bytes());
    new[INFO + 8..INFO + 12].copy_from_slice(&size.to_le_bytes());
    new.extend(kind.lead(size));
    new.extend(match kind {
        Kind::Dxt3 => dxt3::encode(&picture.rgba, size as usize),
        Kind::Palette => palette::encode(&picture.rgba, size as usize),
    });
    new
}
