//! The map pack, as `tools/addon/pack.py` writes it.
//!
//! ```text
//! maps/index.json.zst     Index
//! maps/245-0.svg.zst      the map, from `mg compose-addon`
//! maps/245-0.json.zst     MapData
//! maps/paper-default.jpg.zst  the paper of a tone
//! maps/route-7-0.png.zst  a hand-drawn way over all of a map, for the few that have one
//! maps/SHA256SUMS
//! ```
//! Every file is one zstd frame with its checksum, so a damaged file is found when it is unpacked.
//! Map places are map units: 0 to 512 across the map, x right, y down.
use crate::{
    draw::Rect,
    map_look::Tone,
    state::{Door, Layer, World},
    work::MapId,
};
use serde::{
    Deserialize, Deserializer,
    de::{Error, IgnoredAny},
};
use std::collections::BTreeMap;

pub const FORMAT: u32 = 4;
/// The width and height of a map in map units.
pub const UNITS: f32 = 512.0;
pub const SHEET: Bounds = [0.0, 0.0, UNITS, UNITS];

#[derive(Clone, Debug, Default, Deserialize, PartialEq)]
pub struct Index {
    pub format: u32,
    /// Which set of maps this is, from `zones/version.txt`: the fourth number of the version. 0: the pack does not say.
    #[serde(default)]
    pub version: u32,
    pub zones: BTreeMap<u16, Zone>,
    /// Of every zone that has a name in the repository, also those without a map here: exits lead to them.
    pub names: BTreeMap<u16, String>,
    /// How the kinds of `Marker` and `Exit` look, from `data/markers.toml`. Every marker's kind is here, and those of exits that
    /// are no ordinary way to walk.
    #[serde(default)]
    pub kinds: BTreeMap<String, Kind>,
    /// Of every zone that has another one than the normal one, with or without a map.
    #[serde(default)]
    pub tones: BTreeMap<u16, Tone>,
    /// The parts of the world with their regions, to choose a zone from. A pack from before has none.
    #[serde(default, deserialize_with = "or_default")]
    pub regions: Vec<Area>,
}

/// Such as "Quon".
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Area {
    pub name: String,
    pub regions: Vec<Region>,
}

/// Such as "Ronfaure".
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Region {
    pub name: String,
    pub zones: Vec<u16>,
}

impl Index {
    /// Whether there is such a map. `None` of a zone without any map here, as nobody knows which it has.
    pub fn has(&self, id: MapId) -> Option<bool> {
        self.zones.get(&id.zone).map(|z| z.maps.contains_key(&id.map))
    }

    /// Whether a map has a hand-drawn way.
    pub fn has_route(&self, id: MapId) -> bool {
        self.zones.get(&id.zone).and_then(|z| z.maps.get(&id.map)).is_some_and(|map| map.route)
    }

    /// The map that somebody is on. `said`: the game's own number. The first box that holds the place counts before it. In no box of
    /// a zone that has some, a number that is no map here counts as 0 when there is a map 0: at a step of the ferries the game says
    /// one that they do not have.
    pub fn map_at(&self, zone: u16, said: Option<u8>, at: World) -> Option<u8> {
        let Some(zone) = self.zones.get(&zone).filter(|z| !z.decks.is_empty()) else { return said };
        let deck = zone.decks.iter().find(|d| d.holds(at)).map(|d| d.map);
        let known = said.filter(|map| zone.maps.contains_key(map));
        deck.or(known).or(if zone.maps.contains_key(&0) { Some(0) } else { said })
    }

    /// All regions, whatever part of the world they are in. A region's place here is its number.
    pub fn regions(&self) -> impl Iterator<Item = &Region> {
        self.areas().map(|(_, region)| region)
    }

    /// The same, each with the part of the world that it is in.
    pub fn areas(&self) -> impl Iterator<Item = (&Area, &Region)> {
        self.regions.iter().flat_map(|area| area.regions.iter().map(move |region| (area, region)))
    }

