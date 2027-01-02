//! Whom the map may show as a dot, and the list of them for the core. Nothing here reads memory or asks Windows, so its tests run
//! everywhere: `cargo test -p rm-game`, through `tests/pure.rs`. `crowd` has the reading.
use rm_core::draw::length;
use rm_core::state::{Crowd, Group, Kind, Name, Snapshot, Someone, World};

/// How many places the game's table of characters has.
pub const PLACES: usize = 0x900;

/// What the game keeps about one character, as far as the rule and the list need it. The names are those of Ashita's entity.h.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Character {
    /// The server's number, the same wherever the character goes.
    pub id: u32,
    /// Ends with a zero.
    pub name: [u8; 28],
    pub at: World,
    /// To the player, in yalms, squared, without the height.
    pub distance: f32,
    /// What the object is made of: 0 to 2 and 6 to 8 are people, animals and things, 3 doors, 4 lifts, 5 ships.
    pub made: u8,
    /// The first number of the look, which for `made` 2 and 7 is the whole model.
    pub model: u16,
    /// The first words of `Render`.
    pub flags: [u32; 5],
    /// Where the object is that is drawn for the character, 0 when there is none.
    pub actor: usize,
    pub status: u32,
    pub spawn: u32,
    /// Not 0: a player who plays as a monster.
    pub monstrosity: u16,
}

/// The player, whose own numbers the rule needs too.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Me {
    pub index: u16,
    /// The player's pet, 0 for none.
    pub pet: u16,
}

// Bits of `spawn`. The game works them out anew in each frame.
const PLAYER: u32 = 0x1;
const IN_PARTY: u32 = 0x4;
const IN_ALLIANCE: u32 = 0x8;
const MONSTER: u32 = 0x10;
/// The pet of some player.
const PET: u32 = 0x100;

/// Whether the game shows this character to the player now, so that a dot tells nothing new. In both launchers, as the table is the
/// game's own.
///
/// This is Windower's `valid_target`, and then what the game itself asks before it puts a character on its compass, read in its
/// code. In doubt somebody is left out.
///
/// `drawn` gives two bytes of the character's object, `None` when there is none. It is asked only about those whom nothing else
/// leaves out, as in the game: nobody knows whether the object of the others is still there.
pub fn is_shown(index: u16, c: &Character, me: Me, drawn: impl FnOnce() -> Option<[u8; 2]>) -> bool {
    let [f0, f1, f2, _, f4] = c.flags;
    // An empty place, or one of a character that is not set up yet.
    if c.id == 0 || c.spawn == 0 {
        return false;
    }
    // The player, who has the arrow.
    if index == me.index {
        return false;
    }
    // valid_target: the server has not hidden the character or taken it away, and it is within 50 yalms. Beyond that the game keeps
    // a place that may be old. Not a number is no distance.
    if f0 & 0x4000 != 0 || !(0.0..2500.0).contains(&c.distance) {
        return false;
    }
    // In the world: set when the game has made its object, cleared when it is gone.
    if f0 & 0x200 == 0 {
        return false;
    }
    // Kept in the table but not drawn: hidden by the game, asleep because it is far away, or out of date since the server said that
    // it left.
    if f0 & 0x8000 != 0 || f0 & 0x4_0000 != 0 || f1 & 0x1000 != 0 {
        return false;
    }
    // Hidden by the scene that it takes part in.
    if f0 & 0x80 != 0 && f0 & 0x2_0000 != 0 {
        return false;
    }
    // Nobody sees another player who is Invisible.
    if f2 & 0x40 != 0 {
        return false;
    }
    // The server says that it is no target, such as a monster under the ground.
    if f2 & 0x10 != 0 {
        return false;
    }
    // Its name is hidden, by the server or by a scene; the compass leaves out all three.
    if f4 & 0x80 != 0 || f4 & 0x8000 != 0 || f4 & 0x20_0000 != 0 {
        return false;
    }
    // Doors, lifts and ships.
    if !matches!(c.made, 0..=2 | 6..=8) {
        return false;
    }
    // Things that look like a character to the game. It leaves out the same models.
    if matches!(c.made, 2 | 7) && matches!(c.model, 0x32..=0x3B | 0x737..=0x746 | 0x974..=0x978 | 0x9BA..=0x9BE) {
        return false;
    }
    // Dead: it is about to fade. A player lies there until somebody helps, and stays on the map. 49 is no longer there either.
    if c.spawn & PLAYER == 0 && matches!(c.status, 2 | 3 | 49) {
        return false;
    }
    // The game shows another name than this one.
    if c.monstrosity != 0 {
        return false;
    }
    // No name to show: the game counts one that begins with a space as empty. One without an end is no name.
    if known_name(&c.name).is_none() {
        return false;
    }
    // No zone is as large as this. Not a number is no place.
    if ![c.at.east, c.at.north, c.at.height].iter().all(|n| n.abs() < 10_000.0) {
        return false;
    }
    // Its model is not there (yet), or hidden: by its own flag, or when the game shows only a few of a crowd.
    drawn().is_some_and(|[a, b]| a & 0x80 == 0 && b & 1 == 0)
}

