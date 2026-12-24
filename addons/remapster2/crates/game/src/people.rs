//! Whom the map may show as a dot, and the list of them for the core. Nothing here reads memory or asks Windows, so its tests run
//! everywhere: `cargo test -p rm-game`, through `tests/pure.rs`. `crowd` has the reading.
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
    /// Two bytes of the object that is drawn for the character; `None` when there is none.
    pub drawn: Option<[u8; 2]>,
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
pub fn is_shown(index: u16, c: &Character, me: Me) -> bool {
    let [f0, f1, f2, _, f4] = c.flags;
    // An empty place, or one of a character that is not set up yet.
    if c.id == 0 || c.spawn == 0 {
        return false;
    }
    // The player, who has the arrow, and their own pet, which would lie under it.
    if index == me.index || index == me.pet {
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
    // Its model is not there (yet), or hidden: by its own flag, or when the game shows only a few of a crowd.
    if !c.drawn.is_some_and(|[a, b]| a & 0x80 == 0 && b & 1 == 0) {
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
    if c.name[0] <= b' ' || !c.name.contains(&0) {
        return false;
    }
    [c.at.east, c.at.north, c.at.height].iter().all(|n| n.is_finite())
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
pub fn group(spawn: u32) -> Group {
    if spawn & IN_PARTY != 0 {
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
    /// The game's number of the map at a place. Costs about 5 microseconds.
    fn map_at(&mut self, at: World) -> Option<u8>;
}

/// Seconds between two lists.
const PERIOD: f64 = 0.2;
/// So many floors are asked for in a frame: 40 microseconds.
const FLOORS: usize = 8;
/// Who has moved further than this, in yalms, may be on another floor.
const STEP: f32 = 1.0;

/// What we know about the floor of a character.
#[derive(Clone, Copy, Default)]
struct Floor {
    /// Whose it is: another character can get the same index.
    id: u32,
    map: Option<u8>,
    /// Where they stood when we asked; `None` before that.
    asked_at: Option<World>,
}

/// Makes a new list five times a second, and between two lists finds out floors, a few in each frame.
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
        let Some((_, game)) = game.filter(|(zone, _)| *zone == crowd.zone) else {
            // Nobody of the last zone stays. The first list of the next one waits a little, until the game has filled its table.
            self.next = seconds + PERIOD;
            let changed = zone.is_some() || !crowd.who.is_empty();
            if let Some(zone) = zone {
                crowd.zone = zone;
                self.floors.fill(Floor::default());
            }
            crowd.who.clear();
            crowd.number = crowd.number.wrapping_add(changed.into());
            return changed;
        };
        let due = seconds >= self.next;
        if due {
            self.next = seconds + PERIOD;
            self.list(game, crowd);
        } else {
            self.ask_for_floors(game, crowd);
        }
        due
    }

    fn list(&mut self, game: &impl Game, crowd: &mut Crowd) {
        crowd.number = crowd.number.wrapping_add(1);
        crowd.who.clear();
        let me = game.me();
        for (index, floor) in (0..).zip(&mut self.floors) {
            let Some(c) = game.character(index).filter(|c| is_shown(index, c, me)) else { continue };
            if floor.id != c.id {
                *floor = Floor { id: c.id, ..Default::default() };
            }
            crowd.who.push(Someone {
                index,
                kind: kind(c.spawn),
                group: group(c.spawn),
                at: c.at,
                map: floor.map,
                name: name(&c.name),
            });
        }
    }

    /// Asks for the floors of a few who are new or have moved. They are in the next list.
    fn ask_for_floors(&mut self, game: &mut impl Game, crowd: &Crowd) {
        let mut left = FLOORS;
        for _ in 0..crowd.who.len() {
            if left == 0 {
                return;
            }
            self.turn = (self.turn + 1) % crowd.who.len();
            let someone = &crowd.who[self.turn];
            let floor = &mut self.floors[usize::from(someone.index)];
            if floor.asked_at.is_none_or(|at| is_far(at, someone.at)) {
                (floor.map, floor.asked_at) = (game.map_at(someone.at), Some(someone.at));
                left -= 1;
            }
        }
    }
}

fn is_far(a: World, b: World) -> bool {
    let (east, north, height) = (a.east - b.east, a.north - b.north, a.height - b.height);
    east * east + north * north + height * height > STEP * STEP
}

/// What comes before the zero, cut to what fits.
fn name(from: &[u8; 28]) -> Name {
    let mut name = Name::default();
    let length = from.iter().position(|b| *b == 0).unwrap_or(0).min(name.0.len());
    name.0[..length].copy_from_slice(&from[..length]);
    name
}

/// For `rmap who`: at most ten of the list, from the one with this number on, counted from 1.
pub fn report(crowd: &Crowd, now: &Snapshot, from: usize) -> impl Iterator<Item = String> {
    const ROWS: usize = 10;
    let skip = from.saturating_sub(1).min(crowd.who.len());
    let last = (skip + ROWS).min(crowd.who.len());
    let target = now.target.map_or("none".into(), |t| t.to_string());
    let head =
        format!("Dots {} to {last} of {}, zone {}, target {target}:", from.min(last), crowd.who.len(), crowd.zone);
    let rows = crowd.who[skip..last].iter().map(move |s| {
        let far = (s.at.east - now.at.east).hypot(s.at.north - now.at.north);
        let map = s.map.map_or("-".into(), |m| m.to_string());
        let kind = match s.kind {
            Kind::Player => "player",
            Kind::Npc => "npc",
            Kind::Monster => "monster",
        };
        let group = match s.group {
            Group::None => "none",
            Group::Party => "party",
            Group::Alliance => "alliance",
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
            drawn: Some([0, 0]),
            status: 0,
            spawn: MONSTER,
            monstrosity: 0,
        }
    }

    fn shown(change: impl FnOnce(&mut Character)) -> bool {
        let mut c = bat();
        change(&mut c);
        is_shown(159, &c, ME)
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
        let cases: [(&str, Change); 35] = [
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
            ("no model", |c| c.drawn = None),
            ("hidden model 1", |c| c.drawn = Some([0x80, 0])),
            ("hidden model 2", |c| c.drawn = Some([0, 1])),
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
            ("nowhere", |c| c.at.north = f32::INFINITY),
        ];
        for (what, change) in cases {
            assert!(!shown(change), "{what}");
        }
        assert!(!is_shown(ME.index, &bat(), ME), "the player");
        assert!(!is_shown(ME.pet, &bat(), ME), "the player's pet");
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
            assert_eq!((kind(spawn), group(spawn)), want, "{spawn:#x}");
        }
    }

    #[derive(Default)]
    struct Town {
        who: BTreeMap<u16, Character>,
        asked: Vec<World>,
    }
    impl Game for Town {
        fn me(&self) -> Me {
            ME
        }
        fn character(&self, index: u16) -> Option<Character> {
            self.who.get(&index).copied()
        }
        fn map_at(&mut self, at: World) -> Option<u8> {
            self.asked.push(at);
            Some(at.height as u8)
        }
    }

    fn town(people: u16) -> Town {
        let one =
            |i: u16| Character { id: 7000 + u32::from(i), at: World { height: 4.0, ..World::default() }, ..bat() };
        Town { who: (1..=people).map(|i| (i, one(i))).collect(), asked: vec![] }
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

    #[test]
    fn floors_come_a_few_at_a_time_and_only_for_who_moves() {
        let (mut watcher, mut crowd, mut town) = (Watcher::default(), Crowd::default(), town(20));
        let mut time = 0.0;
        // Up to the next list.
        let mut list = |town: &mut Town, crowd: &mut Crowd| {
            loop {
                let before = town.asked.len();
                time += FRAME;
                let new = watcher.look(time, Some((100, &mut *town)), crowd);
                assert!(town.asked.len() - before <= FLOORS);
                if new {
                    return;
                }
            }
        };
        list(&mut town, &mut crowd);
        list(&mut town, &mut crowd);
        assert!(crowd.who.len() == 20 && crowd.who.iter().all(|w| w.map.is_none()), "nobody knows yet");
        list(&mut town, &mut crowd);
        assert!(crowd.who.iter().all(|w| w.map == Some(4)) && town.asked.len() == 20, "each is asked for once");

        let move_to = |town: &mut Town, height| town.who.get_mut(&5).unwrap().at.height = height;
        move_to(&mut town, 4.9);
        (0..3).for_each(|_| list(&mut town, &mut crowd));
        assert_eq!(town.asked.len(), 20, "a small step");
        move_to(&mut town, 9.0);
        list(&mut town, &mut crowd);
        assert_eq!(
            (crowd.who[4].at.height, crowd.who[4].map),
            (9.0, Some(4)),
            "the last one until the new one is known"
        );
        list(&mut town, &mut crowd);
        assert_eq!((crowd.who[4].map, town.asked.len()), (Some(9), 21));

        town.who.get_mut(&5).unwrap().id = 1;
        list(&mut town, &mut crowd);
        assert_eq!(crowd.who[4].map, None, "somebody else with the same index");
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
        let crowd = Crowd { number: 1, zone: 100, who: vec![one; 13] };
        let now = Snapshot { target: Some(376), ..Default::default() };
        let lines = |from| report(&crowd, &now, from).collect::<Vec<_>>();
        assert_eq!((lines(1).len(), lines(11).len(), lines(0).len(), lines(99).len()), (11, 4, 11, 1));
        assert_eq!(
            lines(11)[..2],
            ["Dots 11 to 13 of 13, zone 100, target 376:", "376 monster none 5.0 map 4 \"Goblin Bounty Hunter\"",]
        );
        assert_eq!(
            report(&Crowd::default(), &Snapshot::default(), 1).collect::<Vec<_>>(),
            ["Dots 0 to 0 of 0, zone 0, target none:"]
        );
    }
}