    /// The number and the name of the region that a zone is in.
    pub fn region_of(&self, zone: u16) -> Option<(u16, &str)> {
        let found = (0..).zip(self.regions()).find(|(_, region)| region.zones.contains(&zone));
        found.map(|(n, region)| (n, region.name.as_str()))
    }

    /// The maps of a zone, those with the lowest numbers first. Two that show the same drawing are one, and each has the ids of all
    /// that it is.
    pub fn maps_of(&self, zone: u16) -> Vec<(&Map, Vec<u8>)> {
        let mut all: Vec<(&Map, Vec<u8>)> = Vec::new();
        for (id, map) in self.zones.get(&zone).into_iter().flat_map(|z| &z.maps) {
            match all.iter_mut().find(|(other, _)| other.file == map.file) {
                Some((_, ids)) => ids.push(*id),
                None => all.push((map, vec![*id])),
            }
        }
        all.sort_by_key(|(map, ids)| (map.number(ids[0]), ids[0]));
        all
    }

    /// What a map is called among those of its zone. `word`: "Map", for one without a name. `None`: there is no such map.
    pub fn map_name(&self, id: MapId, word: &str) -> Option<String> {
        let map = self.zones.get(&id.zone)?.maps.get(&id.map)?;
        Some(map.name.clone().unwrap_or_else(|| format!("{word} {}", map.number(id.map))))
    }

    /// Of a zone, whether it has a map or not.
    pub fn tone(&self, zone: u16) -> Tone {
        self.tones.get(&zone).copied().unwrap_or_default()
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
    /// The places where the game's number is not right, such as the decks of a ship: the first one that holds a place has its map,
    /// see `Index::map_at`. Empty in most zones, and when the pack has a list that makes no sense.
    #[serde(default, deserialize_with = "decks")]
    pub decks: Vec<Deck>,
}

/// A box in the world, in yalms: to the east, to the north and up, at the feet of a character.
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Deck {
    pub map: u8,
    pub x: Side,
    pub n: Side,
    pub h: Side,
}

/// From where to where. `None` is an open end.
pub type Side = [Option<f32>; 2];

/// Only which map a player sees depends on them, so a bad list costs no more than that: the game's number counts then.
fn decks<'de, D: Deserializer<'de>>(from: D) -> Result<Vec<Deck>, D::Error> {
    /// Everybody near the player is looked for in each, five times a second. The pack tool stops at more.
    const MANY: usize = 100;
    let all = or_none::<D, Vec<Deck>>(from)?.filter(|all| all.len() <= MANY && all.iter().all(Deck::is_sound));
    Ok(all.unwrap_or_default())
}

impl Map {
    /// `id`: the game's number of it.
    pub fn number(&self, id: u8) -> u16 {
        self.number.unwrap_or(id.into())
    }
}

/// What cannot be read counts as empty.
fn or_default<'de, D: Deserializer<'de>, T: Deserialize<'de> + Default>(from: D) -> Result<T, D::Error> {
    or_none(from).map(Option::unwrap_or_default)
}

/// What cannot be read counts as not there.
fn or_none<'de, D: Deserializer<'de>, T: Deserialize<'de>>(from: D) -> Result<Option<T>, D::Error> {
    #[derive(Deserialize)]
    #[serde(untagged)]
    enum Read<T> {
        Good(T),
        Bad(IgnoredAny),
    }
    Ok(match Read::deserialize(from)? {
        Read::Good(it) => Some(it),
        Read::Bad(_) => None,
    })
}

impl Deck {
    fn is_sound(&self) -> bool {
        let sound = |[from, to]: Side| {
            [from, to].into_iter().flatten().all(f32::is_finite) && from.zip(to).is_none_or(|(from, to)| from < to)
        };
        [self.x, self.n, self.h].into_iter().all(sound)
    }

