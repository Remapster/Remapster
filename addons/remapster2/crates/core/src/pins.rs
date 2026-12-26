//! The pins that players put on the maps, and their file, `pins.toml`. There is one set of them for all characters.
//!
//! Two games can run at once and each knows only its own changes. So nobody ever writes the pins that they have: a change says
//! what one pin was and what it is now, and goes on the file as it is at that moment.
use crate::{
    read::{Mistake, Reader, Section},
    settings::quoted,
    state::World,
    theme::Tint,
    words::Word,
    work::MapId,
};
use std::{collections::BTreeMap, fmt::Write};

/// So many pins can be on one map, and on all maps together. A file that somebody wrote may have more, and all of them count, but then
/// there is no room for new ones.
pub const ON_A_MAP: usize = 200;
pub const ON_ALL: usize = 2000;
/// The letters of a name.
pub const LETTERS: usize = 32;
/// The longest file, in bytes: many more pins than there can be. One that is longer is not read, and nobody writes over it.
pub const FILE: u64 = 1 << 20;

/// Its picture is `pin-<name>.svg`. The last ones are monsters, one for each thing that the game says when somebody checks one.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord)]
pub enum Symbol {
    #[default]
    Circle,
    Diamond,
    Square,
    Triangle,
    CircleOutline,
    DiamondOutline,
    SquareOutline,
    TriangleOutline,
    EasyPrey,
    DecentChallenge,
    EvenMatch,
    Tough,
    VeryTough,
    IncrediblyTough,
    Impossible,
}

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord)]
pub enum PinColour {
    #[default]
    Red,
    Green,
    Blue,
    Purple,
}

impl Symbol {
    /// With their names in the file.
    pub const ALL: [(&'static str, Self); 15] = [
        ("circle", Self::Circle),
        ("diamond", Self::Diamond),
        ("square", Self::Square),
        ("triangle", Self::Triangle),
        ("circle-outline", Self::CircleOutline),
        ("diamond-outline", Self::DiamondOutline),
        ("square-outline", Self::SquareOutline),
        ("triangle-outline", Self::TriangleOutline),
        ("easy-prey", Self::EasyPrey),
        ("decent-challenge", Self::DecentChallenge),
        ("even-match", Self::EvenMatch),
        ("tough", Self::Tough),
        ("very-tough", Self::VeryTough),
        ("incredibly-tough", Self::IncrediblyTough),
        ("impossible-to-gauge", Self::Impossible),
    ];
    /// So many of them are shapes.
    pub const SHAPES: usize = 8;

    pub fn name(self) -> &'static str {
        Self::ALL[self as usize].0
    }

    /// What a monster stands for. A shape says it itself.
    pub fn word(self) -> Option<Word> {
        let n = (self as usize).checked_sub(Self::SHAPES)?;
        Some(Word::ALL[Word::EasyPrey as usize + n].1)
    }
}

impl PinColour {
    pub const ALL: [(&'static str, Self); 4] =
        [("red", Self::Red), ("green", Self::Green), ("blue", Self::Blue), ("purple", Self::Purple)];

    pub fn name(self) -> &'static str {
        Self::ALL[self as usize].0
    }

    pub fn tint(self) -> Tint {
        [Tint::PinRed, Tint::PinGreen, Tint::PinBlue, Tint::PinPurple][self as usize]
    }
}

/// How a pin looks, besides its name. 0 is no number.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord)]
pub struct Look {
    pub symbol: Symbol,
    pub colour: PinColour,
    pub number: u8,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Pin {
    pub map: MapId,
    /// To the east and the north in the world, in hundredths of a yalm. So a map that is drawn anew does not move it, and two that
    /// are the same are equal.
    pub at: [i32; 2],
    pub look: Look,
    /// Empty: none.
    pub name: String,
}

/// Farther out there is nothing in the game, in hundredths of a yalm.
const FAR: f32 = 1e6;

impl Pin {
    /// `None` when that is no place.
    pub fn place([east, north]: [f32; 2]) -> Option<[i32; 2]> {
        let at = [east, north].map(|v| (v * 100.0).round());
        at.iter().all(|v| v.abs() <= FAR).then(|| at.map(|v| v as i32))
    }

