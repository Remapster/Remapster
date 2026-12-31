//! The row of chunks that a DAT is: four letters, type and size, 8 more bytes, then the content.
use crate::{Result, u32_at};
use std::ops::Range;

pub const START: u32 = 0x01;
pub const END: u32 = 0x00;
pub const TEXTURE: u32 = 0x20;
pub const ELEMENT: u32 = 0x31;
const HEAD: usize = 16;
const UNIT: usize = 16; // sizes count in these
const SIZE: u32 = 0x7FFFF; // the bits of a size, after the 7 of the type

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Chunk {
    pub letters: String,
    pub kind: u32,
    /// Where it starts and ends in the file, its header included.
    pub all: Range<usize>,
}

impl Chunk {
    pub fn content(&self) -> Range<usize> {
        self.all.start + HEAD..self.all.end
    }

    /// What the community calls its type.
    pub fn what(&self) -> &'static str {
        match self.kind {
            START => "start of a group",
            END => "end of a group",
            0x05 => "effect generator",
            0x06 => "camera",
            0x07 => "scheduler",
            0x19 => "key frames",
            0x1C => "zone: placements and collision (MZB)",
            0x1F => "effect mesh",
            TEXTURE => "texture",
            0x21 => "sprite sheet",
            0x25 => "morph mesh",
            0x29 => "skeleton",
            0x2A => "mesh on a skeleton",
            0x2B => "animation",
            0x2E => "zone mesh (MMB)",
            0x2F => "light and weather",
            0x30 => "menu",
            ELEMENT => "pictures of the interface",
            0x36 => "doors and zone lines (RID)",
            0x3D => "sound",
            0x3E => "points",
            _ => "unknown",
        }
    }
}

/// All chunks. They have to fill the file to its last byte.
pub fn read(b: &[u8]) -> Result<Vec<Chunk>> {
    let (mut at, mut out) = (0, Vec::new());
    while at < b.len() {
        if at + HEAD > b.len() {
            return Err("no DAT of chunks: it ends inside a chunk's header".into());
        }
        let word = u32_at(b, at + 4);
        let len = (word >> 7 & SIZE) as usize * UNIT;
        if len < HEAD || at + len > b.len() {
            let left = b.len() - at;
            return Err(format!("no DAT of chunks: the one at byte {at} has {len} bytes, and {left} are left"));
        }
        let letters = String::from_utf8_lossy(&b[at..at + 4]).trim_end_matches('\0').to_string();
        out.push(Chunk { letters, kind: word & 0x7F, all: at..at + len });
        at += len;
    }
    Ok(out)
}

/// The file with another content in one of its chunks. The other chunks stay as they are.
pub fn replace(b: &[u8], chunk: &Chunk, content: &[u8]) -> Result<Vec<u8>> {
    let len = (HEAD + content.len()).next_multiple_of(UNIT);
    let units = u32::try_from(len / UNIT).ok().filter(|&u| u <= SIZE);
    let units = units.ok_or(format!("{} bytes do not fit into a chunk", content.len()))?;
    let mut new = b[chunk.all.start..chunk.all.start + HEAD].to_vec();
    let word = u32_at(&new, 4) & !(SIZE << 7) | units << 7;
    new[4..8].copy_from_slice(&word.to_le_bytes());
    new.extend(content);
    new.resize(len, 0);
    Ok([&b[..chunk.all.start], &new, &b[chunk.all.end..]].concat())
}