    fn holds(&self, at: World) -> bool {
        [(self.x, at.east), (self.n, at.north), (self.h, at.height)]
            .into_iter()
            .all(|([from, to], v)| v.is_finite() && from.is_none_or(|from| from <= v) && to.is_none_or(|to| v <= to))
    }
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Map {
    /// The files' name without its ending, such as `245-0`. Maps that look the same share one.
    pub file: String,
    /// `None`: shown as "Map 3".
    pub name: Option<String>,
    /// The one in its title, which is not that of the game. `None`: the game's is as good, as in a pack from before.
    #[serde(default, deserialize_with = "or_none")]
    pub number: Option<u16>,
    /// u = scale * east - off_x, v = -scale * north - off_y.
    pub scale: f32,
    pub off_x: f32,
    pub off_y: f32,
    /// The part of the sheet that has the floor, the names and the exits, in map units. `None`: not known.
    #[serde(rename = "box")]
    pub drawn: Option<Bounds>,
    /// Its floor between doors, in a zone whose rooms show only once they can be reached, see `rooms`. Empty in all others, in a pack from
    /// before, and when it makes no sense: then the whole map shows.
    #[serde(default, deserialize_with = "areas")]
    pub areas: Areas,
    /// Whether the pack has a hand-drawn way for it, `route-7-0.png.zst`, which `Layer::Route` shows.
    #[serde(default, deserialize_with = "or_default")]
    pub route: bool,
}

/// Areas of a map, by their bits.
pub type Set = u64;

#[derive(Clone, Debug, Default, Deserialize, PartialEq)]
pub struct Areas {
    /// How many there are.
    pub count: u32,
    /// The whole sheet.
    pub parts: Vec<Ground>,
    pub doors: Vec<Between>,
}

/// The ground that belongs to the same areas: to one of them, to both beside a line that parts them, or to none beyond all floors.
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Ground {
    #[serde(deserialize_with = "set")]
    pub of: Set,
    pub boxes: Vec<Rect>,
}

/// A door between two areas, or within one that goes around it.
#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
pub struct Between {
    pub door: Door,
    pub at: [f32; 2],
    joins: [u8; 2],
}

fn set<'de, D: Deserializer<'de>>(from: D) -> Result<Set, D::Error> {
    let all = Vec::<u32>::deserialize(from)?;
    let bit = |n: u32| 1u64.checked_shl(n).ok_or(D::Error::custom("more areas than there can be"));
    all.into_iter().try_fold(0, |all, n| Ok(all | bit(n)?))
}

fn areas<'de, D: Deserializer<'de>>(from: D) -> Result<Areas, D::Error> {
    Ok(or_none::<D, Areas>(from)?.filter(Areas::is_sound).unwrap_or_default())
}

impl Areas {
    fn is_sound(&self) -> bool {
        /// All are looked at while something is hidden. The pack tool stops at more.
        const MANY: usize = 600;
        let on_map = |v: &f32| (0.0..=UNITS).contains(v);
        let boxes = || self.parts.iter().flat_map(|p| &p.boxes);
        (1..=Set::BITS).contains(&self.count)
            && boxes().count() <= MANY
            && boxes().all(|b| [b.x, b.y, b.w, b.h].iter().all(on_map))
            && self.parts.iter().all(|p| p.of.checked_shr(self.count).unwrap_or(0) == 0)
            && self.doors.iter().all(|d| d.at.iter().all(on_map) && d.joins.iter().all(|n| u32::from(*n) < self.count))
    }