/// Whether this is a monster that lies there dead, and that the game would show to the player else.
fn is_fallen(index: u16, c: &Character, me: Me, drawn: impl FnOnce() -> Option<[u8; 2]>) -> bool {
    matches!(c.status, 2 | 3)
        && kind(c.spawn) == Kind::Monster
        && is_shown(index, &Character { status: 0, ..*c }, me, drawn)
}

pub fn kind(spawn: u32) -> Kind {
    let on_our_side = spawn & (PET | IN_PARTY | IN_ALLIANCE) != 0; // pets and trusts can count as monsters
    if spawn & PLAYER != 0 {
        Kind::Player
    } else if spawn & MONSTER != 0 && !on_our_side {
        Kind::Monster
    } else {
        Kind::Npc
    }
}

/// Everybody in the player's own party has both bits.
pub fn group(index: u16, spawn: u32, me: Me) -> Group {
    if me.pet != 0 && index == me.pet {
        Group::Pet
    } else if spawn & IN_PARTY != 0 {
        Group::Party
    } else if spawn & IN_ALLIANCE != 0 {
        Group::Alliance
    } else {
        Group::None
    }
}

/// The game, as the list needs it.
pub trait Game {
    fn me(&self) -> Me;
    /// `None` for an empty place.
    fn character(&self, index: u16) -> Option<Character>;
    /// See `is_shown`.
    fn drawn(&self, c: &Character) -> Option<[u8; 2]>;
    /// The game's number of the map at a place. Costs about 5 microseconds.
    fn map_at(&mut self, at: World) -> Option<u8>;
}

/// Seconds between two lists.
const PERIOD: f64 = 0.2;
/// So many floors are asked for in a frame: 40 microseconds.
const FLOORS: usize = 8;
/// Who has moved further than this, in yalms, may be on another floor, and is asked for again.
const STEP: f32 = 1.0;
/// Who has moved further than this since then did not walk there, or a crowd keeps us busy: we know nothing any more.
const LOST: f32 = 10.0;
/// The same in height: another storey.
const STOREY: f32 = 5.0;
/// Who stands still is asked for again after so many seconds.
const AGAIN: f64 = 2.0;

/// What the game said about a floor.
#[derive(Clone, Copy)]
struct Answer {
    map: Option<u8>,
    seconds: f64,
    /// The number of the list that had them here.
    list: u32,
    at: World,
}

/// What we know about the floor of a character. The game gives a wrong number now and then for a moment, so a number counts when
/// it comes twice in a row, for two lists.
#[derive(Clone, Copy, Default)]
struct Floor {
    /// Whose it is: another character can get the same index. 0 for nobody.
    id: u32,
    last: Option<Answer>,
    /// Whether the answer before that was the same.
    sure: bool,
}

impl Floor {
    /// Whether to ask, `urgent`: about those who have no dot without an answer, or soon will not.
    fn is_due(&self, seconds: f64, list: u32, at: World, urgent: bool) -> bool {
        let Some(last) = self.last else { return urgent };
        if !self.sure || is_apart(last.at, at, LOST / 2.0, STOREY / 2.0) {
            return urgent && last.list != list;
        }
        !urgent && (seconds - last.seconds > AGAIN || is_apart(last.at, at, STEP, STEP))
    }

