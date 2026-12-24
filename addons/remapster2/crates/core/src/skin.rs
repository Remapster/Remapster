//! `data/skin.toml`: where the map is and how it looks. The file explains its own values.
use crate::{
    draw::Argb,
    state::{Chord, Key, Layer, Layers},
};
use serde::{Deserialize, Deserializer, de::Error};
use std::{collections::BTreeMap, fmt::Write};

#[derive(Clone, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Skin {
    pub minimap: Minimap,
    pub zoom: Zoom,
    pub full: Full,
    pub layers: Shown,
    pub menu: Menu,
    pub sizes: Sizes,
    pub places: Places,
    pub colours: Colours,
}

#[derive(Clone, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Minimap {
    pub corner: Edge,
    #[serde(deserialize_with = "offset")]
    pub offset: [f32; 2],
    #[serde(deserialize_with = "within::<_, 60, 600>")]
    pub size: f32,
    pub shape: Shape,
    #[serde(deserialize_with = "within::<_, 0, 300>")]
    pub radius: f32,
    pub turns: bool,
}

#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(rename_all = "kebab-case")]
pub enum Shape {
    Circle,
    Square,
}

#[derive(Clone, Copy, Debug, Deserialize)]
#[serde(deny_unknown_fields, try_from = "ZoomFile")]
pub struct Zoom {
    pub min: f32,
    pub max: f32,
    pub start: f32,
}

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct ZoomFile {
    min: f32,
    max: f32,
    start: f32,
}

impl TryFrom<ZoomFile> for Zoom {
    type Error = &'static str;
    fn try_from(ZoomFile { min, max, start }: ZoomFile) -> Result<Self, &'static str> {
        // Written so that nan fails too.
        let right = 0.1 <= min && min <= start && start <= max && max <= 64.0;
        if right { Ok(Self { min, max, start }) } else { Err("zoom needs 0.1 <= min <= start <= max <= 64") }
    }
}

#[derive(Clone, Copy, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Full {
    pub open: Option<Keys>,
}

/// The layers that show at the start.
#[derive(Clone, Copy, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Shown {
    #[serde(deserialize_with = "layers")]
    pub minimap: Layers,
    #[serde(deserialize_with = "layers")]
    pub full: Layers,
}

/// The menu of the full map: which entries it has for each thing that can be clicked, in their order, and always at its end.
#[derive(Clone, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Menu {
    #[serde(deserialize_with = "entries::<_, 0>")]
    pub map: Vec<Entry>,
    #[serde(deserialize_with = "entries::<_, 1>")]
    pub exit: Vec<Entry>,
    #[serde(deserialize_with = "entries::<_, 2>")]
    pub marker: Vec<Entry>,
    #[serde(deserialize_with = "entries::<_, 3>")]
    pub dot: Vec<Entry>,
    #[serde(deserialize_with = "entries::<_, 4>")]
    pub always: Vec<Entry>,
    #[serde(deserialize_with = "within::<_, 8, 28>")]
    pub text: f32,
    #[serde(deserialize_with = "within::<_, 16, 44>")]
    pub row: f32,
    #[serde(deserialize_with = "within::<_, 8, 40>")]
    pub icons: f32,
    choices: Choices,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Entry {
    Centre,
    Copy,
    Open,
    Details,
    Hide,
    Watch,
    Layer(Layer),
    Rotate,
    Lock,
}

/// What an entry is called: some have two texts.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Choice {
    Centre,
    Copy,
    Open,
    Details,
    HideTravel,
    HideShops,
    Watch,
    Unwatch,
    // In the order of `Layer`.
    Travel,
    Shops,
    Npcs,
    Monsters,
    Players,
    Party,
    Rotate,
    Lock,
}

/// A file in `data/icons`, without its ending, and a text.
#[derive(Clone, Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct ChoiceLook {
    pub icon: String,
    pub text: String,
}

/// In the order of `Choice`.
#[derive(Clone, Debug, Deserialize)]
#[serde(try_from = "BTreeMap<String, ChoiceLook>")]
struct Choices([ChoiceLook; Choice::ALL.len()]);

