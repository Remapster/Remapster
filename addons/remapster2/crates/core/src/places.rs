//! A layout, `data/layouts/<name>.toml`: what there is and where. The file explains its own values. How it looks is in `skin`.
//!
//! What a layout leaves out is as in the default one, but for the widgets: one that is left out is not there.
use crate::{
    read::{Mistake, Names, Reader, Section, find, listed, number},
    state::{Chord, Key, Layer, Layers},
};
use toml::de::DeValue;

pub const DEFAULT: &str = include_str!("../../../data/layouts/default.toml");

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Places {
    pub minimap: Minimap,
    pub zoom: Zoom,
    pub full: Full,
    pub layers: Shown,
    pub menu: Menu,
    /// In the order of `Widget`. `None`: this layout does not have it.
    pub widgets: [Option<Spot>; Widget::ALL.len()],
    /// The maps lie on old paper, not on a flat colour.
    pub paper: bool,
    /// Tracking ends when the dot of the tracked one shows. Not in a layout: it changes what is sent to the server.
    pub tracking_continuity: bool,
}

#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Minimap {
    pub corner: Edge,
    pub offset: [f32; 2],
    pub size: f32,
    pub shape: Shape,
    pub turns: bool,
    pub locked: bool,
    /// Over the game's menus.
    pub over: bool,
    /// Whether it is as strong as `faded` while the mouse is elsewhere.
    pub fades: bool,
    pub faded: f32,
}

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Shape {
    #[default]
    Circle,
    Square,
}

pub const SHAPES: &Names<Shape> = &[("circle", Shape::Circle), ("square", Shape::Square)];

/// What a zone is, as the map pack says it.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ZoneKind {
    City,
    World,
    Dungeon,
    Battlefield,
}

pub const ZONE_KINDS: &Names<ZoneKind> = &[
    ("city", ZoneKind::City),
    ("world", ZoneKind::World),
    ("dungeon", ZoneKind::Dungeon),
    ("battlefield", ZoneKind::Battlefield),
];

/// The minimap's.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Zoom {
    pub min: f32,
    pub max: f32,
    /// In the order of `ZoneKind`.
    pub start: [f32; 4],
}

#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Full {
    pub open: Option<Chord>,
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

/// The layers that show at the start.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Shown {
    pub minimap: Layers,
    pub full: Layers,
}

/// Which entries the menu of the full map has for each thing that can be clicked, in their order, and always at its end.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Menu {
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
pub enum Widget {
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

impl Widget {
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

pub const EDGES: &Names<Edge> = &[
    ("top-left", edge(-1, -1)),
    ("top", edge(0, -1)),
    ("top-right", edge(1, -1)),
    ("right", edge(1, 0)),
    ("bottom-right", edge(1, 1)),
    ("bottom", edge(0, 1)),
    ("bottom-left", edge(-1, 1)),
    ("left", edge(-1, 0)),
];
const CORNERS: &Names<Edge> = &[
    ("top-left", edge(-1, -1)),
    ("top-right", edge(1, -1)),
    ("bottom-right", edge(1, 1)),
    ("bottom-left", edge(-1, 1)),
];
const SIDES: &Names<bool> = &[("left", false), ("right", true)];
/// By their place in `Full::ruler`.
const RULERS: &Names<usize> = &[("left", 0), ("top", 1), ("right", 2), ("bottom", 3)];
const ENDS: &Names<bool> = &[("top", false), ("bottom", true)];

impl Edge {
    pub fn name(self) -> &'static str {
        EDGES.iter().find(|(_, e)| *e == self).map_or("top-left", |(name, _)| name)
    }
}

/// How far from its corner the minimap can be, on a screen 1080 high.
pub const FAR: f32 = 4000.0;
pub const SIZES: std::ops::RangeInclusive<f32> = 60.0..=600.0;
pub const ZOOMS: std::ops::RangeInclusive<f32> = 0.1..=64.0;

impl Places {
    /// The layout that we ship, from the file as it was when this was built.
    pub fn standard() -> Self {
        let mut places = Self::default();
        places.read(DEFAULT);
        places
    }

