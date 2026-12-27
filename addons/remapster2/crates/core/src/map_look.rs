//! How the maps themselves look: the colours that are drawn into their tiles, and those around them that go with them. A file of its
//! own in a theme, `map.toml`, so that both widgets can share it. `themes/paper/paper/map.toml` is ours and explains each value.
use crate::{
    read::{Colour, Mistake, Reader},
    theme::named,
};
use serde::{Deserialize, Deserializer};
use std::sync::{Arc, LazyLock};

/// The colours of the maps of a zone, for which a theme can have another look. The maps of Dynamis are brown, those of the past are
/// paler, and so on.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord)]
pub enum Tone {
    #[default]
    Normal,
    Shadowreign,
    Abyssea,
    Dynamis,
    Escha,
    Woe,
}

impl Tone {
    /// With their names in the map pack, and in the files `map-dynamis.toml` of a theme.
    pub const ALL: [(&'static str, Self); 6] = [
        ("default", Self::Normal),
        ("shadowreign", Self::Shadowreign),
        ("abyssea", Self::Abyssea),
        ("dynamis", Self::Dynamis),
        ("escha", Self::Escha),
        ("woe", Self::Woe),
    ];

    pub fn name(self) -> &'static str {
        Self::ALL[self as usize].0
    }
}

/// One that this version does not know is a normal one.
impl<'de> Deserialize<'de> for Tone {
    fn deserialize<D: Deserializer<'de>>(from: D) -> Result<Self, D::Error> {
        let name = String::deserialize(from)?;
        Ok(Self::ALL.into_iter().find(|(of, _)| *of == name).map_or(Self::Normal, |(_, tone)| tone))
    }
}

named! {
    /// A colour of the maps. Those up to `Grid` are drawn into the tiles.
    MapTint, 40:
    Paper "paper", Floor "floor", Ground "ground", GroundEdge "ground-edge", Road "road", Building "building", Pit "pit", Snow "snow", Sand "sand", Lava "lava",
    Wall "wall", Stairs "stairs", Drawing "drawing", Trail "trail",
    Water "water", WaterEdge "water-edge", WaterLine "water-line", Pond "pond", Grass "grass",
    Tree "tree", Palm "palm", Canopy "canopy", Rock "rock", Mountain "mountain", Crystal "crystal",
    OneWay "one-way", OneWayEdge "one-way-edge", WayOut "way-out", WayHome "way-home", Shadow "shadow", Light "light", Grid "grid",
    Name "name", NameWater "name-water", Ruler "ruler", OnRuler "on-ruler", BarDark "bar-dark", BarLight "bar-light", Cone "cone", ConeEdge "cone-edge",
}

/// The first one that can let what is under it shine through. The maps have their own strengths for what they draw, so nobody can make
/// the walls go away.
const SEE_THROUGH: MapTint = MapTint::Ruler;

const OURS: [&str; Tone::ALL.len()] = [
    include_str!("../../../themes/paper/paper/map.toml"),
    include_str!("../../../themes/paper/paper/map-shadowreign.toml"),
    include_str!("../../../themes/paper/paper/map-abyssea.toml"),
    include_str!("../../../themes/paper/paper/map-dynamis.toml"),
    include_str!("../../../themes/paper/paper/map-escha.toml"),
    include_str!("../../../themes/paper/paper/map-woe.toml"),
];

static LOOKS: LazyLock<Looks> = LazyLock::new(|| {
    Tone::ALL.map(|(_, tone)| {
        let mut look = MapLook::default();
        look.read(OURS[0]);
        look.read(OURS[tone as usize]);
        MapLook { sheet: Some(Sheet::Old(tone)), ..look }
    })
});

/// Of each tone, in the order of `Tone`.
pub type Looks = [MapLook; Tone::ALL.len()];

/// What is drawn on the ground and is no part of the way.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Show {
    pub trees: bool,
    pub rocks: bool,
    pub mountains: bool,
}

/// What lies over the maps and beside them.
#[derive(Clone, Debug, PartialEq)]
pub enum Sheet {
    /// The old paper of these zones, which is in the map pack.
    Old(Tone),
    /// A picture of a theme.
    Own(Picture),
    /// The pattern of one of the game's own windows, from 1 to 8.
    Game(u8),
}