    fn hear(&mut self, new: Answer) {
        self.sure = self.last.is_some_and(|l| l.map == new.map && !is_apart(l.at, new.at, LOST, STOREY));
        self.last = Some(new);
    }

    /// The map of somebody who is here now, `None` while there is a doubt.
    fn map(&self, at: World) -> Option<u8> {
        self.last.filter(|l| self.sure && !is_apart(l.at, at, LOST, STOREY))?.map
    }
}

/// Makes a new list five times a second, and finds out floors, a few in each frame.
pub struct Watcher {
    next: f64,
    /// By the character's index.
    floors: Vec<Floor>,
    /// Whose floor is looked at next, as a place in the list, so that all get their turn.
    turn: usize,
}

impl Default for Watcher {
    fn default() -> Self {
        Self { next: 0.0, floors: vec![Floor::default(); PLACES], turn: 0 }
    }
}

impl Watcher {
    /// Once a frame. `game` has the zone and the game in it, `None` while the player is in no zone or everything hides. True when
    /// `crowd` has changed.
    pub fn look(&mut self, seconds: f64, game: Option<(u16, &mut impl Game)>, crowd: &mut Crowd) -> bool {
        let zone = game.as_ref().map(|(zone, _)| *zone);
        if zone.is_none() && !crowd.who.is_empty() {
            self.floors.fill(Floor::default());
        }
        let Some((_, game)) = game.filter(|(zone, _)| *zone == crowd.zone) else {
            // Nobody of the last zone stays. The first list of the next one waits a little, until the game has filled its table.
            self.next = seconds + PERIOD;
            let changed = zone.is_some() || !crowd.who.is_empty();
            if let Some(zone) = zone {
                crowd.zone = zone;
                self.floors.fill(Floor::default());
            }
            crowd.who.clear();
            crowd.fallen.clear();
            crowd.number = crowd.number.wrapping_add(changed.into());
            return changed;
        };
        let due = seconds >= self.next;
        if due {
            self.next = seconds + PERIOD;
            self.list(game, crowd);
        }
        self.ask_for_floors(seconds, game, crowd);
        due
    }

    fn list(&mut self, game: &impl Game, crowd: &mut Crowd) {
        crowd.number = crowd.number.wrapping_add(1);
        crowd.who.clear();
        crowd.fallen.clear();
        let me = game.me();
        for (index, floor) in (0..).zip(&mut self.floors) {
            let shows = |c: &Character| is_shown(index, c, me, || game.drawn(c));
            let fallen = |c: &Character| is_fallen(index, c, me, || game.drawn(c));
            let c = game
                .character(index)
                .and_then(|c| Some((c, if shows(&c) { false } else { fallen(&c).then_some(true)? })));
            let Some((c, fallen)) = c else {
                // They may come back somewhere else.
                floor.id = 0;
                continue;
            };
            if floor.id != c.id {
                *floor = Floor { id: c.id, ..Default::default() };
            }
            let list = if fallen { &mut crowd.fallen } else { &mut crowd.who };
            list.push(Someone {
                index,
                kind: kind(c.spawn),
                group: group(index, c.spawn, me),
                at: c.at,
                map: floor.map(c.at),
                name: name(&c.name),
            });
        }
    }

    /// Asks for the floors of a few, the urgent ones first, and all in turn. They are in the next list.
    fn ask_for_floors(&mut self, seconds: f64, game: &mut impl Game, crowd: &Crowd) {
        let (mut left, count) = (FLOORS, crowd.who.len() + crowd.fallen.len());
        for urgent in [true, false] {
            for _ in 0..count {
                if left == 0 {
                    return;
                }
                self.turn = (self.turn + 1) % count;
                let one = crowd.who.get(self.turn).unwrap_or_else(|| &crowd.fallen[self.turn - crowd.who.len()]);
                let Someone { index, at, .. } = *one;
                let floor = &mut self.floors[usize::from(index)];
                if floor.is_due(seconds, crowd.number, at, urgent) {
                    floor.hear(Answer { map: game.map_at(at), seconds, list: crowd.number, at });
                    left -= 1;
                }
            }
        }
    }
}

