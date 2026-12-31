//! What makes a DAT a map: one texture, and one element of the interface that says where the game draws it.
use crate::chunk::{self, Chunk};
use crate::picture::Picture;
use crate::texture::{self, Kind};
use crate::{Result, u16_at};

/// The largest picture: 4096 px have more bytes than a chunk can hold.
pub const LARGEST: u32 = 2048;
const PART: usize = 61; // bytes of one part of an element
const FIRST: usize = 16 + 1 + 16 + 3; // before it: the element's name, one texture and its name, one picture of one part
const COLOURS: std::ops::Range<usize> = FIRST + 25..FIRST + 41; // red, green, blue and alpha at each of the four corners

pub struct MapDat {
    bytes: Vec<u8>,
    texture: Chunk,
    element: Chunk,
    pub name: String,
    pub kind: Kind,
    /// Width and height of the texture.
    pub size: u32,
    /// The top left corner of the map as the game places it: minus the px of the world's origin, of 512.
    pub corner: (i16, i16),
    /// The part of the texture that is drawn: width and height, then the px it starts at.
    pub drawn: (u16, u16),
    pub start: (u16, u16),
}

fn only(all: &[Chunk], kind: u32, what: &str) -> Result<Chunk> {
    let mut found = all.iter().filter(|c| c.kind == kind);
    match (found.next(), found.next()) {
        (Some(c), None) => Ok(c.clone()),
        (None, _) => Err(format!("no map: it has no {what}")),
        _ => Err(format!("no map: it has more than one {what}")),
    }
}

impl MapDat {
    pub fn parse(bytes: Vec<u8>) -> Result<Self> {
        let all = chunk::read(&bytes)?;
        let texture = only(&all, chunk::TEXTURE, "texture")?;
        let element = only(&all, chunk::ELEMENT, "element that places it")?;
        let (kind, size) = texture::readable(&bytes[texture.content()])?;
        if size > LARGEST {
            return Err(format!("its texture has {size} px; a map has at most {LARGEST}"));
        }
        let e = &bytes[element.content()];
        if e.len() < FIRST + PART || e[16] != 1 || e[FIRST - 3..FIRST] != [1, 0, 1] {
            return Err("no map: its element is not one picture in one part".into());
        }
        let at = |k: usize| u16_at(e, FIRST + k);
        Ok(MapDat {
            name: texture::Header::read(&bytes[texture.content()])?.name,
            kind,
            size,
            corner: (at(0) as i16, at(2) as i16),
            drawn: (at(16), at(18)),
            start: (at(20), at(22)),
            texture,
            element,
            bytes,
        })
    }

    pub fn bytes(&self) -> &[u8] {
        &self.bytes
    }

    pub fn picture(&self) -> Result<Picture> {
        texture::picture(&self.bytes[self.texture.content()])
    }

    /// This DAT with another picture. `start` is where the drawn part begins; None keeps it at the same place of the map.
    /// The game multiplies the picture by the element's colours: with FF in all of them it shows as it is.
    /// Names, the map's corner and every other chunk stay as they are.
    pub fn with(&self, picture: &Picture, kind: Kind, start: Option<(u16, u16)>) -> Result<MapDat> {
        let scaled = |v: u16| (u32::from(v) * picture.size / self.size) as u16;
        let start = start.unwrap_or((scaled(self.start.0), scaled(self.start.1)));
        let mut element = self.bytes[self.element.content()].to_vec();
        for (at, v) in [(16, scaled(self.drawn.0)), (18, scaled(self.drawn.1)), (20, start.0), (22, start.1)] {
            element[FIRST + at..FIRST + at + 2].copy_from_slice(&v.to_le_bytes());
        }
        element[COLOURS].fill(0xFF);
        // the element keeps its length, so the texture is still where it was
        let bytes = chunk::replace(&self.bytes, &self.element, &element)?;
        let texture = texture::with(&bytes[self.texture.content()], picture, kind);
        MapDat::parse(chunk::replace(&bytes, &self.texture, &texture)?)
    }

    /// This DAT as dark as the game's own maps, which have 7F in all colours.
    pub fn half_bright(mut self) -> MapDat {
        let element = self.element.content();
        self.bytes[element][COLOURS].fill(0x7F);
        self
    }
}