    /// Those that a place belongs to.
    pub fn at(&self, place: [f32; 2]) -> Set {
        self.parts.iter().find(|p| p.boxes.iter().any(|b| b.has(place))).map_or(0, |p| p.of)
    }
}

impl Between {
    pub fn sides(&self) -> Set {
        self.joins.iter().fold(0, |all, n| all | 1 << n)
    }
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
    /// What moves here, such as a drawbridge. Empty in a pack from before, and when the list makes no sense.
    #[serde(default, deserialize_with = "moving")]
    pub moving: Vec<Mover>,
    /// What the ships look like that come here. `None`: this map shows none.
    #[serde(default, deserialize_with = "or_none")]
    pub ships: Option<ShipKind>,
}

#[derive(Clone, Copy, Debug, Deserialize, PartialEq)]
#[serde(rename_all = "lowercase")]
pub enum ShipKind {
    Airship,
    Ferry,
    Manaclipper,
}

/// A thing that the map shows as it stands in the game. In the picture of the map its way is free.
#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct Mover {
    pub door: Door,
    /// The middle of the part that moves.
    pub at: [f32; 2],
    /// Its width and height.
    pub size: [f32; 2],
    #[serde(flatten)]
    pub kind: MoverKind,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
#[serde(tag = "move", rename_all = "lowercase")]
pub enum MoverKind {
    /// Its two halves open from the middle of the longer side. `under`: the ground that shows then is what the map has so many
    /// grid cells away. `arm`: how long a half is in the game. `seconds`: how long they move.
    Bridge { under: [f32; 2], arm: f32, seconds: f32 },
    /// A platform. `turn`: clockwise, in radians. `floors`: how high the ground of this map is where one gets on, in yalms.
    Lift {
        turn: f32,
        floors: Vec<f32>,
        #[serde(default)]
        round: bool,
    },
    /// A door, a boulder. The first of `size` is how long it lies across the way, the other how thick it is. `turn`: clockwise,
    /// in radians. `seconds`: how long it moves.
    Gate { turn: f32, seconds: f32 },
    /// Gas that comes and goes. Nobody gets through while it is there, which is when its door is closed.
    Gas,
}

/// A lift has fewer landings on one map.
const FLOORS: usize = 10;

/// The map is all there without them, so a bad list costs no more than what moves.
fn moving<'de, D: Deserializer<'de>>(from: D) -> Result<Vec<Mover>, D::Error> {
    /// Each is looked at in every frame.
    const MANY: usize = 200;
    let all = or_none::<D, Vec<Mover>>(from)?.filter(|all| all.len() <= MANY && all.iter().all(Mover::is_sound));
    Ok(all.unwrap_or_default())
}

impl Mover {
    fn is_sound(&self) -> bool {
        let on_map = |v: &f32| (0.0..=UNITS).contains(v);
        let lasts = |seconds: &f32| *seconds > 0.0 && *seconds <= 60.0;
        self.at.iter().chain(&self.size).all(on_map)
            && self.size.iter().all(|v| *v > 0.0)
            && match &self.kind {
                MoverKind::Bridge { under, arm, seconds } => {
                    on_map(arm) && lasts(seconds) && under.iter().all(|v| v.abs() <= 16.0)
                }
                MoverKind::Lift { turn, floors, .. } => {
                    turn.is_finite() && floors.len() <= FLOORS && floors.iter().all(|v| v.is_finite())
                }
                MoverKind::Gate { turn, seconds } => turn.is_finite() && lasts(seconds),
                MoverKind::Gas => true,
            }
    }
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
    pub style: BTreeMap<String, String>,
    /// The name of its colour, as the shapes of a map have it: `way_out`.
    #[serde(default)]
    pub colour: String,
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
    pub opacity: f32,
    pub width: f32,
    pub start: Option<LeaderStart>,
}

#[derive(Clone, Debug, Deserialize, PartialEq)]
pub struct LeaderStart {
    pub r: Option<f32>,
    pub points: Option<Vec<[f32; 2]>>,
    pub opacity: f32,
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
    pub fn units(&self, at: World) -> [f32; 2] {
        [self.scale * at.east - self.off_x, -self.scale * at.north - self.off_y]
    }

    /// The other way round: to the east and to the north.
    pub fn world(&self, [u, v]: [f32; 2]) -> [f32; 2] {
        [(u + self.off_x) / self.scale, -(v + self.off_y) / self.scale]
    }

