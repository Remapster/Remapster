//! What the core asks of the tile thread, and what comes back. The thread does everything slow: files, unpacking, drawing.
use crate::{
    draw::Pixels,
    map_look::{Looks, MapLook, Tone},
    pack,
    pins::{Change, Pin},
    settings::{Choice, Settings},
    state::Name,
    theme::Theme,
    widget::{PerWidget, Widget},
    words::Words,
};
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
    /// The number of one of `Wanted::looks`.
    pub look: u32,
    /// With the hand-drawn way of the map over it.
    pub route: bool,
}

/// A small picture for the sheet.
#[derive(Clone, Debug, PartialEq)]
pub enum Art {
    /// The widget has no use for this one. It keeps its number.
    None,
    /// `icons/<name>.svg`, drawn `size` pixels wide and high. `on_map`: in the colours of what lies on the maps.
    Icon { name: String, size: u32, on_map: bool },
    /// Of what moves on the maps: `icons/<name>.svg`, drawn as an icon on the maps, but only the part of it that is not empty.
    Moving { name: String, size: u32 },
    /// The picture of a marker: `icons/<name>.svg`, drawn as an icon is, or `icons/<name>.png`, pixel for pixel. A large PNG is
    /// drawn at half its size, unless `whole`. `scale`: what a PNG is drawn at by that size; `size` has it already. `plate`: what lies
    /// under it, and how large that is by the longer side of the picture.
    Marker { name: String, size: u32, whole: bool, scale: f32, plate: Option<(String, f32)> },
    /// One line of text, `size` pixels high (font size). `style` is SVG attributes, such as `font-weight="600"`.
    Text { text: String, size: f32, style: String },
    /// The symbol of a pin, `size` pixels wide and high. `css`: the rules for its colour. With a number, which is one of the
    /// pictures `pin-number-1` to `pin-number-9`, it is cut away around that.
    Pin { symbol: String, css: String, number: u8, size: u32 },
}

/// Everything drawn at screen size besides tiles. A new one when the size or the look changes, or when its textures are lost;
/// `version` tells them apart. Version 0 asks for nothing.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct ArtRequest {
    pub version: u32,
    /// Whose pictures and fonts it is drawn with.
    pub widget: Widget,
    /// `Files::pictures` of that: another number when a picture or a font changed.
    pub files: u32,
    /// The kind of zone whose own pictures go over the others. The normal one when the theme has none for it.
    pub tone: Tone,
    /// It is for both widgets that show the maps. When it does not fit on one sheet, each of them gets one of its own.
    pub joined: bool,
    /// Style rules for the icons, the text, the mask and the frame: this is how a theme colours them.
    pub css: String,
    /// The same for what lies on the maps: some icons, all markers and pins.
    pub map_css: String,
    pub items: Vec<Art>,
    /// Whole SVG documents, drawn at their own size in pixels from the top left corner. When a side is not a power of two, the
    /// picture that comes back is larger and empty there. Empty: none is needed.
    pub mask: String,
    pub frame: String,
    /// Drawn over the frame: a picture of the theme, and how many pixels of it from the top left corner it fills.
    pub over_frame: Option<(String, u32)>,
}

impl ArtRequest {
    /// Whether it asks for the same.
    pub fn same(&self, other: &Self) -> bool {
        self.looks() == other.looks() && self.items == other.items
    }

    fn looks(&self) -> (u32, Tone, &str, &str) {
        (self.files, self.tone, &self.css, &self.map_css)
    }

    /// Takes over the pictures of another request, which asks for nothing then. False when both do not fit on one sheet, as one
    /// of the pictures is to look different.
    pub fn join(&mut self, other: &mut Self) -> bool {
        let fit = |(a, b): (&Art, &Art)| a == b || *a == Art::None || *b == Art::None;
        let fits = self.looks() == other.looks()
            && self.items.len() == other.items.len()
            && self.items.iter().zip(&other.items).all(fit);
        if fits {
            for (to, from) in
                self.items.iter_mut().zip(std::mem::take(&mut other.items)).filter(|(to, _)| **to == Art::None)
            {
                *to = from;
            }
            *other = Self { version: other.version, widget: other.widget, ..Self::default() };
            self.joined = true;
        }
        fits
    }
}

/// A player's settings as they are now, for the tile thread to keep.
#[derive(Clone, Debug, Default)]
pub struct Keep {
    /// Another number for each change. 0: nobody changed anything yet.
    pub version: u32,
    /// The character that `own` is of.
    pub who: Name,
    pub own: Settings,
    /// Of all characters.
    pub shared: Settings,
    /// One more each time that somebody went back to the start: the file as it was is kept beside the new one.
    pub resets: u32,
    /// `Files::read` when this was made. By another one the file says something else by now, and that counts.
    pub read: [u32; 2],
}

/// What the files say that people write.
#[derive(Clone, Debug, Default)]
pub struct Files {
    pub worn: PerWidget<Worn>,
    pub words: Arc<Words>,
    /// All packs that there are, in their order. Ours is the first.
    pub packs: Arc<[Pack]>,
    /// The settings that were read just now: of all characters, and of one of them.
    pub shared: Option<Settings>,
    pub own: Option<(Name, Settings)>,
    /// How often each of the two was read from its file.
    pub read: [u32; 2],
    /// There was no file of ours at all: a new player.
    pub first_start: bool,
}