    pub fn world(&self) -> World {
        let [east, north] = self.at.map(|v| v as f32 / 100.0);
        World { east, north, height: 0.0 }
    }
}

/// A letter that the skin's fonts have: those of the western and the central European languages.
pub fn writable(c: char) -> bool {
    matches!(c, ' '..='~' | '\u{a1}'..='\u{ac}' | '\u{ae}'..='\u{17e}')
}

/// Whether one more can be put on this map.
pub fn has_room<'a>(pins: impl Iterator<Item = &'a Pin>, map: MapId) -> bool {
    let (mut here, mut all) = (0, 0);
    for pin in pins {
        here += usize::from(pin.map == map);
        all += 1;
    }
    here < ON_A_MAP && all < ON_ALL
}

/// What somebody did with one pin.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Change {
    pub id: u32,
    /// What it was before, `None` for a new one, and what it is now, `None` for one that is gone.
    pub from: Option<Pin>,
    pub to: Option<Pin>,
}

impl Change {
    /// Puts it on these pins, which may have been changed by somebody else since. What was made of a pin stays, even when that pin is
    /// gone or another one by now, so nothing that somebody made is ever lost.
    pub fn apply(&self, pins: &mut Vec<Pin>) {
        let at = self.from.as_ref().and_then(|from| pins.iter().position(|p| p == from));
        match (at, &self.to) {
            (Some(at), Some(to)) => pins[at] = to.clone(),
            (Some(at), None) => drop(pins.remove(at)),
            // Two that are the same in all would lie on each other.
            (None, Some(to)) if !pins.contains(to) => pins.push(to.clone()),
            (None, _) => {}
        }
    }
}

const HEAD: &str = "\
# Your pins, the same for all characters. The addon writes this file, and neither an update nor a reset touches it.
# You can change it too: the game takes it over when you save. The next change in the game writes it new, without comments of yours.
#
# zone and map are the game's numbers, and at is how far to the east and the north of the middle of the zone. The rest can be left out.
";

/// All of the file. `zones`: their names, for whoever reads it.
pub fn write(pins: &[Pin], zones: &BTreeMap<u16, String>) -> String {
    let mut out = String::from(HEAD);
    let all = |names: Vec<&str>| names.join(", ");
    let symbols = all(Symbol::ALL.map(|s| s.0).into());
    let _ = writeln!(out, "# symbol: {symbols}\n# colour: {}", all(PinColour::ALL.map(|c| c.0).into()));
    let _ = writeln!(out, "# number: 1 to 9\n# name: at most {LETTERS} letters\n\npins = [");
    let mut sorted: Vec<_> = pins.iter().collect();
    sorted.sort_by_key(|p| p.map);
    let mut last = None;
    for Pin { map: MapId { zone, map }, at, look, name } in sorted {
        if last.replace(*zone) != Some(*zone) {
            let zone =
                zones.get(zone).map_or_else(|| format!("Zone {zone}"), |name| name.replace(char::is_control, ""));
            let _ = writeln!(out, "    # {zone}");
        }
        let [east, north] = at.map(|v| f64::from(v) / 100.0);
        let _ = write!(out, "    {{ zone = {zone}, map = {map}, at = [{east}, {north}]");
        let _ = write!(out, ", symbol = \"{}\", colour = \"{}\"", look.symbol.name(), look.colour.name());
        if look.number > 0 {
            let _ = write!(out, ", number = {}", look.number);
        }
        if !name.is_empty() {
            let _ = write!(out, ", name = {}", quoted(name));
        }
        out.push_str(" },\n");
    }
    out + "]\n"
}