impl TryFrom<BTreeMap<String, ChoiceLook>> for Choices {
    type Error = String;
    fn try_from(mut all: BTreeMap<String, ChoiceLook>) -> Result<Self, String> {
        let mut looks = [const { ChoiceLook { icon: String::new(), text: String::new() } }; Choice::ALL.len()];
        for (choice, look) in Choice::ALL.into_iter().zip(&mut looks) {
            let name = choice.name();
            *look = all.remove(name).ok_or_else(|| format!("menu.choices has no \"{name}\""))?;
        }
        all.keys().next().map_or(Ok(Self(looks)), |name| Err(format!("\"{name}\" is no choice of the menu")))
    }
}

impl Choice {
    pub const ALL: [Self; 16] = [
        Self::Centre,
        Self::Copy,
        Self::Open,
        Self::Details,
        Self::HideTravel,
        Self::HideShops,
        Self::Watch,
        Self::Unwatch,
        Self::Travel,
        Self::Shops,
        Self::Npcs,
        Self::Monsters,
        Self::Players,
        Self::Party,
        Self::Rotate,
        Self::Lock,
    ];

    fn name(self) -> &'static str {
        const NAMES: [&str; 8] = ["centre", "copy", "open", "details", "hide-travel", "hide-shops", "watch", "unwatch"];
        match self {
            Self::Rotate => "rotate",
            Self::Lock => "lock",
            _ => NAMES.get(self as usize).copied().unwrap_or_else(|| Layer::ALL[self as usize - NAMES.len()].name()),
        }
    }

    pub fn of_layer(layer: Layer) -> Self {
        Self::ALL[Self::Travel as usize + layer as usize]
    }
}

impl Menu {
    pub fn look(&self, choice: Choice) -> &ChoiceLook {
        &self.choices.0[choice as usize]
    }
}

/// The lists by their number in `Menu`. Some entries mean something for one thing only.
fn entries<'de, D: Deserializer<'de>, const LIST: usize>(d: D) -> Result<Vec<Entry>, D::Error> {
    const ANYWHERE: [(&str, Entry); 4] =
        [("centre", Entry::Centre), ("copy", Entry::Copy), ("rotate", Entry::Rotate), ("lock", Entry::Lock)];
    let own: &[(&str, Entry)] = match LIST {
        1 => &[("open", Entry::Open)],
        2 => &[("details", Entry::Details), ("hide", Entry::Hide)],
        3 => &[("watch", Entry::Watch)],
        _ => &[],
    };
    let mut all = Vec::new();
    for name in Vec::<String>::deserialize(d)? {
        let known = own.iter().chain(&ANYWHERE).find(|(n, _)| *n == name).map(|(_, entry)| *entry);
        let entry = known.or_else(|| Layer::ALL.into_iter().find(|l| l.name() == name).map(Entry::Layer));
        let entry = entry.ok_or_else(|| {
            let names = own.iter().chain(&ANYWHERE).map(|(n, _)| *n).chain(Layer::ALL.map(Layer::name));
            let names = names.collect::<Vec<_>>().join(", ");
            D::Error::custom(format!("\"{name}\" is no entry of this list: there are {names}"))
        })?;
        if all.contains(&entry) {
            return Err(D::Error::custom(format!("\"{name}\" is there twice")));
        }
        all.push(entry);
    }
    Ok(all)
}

fn layers<'de, D: Deserializer<'de>>(d: D) -> Result<Layers, D::Error> {
    let one = |name: String| {
        Layer::from_name(&name).ok_or_else(|| {
            let all = Layer::ALL.map(Layer::name).join(", ");
            D::Error::custom(format!("\"{name}\" is no layer: they are {all}"))
        })
    };
    Vec::<String>::deserialize(d)?.into_iter().map(one).collect()
}

#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(try_from = "String")]
pub struct Keys(pub Chord);

