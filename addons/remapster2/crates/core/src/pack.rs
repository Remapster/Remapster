//! The map pack, as `tools/addon/pack.py` writes it.
//!
//! ```text
//! maps/index.json.zst     Index
//! maps/245-0.svg.zst      the map, from `mg compose-addon`
//! maps/245-0.json.zst     MapData
//! maps/paper-default.jpg.zst  the paper of a tone
//! maps/SHA256SUMS
//! ```
//! Every file is one zstd frame with its checksum, so a damaged file is found when it is unpacked.
//! Map places are map units: 0 to 512 across the map, x right, y down.
use crate::{
    read::Colour,
    state::{Layer, Name},
};
use serde::Deserialize;
use std::collections::BTreeMap;

pub const FORMAT: u32 = 3;
/// The width and height of a map in map units.
pub const UNITS: f32 = 512.0;
pub const SHEET: Bounds = [0.0, 0.0, UNITS, UNITS];

#[derive(Clone, Debug, Default, Deserialize, PartialEq)]
pub struct Index {
    pub format: u32,
    pub zones: BTreeMap<u16, Zone>,
    /// Of every zone that has a name in the repository, also those without a map here: exits lead to them.
    pub names: BTreeMap<u16, String>,
    /// How the kinds of `Marker` and `Exit` look, from `data/markers.toml`. Every marker's kind is here, and those of exits that
    /// are no ordinary way to walk.
    #[serde(default)]
    pub kinds: BTreeMap<String, Kind>,
    /// By the name that zones have. A pack from before has none, and its maps no paper.
    #[serde(default, rename = "themes")]
    pub tones: BTreeMap<String, Tone>,
    /// Of every zone that has another tone than the normal one, with or without a map.
    #[serde(default, rename = "zone_themes")]
    pub zone_tones: BTreeMap<u16, String>,
}

impl Index {
    /// Whether the game can mean this map. Of a zone without a map here nobody knows which it has, so each number counts.
    pub fn can_be(&self, zone: u16, map: u8) -> bool {
        self.zones.get(&zone).is_none_or(|z| z.maps.contains_key(&map))
    }
}

/// The paper that a zone's maps lie on, and how the colours of a normal map become those of the tone.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
pub struct Tone {
    /// The colour of the paper without its stains, on which the maps are drawn.
    #[serde(deserialize_with = "colour")]
    pub paper: Colour,
    /// A colour's new red, green and blue, from 0 to 1, are its old ones times the first three, plus the fourth.
    pub tint: Option<[[f32; 4]; 3]>,
}

fn colour<'de, D: serde::Deserializer<'de>>(from: D) -> Result<Colour, D::Error> {
    let text = String::deserialize(from)?;
    Colour::new(&text).ok_or_else(|| serde::de::Error::custom("no colour"))
}

impl Tone {
    pub const NORMAL: &str = "default";

    pub fn change(&self, colour: Colour) -> Colour {
        let Some(tint) = self.tint else { return colour };
        let [r, g, b, a] = colour.0;
        let old = [r, g, b].map(|c| f32::from(c) / 255.0);
        let [r, g, b] = tint.map(|[r, g, b, more]| {
            ((r * old[0] + g * old[1] + b * old[2] + more).clamp(0.0, 1.0) * 255.0).round() as u8
        });
        Colour([r, g, b, a])
    }
}

