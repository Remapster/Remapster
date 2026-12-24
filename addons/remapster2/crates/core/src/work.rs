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
/// `version` tells them apart. Version 0 asks for nothing.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct ArtRequest {
    pub version: u32,
    /// Style rules for the icons, the text, the mask and the frame: this is how a skin colours them.
    pub css: String,
    pub items: Vec<Art>,
    /// Whole SVG documents, drawn at their own size in pixels from the top left corner. When a side is not a power of two, the
    /// picture that comes back is larger and empty there.
    pub mask: String,
    pub frame: String,
}

/// Where item `n` of the request is on the sheet, in pixels. Width and height 0: there is nothing to see, such as a space, or
/// it could not be drawn, or the largest sheet has no room for it: then the last items of the request are missing, which have an
/// advance of 0 too.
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
    /// The names of the map that the full map shows; also drawn on a sheet. Its mask and frame are empty. Version 0 asks for
    /// nothing.
    pub labels: Arc<ArtRequest>,
    /// Find out whether this map can be drawn. `None`: none needed.
    pub map: Option<MapId>,
    /// Send this map's data. `None`: none needed, or it is there. The thread sends it once and then not again until another map
    /// or none was wanted, so the core keeps the last one that came, even when it shows another map by then.
    pub data: Option<MapId>,
    /// Most important first. What is not here any more is not wanted any more.
    pub tiles: Vec<TileKey>,
    /// How many `Done::Tile` the core has taken in since it began. A tile that is listed here but was sent after that number is
    /// still on its way; one that had arrived by then is lost, by a device reset or because its place was needed, and is drawn
    /// again. So the core must count every tile, also one it throws away, and a new count is a new `Wanted`.
    pub received: u64,
}

#[derive(Clone, Debug)]
pub enum Done {
    /// Once, at the start. `format` is 0 when the index is missing, damaged or of another format.
    Index(Arc<pack::Index>),
    Art {
        version: u32,
        sheet: Pixels,
        places: Vec<Place>,
        mask: Pixels,
        frame: Pixels,
    },
    Labels {
        version: u32,
        sheet: Pixels,
        places: Vec<Place>,
    },
    /// Empty when the file is missing or damaged: the map can still be shown.
    Data(MapId, Arc<pack::MapData>),
    Tile {
        key: TileKey,
        pixels: Pixels,
    },
    /// This map cannot be drawn: missing, damaged or too large. Never asked for again until the pack changes.
    NoMap(MapId),
}