/// The theme of a widget.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Worn {
    pub of: Choice,
    /// With the colours of the maps of a zone with the normal ones.
    pub theme: Arc<Theme>,
    /// How the maps look in it.
    pub looks: Arc<Looks>,
    /// Another number when one of its pictures or fonts changed. Two widgets have the same one when theirs are the same.
    pub pictures: u32,
    /// The kinds of zones that it has pictures of their own for, in the order of `Tone`.
    pub tones: [bool; Tone::ALL.len()],
}

impl Worn {
    /// The kind of zone whose pictures it uses on the maps of this one.
    pub fn drawn_in(&self, tone: Tone) -> Tone {
        if self.tones[tone as usize] { tone } else { Tone::Normal }
    }
}

/// A theme pack that can be chosen.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Pack {
    /// As their folder and their file write them.
    pub package: Name,
    pub name: Name,
    /// Whether it has a theme for each of them, itself or through its base.
    pub has: PerWidget<bool>,
}

impl Pack {
    pub fn choice(&self) -> Choice {
        Choice::new(self.package, self.name)
    }
}

/// Where item `n` of the request is on the sheet, in pixels. Width and height 0: there is nothing to see, such as a space, or
/// it could not be drawn, or the largest sheet has no room for it: then the last items of the request are missing, which have an
/// advance of 0 too.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct OnSheet {
    pub x: u32,
    pub y: u32,
    pub w: u32,
    pub h: u32,
    /// Text only: from the start of the line on its base line to the picture's top left corner, and the width to the next
    /// text on the same line. Of a marker: how far its plate goes beyond it on each side.
    /// Of `Art::Moving`: from its middle to the picture's top left corner.
    pub dx: f32,
    pub dy: f32,
    pub advance: f32,
}

/// The whole of what is wanted now; the thread looks at the newest one after each piece of work.
#[derive(Clone, Debug, Default)]
pub struct Wanted {
    pub art: PerWidget<Arc<ArtRequest>>,
    /// The widget that shows. What it needs comes first.
    pub front: Widget,
    /// The names of the map that the full map shows; also drawn on a sheet. Its mask and frame are empty. Version 0 asks for
    /// nothing.
    pub labels: Arc<ArtRequest>,
    /// The pictures of the pins, as with `labels`.
    pub pin_art: Arc<ArtRequest>,
    /// The pictures of what moves on the map that shows, as with `labels`.
    pub moving_art: Arc<ArtRequest>,
    /// What the player did with the pins, in its order, and is not known to be in the file. The same number with something else is the
    /// same change grown larger.
    pub pins: Arc<Vec<Change>>,
    /// How the tiles and the paper look that are asked for here, by their numbers.
    pub looks: Arc<Vec<(u32, MapLook)>>,
    pub paper: PaperRequest,
    /// Find out whether this map can be drawn. `None`: none needed.
    pub map: Option<MapId>,
    /// The player's character, empty before there is one: its settings are wanted.
    pub me: Name,
    /// See `Snapshot`: a theme can follow that.
    pub game_window: u8,
    /// What the player changed.
    pub keep: Arc<Keep>,
    /// Make a zip of this package. Another number for each time that somebody asks; 0 is nobody yet.
    pub zip: (u32, Name),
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

/// How many tiles the paper without a map has.
pub const PAPER_PARTS: u8 = 4;

/// The paper of a look, to be drawn where there is no tile. A new version when it is another one, or when the texture is lost.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct PaperRequest {
    pub version: u32,
    /// Its number. `None`: none needed.
    pub look: Option<u32>,
}

#[derive(Clone, Debug)]
pub enum Done {
    /// At the start, for another character, and whenever one of the files changed. Nothing shows before the first one.
    Files(Box<Files>),
    /// Nothing to hand on, but there is more to do, so do not rest. The core never sees it.
    More,
    /// A line for the player. The launcher part takes it; the core never sees it.
    Say(String),
    /// A line for the launcher's console: why something else is used than what was asked for. The core never sees it either.
    Console(String),
    /// A line for the log, for us. The core never sees it either.
    Log(String),
    /// Once, at the start. `format` is 0 when the index is missing, damaged or of another format.
    Index(Arc<pack::Index>),
    Art {
        widget: Widget,
        version: u32,
        sheet: Pixels,
        places: Vec<OnSheet>,
        /// How many of the pictures had no room on the largest sheet.
        left_out: usize,
        /// The mask and the frame, if they were asked for.
        around: Option<[Pixels; 2]>,
    },
    Labels {
        version: u32,
        sheet: Pixels,
        places: Vec<OnSheet>,
    },
    PinArt {
        version: u32,
        sheet: Pixels,
        places: Vec<OnSheet>,
    },
    MovingArt {
        version: u32,
        sheet: Pixels,
        places: Vec<OnSheet>,
    },
    /// All pins that the file has, at the start and whenever that changed, and which changes are among them: their number and what
    /// they made of the pin.
    Pins {
        pins: Vec<Pin>,
        applied: Vec<(u32, Option<Pin>)>,
        /// The file can be read, or there is none yet. If not, `pins` are the last ones that were read, and nothing can be written.
        good: bool,
    },
    /// One of the four tiles of level 1 of an empty map: the two above from the left, then those below. Never sent when the file
    /// is missing or damaged: then all paper is flat.
    Paper {
        version: u32,
        part: u8,
        pixels: Pixels,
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
