//! Where things are: how a theme arranges a widget, and what sits on the minimap. The theme's own files explain the values.
use crate::{
    read::{Choices, Section, find, listed, number},
    state::Layer,
};
use toml::de::DeValue;

/// Where the widget is and how its parts lie, in the section [place]. Each widget has only some of it: see `theme::ONLY`.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Arrangement {
    // Of the minimap and the compass: where they are at the start. A player who moves one keeps that, and the same goes for sizes.
    pub corner: Edge,
    pub offset: [f32; 2],
    // Of the minimap.
    pub size: f32,
    pub shape: Shape,
    // Of the compass.
    pub width: f32,
    pub height: f32,
    // Of the full map.
    /// From the screen's edges.
    pub margin: f32,
    /// The header is below the map, and the strip at its right.
    pub header_below: bool,
    pub strip_right: bool,
    /// Which edges of the map have the letters and numbers of its cells: left, top, right and bottom.
    pub ruler: [bool; 4],
    /// The corner of the map with the zoom and the way back to the player.
    pub controls: Edge,
}

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Shape {
    #[default]
    Circle,
    Square,
}

pub const SHAPES: &Choices<Shape> = &[("circle", Shape::Circle), ("square", Shape::Square)];

/// Which entries the menu of the full map has for each thing that can be clicked, in their order, and always at its end.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Entries {
    pub map: Vec<Entry>,
    pub exit: Vec<Entry>,
    pub marker: Vec<Entry>,
    pub dot: Vec<Entry>,
    pub pin: Vec<Entry>,
    pub always: Vec<Entry>,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Entry {
    Centre,
    Copy,
    Open,
    Details,
    Hide,
    Watch,
    AddPin,
    EditPin,
    DeletePin,
    Layer(Layer),
    Rotate,
    Lock,
    Settings,
}

/// What sits on the minimap.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Part {
    ZoomIn,
    ZoomOut,
    Layers,
    Lock,
    Full,
    Settings,
    /// Its place is where north is.
    North,
    Position,
    Clock,
    /// The day of the week and the moon.
    Day,
    Weather,
}

impl Part {
    pub const ALL: [(&'static str, Self); 11] = [
        ("zoom-in", Self::ZoomIn),
        ("zoom-out", Self::ZoomOut),
        ("layers", Self::Layers),
        ("lock", Self::Lock),
        ("full", Self::Full),
        ("settings", Self::Settings),
        ("north", Self::North),
        ("position", Self::Position),
        ("clock", Self::Clock),
        ("day", Self::Day),
        ("weather", Self::Weather),
    ];

    pub fn name(self) -> &'static str {
        Self::ALL[self as usize].0
    }
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Spot {
    pub at: Place,
    /// From there, right and down.
    pub shift: [f32; 2],
    pub show: bool,
}

/// Where something sits on a map view.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Place {
    /// On the rim, in degrees: 0 is up, growing clockwise.
    Rim(f32),
    /// Inside the square around the view.
    Edge(Edge),
}

/// A corner or the middle of an edge: -1 is left or top, 0 the middle, 1 right or bottom.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Edge {
    pub x: i8,
    pub y: i8,
}

const fn edge(x: i8, y: i8) -> Edge {
    Edge { x, y }
}

pub const EDGES: &Choices<Edge> = &[
    ("top-left", edge(-1, -1)),
    ("top", edge(0, -1)),
    ("top-right", edge(1, -1)),
    ("right", edge(1, 0)),
    ("bottom-right", edge(1, 1)),
    ("bottom", edge(0, 1)),
    ("bottom-left", edge(-1, 1)),
    ("left", edge(-1, 0)),
];
const CORNERS: &Choices<Edge> = &[
    ("top-left", edge(-1, -1)),
    ("top-right", edge(1, -1)),
    ("bottom-right", edge(1, 1)),
    ("bottom-left", edge(-1, 1)),
];
const SIDES: &Choices<bool> = &[("left", false), ("right", true)];
/// By their place in `Full::ruler`.
const RULERS: &Choices<usize> = &[("left", 0), ("top", 1), ("right", 2), ("bottom", 3)];
const ENDS: &Choices<bool> = &[("top", false), ("bottom", true)];

impl Edge {
    pub fn name(self) -> &'static str {
        EDGES.iter().find(|(_, e)| *e == self).map_or("top-left", |(name, _)| name)
    }
}