/// What a file says.
#[derive(Debug, Default, PartialEq)]
pub struct Read {
    /// Those that are right.
    pub pins: Vec<Pin>,
    pub mistakes: Vec<Mistake>,
    /// The text could not be taken apart: nobody knows what was in it.
    pub broken: bool,
}

pub fn read(text: &str) -> Read {
    let mut r = Reader::new(text);
    let (broken, empty) = (r.unreadable(), !r.has("pins"));
    let (pins, listed) = r.list("pins", one);
    let mut mistakes = r.end().0;
    if empty && !broken {
        // The game always writes the list, so somebody or something has emptied the file.
        let says =
            "There is no list \"pins\". Put \"pins before.toml\" in its place, or delete it to begin without pins.";
        mistakes.insert(0, Mistake { line: 1, says: says.into() });
    }
    Read { pins, mistakes, broken: broken || empty || !listed }
}

/// `None` when it cannot be known where it is. Anything else that is wrong is as if it was left out.
fn one(s: &mut Section, start: usize) -> Option<Pin> {
    let (mut zone, mut map, mut number) = (None, None, 0);
    let mut at = None;
    let mut look = Look::default();
    s.value("zone", &mut zone, |v| whole(v, 0, u16::MAX).map(Some));
    s.value("map", &mut map, |v| whole(v, 0, u8::MAX.into()).map(|n| Some(n as u8)));
    s.value("at", &mut at, |value| {
        let two = value.as_array().and_then(|all| {
            let [east, north] = &all[..] else { return None };
            Pin::place([crate::read::number(east.get_ref())?, crate::read::number(north.get_ref())?])
        });
        two.map(Some).ok_or_else(|| "two numbers in brackets, such as at = [12.5, -30]".into())
    });
    s.one("symbol", &Symbol::ALL, &mut look.symbol);
    s.one("colour", &PinColour::ALL, &mut look.colour);
    s.value("number", &mut number, |v| whole(v, 1, 9));
    look.number = number as u8;
    let mut name = String::new();
    s.text("name", LETTERS, &mut name);
    for key in ["zone", "map", "at"] {
        if !s.has(key) {
            s.wrong(start, "pins", &format!("\"{key}\" in each pin"));
        }
    }
    Some(Pin { map: MapId { zone: zone?, map: map? }, at: at?, look, name })
}

fn whole(value: &toml::de::DeValue, least: u16, most: u16) -> Result<u16, String> {
    let number = crate::read::number(value).filter(|n| n.fract() == 0.0);
    let number = number.filter(|n| (f32::from(least)..=f32::from(most)).contains(n));
    number.map(|n| n as u16).ok_or_else(|| format!("a whole number from {least} to {most}"))
}

#[cfg(test)]
mod tests {
    use super::*;

    fn pin(zone: u16, east: i32, name: &str) -> Pin {
        Pin { map: MapId { zone, map: 1 }, at: [east, -12345], look: Look::default(), name: name.into() }
    }

    #[test]
    fn what_is_written_is_read_again() {
        let mut pins = vec![pin(100, 5, "Gr\u{fc}n \"a\" \\ # b"), pin(3, -1_000_000, ""), pin(100, 0, "\u{17e}")];
        for (n, (_, symbol)) in Symbol::ALL.into_iter().enumerate() {
            let look = Look { symbol, colour: PinColour::ALL[n % 4].1, number: n as u8 % 10 };
            pins.push(Pin { look, ..pin(100, n as i32, "x") });
        }
        let text = write(&pins, &[(3, "Somewhere".to_string())].into());
        assert!(text.contains("    # Somewhere\n    { zone = 3, map = 1, at = [-10000, -123.45], symbol"), "{text}");
        assert!(text.contains("    # Zone 100\n"));
        pins.sort_by_key(|p| p.map);
        assert_eq!(read(&text), Read { pins, ..Default::default() }, "{text}");
        assert_eq!(read(&write(&[], &BTreeMap::new())), Read::default());
    }

