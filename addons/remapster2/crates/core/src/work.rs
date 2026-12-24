//! What the core asks of the tile thread, and what comes back. The thread does everything slow: files, unpacking, drawing.
use crate::{draw::Pixels, pack};
use std::sync::Arc;

/// A tile is 512 pixels: 510 of the map and a border of one pixel, which shows the map's next pixel, so that filtering never
/// shows a seam. At the map's edge the border repeats nothing: it is the map drawn past its edge, which is empty.
pub const TILE: u32 = 512;
pub const TILE_MAP: u32 = 510;
/// Level `n` is the map drawn `TILE_MAP << n` pixels wide, so it has `1 << n` tiles a side.
pub const LEVELS: u8 = 7;

#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct MapId {
    pub zone: u16,
    pub map: u8,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct TileKey {
    pub map: MapId,
    pub level: u8,
    pub x: u8,
    pub y: u8,
}

/// A small picture for the sheet.
#[derive(Clone, Debug, PartialEq)]
pub enum Art {
    /// `icons/<name>.svg`, drawn `size` pixels wide and high.
    Icon { name: String, size: u32 },
    /// One line of text, `size` pixels high (font size). `style` is SVG attributes, such as `font-weight="600"`.
    Text { text: String, size: f32, style: String },
}

/// Everything drawn at screen size besides tiles. A new one when the size or the skin changes, or when its textures are lost;
/// `version` tells them apart. Version 0 is empty: nothing is wanted yet.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct ArtRequest {
    pub version: u32,
    /// Style rules for the icons, the text, the mask and the frame: this is how a skin colours them.
    pub css: String,
    pub items: Vec<Art>,
    /// Whole SVG documents, drawn at their own size in pixels. Their sides are powers of two already.
    pub mask: String,
    pub frame: String,
}

/// Where item `n` of the request is on the sheet, in pixels.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Place {
    pub x: u32,
    pub y: u32,
    pub w: u32,
    pub h: u32,
    /// Text only: from the start of the line on its base line to the picture's top left corner, and the width to the next
    /// text on the same line.
    pub dx: f32,
    pub dy: f32,
    pub advance: f32,
}

/// The whole of what is wanted now; the thread looks at the newest one after each piece of work.
#[derive(Clone, Debug, Default)]
pub struct Wanted {
    pub art: Arc<ArtRequest>,
    /// Load this map's data. `None`: none needed.
    pub map: Option<MapId>,
    /// Most important first. What is not here any more is not wanted any more.
    pub tiles: Vec<TileKey>,
    /// How many `Done::Tile` the core had received when it wrote this. A tile of the list that the thread sent later than that
    /// is on its way; one it sent before is wanted once more, because its texture is gone.
    pub received: u64,
}

#[derive(Clone, Debug)]
pub enum Done {
    /// Once, at the start.
    Index(Arc<pack::Index>),
    Art {
        version: u32,
        sheet: Pixels,
        places: Vec<Place>,
        mask: Pixels,
        frame: Pixels,
    },
    Tile {
        key: TileKey,
        pixels: Pixels,
    },
    /// This map cannot be drawn: missing, damaged or too large. Never asked for again until the pack changes.
    NoMap(MapId),
}
