//! What the map does, whatever it looks like: the keys, the layers, the zoom and so on. No theme can change it. It is the same for
//! everybody until a player changes it in the settings.
use crate::{
    read::{Names, Section},
    state::{Chord, Key, Layer, Layers},
};
use toml::de::DeValue;

/// Which way is up on the minimap. The full map always has north there.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Turning {
    #[default]
    North,
    /// Where the player looks.
    You,
    /// Where the camera looks.
    Camera,
}

pub const TURNINGS: &Names<Turning> = &[("north", Turning::North), ("you", Turning::You), ("camera", Turning::Camera)];

impl Turning {
    /// The one after it, or the one before.
    pub fn next(self, on: bool) -> Self {
        let step = if on { 1 } else { TURNINGS.len() - 1 };
        TURNINGS[(self as usize + step) % TURNINGS.len()].1
    }
}

/// Where the view cone begins.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum ConeFrom {
    #[default]
    Camera,
    You,
}

pub const CONE_FROM: &Names<ConeFrom> = &[("camera", ConeFrom::Camera), ("you", ConeFrom::You)];

impl ConeFrom {
    pub fn other(self) -> Self {
        if self == Self::Camera { Self::You } else { Self::Camera }
    }
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Behaviour {
    /// Whether they show.
    pub minimap: bool,
    pub compass: bool,
    /// On the compass, whoever is higher up is nearer to its upper edge, and whoever is closer is larger.
    pub by_height: bool,
    pub by_distance: bool,
    /// The key that opens and closes the full map.
    pub open: Option<Chord>,
    pub turns: Turning,
    /// Clicks on it go to the game.
    pub locked: bool,
    /// Over the game's menus.
    pub over: bool,
    /// Whether it is as strong as `faded` while the mouse is elsewhere.
    pub fades: bool,
    pub faded: f32,
    pub zoom: Zoom,
    pub layers: Shown,
    /// The maps lie on old paper, not on a flat colour.
    pub paper: bool,
    /// What the camera sees shows on the maps.
    pub cone: bool,
    pub cone_from: ConeFrom,
    /// Tracking ends when the dot of the tracked one shows. It changes what is sent to the server.
    pub tracking_continuity: bool,
    /// The game's own compass is away, with its clock and position. The part for the game does that.
    pub hides_compass: bool,
}

impl Default for Behaviour {
    fn default() -> Self {
        use Layer::*;
        let layers = [Travel, Shops, Npcs, Monsters, Party, Pins].into_iter().collect();
        Self {
            minimap: true,
            compass: false,
            by_height: true,
            by_distance: true,
            open: Some(Chord { ctrl: false, alt: true, shift: false, key: Key::Letter(b'M') }),
            turns: Turning::North,
            locked: true,
            over: false,
            fades: false,
            faded: 0.5,
            // At 2 the map is as sharp as it gets on a screen 1080 high.
            zoom: Zoom { min: 0.71, max: 16.0, start: [2.0; 4] },
            layers: Shown { minimap: layers, full: layers },
            paper: true,
            cone: true,
            cone_from: ConeFrom::Camera,
            tracking_continuity: false,
            hides_compass: false,
        }
    }
}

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

/// The layers that show at the start.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Shown {
    pub minimap: Layers,
    pub full: Layers,
}

/// How strong the faded minimap can be.
pub const FADED: std::ops::RangeInclusive<f32> = 0.1..=1.0;
/// In pixels for a map unit, of which a map is 512 wide.
pub const ZOOMS: std::ops::RangeInclusive<f32> = 0.1..=64.0;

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