    #[test]
    fn a_mistake_in_one_pin_leaves_the_others() {
        let good = "{ zone = 1, map = 0, at = [1, 2] }";
        for (bad, says, stays) in [
            ("{ map = 0, at = [1, 2] }", "\"zone\" in each pin", false),
            ("{ zone = 1.5, map = 0, at = [1, 2] }", "a whole number from 0 to 65535", false),
            ("{ zone = 1, map = 0, at = [1] }", "such as at = [12.5, -30]", false),
            ("{ zone = 1, map = 0, at = [1, 2e9] }", "two numbers", false),
            ("{ zone = 2, map = 0, at = [1, 2], symbol = \"star\" }", "circle, diamond", true),
            ("{ zone = 2, map = 0, at = [1, 2], number = 0 }", "from 1 to 9", true),
            ("{ zone = 2, map = 0, at = [1, 2], nmae = \"x\" }", "There can be: zone, map, at", true),
            ("3", "in { }", false),
        ] {
            let read = read(&format!("pins = [\n{good},\n{bad},\n{good}]"));
            assert_eq!((read.pins.len(), read.broken), (2 + usize::from(stays), false), "{bad}");
            assert!(!read.mistakes.is_empty() && read.mistakes[0].line == 3, "{bad}: {:?}", read.mistakes);
            assert!(read.mistakes.iter().any(|m| m.says.contains(says)), "{bad}: {:?}", read.mistakes);
        }
        for broken in ["", "# mine", "pins = [", "pins = 3", "pins = [{ zone = 1 ]"] {
            assert!(read(broken).broken && read(broken).mistakes.len() == 1, "{broken}");
        }
    }

    #[test]
    fn changes_go_on_whatever_is_there() {
        let (a, b, c) = (pin(1, 1, "a"), pin(1, 1, "b"), pin(1, 1, "c"));
        let after = |pins: &[&Pin], from: Option<&Pin>, to: Option<&Pin>| {
            let mut pins: Vec<_> = pins.iter().map(|p| (*p).clone()).collect();
            Change { id: 1, from: from.cloned(), to: to.cloned() }.apply(&mut pins);
            pins.iter().map(|p| p.name.clone()).collect::<String>()
        };
        assert_eq!(after(&[&a, &c], Some(&a), Some(&b)), "bc");
        assert_eq!(after(&[&a, &c], Some(&a), None), "c");
        assert_eq!(after(&[&c], None, Some(&a)), "ca");
        // Somebody else deleted it, or made something else of it: this one stays, and so does the other.
        assert_eq!(after(&[], Some(&a), Some(&b)), "b");
        assert_eq!(after(&[&c], Some(&a), Some(&b)), "cb");
        assert_eq!(after(&[&c], Some(&a), None), "c");
        assert_eq!(after(&[&b], None, Some(&b)), "b");
    }

    #[test]
    fn there_is_room_up_to_a_limit() {
        let many = |count: usize, zone: fn(usize) -> u16| (0..count).map(|n| pin(zone(n), 0, "")).collect::<Vec<_>>();
        let map = pin(1, 0, "").map;
        assert!(has_room(many(ON_A_MAP - 1, |_| 1).iter(), map) && !has_room(many(ON_A_MAP, |_| 1).iter(), map));
        assert!(has_room(many(ON_A_MAP, |_| 2).iter(), map));
        assert!(!has_room(many(ON_ALL, |n| 2 + (n % 50) as u16).iter(), map));
        // The fullest file that the game writes is far below what it reads.
        let longest = "\\".repeat(LETTERS);
        let all: Vec<_> = (0..ON_ALL).map(|n| pin(n as u16, -999_999, &longest)).collect();
        assert!((write(&all, &BTreeMap::new()).len() as u64) < FILE / 2);
    }
}