impl TryFrom<String> for Keys {
    type Error = String;
    fn try_from(text: String) -> Result<Self, String> {
        let lower = text.to_ascii_lowercase();
        let mut parts = lower.split('+').map(str::trim).rev();
        let key = parts.next().and_then(|name| match name.as_bytes() {
            [c] if c.is_ascii_alphanumeric() => Some(Key::Letter(c.to_ascii_uppercase())),
            // `parse` alone would also take f+1 and f01.
            [b'f', b'1'..=b'9', ..] => name[1..].parse().ok().filter(|n| *n <= 12).map(Key::F),
            _ => None,
        });
        let mut chord = key.map(|key| Chord { ctrl: false, alt: false, shift: false, key });
        for name in parts {
            let modifier = chord.as_mut().and_then(|c| match name {
                "ctrl" => Some(&mut c.ctrl),
                "alt" => Some(&mut c.alt),
                "shift" => Some(&mut c.shift),
                _ => None,
            });
            match modifier {
                Some(down) if !*down => *down = true,
                _ => chord = None,
            }
        }
        chord.map(Self).ok_or_else(|| format!("\"{text}\" is not a key such as alt+m, f10 or ctrl+shift+1"))
    }
}

#[derive(Clone, Copy, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Sizes {
    #[serde(deserialize_with = "within::<_, 8, 100>")]
    pub buttons: f32,
    #[serde(deserialize_with = "within::<_, 8, 100>")]
    pub arrow: f32,
    #[serde(deserialize_with = "within::<_, 8, 100>")]
    pub north: f32,
    #[serde(deserialize_with = "within::<_, 6, 40>")]
    pub text: f32,
    #[serde(deserialize_with = "within::<_, 8, 60>")]
    pub markers: f32,
    #[serde(deserialize_with = "within::<_, 4, 40>")]
    pub dots: f32,
}

#[derive(Clone, Copy, Debug, Deserialize)]
#[serde(deny_unknown_fields, rename_all = "kebab-case")]
pub struct Places {
    pub zoom_in: Option<Place>,
    pub zoom_out: Option<Place>,
    pub lock: Option<Place>,
    pub full: Option<Place>,
    pub position: Option<Place>,
}

/// Where something sits on a map view.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(try_from = "PlaceFile")]
pub enum Place {
    /// On the rim, in radians: 0 is up, growing clockwise.
    Rim(f32),
    /// Inside the square around the view.
    Edge(Edge),
}

#[derive(Deserialize)]
#[serde(untagged, expecting = "expected an angle in degrees or the name of a corner or an edge")]
enum PlaceFile {
    Angle(f32),
    Name(String),
}

impl TryFrom<PlaceFile> for Place {
    type Error = String;
    fn try_from(p: PlaceFile) -> Result<Self, String> {
        match p {
            PlaceFile::Angle(a) if a.is_finite() => Ok(Self::Rim((a % 360.0).to_radians())),
            PlaceFile::Angle(a) => Err(format!("{a} is not an angle")),
            PlaceFile::Name(n) => Edge::try_from(n).map(Self::Edge),
        }
    }
}

/// A corner or the middle of an edge: -1 is left or top, 0 the middle, 1 right or bottom.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(try_from = "String")]
pub struct Edge {
    pub x: i8,
    pub y: i8,
}

impl TryFrom<String> for Edge {
    type Error = String;
    fn try_from(name: String) -> Result<Self, String> {
        let (x, y) = match name.as_str() {
            "top-left" => (-1, -1),
            "top" => (0, -1),
            "top-right" => (1, -1),
            "right" => (1, 0),
            "bottom-right" => (1, 1),
            "bottom" => (0, 1),
            "bottom-left" => (-1, 1),
            "left" => (-1, 0),
            _ => return Err(format!("\"{name}\" is not a corner or an edge, such as top-left or bottom")),
        };
        Ok(Self { x, y })
    }
}

#[derive(Clone, Copy, Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Colours {
    pub paper: Colour,
    pub button: Colour,
    pub ink: Colour,
    pub gold: Colour,
    pub arrow: Colour,
    pub text: Colour,
    pub panel: Colour,
    pub cream: Colour,
    pub party: Colour,
    pub alliance: Colour,
    pub player: Colour,
    pub npc: Colour,
    pub monster: Colour,
    pub target: Colour,
    pub watched: Colour,
}

/// Red, green, blue, alpha.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(try_from = "String")]
pub struct Colour([u8; 4]);