/// A JPEG from the folder `pictures` of a theme.
#[derive(Clone, Debug, PartialEq)]
pub struct Picture {
    /// The name of its file, in small letters.
    pub name: String,
    /// The file. It is empty until somebody has looked for it.
    pub data: Arc<Vec<u8>>,
}

impl Sheet {
    /// For the log.
    pub fn name(&self) -> &str {
        match self {
            Self::Old(tone) => tone.name(),
            Self::Own(picture) => &picture.name,
            Self::Game(_) => "of the game",
        }
    }
}

#[derive(Clone, Debug, Default, PartialEq)]
pub struct MapLook {
    /// In the order of `MapTint`.
    colours: Vec<Colour>,
    pub show: Show,
    /// How much there is of light and shade, from 0 to 1.
    pub shading: f32,
    /// `None`: the paper is a plain colour.
    pub sheet: Option<Sheet>,
}

impl MapLook {
    /// In the theme that we ship. The maps are drawn in these colours.
    pub fn ours(tone: Tone) -> &'static Self {
        &LOOKS[tone as usize]
    }

    /// Of all tones.
    pub fn all_ours() -> &'static Looks {
        &LOOKS
    }

    pub fn without_sheet(&self) -> Self {
        Self { sheet: None, ..self.clone() }
    }

    /// Takes over what is right, and gives the mistakes. The caller has to say which old paper it is, and to find a picture.
    pub fn read(&mut self, text: &str) -> Vec<Mistake> {
        self.colours.resize(MapTint::ALL.len(), Colour::default());
        let mut r = Reader::new(text);
        r.section("colours", |s| {
            for ((name, tint), colour) in MapTint::ALL.into_iter().zip(&mut self.colours) {
                if (tint as usize) < SEE_THROUGH as usize {
                    s.whole_colour(name, colour);
                } else {
                    s.colour(name, 0, colour);
                }
            }
        });
        r.section("show", |s| {
            s.flag("trees", &mut self.show.trees);
            s.flag("rocks", &mut self.show.rocks);
            s.flag("mountains", &mut self.show.mountains);
        });
        r.section("shading", |s| s.number("strength", 0.0..=1.0, &mut self.shading));
        r.section("background", |s| {
            s.value("picture", &mut self.sheet, |value| match (value.as_bool(), value.as_str()) {
                (Some(old), _) => Ok(old.then_some(Sheet::Old(Tone::Normal))),
                _ if let Some(n @ 1..=8) = value.as_integer().and_then(|n| n.as_str().parse().ok()) => Ok(Some(Sheet::Game(n))),
                (_, Some(name)) if name.len() <= 100 && [".jpg", ".jpeg"].iter().any(|end| name.to_lowercase().ends_with(end)) => {
                    Ok(Some(Sheet::Own(Picture { name: name.to_lowercase(), data: Arc::default() })))
                }
                _ => Err("true for the old paper, false for a plain colour, or in quotes the name of a JPEG in the folder pictures, such as \"stars.jpg\"".into()),
            });
        });
        r.end().0
    }

    pub fn colour(&self, tint: MapTint) -> Colour {
        self.colours.get(tint as usize).copied().unwrap_or_default()
    }

    /// By the name that the maps have for it, which has `_` for `-`.
    pub fn named(&self, name: &str) -> Option<Colour> {
        let tint = MapTint::ALL.iter().position(|(of, _)| {
            of.len() == name.len() && of.bytes().zip(name.bytes()).all(|(a, b)| a == b || (a, b) == (b'-', b'_'))
        });
        self.colours.get(tint?).copied()
    }

    /// Whether a map has the same colours and shapes in both, apart from what lies over it.
    pub fn is_drawn_as(&self, other: &Self) -> bool {
        let drawn = |look: &Self| (look.show, look.shading);
        let colours = MapTint::ALL.iter().take(MapTint::Grid as usize + 1);
        drawn(self) == drawn(other) && colours.into_iter().all(|(_, tint)| self.colour(*tint) == other.colour(*tint))
    }

    /// Only what a tile shows of it, so that two looks with the same one have the same tiles. `paper`: with what lies over it.
    fn on_tiles(&self, paper: bool) -> Self {
        let mut look = self.clone();
        look.colours.truncate(MapTint::Grid as usize + 1);
        look.sheet = look.sheet.filter(|_| paper);
        look
    }
}