/// How far from its corner a widget can be, on a screen 1080 high.
pub const FAR: f32 = 4000.0;
pub const SIZES: std::ops::RangeInclusive<f32> = 60.0..=600.0;
/// Of the compass.
pub const WIDTHS: std::ops::RangeInclusive<f32> = 200.0..=1900.0;
pub const HEIGHTS: std::ops::RangeInclusive<f32> = 16.0..=80.0;

impl Arrangement {
    pub fn read(&mut self, s: &mut Section) {
        s.one("corner", EDGES, &mut self.corner);
        if s.has("corner") {
            self.offset = [0.0; 2]; // that of another corner says nothing here
        }
        s.pair("offset", -FAR..=FAR, &mut self.offset);
        s.number("size", SIZES, &mut self.size);
        s.one("shape", SHAPES, &mut self.shape);
        s.number("width", WIDTHS, &mut self.width);
        s.number("height", HEIGHTS, &mut self.height);
        s.number("margin", 0.0..=300.0, &mut self.margin);
        s.one("header", ENDS, &mut self.header_below);
        s.one("strip", SIDES, &mut self.strip_right);
        s.one("controls", CORNERS, &mut self.controls);
        let mut sides: Vec<_> = (0..4).filter(|n| self.ruler[*n]).collect();
        s.many("ruler", RULERS, &mut sides);
        self.ruler = [0, 1, 2, 3].map(|n| sides.contains(&n));
    }
}

impl Entries {
    pub fn read(&mut self, s: &mut Section) {
        let own: [(_, &Choices<Entry>, _); 6] = [
            ("map", &[("add-pin", Entry::AddPin)], &mut self.map),
            ("exit", &[("open", Entry::Open)], &mut self.exit),
            ("marker", &[("details", Entry::Details), ("hide", Entry::Hide)], &mut self.marker),
            ("dot", &[("watch", Entry::Watch)], &mut self.dot),
            ("pin", &[("edit-pin", Entry::EditPin), ("delete-pin", Entry::DeletePin)], &mut self.pin),
            ("always", &[], &mut self.always),
        ];
        for (key, own, to) in own {
            let anywhere = [
                ("centre", Entry::Centre),
                ("copy", Entry::Copy),
                ("rotate", Entry::Rotate),
                ("lock", Entry::Lock),
                ("settings", Entry::Settings),
            ];
            let layers = Layer::ALL.map(|l| (l.name(), Entry::Layer(l)));
            let all: Vec<_> = own.iter().copied().chain(anywhere).chain(layers).collect();
            s.many(key, &all, to);
        }
    }
}

/// A place, { at, shift, show }, or false: not there.
pub fn spot_from(value: &DeValue) -> Result<Option<Spot>, String> {
    let needs = || {
        format!(
            "an angle from -360 to 360, or in quotes a corner or an edge: {}. To move it from there or to hide it: \
             {{ at = \"top-left\", shift = [0, 30], show = false }}. false takes it away",
            listed(EDGES)
        )
    };
    if value.as_bool() == Some(false) {
        return Ok(None);
    }
    let mut spot = Spot { at: Place::Rim(0.0), shift: [0.0; 2], show: true };
    let Some(table) = value.as_table() else {
        spot.at = place(value).ok_or_else(needs)?;
        return Ok(Some(spot));
    };
    let mut placed = false;
    for (key, value) in table.iter() {
        let value = value.get_ref();
        match &**key.get_ref() {
            "at" => (spot.at, placed) = (place(value).ok_or_else(needs)?, true),
            "shift" => spot.shift = shift(value).ok_or_else(needs)?,
            "show" => spot.show = value.as_bool().ok_or_else(needs)?,
            _ => return Err(needs()),
        }
    }
    if placed { Ok(Some(spot)) } else { Err(needs()) }
}

pub fn place(value: &DeValue) -> Option<Place> {
    match value.as_str() {
        Some(name) => find(EDGES, name).map(Place::Edge),
        None => number(value).filter(|a| a.abs() <= 360.0).map(Place::Rim),
    }
}

pub fn shift(value: &DeValue) -> Option<[f32; 2]> {
    let [x, y] = &value.as_array()?[..] else { return None };
    let one = |v: &toml::Spanned<DeValue>| number(v.get_ref()).filter(|v| v.abs() <= 1000.0);
    Some([one(x)?, one(y)?])
}