    /// As `units`, but `None` for what is farther than any map reaches, or no number at all.
    pub fn place(&self, at: World) -> Option<[f32; 2]> {
        Some(self.units(at)).filter(|at| at.iter().all(|v| v.abs() < 1e5))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// As the pack has them for the ferries 220 and 46 and the airship 223. Zone 9 has no list. Zone 20 has a floor below the maps
    /// 3 and 4 for which the game has no number, and a box that nothing is drawn for.
    fn ships() -> Index {
        let of = |maps: &[u8], decks: &str| {
            let map = |n| format!(r#""{n}": {{ "file": "a", "name": null, "scale": 1, "off_x": 0, "off_y": 0 }}"#);
            let maps: Vec<_> = maps.iter().map(map).collect();
            format!(r#"{{ "type": "city", "maps": {{ {} }}{decks} }}"#, maps.join(","))
        };
        let zone = |decks: &str| of(&[0, 101], decks);
        let below = r#"{ "map": 101, "x": [-10, 10], "n": [-24, 21], "h": [0, 6.9] }"#;
        let ferry = |stairs: &str| zone(&format!(r#", "decks": [{{ "map": 0, {stairs} }}, {below}]"#));
        let airship = zone(
            r#", "decks": [{ "map": 101, "x": [-2.1, 2.1], "n": [-0.5, 7.2], "h": [-6, 3.05] },
                { "map": 101, "x": [-13, 13], "n": [-25, 29], "h": [-8, 0.3] }]"#,
        );
        let (first, second) = (
            ferry(r#""x": [-2, 4], "n": [-18.2, -10], "h": [4.0, null]"#),
            ferry(r#""x": [-6.4, 4], "n": [-18.3, -10], "h": [2.9, null]"#),
        );
        let floors = of(
            &[3, 4, 101],
            r#", "decks": [{ "map": 101, "x": [0, 20], "n": [0, 20], "h": [-50, -40] },
                { "map": 102, "x": [30, 40], "n": [0, 20], "h": [-50, -40] }]"#,
        );
        let none = zone("");
        let zones = format!(r#"{{ "220": {first}, "46": {second}, "223": {airship}, "9": {none}, "20": {floors} }}"#);
        serde_json::from_str(&format!(r#"{{ "format": 4, "zones": {zones}, "names": {{}} }}"#)).unwrap()
    }

    fn on(zone: u16, said: Option<u8>, [east, north, height]: [f32; 3]) -> Option<u8> {
        ships().map_at(zone, said, World { east, north, height })
    }

    #[test]
    fn the_place_says_which_deck_it_is() {
        for (zone, at, map) in [
            // The four places that were read in the game.
            (220, [0.0, 26.49, 7.66], 0),
            (220, [0.0, -22.0, 7.99], 0),
            (220, [0.0, -10.0, 7.16], 0),
            (220, [0.0, 0.0, 2.10], 101),
            // Where the upper stairs end and the lower ones begin, and beside the stairs at the same height.
            (220, [0.0, -15.0, 4.0], 0),
            (220, [0.0, -15.0, 3.99], 101),
            (220, [5.0, -15.0, 4.5], 101),
            (46, [-6.0, -15.0, 2.9], 0),
            (46, [-6.0, -15.0, 2.8], 101),
            // The open end.
            (220, [0.0, -15.0, 1e9], 0),
            // In no box: beside the ship, below it, and no place at all.
            (220, [50.0, 0.0, 2.0], 0),
            (220, [0.0, 0.0, -3.0], 0),
            (220, [f32::NAN; 3], 0),
            (223, [0.0, 5.0, 3.0], 101),
            (223, [0.0, 5.0, 3.1], 0),
            (223, [8.0, 5.0, 0.2], 101),
            (223, [8.0, 5.0, 3.0], 0),
        ] {
            // Whatever the game says, such as the 6 at the bow, which is no map of the ship.
            for said in [Some(0), Some(6), None] {
                assert_eq!(on(zone, said, at), Some(map), "{zone} {at:?} {said:?}");
            }
        }
    }

    #[test]
    fn a_box_counts_before_the_number_of_the_game() {
        let (inside, outside) = ([10.0, 10.0, -45.0], [10.0, 10.0, -30.0]);
        for said in [Some(0), Some(3), Some(4), Some(7), None] {
            assert_eq!(on(20, said, inside), Some(101), "{said:?}");
            assert_eq!(on(20, said, [35.0, 10.0, -45.0]), Some(102), "a floor that nobody has drawn yet");
        }
        for at in [outside, [f32::NAN; 3]] {
            assert_eq!([3, 4].map(|said| on(20, Some(said), at)), [Some(3), Some(4)], "{at:?}");
        }
        // Without a map 0 a place in no box has what the game says.
        for said in [Some(0), Some(7), None] {
            assert_eq!(on(20, said, outside), said);
        }
    }

    #[test]
    fn a_map_0_counts_only_where_there_is_one() {
        let has = |(zone, map)| ships().has(MapId { zone, map });
        assert_eq!([(220, 0), (20, 0), (10, 0)].map(has), [Some(true), Some(false), None]);
        assert_eq!([(20, 101), (20, 102)].map(has), [Some(true), Some(false)]);
    }

    #[test]
    fn without_a_list_the_game_says_it() {
        for zone in [9, 10] {
            for said in [Some(0), Some(6), None] {
                assert_eq!(on(zone, said, [0.0, 0.0, 2.0]), said);
            }
        }
    }

    #[test]
    fn a_bad_list_of_what_moves_costs_nothing_else() {
        let read = |moving: &str| {
            let rest = r#""labels": [], "leaders": [], "exits": [], "markers": [{ "kind": "inn", "x": 1, "y": 2 }]"#;
            let data: MapData = serde_json::from_str(&format!(r#"{{ "format": 4, {rest}{moving} }}"#)).unwrap();
            assert_eq!(data.markers.len(), 1);
            data.moving
        };
        let good = r#"{ "door": "_6ke", "move": "bridge", "at": [320, 304], "size": [10.4, 37], "under": [-1, 0], "arm": 32.4, "seconds": 5.1 }"#;
        let ships = |of: &str| -> Option<ShipKind> {
            let rest = r#""labels": [], "leaders": [], "exits": [], "markers": []"#;
            serde_json::from_str::<MapData>(&format!(r#"{{ "format": 4, {rest}{of} }}"#)).unwrap().ships
        };
        assert_eq!(ships(r#", "ships": "ferry""#), Some(ShipKind::Ferry));
        for none in ["", r#", "ships": null"#, r#", "ships": "canoe""#, r#", "ships": 7"#] {
            assert_eq!(ships(none), None);
        }
        let list = |one: &str| format!(r#", "moving": [{one}]"#);
        let bridge = Mover {
            door: Door(*b"_6ke"),
            at: [320.0, 304.0],
            size: [10.4, 37.0],
            kind: MoverKind::Bridge { under: [-1.0, 0.0], arm: 32.4, seconds: 5.1 },
        };
        let lift = r#"{ "door": "@3z0", "move": "lift", "at": [399, 206], "size": [4.9, 4.1], "turn": 0.5, "floors": [-1, 32] }"#;
        let kind = |round| MoverKind::Lift { turn: 0.5, floors: vec![-1.0, 32.0], round };
        assert_eq!(read(&list(&format!("{good}, {lift}")))[1].kind, kind(false));
        assert_eq!(read(&list(&lift.replacen("0.5", "0.5, \"round\": true", 1)))[0].kind, kind(true));
        for (from, to) in [("0.5", "null"), ("0.5", "1e39"), ("[-1, 32]", "7"), ("[-1, 32]", "[1e39]"), ("4.9", "-1")] {
            assert_eq!(read(&list(&lift.replacen(from, to, 1))), [], "{to}");
        }
        assert_eq!(read(&list(&lift.replacen("32", &["32"; 10].join(","), 1))), [], "more floors than there can be");
        let gate =
            r#"{ "door": "_4u0", "move": "gate", "at": [226, 293], "size": [5.8, 2.8], "turn": 0.5, "seconds": 2.5 }"#;
        assert_eq!(read(&list(gate))[0].kind, MoverKind::Gate { turn: 0.5, seconds: 2.5 });
        for (from, to) in [("0.5", "null"), ("0.5", "1e39"), ("2.5", "0"), ("2.5", "61"), ("5.8", "0"), ("226", "513")]
        {
            assert_eq!(read(&list(&gate.replacen(from, to, 1))), [], "{to}");
        }
        assert_eq!(read(&list(&gate.replacen(r#""size": [5.8, 2.8], "#, "", 1))), [], "a gate has a size");
        let gas = r#"{ "door": "_07i", "move": "gas", "at": [312, 266], "size": [0.96, 0.17] }"#;
        assert_eq!(read(&list(gas))[0].kind, MoverKind::Gas);
        assert_eq!(read(&list(&gas.replacen("0.96", "0", 1))), [], "gas has a size");
        assert_eq!(read(&list(good)), [bridge]);
        assert_eq!(read(""), [], "a pack from before");
        for (from, to) in [
            ("_6ke", "_6k"),
            ("_6ke", "_6kex"),
            ("\"bridge\"", "\"ladder\""),
            ("[320, 304]", "[320]"),
            ("[320, 304]", "[320, -1]"),
            ("[320, 304]", "[320, 1e39]"),
            ("[10.4, 37]", "[0, 37]"),
            ("[-1, 0]", "[-1, 99]"),
            ("32.4", "null"),
            ("32.4", "-1"),
            ("5.1", "0"),
            ("5.1", "61"),
        ] {
            assert!(good.contains(from));
            assert_eq!(read(&list(&good.replacen(from, to, 1))), [], "{to}");
        }
        assert_eq!(read(r#", "moving": "all of it""#), []);
        assert_eq!(read(&list(&vec![good; 200].join(","))).len(), 200);
        assert_eq!(read(&list(&vec![good; 201].join(","))), []);
    }

    #[test]
    fn areas_make_sense_or_the_whole_map_shows() {
        let good = r#"{ "count": 2, "parts": [{ "of": [], "boxes": [[0, 0, 512, 100]] }, { "of": [0], "boxes": [[0, 100, 200, 412]] },
            { "of": [0, 1], "boxes": [[200, 100, 4, 412]] }, { "of": [1], "boxes": [[204, 100, 308, 412]] }],
            "doors": [{ "door": "_abc", "at": [202, 300], "joins": [0, 1] }, { "door": "_abd", "at": [100, 300], "joins": [0, 0] }] }"#;
        let read = |areas: &str| {
            let map = r#"{ "file": "a", "name": null, "scale": 0.5, "off_x": 0, "off_y": 0, "areas": ALL }"#;
            serde_json::from_str::<Map>(&map.replace("ALL", areas)).unwrap().areas
        };
        let areas = read(good);
        assert_eq!([[50.0, 50.0], [50.0, 300.0], [202.0, 300.0], [300.0, 300.0]].map(|at| areas.at(at)), [0, 1, 3, 2]);
        assert_eq!(areas.doors.iter().map(Between::sides).collect::<Vec<_>>(), [3, 1]);
        for (from, to) in [
            (r#""count": 2"#, r#""count": 1"#),
            (r#""count": 2"#, r#""count": 0"#),
            (r#""count": 2"#, r#""count": 65"#),
            (r#""of": [1]"#, r#""of": [2]"#),
            (r#""of": [1]"#, r#""of": [64]"#),
            (r#""of": [1]"#, r#""of": [-1]"#),
            ("[202, 300]", "[202, 1e39]"),
            ("[202, 300]", "[202, 513]"),
            ("[0, 1] }, {", "[0, 2] }, {"),
            ("_abc", "_abcd"),
            ("[0, 0, 512, 100]", "[0, 0, 512]"),
            ("[0, 0, 512, 100]", "[0, 0, 512, -1]"),
            (good, "[]"),
            (good, "null"),
        ] {
            assert!(good.contains(from));
            assert_eq!(read(&good.replacen(from, to, 1)), Areas::default(), "{to}");
        }
        let many = |n: usize| good.replacen("[0, 0, 512, 100]", &vec!["[0, 0, 1, 1]"; n].join(","), 1);
        assert!(read(&many(597)).count == 2 && read(&many(598)).count == 0);
        let every = r#"{ "count": 64, "parts": [{ "of": [63], "boxes": [[0, 0, 512, 512]] }], "doors": [] }"#;
        assert_eq!(read(every).at([1.0; 2]), 1 << 63);
    }
}