    /// Takes over what is right. Gives the mistakes, and the names of what is not in the file.
    pub fn read(&mut self, text: &str) -> (Vec<Mistake>, Vec<String>) {
        let mut r = Reader::new(text);
        if !r.unreadable() {
            self.widgets = Default::default();
        }
        r.section("minimap", |s| {
            let m = &mut self.minimap;
            s.one("corner", EDGES, &mut m.corner);
            s.pair("offset", -FAR..=FAR, &mut m.offset);
            s.number("size", SIZES, &mut m.size);
            s.one("shape", SHAPES, &mut m.shape);
            s.flag("turns", &mut m.turns);
            s.flag("locked", &mut m.locked);
            s.flag("over-menus", &mut m.over);
            s.flag("fades", &mut m.fades);
            s.number("faded", 0.1..=1.0, &mut m.faded);
        });
        r.section("widgets", |s| {
            for ((name, _), widget) in Widget::ALL.into_iter().zip(&mut self.widgets) {
                let mut spot = Spot { at: Place::Rim(0.0), shift: [0.0; 2], show: true };
                s.value(name, &mut spot, spot_from);
                // One with a mistake is there too, at the top.
                if s.has(name) {
                    *widget = Some(spot);
                }
            }
        });
        r.section("zoom", |s| {
            let zoom = &mut self.zoom;
            s.number("min", ZOOMS, &mut zoom.min);
            s.number("max", ZOOMS, &mut zoom.max);
            if zoom.min > zoom.max {
                s.wrong_as_whole("\"min\" has to be smaller than \"max\"");
                (zoom.min, zoom.max) = (zoom.max, zoom.min);
            }
            for ((name, _), start) in ZONE_KINDS.iter().zip(&mut zoom.start) {
                s.number(name, zoom.min..=zoom.max, start);
                *start = start.clamp(zoom.min, zoom.max);
            }
        });
        r.section("maps", |s| s.flag("paper", &mut self.paper));
        r.section("full", |s| {
            let full = &mut self.full;
            s.value("open", &mut full.open, chord);
            s.number("margin", 0.0..=300.0, &mut full.margin);
            s.one("header", ENDS, &mut full.header_below);
            s.one("strip", SIDES, &mut full.strip_right);
            s.one("controls", CORNERS, &mut full.controls);
            let mut sides: Vec<_> = (0..4).filter(|n| full.ruler[*n]).collect();
            s.many("ruler", RULERS, &mut sides);
            full.ruler = [0, 1, 2, 3].map(|n| sides.contains(&n));
        });
        r.section("layers", |s| {
            layers(s, "minimap", &mut self.layers.minimap);
            layers(s, "full", &mut self.layers.full);
        });
        r.section("menu", |s| {
            let own: [(_, &Names<Entry>, _); 6] = [
                ("map", &[("add-pin", Entry::AddPin)], &mut self.menu.map),
                ("exit", &[("open", Entry::Open)], &mut self.menu.exit),
                ("marker", &[("details", Entry::Details), ("hide", Entry::Hide)], &mut self.menu.marker),
                ("dot", &[("watch", Entry::Watch)], &mut self.menu.dot),
                ("pin", &[("edit-pin", Entry::EditPin), ("delete-pin", Entry::DeletePin)], &mut self.menu.pin),
                ("always", &[], &mut self.menu.always),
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
        });
        r.end()
    }

    /// Where a widget sits, if it shows.
    pub fn spot(&self, widget: Widget) -> Option<Spot> {
        self.widgets[widget as usize].filter(|spot| spot.show)
    }
}

/// In a list of layers: the pins are off.
pub const NO_PINS: &str = "no-pins";

/// `to` is what shows. A list from before there were pins says nothing about them, and they show.
pub fn layers(s: &mut Section, key: &'static str, to: &mut Layers) {
    let names: Vec<_> = Layer::ALL.map(|l| (l.name(), Some(l))).into_iter().chain([(NO_PINS, None)]).collect();
    let mut all = Vec::new();
    let before = s.mistakes();
    s.many(key, &names, &mut all);
    if s.has(key) && s.mistakes() == before {
        let pins = (!all.contains(&None)).then_some(Layer::Pins);
        *to = all.into_iter().flatten().filter(|l| *l != Layer::Pins).chain(pins).collect();
    }
}

/// A place, "off", or { at, shift, show }.
fn spot_from(value: &DeValue) -> Result<Spot, String> {
    let needs = || {
        format!(
            "an angle from -360 to 360, or in quotes a corner or an edge: {}. To move it from there or to hide it: \
             {{ at = \"top-left\", shift = [0, 30], show = false }}",
            listed(EDGES)
        )
    };
    let mut spot = Spot { at: Place::Rim(0.0), shift: [0.0; 2], show: true };
    let Some(table) = value.as_table() else {
        spot.at = place(value).ok_or_else(needs)?;
        return Ok(spot);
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
    if placed { Ok(spot) } else { Err(needs()) }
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

/// Such as "alt+m"; "" is none.
pub fn chord(value: &DeValue) -> Result<Option<Chord>, String> {
    let needs = || {
        "a key in quotes: a letter, a digit or f1 to f12, and before it any of ctrl+, alt+ and shift+, such as \"alt+m\". \
         \"\" is no key"
            .to_string()
    };
    let text = value.as_str().ok_or_else(needs)?;
    if text.is_empty() {
        return Ok(None);
    }
    let lower = text.to_ascii_lowercase();
    let mut parts = lower.split('+').map(str::trim).rev();
    let key = parts.next().and_then(|name| match name.as_bytes() {
        [c] if c.is_ascii_alphanumeric() => Some(Key::Letter(c.to_ascii_uppercase())),
        // `parse` alone would also take f+1 and f01.
        [b'f', b'1'..=b'9', ..] => name[1..].parse().ok().filter(|n| *n <= 12).map(Key::F),
        _ => None,
    });
    let mut chord = Chord { ctrl: false, alt: false, shift: false, key: key.ok_or_else(needs)? };
    for name in parts {
        let down = match name {
            "ctrl" => &mut chord.ctrl,
            "alt" => &mut chord.alt,
            "shift" => &mut chord.shift,
            _ => return Err(needs()),
        };
        if std::mem::replace(down, true) {
            return Err(needs());
        }
    }
    Ok(Some(chord))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_layout_we_ship_has_every_value() {
        let mut places = Places::default();
        assert_eq!(places.read(DEFAULT), (vec![], vec![]));
        assert!(places.widgets.iter().all(Option::is_some));
        assert_eq!(places.spot(Widget::ZoomIn).unwrap().at, Place::Rim(315.0));
    }

    #[test]
    fn a_mistake_names_its_line() {
        // The start of the line to change, what it becomes, and words that the message has.
        for (at, new, says) in [
            ("size =", "size = 9000", "from 60 to 600, such as size = 260"),
            ("corner =", "corner = \"up\"", "top-left, top, top-right"),
            ("shape =", "shape = \"star\"", "circle, square"),
            ("offset =", "offset = [0, 5000]", "two numbers from -4000 to 4000"),
            ("zoom-in =", "zoom-in = true", "an angle from -360 to 360"),
            ("lock =", "lock = \"rim\"", "a corner or an edge"),
            ("lock =", "lock = { at = 3, move = 4 }", "show = false }"),
            ("lock =", "lock = { show = false }", "show = false }"),
            ("city =", "city = 100", "a number from 0.71 to 16"),
            ("map =", "map = [\"open\"]", "centre, copy"),
            ("dot =", "dot = [\"watch\", \"watch\"]", "only once"),
            ("open =", "open = \"alt+mm\"", "such as \"alt+m\""),
            ("controls =", "controls = \"top\"", "top-left, top-right, bottom-right, bottom-left"),
            ("ruler =", "ruler = [\"up\"]", "left, top, right, bottom"),
            ("ruler =", "ruler = true", "a list such as ruler = [\"left\"]"),
        ] {
            let i = DEFAULT.lines().position(|l| l.starts_with(at)).unwrap();
            let bad: Vec<_> = DEFAULT.lines().enumerate().map(|(n, l)| if n == i { new } else { l }).collect();
            let (mistakes, _) = Places::standard().read(&bad.join("\n"));
            assert!(mistakes.len() == 1 && mistakes[0].line == i + 1, "{new}: {mistakes:?}");
            assert!(mistakes[0].says.contains(says), "{new}: {}", mistakes[0].says);
        }
        let turned = DEFAULT.replace("min = 0.71", "min = 20").replace("max = 16", "max = 10");
        assert!(Places::standard().read(&turned).0[0].says.contains("smaller"));
    }

    #[test]
    fn a_widget_that_is_left_out_is_not_there() {
        let mut places = Places::standard();
        places.read("[widgets]\nlock = { at = \"left\", shift = [1, -2] }\n");
        assert_eq!(places.widgets.iter().flatten().count(), 1);
        let left = Place::Edge(Edge { x: -1, y: 0 });
        assert_eq!(places.spot(Widget::Lock), Some(Spot { at: left, shift: [1.0, -2.0], show: true }));
        assert_eq!(places.minimap, Places::standard().minimap);
    }

    #[test]
    fn the_ruler_has_the_sides_of_the_list_and_all_in_an_older_file() {
        for (text, sides) in [
            ("[full]\nmargin = 9", [true; 4]),
            ("[full]\nruler = []", [false; 4]),
            ("[full]\nruler = [\"bottom\", \"left\"]", [true, false, false, true]),
        ] {
            let mut places = Places::standard();
            assert!(places.read(text).0.is_empty());
            assert_eq!(places.full.ruler, sides);
        }
    }

    #[test]
    fn keys_by_name() {
        let key = |s: &str| chord(&DeValue::String(s.into())).ok().flatten().map(|k| (k.ctrl, k.alt, k.shift, k.key));
        assert_eq!(key("alt+m"), Some((false, true, false, Key::Letter(b'M'))));
        assert_eq!(key("Shift + Ctrl + F12"), Some((true, false, true, Key::F(12))));
        assert_eq!(key("0"), Some((false, false, false, Key::Letter(b'0'))));
        for wrong in
            ["", "f0", "f13", "f+1", "f01", "alt", "alt+", "+m", "alt+alt+m", "win+m", "m+alt", "\u{e4}", "ctrl+f999"]
        {
            assert_eq!(key(wrong), None, "{wrong}");
        }
    }
}