impl TryFrom<String> for Colour {
    type Error = String;
    fn try_from(text: String) -> Result<Self, String> {
        let hex =
            text.strip_prefix('#').filter(|h| matches!(h.len(), 6 | 8) && h.bytes().all(|b| b.is_ascii_hexdigit()));
        let n = hex.and_then(|h| u32::from_str_radix(h, 16).ok().map(|n| if h.len() == 6 { n << 8 | 0xFF } else { n }));
        n.map(|n| Self(n.to_be_bytes())).ok_or_else(|| format!("\"{text}\" is not a colour such as #33261b"))
    }
}

impl Colour {
    pub fn premultiplied(self) -> Argb {
        let [r, g, b, a] = self.0;
        let by_alpha = |c: u8| ((u32::from(c) * u32::from(a) + 127) / 255) as u8;
        Argb::from_be_bytes([a, by_alpha(r), by_alpha(g), by_alpha(b)])
    }
}

impl Colours {
    /// The lines of the maps' grid: the maps multiply the paper with #d9d0bb.
    pub fn grid(&self) -> Argb {
        let Colour([r, g, b, a]) = self.paper;
        let by = |c: u8, line: u16| (u16::from(c) * line / 255) as u8;
        Colour([by(r, 0xD9), by(g, 0xD0), by(b, 0xBB), a]).premultiplied()
    }
}

impl Skin {
    /// An error is one line for the chat and names the line of the file.
    pub fn parse(text: &str) -> Result<Self, String> {
        toml::from_str(text).map_err(|e| {
            let line = e.span().map_or(1, |s| 1 + text.bytes().take(s.start).filter(|b| *b == b'\n').count());
            format!("skin.toml, line {line}: {}", e.message().replace('\n', " "))
        })
    }

    /// One class to fill and one to draw lines with, for each colour.
    pub fn css(&self) -> String {
        let c = &self.colours;
        let all = [
            ("paper", c.paper),
            ("button", c.button),
            ("ink", c.ink),
            ("gold", c.gold),
            ("arrow", c.arrow),
            ("text", c.text),
            ("panel", c.panel),
            ("cream", c.cream),
            ("party", c.party),
            ("alliance", c.alliance),
            ("player", c.player),
            ("npc", c.npc),
            ("monster", c.monster),
            ("target", c.target),
            ("watched", c.watched),
            // For pictures that the core colours itself.
            ("white", Colour([0xFF; 4])),
        ];
        let mut css = String::new();
        for (name, Colour([r, g, b, a])) in all {
            let (rgb, alpha) = (format!("#{r:02x}{g:02x}{b:02x}"), f32::from(a) / 255.0);
            let _ = writeln!(css, ".fill-{name}{{fill:{rgb};fill-opacity:{alpha}}}");
            let _ = writeln!(css, ".stroke-{name}{{stroke:{rgb};stroke-opacity:{alpha}}}");
        }
        css
    }
}

fn within<'de, D: Deserializer<'de>, const MIN: u16, const MAX: u16>(d: D) -> Result<f32, D::Error> {
    let v = f32::deserialize(d)?;
    let right = (f32::from(MIN)..=f32::from(MAX)).contains(&v);
    if right { Ok(v) } else { Err(D::Error::custom(format!("{v} is not between {MIN} and {MAX}"))) }
}

fn offset<'de, D: Deserializer<'de>>(d: D) -> Result<[f32; 2], D::Error> {
    let v = <[f32; 2]>::deserialize(d)?;
    let right = v.iter().all(|v| v.abs() <= 4000.0);
    if right { Ok(v) } else { Err(D::Error::custom("an offset is at most 4000 either way")) }
}

#[cfg(test)]
mod tests {
    use super::*;
    const SKIN: &str = include_str!("../../../data/skin.toml");