fn is_apart(a: World, b: World, far: f32, high: f32) -> bool {
    length(a.east - b.east, a.north - b.north) > far || (a.height - b.height).abs() > high
}

/// What the game calls somebody, whether they show or not; `None` without a name.
pub fn known_name(from: &[u8; 28]) -> Option<Name> {
    (from[0] > b' ' && from.contains(&0)).then(|| name(from))
}

/// What comes before the zero, cut to what fits.
fn name(from: &[u8; 28]) -> Name {
    let mut name = Name::default();
    let length = from.iter().position(|b| *b == 0).unwrap_or(0).min(name.0.len());
    name.0[..length].copy_from_slice(&from[..length]);
    name
}

/// For `rmap who`: at most ten of those on the player's map, from the one with this number on, counted from 1. About the others
/// it says nothing, as the map itself. `on`: the map of somebody, from the game's number and their place.
pub fn report(
    crowd: &Crowd,
    now: &Snapshot,
    from: usize,
    on: impl Fn(Option<u8>, World) -> Option<u8> + Copy,
) -> impl Iterator<Item = String> {
    const ROWS: usize = 10;
    let home = on(now.map, now.at);
    let here = move |s: &&Someone| home.is_some() && on(s.map, s.at) == home;
    let count = crowd.who.iter().filter(here).count();
    let skip = from.saturating_sub(1).min(count);
    let last = (skip + ROWS).min(count);
    let target = now.target.map_or("none".into(), |t| t.to_string());
    let head = format!("Dots {} to {last} of {count}, zone {}, target {target}:", from.min(last), crowd.zone);
    let rows = crowd.who.iter().filter(here).skip(skip).take(ROWS).map(move |s| {
        let far = length(s.at.east - now.at.east, s.at.north - now.at.north);
        let map = home.map_or("-".into(), |m| m.to_string());
        let kind = match s.kind {
            Kind::Player => "player",
            Kind::Npc => "npc",
            Kind::Monster => "monster",
        };
        let group = match s.group {
            Group::None => "none",
            Group::Party => "party",
            Group::Alliance => "alliance",
            Group::Pet => "pet",
        };
        let name = String::from_utf8_lossy(&s.name.0);
        format!("{} {kind} {group} {far:.1} map {map} \"{}\"", s.index, name.trim_end_matches('\0'))
    });
    std::iter::once(head).chain(rows)
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeMap;

    const ME: Me = Me { index: 1024, pet: 1800 };

    fn named(text: &str) -> [u8; 28] {
        let mut name = [0; 28];
        name[..text.len()].copy_from_slice(text.as_bytes());
        name
    }

    /// As the game has a bat in Horutoto, and with other `spawn` a player or an NPC.
    fn bat() -> Character {
        Character {
            id: 0x0106_409F,
            name: named("Seeker Bats"),
            at: World { east: -102.3, north: -52.3, height: -0.5 },
            distance: 22.2,
            made: 2,
            model: 0x100,
            flags: [0x4040_2200, 0x0200_0448, 0, 0x2000_0000, 0],
            actor: 1,
            status: 0,
            spawn: MONSTER,
            monstrosity: 0,
        }
    }

    fn shown(change: impl FnOnce(&mut Character)) -> bool {
        let mut c = bat();
        change(&mut c);
        is_shown(159, &c, ME, || Some([0, 0]))
    }

    #[test]
    fn whom_the_game_shows() {
        assert!(shown(|_| ()));
        assert!(shown(|c| c.distance = 0.0));
        assert!(shown(|c| c.distance = 2499.9));
        for made in [0, 1, 2, 6, 7, 8] {
            assert!(shown(|c| c.made = made), "{made}");
        }
        // Flags that the game sets on characters that anybody can see.
        assert!(shown(|c| c.flags = [0x4050_0200, 0x0000_2800, 0, 0x2010_0000, 0]));
        assert!(shown(|c| c.flags = [0xC040_2200, 0x0200_0800, 0, 0x2030_0000, 0]));
        // Taking part in a scene does not hide, nor does a flag of the scene on somebody who takes no part.
        assert!(shown(|c| c.flags[0] |= 0x80));
        assert!(shown(|c| c.flags[0] |= 0x2_0000));
    }

    #[test]
    fn whom_the_game_does_not_show() {
        type Change = fn(&mut Character);
        let cases: [(&str, Change); 33] = [
            ("an empty place", |c| c.id = 0),
            ("not set up yet", |c| c.spawn = 0),
            ("hidden by the server", |c| c.flags[0] |= 0x4000),
            ("too far", |c| c.distance = 2500.0),
            ("no distance", |c| c.distance = f32::NAN),
            ("below 0", |c| c.distance = -1.0),
            ("not in the world", |c| c.flags[0] &= !0x200),
            ("hidden by the game", |c| c.flags[0] |= 0x8000),
            ("asleep", |c| c.flags[0] |= 0x4_0000),
            ("out of date", |c| c.flags[1] |= 0x1000),
            ("hidden by its scene", |c| c.flags[0] |= 0x2_0080),
            ("Invisible", |c| c.flags[2] |= 0x40),
            ("no target", |c| c.flags[2] |= 0x10),
            ("name hidden 1", |c| c.flags[4] |= 0x80),
            ("name hidden 2", |c| c.flags[4] |= 0x8000),
            ("name hidden 3", |c| c.flags[4] |= 0x20_0000),
            ("a door", |c| c.made = 3),
            ("a lift", |c| c.made = 4),
            ("a ship", |c| c.made = 5),
            ("something new", |c| c.made = 9),
            ("a thing 1", |c| c.model = 0x32),
            ("a thing 2", |c| c.model = 0x740),
            ("a thing 3", |c| c.model = 0x978),
            ("a thing 4", |c| (c.made, c.model) = (7, 0x9BA)),
            ("dead", |c| c.status = 2),
            ("dead in a fight", |c| c.status = 3),
            ("gone", |c| c.status = 49),
            ("a player as a monster", |c| (c.spawn, c.monstrosity) = (PLAYER, 1)),
            ("no name", |c| c.name = named("")),
            ("a blank name", |c| c.name = named(" x")),
            ("a name without an end", |c| c.name = [b'x'; 28]),
            ("nowhere", |c| c.at.north = f32::NAN),
            ("beyond every zone", |c| c.at.height = -1e30),
        ];
        for (what, change) in cases {
            let mut c = bat();
            change(&mut c);
            assert!(!is_shown(159, &c, ME, || panic!("nobody may look at the object: {what}")), "{what}");
        }
        for (what, index, drawn) in [
            ("the player", ME.index, Some([0, 0])),
            ("no model", 159, None),
            ("hidden model 1", 159, Some([0x80, 0])),
            ("hidden model 2", 159, Some([0, 1])),
        ] {
            assert!(!is_shown(index, &bat(), ME, || drawn), "{what}");
        }
    }

    #[test]
    fn a_dead_player_stays() {
        assert!(shown(|c| (c.made, c.spawn, c.status) = (0, PLAYER | IN_PARTY | IN_ALLIANCE, 3)));
        assert!(shown(|c| (c.made, c.spawn, c.model) = (0, PLAYER, 0x32)), "a face, not a model");
    }

    #[test]
    fn kinds_and_groups() {
        for (spawn, want) in [
            (0x01, (Kind::Player, Group::None)),
            (0x02, (Kind::Npc, Group::None)),
            (0x10, (Kind::Monster, Group::None)),
            (0x0D, (Kind::Player, Group::Party)),
            (0x09, (Kind::Player, Group::Alliance)),
            (0x0E, (Kind::Npc, Group::Party)),     // a trust
            (0x1C, (Kind::Npc, Group::Party)),     // one that counts as a monster
            (0x102, (Kind::Npc, Group::None)),     // a pet
            (0x110, (Kind::Npc, Group::None)),     // a charmed monster
            (0x401, (Kind::Player, Group::None)),  // in Ballista
            (0x810, (Kind::Monster, Group::None)), // a bit that says nothing here
        ] {
            assert_eq!((kind(spawn), group(159, spawn, ME)), want, "{spawn:#x}");
        }
        assert_eq!((kind(0x102), group(ME.pet, 0x102, ME)), (Kind::Npc, Group::Pet));
        assert_eq!(group(0, 0x102, Me { pet: 0, ..ME }), Group::None, "0 is no pet");
    }

    #[derive(Default)]
    struct Town {
        who: BTreeMap<u16, Character>,
        asked: Vec<World>,
        /// The next answers, instead of the right ones.
        wrong: Vec<u8>,
    }
    impl Game for Town {
        fn me(&self) -> Me {
            ME
        }
        fn character(&self, index: u16) -> Option<Character> {
            self.who.get(&index).copied()
        }
        fn drawn(&self, _: &Character) -> Option<[u8; 2]> {
            Some([0, 0])
        }
        fn map_at(&mut self, at: World) -> Option<u8> {
            self.asked.push(at);
            self.wrong.pop().or(Some(at.height as u8))
        }
    }

    fn town(people: u16) -> Town {
        let one =
            |i: u16| Character { id: 7000 + u32::from(i), at: World { height: 4.0, ..World::default() }, ..bat() };
        Town { who: (1..=people).map(|i| (i, one(i))).collect(), ..Town::default() }
    }

    const FRAME: f64 = 1.0 / 60.0;

    #[test]
    fn five_lists_a_second_without_new_memory() {
        let (mut watcher, mut crowd, mut town) = (Watcher::default(), Crowd::default(), town(200));
        let mut look = |frame: i32| watcher.look(f64::from(frame) * FRAME, Some((100, &mut town)), &mut crowd);
        assert!(look(0), "the zone is new");
        let lists = (1..=120).filter(|frame| look(*frame)).count();
        assert!((9..=10).contains(&lists), "{lists}");
        assert_eq!((crowd.zone, crowd.who.len(), crowd.number), (100, 200, 1 + lists as u32));
        let memory = crowd.who.as_ptr();
        (0..60).for_each(|n| {
            watcher.look(3.0 + f64::from(n) * FRAME, Some((100, &mut town)), &mut crowd);
        });
        assert_eq!(memory, crowd.who.as_ptr());
    }

    #[test]
    fn nobody_of_the_last_zone_stays() {
        let (mut watcher, mut crowd, mut town) = (Watcher::default(), Crowd::default(), town(3));
        watcher.look(0.0, Some((100, &mut town)), &mut crowd);
        watcher.look(1.0, Some((100, &mut town)), &mut crowd);
        assert_eq!(crowd.who.len(), 3);
        // Hidden: told once.
        let before = crowd.number;
        assert!(watcher.look(1.1, None::<(u16, &mut Town)>, &mut crowd));
        assert_eq!((crowd.who.len(), crowd.number), (0, before + 1));
        assert!(!watcher.look(1.2, None::<(u16, &mut Town)>, &mut crowd));
        // Back again: not at once.
        assert!(!watcher.look(1.21, Some((100, &mut town)), &mut crowd));
        assert!(watcher.look(1.5, Some((100, &mut town)), &mut crowd) && crowd.who.len() == 3);
        // Another zone without a frame between.
        assert!(watcher.look(1.51, Some((101, &mut town)), &mut crowd));
        assert_eq!((crowd.zone, crowd.who.len()), (101, 0));
        assert!(watcher.look(1.8, Some((101, &mut town)), &mut crowd) && crowd.who.len() == 3);
    }

    /// The watcher at work, frame by frame.
    struct Look {
        watcher: Watcher,
        crowd: Crowd,
        town: Town,
        time: f64,
    }
    impl Look {
        fn at(town: Town) -> Self {
            Self { watcher: Watcher::default(), crowd: Crowd::default(), town, time: 0.0 }
        }
        fn frame(&mut self) -> bool {
            let before = self.town.asked.len();
            self.time += FRAME;
            let new = self.watcher.look(self.time, Some((100, &mut self.town)), &mut self.crowd);
            assert!(self.town.asked.len() - before <= FLOORS);
            new
        }
        /// Up to the next list.
        fn list(&mut self) {
            while !self.frame() {}
        }
        fn map(&self, index: u16) -> Option<u8> {
            self.crowd.who.iter().find(|w| w.index == index).unwrap().map
        }
        fn move_to(&mut self, index: u16, east: f32, height: f32) {
            self.town.who.get_mut(&index).unwrap().at = World { east, height, north: 0.0 };
        }
    }

    #[test]
    fn floors_come_a_few_at_a_time_and_mostly_for_who_moves() {
        let mut l = Look::at(town(20));
        (0..2).for_each(|_| l.list());
        assert!(l.crowd.who.len() == 20 && l.crowd.who.iter().all(|w| w.map.is_none()), "nobody knows yet");
        (0..2).for_each(|_| l.list());
        assert!(l.crowd.who.iter().all(|w| w.map == Some(4)), "{:?}", l.crowd.who);
        assert_eq!(l.town.asked.len(), 40, "each is asked for twice");
        l.move_to(5, 0.9, 4.0);
        (0..3).for_each(|_| l.list());
        assert_eq!(l.town.asked.len(), 40, "a small step");
        for step in 1..4 {
            l.move_to(5, step as f32 * 2.0, 4.0);
            l.list();
            assert_eq!(l.map(5), Some(4), "who walks stays on the map");
        }
        assert!((42..=43).contains(&l.town.asked.len()), "{}", l.town.asked.len());
        let before = l.town.asked.len();
        (0..11).for_each(|_| l.list());
        assert!((20..=24).contains(&(l.town.asked.len() - before)), "all again after two seconds");
        l.town.who.get_mut(&5).unwrap().id = 1;
        l.list();
        assert_eq!(l.map(5), None, "somebody else with the same index");
    }

    #[test]
    fn floors_come_also_when_every_frame_has_a_list() {
        let (mut watcher, mut crowd, mut town) = (Watcher::default(), Crowd::default(), town(3));
        for n in 0..8 {
            watcher.look(f64::from(n) * 0.25, Some((100, &mut town)), &mut crowd);
        }
        assert!(crowd.who.len() == 3 && crowd.who.iter().all(|w| w.map == Some(4)), "{:?}", crowd.who);
    }

    #[test]
    fn dead_monsters_are_on_a_list_of_their_own() {
        let mut l = Look::at(town(5));
        let change = |l: &mut Look, index, change: fn(&mut Character)| change(l.town.who.get_mut(&index).unwrap());
        // One is dead already when it is seen first, the others are no monsters or nobody would see them.
        change(&mut l, 1, |c| c.status = 3);
        change(&mut l, 2, |c| (c.status, c.spawn) = (3, 0x02));
        change(&mut l, 3, |c| (c.status, c.spawn) = (3, 0x110));
        change(&mut l, 4, |c| (c.status, c.distance) = (3, 2500.0));
        (0..4).for_each(|_| l.list());
        let fallen = |l: &Look| l.crowd.fallen.iter().map(|w| (w.index, w.kind, w.map)).collect::<Vec<_>>();
        assert_eq!(fallen(&l), [(1, Kind::Monster, Some(4))]);
        assert!(l.crowd.who.iter().map(|w| w.index).eq([5]));
        // One that dies keeps its map.
        change(&mut l, 5, |c| c.status = 2);
        l.list();
        assert_eq!(fallen(&l), [(1, Kind::Monster, Some(4)), (5, Kind::Monster, Some(4))]);
        assert!(l.crowd.who.is_empty());
        l.town.who.clear();
        l.list();
        assert!(l.crowd.fallen.is_empty());
    }

    #[test]
    fn a_rider_in_a_crowd_keeps_their_dot() {
        let mut l = Look::at(town(200));
        (0..12).for_each(|_| l.list());
        // Everybody walks, one rides at 12 yalms a second.
        for n in 1..60 {
            (1..=200).for_each(|i| l.move_to(i, n as f32 * if i == 7 { 2.4 } else { 1.0 }, 4.0));
            l.list();
            assert!(l.crowd.who.iter().all(|w| w.map == Some(4)), "{n}");
        }
    }

    #[test]
    fn one_wrong_answer_puts_nobody_on_another_floor() {
        // At the first look, and later for somebody who stands.
        for first in [true, false] {
            let mut l = Look::at(town(1));
            for n in 0..600 {
                if n == if first { 0 } else { 300 } {
                    l.town.wrong = vec![9];
                }
                l.frame();
                assert!(l.crowd.who.iter().all(|w| matches!(w.map, None | Some(4))), "{n}");
            }
            assert_eq!((l.map(1), l.town.wrong.len()), (Some(4), 0));
        }
    }

    #[test]
    fn nobody_keeps_a_floor_that_they_left() {
        let mut l = Look::at(town(1));
        let settle = |l: &mut Look| (0..4).for_each(|_| l.list());
        // Never the old one again, and then the new one.
        let ends_on = |l: &mut Look, old: u8, new: u8, what: &str| {
            for _ in 0..4 {
                l.list();
                assert_ne!(l.map(1), Some(old), "{what}");
            }
            assert_eq!(l.map(1), Some(new), "{what}");
        };
        settle(&mut l);
        assert_eq!(l.map(1), Some(4));

        let gone = l.town.who.remove(&1).unwrap();
        l.list();
        l.town.who.insert(1, gone);
        l.move_to(1, 0.0, 5.0);
        ends_on(&mut l, 4, 5, "comes back");

        l.watcher.look(l.time, None::<(u16, &mut Town)>, &mut l.crowd);
        l.move_to(1, 0.0, 6.0);
        ends_on(&mut l, 5, 6, "after a cutscene");

        l.move_to(1, 0.0, 12.0);
        ends_on(&mut l, 6, 12, "a warp to another storey");
    }

    #[test]
    fn names_are_cut_like_the_watched_ones() {
        assert_eq!(name(&named("Goblin Bounty Hunter")), Name::new("Goblin Bounty Hunter"));
        assert_eq!(name(&named("Abcdefghijklmnopqrstuvwxyz")), Name::new("Abcdefghijklmnopqrstuvwxyz"));
        let mut old = named("Bee");
        old[4..8].copy_from_slice(b"rest");
        assert_eq!(name(&old), Name::new("Bee"));
    }

    #[test]
    fn who_is_there_in_ten_lines() {
        let one = Someone {
            index: 376,
            kind: Kind::Monster,
            at: World { east: 3.0, north: 4.0, height: 90.0 },
            map: Some(4),
            name: Name::new("Goblin Bounty Hunter"),
            ..Default::default()
        };
        let mut crowd = Crowd { number: 1, zone: 100, who: vec![one; 13], fallen: vec![] };
        // Two whom the map does not show either.
        crowd.who.insert(3, Someone { map: Some(3), ..one });
        crowd.who.insert(3, Someone { map: None, ..one });
        let now = Snapshot { target: Some(376), map: Some(4), ..Default::default() };
        let lines = |from| report(&crowd, &now, from, |map, _| map).collect::<Vec<_>>();
        assert_eq!((lines(1).len(), lines(11).len(), lines(0).len(), lines(99).len()), (11, 4, 11, 1));
        assert_eq!(
            lines(11)[..2],
            ["Dots 11 to 13 of 13, zone 100, target 376:", "376 monster none 5.0 map 4 \"Goblin Bounty Hunter\"",]
        );
        // On a ship the place says it: all are up there, and the player is below.
        let deck = |_, at: World| Some(if at.height > 50.0 { 0 } else { 101 });
        assert_eq!(report(&crowd, &now, 1, deck).count(), 1);
        let up = Snapshot { at: one.at, ..now };
        assert_eq!(
            report(&crowd, &up, 11, deck).nth(1).unwrap(),
            "376 monster none 0.0 map 0 \"Goblin Bounty Hunter\""
        );
        assert_eq!(
            report(&Crowd::default(), &Snapshot::default(), 1, |map, _| map).collect::<Vec<_>>(),
            ["Dots 0 to 0 of 0, zone 0, target none:"]
        );
    }
}
