//! The names on the full map, their leader lines and the exits that can be clicked.
//!
//! A name keeps its size on the screen, so names that are apart on a large map run into each other on a small one. Which of
//! them show depends on the zoom alone and is worked out once: each has the zoom from which on it shows and stays.
//!
//! A name beside the place that it belongs to is away from it as on the map until the map has opened. Past that zoom it comes in
//! along its leader and then stays at a fixed distance, so that somebody who sees the place can read its name.
mod build;
mod draw;
mod place;
mod sprites;
#[cfg(test)]
mod tests;

use crate::{
    draw::{Argb, Rect},
    scale::Scale,
    state::{Action, Layer, Layers},
    theme::{Markers, NameSizes},
    work::Art,
};
pub use place::PICTURES_MEET;

const NEARBY: usize = 4;

/// The first pictures of the request, in this order.
const ICONS: [&str; 4] = ["label-line", "label-plate", "exit", "portal"];

const EXIT_ART: usize = 2;
const PORTAL_ART: usize = 3;

/// What is written on one map.
#[derive(Default)]
pub struct Labels {
    /// How many of the items have their place.
    placed: usize,
    scale: Scale,
    look: Sizes,
    markers: Markers,
    /// SVG attributes for the text of a tooltip.
    tips: String,
    /// The same with the colour of a text on a plate.
    on_ink: String,
    /// The colour of the lines from the names to their places.
    leader: Argb,
    /// Of all names, instead of the fonts of the map.
    font: Option<String>,
    /// The zoom at which this map opens, about, in pixels per map unit.
    opening: f32,
    art: Vec<Art>,
    /// The most important first.
    items: Vec<Item>,
    layers: Layers,
    /// Another number whenever the names may have other places.
    version: u32,
    /// The map's own, see `MapData`.
    walls: Vec<Vec<[f32; 2]>>,
    /// Where the picture that lines and dots are made of is on the sheet.
    line: Rect,
}

/// What the theme says, on a screen 1080 high.
#[derive(Clone, Copy, Default)]
struct Sizes {
    sizes: NameSizes,
    /// What a plate adds beside its text and above it.
    pad: [f32; 2],
    /// The text of a tooltip.
    tip: f32,
}

/// A name, or the icon of a marker or of an exit that has no name.
struct Item {
    /// The place on the map that it belongs to: what its leader points at, the exit, else where its text is.
    of: [f32; 2],
    /// The exit itself, which may be a little beside that.
    place: [f32; 2],
    /// For the name of an exit with an arrow on the map: the arrow's start and tip. `of` is then the tip.
    arrow: Option<[[f32; 2]; 2]>,
    /// How many pixels from the tip it is clear of the arrow, at any zoom.
    clear: f32,
    /// From there to where it hangs on the composed map, in map units: the end of its leader, else the middle of the text's
    /// height at the side where it is anchored. Everything else is in pixels from here.
    away: [f32; 2],
    /// How much of `away` there is on the screen.
    reach: Reach,
    /// Empty for an icon.
    lines: Vec<Line>,
    /// It is a name of the player's, whose lines are elsewhere.
    own: bool,
    /// Which part of the text is on `at`: 0 its left end, 1 its right end.
    anchor: f32,
    /// On the composed map the text is turned about `at` by this, in radians. Here it is upright, about the same middle.
    turned: f32,
    leader: Option<Leader>,
    exit: Option<Exit>,
    icon: usize,
    /// For the picture of a kind: the point of it that is on the place, see `pack::Kind`.
    stands: Option<[f32; 2]>,
    /// For an icon: what it is, or where it leads.
    tip: Option<Tip>,
    /// Shows only while this one does. A name always does.
    layer: Option<Layer>,

    // Known when the pictures are there.
    drawn: bool,
    /// The smallest zoom that shows it, in pixels per map unit.
    from: f32,
    /// What it covers, without its leader and its glow.
    covers: Rect,
    sprites: Vec<Sprite>,
    /// So many sprites at the start are the glow of its text.
    glows: usize,
    /// At how many of the `ZOOMS` it lies on a wall, for each of the `NEARBY` distances.
    on_walls: [Option<u8>; NEARBY],
}

/// How many pixels a map unit between a place and its name takes, by the zoom. As many as everywhere up to `to[0]`, and `near`
/// from `to[1]` on; between them it goes in a straight line, so that it can be worked out when two names touch.
#[derive(Clone, Copy)]
struct Reach {
    to: [f32; 2],
    near: f32,
}

struct Line {
    /// In the request.
    text: usize,
    glow: Option<usize>,
    size: f32,
    /// Where the base line begins or ends, or its middle.
    at: [f32; 2],
}

struct Leader {
    /// From the place that is named to the label, in map units away from that place.
    points: Vec<[f32; 2]>,
    half: f32,
    color: Argb,
    start: Option<(Start, Argb)>,
}

enum Start {
    /// Its radius.
    Dot(f32),
    /// Corners around the first point.
    Shape(Vec<[f32; 2]>),
}

struct Exit {
    does: Action,
    /// Its map is in the pack.
    known: bool,
}

/// An exit or a marker that was clicked.
pub struct Found {
    /// Its place, in map units.
    pub at: [f32; 2],
    /// What can be seen of it on the screen.
    pub covers: Rect,
    pub title: String,
    /// What a click on an exit does.
    pub does: Option<Action>,
    /// Shows it and hides it. A name on the map has none.
    pub layer: Option<Layer>,
}

/// What a name of the player's has to leave free besides the names of the map.
#[derive(Default)]
pub struct Free {
    items: Vec<Item>,
}

impl Free {
    /// This much around a place of the map, at every zoom.
    pub fn keep(&mut self, of: [f32; 2], covers: Rect) {
        self.items.push(Item { covers, from: 0.0, ..Item::new(of) });
    }
}

struct Tip {
    text: usize,
    covers: Rect,
    sprites: Vec<Sprite>,
}

/// A piece of the sheet, at whole pixels from its item's place.
#[derive(Clone, Copy)]
struct Sprite {
    at: Rect,
    part: Rect,
    color: Argb,
}

impl Labels {
    /// Another number whenever a name may have another place, also those of another map.
    pub fn version(&self) -> u32 {
        self.version
    }

    /// How many names and icons there are.
    pub fn count(&self) -> usize {
        self.items.len()
    }

    /// Whether this is an icon, and not a name.
    pub fn is_icon(&self, n: usize) -> bool {
        self.items[n].lines.is_empty()
    }
}

impl Item {
    fn new(of: [f32; 2]) -> Self {
        Self {
            of,
            place: of,
            arrow: None,
            clear: 0.0,
            away: [0.0; 2],
            reach: Reach::ALL,
            icon: EXIT_ART,
            stands: None,
            lines: Vec::new(),
            own: false,
            anchor: 0.5,
            turned: 0.0,
            leader: None,
            exit: None,
            tip: None,
            layer: None,
            drawn: false,
            from: f32::INFINITY,
            covers: Rect::default(),
            sprites: Vec::new(),
            glows: 0,
            on_walls: [None; NEARBY],
        }
    }

    /// It is a name, and not an icon.
    fn is_text(&self) -> bool {
        self.own || !self.lines.is_empty()
    }
}

fn faded(color: Argb, share: f32) -> Argb {
    Argb::from_be_bytes(color.to_be_bytes().map(|c| (f32::from(c) * share).round() as u8))
}