impl Index {
    /// Of a zone, whether it has a map or not. `None` in a pack from before there were tones.
    pub fn tone(&self, zone: u16) -> Option<(Name, Tone)> {
        let name = self.zone_tones.get(&zone).map_or(Tone::NORMAL, |name| name);
        self.tones.get(name).map(|tone| (Name::new(name), *tone))
    }
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Kind {
    /// A file in the folder icons of a theme, without its ending.
    pub icon: String,
    pub layer: MarkerLayer,
    /// What the tooltip says.
    pub name: String,
    /// The point of its picture that stands on its place, from the left and from the top, as a share of its size.
    #[serde(default = "middle")]
    pub anchor: [f32; 2],
}

fn middle() -> [f32; 2] {
    [0.5; 2]
}

/// The switch that shows and hides a marker, one of the first two of `state::Layer`.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "lowercase")]
pub enum MarkerLayer {
    Travel,
    Shops,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Zone {
    /// city, world, dungeon or battlefield.
    #[serde(rename = "type")]
    pub kind: String,
    /// By the game's number of the map. Only maps that can be drawn are here.
    pub maps: BTreeMap<u8, Map>,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Map {
    /// The files' name without its ending, such as `245-0`. Maps that look the same share one.
    pub file: String,
    /// `None`: shown as "Map 3".
    pub name: Option<String>,
    /// u = scale * east - off_x, v = -scale * north - off_y.
    pub scale: f32,
    pub off_x: f32,
    pub off_y: f32,
    /// The part of the sheet that has the floor, the names and the exits, in map units. `None`: not known.
    #[serde(rename = "box")]
    pub drawn: Option<Bounds>,
}

/// Left, top, right, bottom.
pub type Bounds = [f32; 4];

#[derive(Clone, Debug, Default, Deserialize, PartialEq)]
pub struct MapData {
    pub format: u32,
    pub labels: Vec<Label>,
    pub leaders: Vec<Leader>,
    pub exits: Vec<Exit>,
    pub markers: Vec<Marker>,
    /// The drawn walls near the places whose names have a leader, as lines. A pack from before has none.
    #[serde(default)]
    pub walls: Vec<Vec<[f32; 2]>>,
}

/// As `mg compose-addon` writes it.
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Label {
    pub id: String,
    pub class: String,
    /// SVG's text-anchor: start, middle or end.
    pub anchor: String,
    /// Degrees, about the first line's place.
    pub rotate: f32,
    pub opacity: f32,
    pub on_tint: bool,
    pub style: BTreeMap<String, String>,
    pub lines: Vec<Line>,
    /// The higher one stays when two overlap.
    pub priority: u8,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Line {
    pub text: String,
    pub x: f32,
    pub y: f32,
    #[serde(rename = "font-size")]
    pub font_size: Option<String>,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Leader {
    pub label: String,
    pub points: Vec<[f32; 2]>,
    pub colour: String,
    pub opacity: f32,
    pub width: f32,
    pub start: Option<LeaderStart>,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct LeaderStart {
    pub r: Option<f32>,
    pub points: Option<Vec<[f32; 2]>>,
    pub colour: String,
    pub opacity: f32,
    pub width: Option<f32>,
}

/// A way to another map.
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Exit {
    /// The label that stands for it, when it has one.
    pub label: Option<String>,
    /// What it is, when no label stands for it: a key of `Index::kinds` such as `maw_past_left`, or else an ordinary way such as
    /// `zone`, `map_a`, `drop_b` or `land_b`.
    pub kind: Option<String>,
    pub x: f32,
    pub y: f32,
    pub zone: u16,
    /// `None`: not known which map of the zone it leads to.
    pub map: Option<u8>,
    /// The arrow that the map has beside its name: where it starts, and its tip.
    #[serde(default)]
    pub arrow: Option<[[f32; 2]; 2]>,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Marker {
    /// A key of `Index::kinds`, such as `homepoint_1`.
    pub kind: String,
    pub x: f32,
    pub y: f32,
}

impl From<MarkerLayer> for Layer {
    fn from(layer: MarkerLayer) -> Self {
        match layer {
            MarkerLayer::Travel => Self::Travel,
            MarkerLayer::Shops => Self::Shops,
        }
    }
}

impl Exit {
    /// The picture that stands for it when it has none of its own: an arrow for a way to walk or a boat, else a spiral for
    /// something that takes one there from the middle of the map.
    pub fn walks(&self) -> bool {
        let starts = |kind: &str| ["zone", "map", "land", "drop", "ferry"].iter().any(|start| kind.starts_with(start));
        self.kind.as_deref().is_none_or(starts)
    }
}

impl Map {
    /// Map units of a place in the world.
    pub fn units(&self, at: crate::state::World) -> [f32; 2] {
        [self.scale * at.east - self.off_x, -self.scale * at.north - self.off_y]
    }

    /// The other way round: to the east and to the north.
    pub fn world(&self, [u, v]: [f32; 2]) -> [f32; 2] {
        [(u + self.off_x) / self.scale, -(v + self.off_y) / self.scale]
    }

    /// As `units`, but `None` for what is farther than any map reaches, or no number at all.
    pub fn place(&self, at: crate::state::World) -> Option<[f32; 2]> {
        Some(self.units(at)).filter(|at| at.iter().all(|v| v.abs() < 1e5))
    }
}