    #[test]
    fn the_skin_we_ship_is_right_and_colours_the_icons() {
        let skin = Skin::parse(SKIN).unwrap();
        assert_eq!(skin.places.zoom_in, Some(Place::Rim(315f32.to_radians())));
        assert!(skin.css().contains(".fill-ink{fill:#33261b;fill-opacity:1}"), "{}", skin.css());
        // Whatever class an icon uses must be one the skin gives a colour, or it would come out black.
        for file in std::fs::read_dir(concat!(env!("CARGO_MANIFEST_DIR"), "/../../data/icons")).unwrap() {
            let file = file.unwrap().path();
            let svg = std::fs::read_to_string(&file).unwrap();
            let classes: Vec<_> =
                svg.split("class=\"").skip(1).flat_map(|s| s.split('"').next().unwrap().split(' ')).collect();
            // White: the lines take their colour from the map.
            assert!(!classes.is_empty() || file.ends_with("label-line.svg"));
            for class in classes {
                assert!(skin.css().contains(&format!(".{class}{{")), "{class}");
            }
        }
    }

    #[test]
    fn a_mistake_names_its_line() {
        let line_of = |start: &str| 1 + SKIN.lines().position(|l| l.starts_with(start)).unwrap();
        // The line to change, what it becomes, and a word the error must have. An error in [zoom] as a whole names its head.
        for (at, new, named, says) in [
            ("size =", "size = 9000", "size =", "between"),
            ("size =", "size = nan", "size =", "between"),
            ("size =", "size = \"big\"", "size =", "string"),
            ("size =", "size = ", "size =", ""),
            ("size =", "sise = 200", "sise =", "sise"),
            ("corner =", "corner = \"up\"", "corner =", "corner"),
            ("shape =", "shape = \"star\"", "shape =", "star"),
            ("offset =", "offset = [0, inf]", "offset =", "offset"),
            ("zoom-in =", "zoom-in = true", "zoom-in =", "angle"),
            ("lock =", "lock = \"rim\"", "lock =", "rim"),
            ("start =", "start = 100", "[zoom]", "start"),
            ("start =", "start = nan", "[zoom]", "start"),
            ("map =", "map = [\"open\"]", "map =", "no entry"),
            ("dot =", "dot = [\"watch\", \"watch\"]", "dot =", "twice"),
            ("row =", "row = 60", "row =", "between"),
            ("unwatch =", "", "[menu.choices]", "unwatch"),
            ("unwatch =", "unwatsh = { icon = \"a\", text = \"b\" }", "[menu.choices]", "unwatch"),
            ("open =", "open = \"alt+mm\"", "open =", "alt+mm"),
            ("open =", "open = \"alt+escape\"", "open =", "key"),
            ("open =", "open = \"\"", "open =", "key"),
            ("open =", "open = 5", "open =", "string"),
            ("ink =", "ink = \"#33261\"", "ink =", "#33261"),
            ("ink =", "ink = \"#+3261b\"", "ink =", "colour"),
        ] {
            let i = line_of(at) - 1;
            let bad: Vec<_> = SKIN.lines().enumerate().map(|(n, l)| if n == i { new } else { l }).collect();
            let bad = bad.join("\n");
            let line = 1 + bad.lines().position(|l| l.starts_with(named.trim_end())).unwrap();
            let e = Skin::parse(&bad).unwrap_err();
            assert!(e.starts_with(&format!("skin.toml, line {line}: ")) && e.contains(says), "{new}: {e}");
            assert!(!e.contains('\n'), "{e}");
        }
    }

    #[test]
    fn keys_by_name() {
        let key = |s: &str| Keys::try_from(s.to_string()).ok().map(|k| (k.0.ctrl, k.0.alt, k.0.shift, k.0.key));
        assert_eq!(key("alt+m"), Some((false, true, false, Key::Letter(b'M'))));
        assert_eq!(key("Shift + Ctrl + F12"), Some((true, false, true, Key::F(12))));
        assert_eq!(key("0"), Some((false, false, false, Key::Letter(b'0'))));
        for wrong in
            ["f0", "f13", "f+1", "f01", "alt", "alt+", "+m", "alt+alt+m", "win+m", "m+alt", "\u{e4}", "ctrl+f999"]
        {
            assert_eq!(key(wrong), None, "{wrong}");
        }
    }

    #[test]
    fn colours_are_premultiplied_for_the_renderer() {
        let c = |s: &str| Colour::try_from(s.to_string()).unwrap().premultiplied();
        assert_eq!(c("#ff8000"), 0xFFFF_8000);
        assert_eq!(c("#ff800080"), 0x8080_4000);
        assert_eq!(c("#ffffff00"), 0);
    }
}