/// The looks of the tiles by their numbers, as `TileKey::look` has them. A number is never given twice.
#[derive(Default)]
pub struct Numbers {
    last: u32,
    /// Those that were needed last, the newest one at the end.
    pub known: Arc<Vec<(u32, MapLook)>>,
}

/// Both widgets, and what each had before it changed.
const KNOWN: usize = 4;

impl Numbers {
    pub fn of(&mut self, look: &MapLook, paper: bool) -> u32 {
        let look = look.on_tiles(paper);
        let known = Arc::make_mut(&mut self.known);
        let found = known.iter().position(|(_, other)| *other == look).map(|n| known.remove(n));
        let new = found.unwrap_or_else(|| {
            self.last += 1;
            (self.last, look)
        });
        let number = new.0;
        known.push(new);
        if known.len() > KNOWN {
            known.remove(0);
        }
        number
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn ours_have_every_value() {
        for (n, text) in OURS.iter().enumerate() {
            let mut look = MapLook::default();
            assert_eq!(look.read(text), []);
            assert!(look.colours.iter().all(|colour| colour.0[3] > 0), "{}", Tone::ALL[n].0);
            // What has no colour is for all of them, and only the first file has it.
            assert_eq!((look.shading, look.show.rocks), if n == 0 { (1.0, true) } else { (0.0, false) });
        }
        for (n, (name, tone)) in Tone::ALL.into_iter().enumerate() {
            assert_eq!(
                (tone as usize, tone.name(), MapLook::ours(tone).sheet.clone()),
                (n, name, Some(Sheet::Old(tone)))
            );
        }
    }

    #[test]
    fn only_what_lies_beside_the_map_can_be_see_through() {
        let mut look = MapLook::ours(Tone::Normal).clone();
        let mistakes = look.read("[colours]\nwall = \"#01020304\"\nruler = \"#01020304\"\nwater = \"#0102\"");
        assert_eq!(mistakes.iter().map(|m| m.line).collect::<Vec<_>>(), [2, 4]);
        assert!(mistakes[0].says.contains("without a strength"), "{mistakes:?}");
        assert_eq!(look.colour(MapTint::Wall), MapLook::ours(Tone::Normal).colour(MapTint::Wall));
        assert_eq!(look.colour(MapTint::Ruler), Colour([1, 2, 3, 4]));
        assert_eq!(look.named("ground_edge"), Some(look.colour(MapTint::GroundEdge)));
        assert_eq!((look.named("ground-edge").is_some(), look.named("white")), (true, None));
    }

    #[test]
    fn a_background_is_the_old_paper_or_nothing_or_a_jpeg() {
        let mut look = MapLook::ours(Tone::Dynamis).clone();
        assert_eq!((look.read("[background]\npicture = false"), look.sheet.clone()), (vec![], None));
        assert_eq!(look.read("[background]\npicture = \"Stars.JPG\""), []);
        assert!(matches!(&look.sheet, Some(Sheet::Own(own)) if own.name == "stars.jpg" && own.data.is_empty()));
        for wrong in ["0", "9", "\"stars.png\"", "\"\"", "[]"] {
            assert_eq!(look.read(&format!("[background]\npicture = {wrong}"))[0].line, 2, "{wrong}");
            assert_eq!(look.sheet.as_ref().map(Sheet::name), Some("stars.jpg"));
        }
        assert_eq!((look.read("[background]\npicture = true"), look.sheet), (vec![], Some(Sheet::Old(Tone::Normal))));
    }

    #[test]
    fn looks_with_the_same_tiles_have_one_number() {
        let (ours, mut numbers) = (MapLook::ours(Tone::Normal), Numbers::default());
        let (first, flat) = (numbers.of(ours, true), numbers.of(ours, false));
        let mut other = ours.clone();
        assert_eq!(other.read("[colours]\ncone = \"#010203\"\nname = \"#010203\""), []);
        assert_eq!([numbers.of(&other, true), numbers.of(ours, false)], [first, flat]);
        let mut all = vec![first, flat];
        for n in 0..6 {
            other.read(&format!("[colours]\nwall = \"#01020{n}\""));
            all.push(numbers.of(&other, true));
        }
        assert_eq!(numbers.known.iter().map(|(n, _)| *n).collect::<Vec<_>>(), all[4..]);
        assert!(!all.contains(&numbers.of(ours, true)), "it was forgotten, and tiles with its number may be there");
    }
}
