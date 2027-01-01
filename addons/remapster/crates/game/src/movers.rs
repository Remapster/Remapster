//! What moves in the zone, and of which things the game knows now how they stand. Nothing here reads memory or asks Windows, so its
//! tests run everywhere, as those of `people`. `crowd` has the reading.
use crate::people::PLACES;
use rm_core::draw::length;
use rm_core::state::{Door, Lift, Moving, Ship, World};
use std::f32::consts::{FRAC_PI_2, TAU};

/// What the game keeps about a door, a lift or a ship.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Thing {
    /// 3 for a door, 4 for a lift, 5 for a ship. All else is none of these.
    pub made: u8,
    pub door: Door,
    pub status: u32,
    /// The first words of `Render`.
    pub flags: [u32; 2],
    /// Where the object is that is drawn for it, 0 when there is none.
    pub actor: usize,
    /// For people to read.
    pub name: [u8; 28],
    /// For a door the middle of it. That of the others can be wrong.
    pub at: World,
}

const DOOR: u8 = 3;
const LIFT: u8 = 4;
const SHIP: u8 = 5;
/// From `DOOR` on.
const KINDS: [&str; 3] = ["door", "lift", "ship"];
/// The two values of `status` that a door has when its way is free, and when it is not.
const FREE: u32 = 8;
const CLOSED: u32 = 9;
/// The one that a lift has on its way to the first of its ends, and afterwards. The next one is that of the second.
const TO_FIRST: u32 = 10;
/// A lift that is so close to its end, in yalms, is there.
const THERE: f32 = 0.01;

impl Thing {
    /// Whether the game knows it now. What it does not know any more stays in its table as it was.
    fn is_known(&self) -> bool {
        // In the world, and not out of date.
        self.actor != 0 && self.flags[0] & 0x200 != 0 && self.flags[1] & 0x1000 == 0
    }

    /// Of a door, whether its way is free. `None`: nobody knows that now.
    fn is_free(&self) -> Option<bool> {
        let free = match self.status {
            FREE => true,
            CLOSED => false,
            _ => return None,
        };
        (self.made == DOOR && self.is_known()).then_some(free)
    }

    /// How a lift stands.
    fn lifts(&self, game: &impl Things) -> Option<Lift> {
        if self.made != LIFT || !self.is_known() {
            return None;
        }
        // The game counts them down.
        let [height, ends @ ..] = game.lift(self.actor)?.map(|v| -v);
        let to = ends.get(self.status.checked_sub(TO_FIRST)? as usize)?;
        let far = to - height;
        (height.abs() <= FAR && to.abs() <= FAR).then_some(Lift {
            door: self.door,
            height,
            rises: (far.abs() > THERE).then_some(far > 0.0),
        })
    }

    /// A ship on its way or at its dock.
    fn sails(&self, game: &impl Things) -> Option<Ship> {
        // Between two voyages the game hides it.
        if self.made != SHIP || !self.is_known() || self.flags[0] & 0x4000 != 0 {
            return None;
        }
        let all = game.ship(self.actor)?;
        let [east, down, north, turn] = all;
        all.iter()
            .all(|v| v.abs() <= FAR)
            .then(|| Ship { at: World { east, north, height: -down }, heading: (turn + FRAC_PI_2).rem_euclid(TAU) })
    }
}

/// The game, as this needs it.
pub trait Things {
    /// `None` for an empty place.
    fn thing(&self, index: u16) -> Option<Thing>;
    /// Of what is drawn for a lift: how far down it is, and its two ends. `None`: it is no lift.
    fn lift(&self, actor: usize) -> Option<[f32; 3]>;
    /// Of what is drawn for a ship: east, down, north and its direction, clockwise from east. `None`: it is no ship.
    fn ship(&self, actor: usize) -> Option<[f32; 4]>;
}

/// Seconds between two looks at the whole table.
const PERIOD: f64 = 0.2;
/// As many doors, lifts and ships as we look at in each frame. No zone has nearly as many.
const MANY: usize = 500;
/// No zone reaches as far, in yalms.
const FAR: f32 = 10_000.0;

/// Finds the doors, lifts and ships in the game's table five times a second, and says in every frame how they stand.
#[derive(Default)]
pub struct Movers {
    next: f64,
    /// Where they are in the table, and what is there.
    places: Vec<(u16, u8, Door)>,
}

impl Movers {
    /// Once a frame. `game` has the zone and the game in it, `None` while the map is hidden, as in a cutscene.
    pub fn look(&mut self, seconds: f64, game: Option<(u16, &impl Things)>, now: &mut Moving) {
        now.doors.clear();
        now.lifts.clear();
        now.ships.clear();
        let Some((zone, game)) = game else { return };
        if zone != now.zone {
            // The first look waits a little, until the game has filled its table.
            now.zone = zone;
            self.places.clear();
            self.next = seconds + PERIOD;
        }
        if seconds >= self.next {
            self.next = seconds + PERIOD;
            self.places.clear();
            let all = (0..PLACES as u16).filter_map(|i| game.thing(i).map(|t| (i, t.made, t.door)));
            self.places.extend(all.filter(|(_, made, _)| (DOOR..=SHIP).contains(made)).take(MANY));
        }
        for &(index, made, door) in &self.places {
            // Something else can have come to the place since then.
            let Some(t) = game.thing(index).filter(|t| (t.made, t.door) == (made, door)) else { continue };
            now.doors.extend(t.is_free().map(|free| (door, free)));
            now.lifts.extend(t.lifts(game));
            now.ships.extend(t.sails(game));
        }
    }
}

/// For `rmap who doors`: ten of the doors, lifts and ships that the game has in its table, the nearest first, from the one with this
/// number on, counted from 1.
pub fn report(game: &impl Things, me: World, from: usize) -> Vec<String> {
    const ROWS: usize = 10;
    let far = |at: World| length(at.east - me.east, at.north - me.north);
    let kind = |made: u8| KINDS.get(usize::from(made.checked_sub(DOOR)?));
    let there = |i| game.thing(i).and_then(|t| Some((far(t.at), i, *kind(t.made)?, t)));
    let mut all: Vec<_> = (0..PLACES as u16).filter_map(there).collect();
    all.sort_by(|a, b| a.0.total_cmp(&b.0));
    let skip = from.saturating_sub(1).min(all.len());
    let last = (skip + ROWS).min(all.len());
    let head = format!("Doors, lifts and ships {} to {last} of {}:", from.min(last), all.len());
    let rows = all[skip..last].iter().map(|(far, index, kind, t)| {
        let known = if t.is_known() { "known" } else { "not known" };
        let [door, name] = [&t.door.0[..], &t.name].map(|text| {
            let end = text.iter().position(|b| *b == 0).unwrap_or(text.len());
            String::from_utf8_lossy(&text[..end]).into_owned()
        });
        format!("{index} {kind} {door} \"{name}\" status {} {known} {far:.1}", t.status)
    });
    std::iter::once(head).chain(rows).collect()
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeMap;

    /// As the game has the bridge of Port Bastok while it is down.
    fn bridge() -> Thing {
        let mut name = [0; 28];
        name[..6].copy_from_slice(b"Bridge");
        Thing {
            made: DOOR,
            door: Door(*b"_6ke"),
            status: 8,
            flags: [0x4040_0200, 0x880],
            actor: 1,
            name,
            ..Default::default()
        }
    }

    #[test]
    fn what_the_game_knows() {
        let free = |change: fn(&mut Thing)| {
            let mut t = bridge();
            change(&mut t);
            t.is_free()
        };
        assert_eq!(free(|_| ()), Some(true));
        assert_eq!(free(|t| t.status = 9), Some(false));
        assert_eq!(free(|t| t.status = 0), None, "a status that no door has");
        assert_eq!(free(|t| t.actor = 0), None, "nothing is drawn for it");
        assert_eq!(free(|t| t.flags[0] &= !0x200), None, "not in the world");
        assert_eq!(free(|t| t.flags[1] |= 0x1000), None, "out of date");
        assert_eq!(free(|t| t.made = 4), None, "no door");
        // As it is when the player is too far away.
        assert_eq!(free(|t| (t.actor, t.flags) = (0, [0x4040_4000, 0x1000])), None);
    }

    #[derive(Default)]
    struct Port(BTreeMap<u16, Thing>);
    impl Things for Port {
        fn thing(&self, index: u16) -> Option<Thing> {
            self.0.get(&index).copied()
        }

        /// The one with the number 1 is on its way between 2 yalms below and 10 above, 2 has numbers that are none, 3 is
        /// all the way up, 4 is no lift.
        fn lift(&self, actor: usize) -> Option<[f32; 3]> {
            [[-4.0, 2.0, -10.0], [f32::NAN, 2.0, -10.0], [-10.0, 2.0, -10.0]].get(actor - 1).copied()
        }

        /// The one with the number 1 lies at its dock with the bow to the north, 2 has numbers that are none, 3 is no ship.
        fn ship(&self, actor: usize) -> Option<[f32; 4]> {
            [[10.0, -5.0, 20.0, -FRAC_PI_2], [f32::NAN, 0.0, 0.0, 0.0]].get(actor - 1).copied()
        }
    }

    #[test]
    fn a_lift_as_high_as_it_is() {
        let (mut movers, mut now, mut port) =
            (Movers::default(), Moving { zone: 237, ..Default::default() }, Port::default());
        let door = Door(*b"@6l0");
        let mut lifts = |change: fn(&mut Thing)| {
            port.0.insert(67, Thing { made: LIFT, door, status: 0xB, ..bridge() });
            change(port.0.get_mut(&67).unwrap());
            movers.look(1.0, Some((237, &port)), &mut now);
            assert_eq!((now.doors.len(), now.ships.len()), (0, 0));
            now.lifts.clone()
        };
        let at = |rises: bool| [Lift { door, height: 4.0, rises: Some(rises) }];
        assert_eq!(lifts(|_| ()), at(true));
        assert_eq!(lifts(|t| t.status = 0xA), at(false));
        assert_eq!(lifts(|t| t.status = 0), [], "a status that no lift has");
        assert_eq!(lifts(|t| t.status = 0xC), []);
        assert_eq!(lifts(|t| t.flags[1] |= 0x1000), [], "out of date");
        assert_eq!(lifts(|t| t.actor = 0), []);
        assert_eq!(lifts(|t| t.actor = 2), [], "no numbers");
        assert_eq!(lifts(|t| t.actor = 4), [], "something else is drawn for it");
        assert_eq!(lifts(|t| t.actor = 3), [Lift { door, height: 10.0, rises: None }]);
        assert_eq!(
            lifts(|t| (t.actor, t.status) = (3, 0xA)),
            [Lift { door, height: 10.0, rises: Some(false) }],
            "it starts"
        );
    }

    #[test]
    fn a_ship_where_it_is() {
        let (mut movers, mut now, mut port) =
            (Movers::default(), Moving { zone: 236, ..Default::default() }, Port::default());
        let ship = Thing { made: SHIP, door: Door([0; 4]), status: 0x12, ..bridge() };
        let mut ships = |change: fn(&mut Thing)| {
            port.0.insert(99, ship);
            change(port.0.get_mut(&99).unwrap());
            movers.look(1.0, Some((236, &port)), &mut now);
            assert_eq!(now.doors, []);
            now.ships.clone()
        };
        let docked = [Ship { at: World { east: 10.0, north: 20.0, height: 5.0 }, heading: 0.0 }];
        assert_eq!(ships(|_| ()), docked);
        assert_eq!(ships(|t| t.status = 0x13), docked, "whatever it does");
        assert_eq!(ships(|t| t.flags = [0x40D1_4200, 0]), [], "gone");
        assert_eq!(ships(|t| t.flags[1] |= 0x1000), [], "out of date");
        assert_eq!(ships(|t| t.actor = 0), []);
        assert_eq!(ships(|t| t.actor = 2), [], "no numbers");
        assert_eq!(ships(|t| t.actor = 3), [], "something else is drawn for it");
        assert_eq!(ships(|_| ()), docked);
        movers.look(1.1, None::<(u16, &Port)>, &mut now);
        assert_eq!(now.ships, [], "in a cutscene");
    }

    const BRIDGE: Door = Door(*b"_6ke");

    #[test]
    fn a_new_list_five_times_a_second_and_the_state_in_every_frame() {
        let (mut movers, mut now, mut port) = (Movers::default(), Moving::default(), Port::default());
        port.0.insert(90, bridge());
        let look = |movers: &mut Movers, now: &mut Moving, port: &Port, at: f64| {
            movers.look(at, Some((236, port)), now);
            now.doors.clone()
        };
        assert_eq!(look(&mut movers, &mut now, &port, 1.0), [], "a new zone waits");
        assert_eq!(look(&mut movers, &mut now, &port, 1.1), []);
        assert_eq!(look(&mut movers, &mut now, &port, 1.3), [(BRIDGE, true)]);
        port.0.get_mut(&90).unwrap().status = 9;
        port.0.insert(91, Thing { door: Door(*b"_6ks"), ..bridge() });
        assert_eq!(look(&mut movers, &mut now, &port, 1.31), [(BRIDGE, false)], "the state at once, a new door later");
        assert_eq!(look(&mut movers, &mut now, &port, 1.6), [(BRIDGE, false), (Door(*b"_6ks"), true)]);
        port.0.get_mut(&90).unwrap().door = Door(*b"_6kt");
        assert_eq!(look(&mut movers, &mut now, &port, 1.61), [(Door(*b"_6ks"), true)], "another door at its place");
        port.0.clear();
        assert_eq!(look(&mut movers, &mut now, &port, 1.62), [], "gone at once");

        port.0.insert(90, bridge());
        look(&mut movers, &mut now, &port, 2.0);
        movers.look(2.01, None::<(u16, &Port)>, &mut now);
        assert_eq!(now.doors, [], "in a cutscene");
        assert_eq!(look(&mut movers, &mut now, &port, 2.02), [(BRIDGE, true)], "at once after it");
        movers.look(2.03, Some((235, &port)), &mut now);
        assert_eq!((now.zone, now.doors.len()), (235, 0), "another zone waits");
    }

    #[test]
    fn a_table_of_nothing_but_doors() {
        let (mut movers, mut now) = (Movers::default(), Moving { zone: 1, ..Default::default() });
        let port = Port((0..PLACES as u16).map(|i| (i, bridge())).collect());
        movers.look(0.0, Some((1, &port)), &mut now);
        assert_eq!(now.doors.len(), MANY);
        let memory = now.doors.as_ptr();
        (1..60).for_each(|i| movers.look(f64::from(i) * 0.1, Some((1, &port)), &mut now));
        assert_eq!((now.doors.as_ptr(), now.doors.len()), (memory, MANY));
    }

    #[test]
    fn which_doors_there_are_in_ten_lines() {
        let at = |east: f32| World { east, north: 4.0, height: 0.0 };
        let mut port = Port((0..12).map(|i| (100 + i, Thing { at: at(50.0 - f32::from(i)), ..bridge() })).collect());
        port.0.insert(5, Thing { made: 5, door: Door([0; 4]), name: [0; 28], status: 19, at: at(3.0), ..bridge() });
        port.0.insert(
            6,
            Thing { made: 4, door: Door([0xFF; 4]), name: [b'x'; 28], at: at(f32::NAN), actor: 0, ..bridge() },
        );
        port.0.insert(7, Thing { made: 2, ..bridge() });
        let lines = |from| report(&port, World::default(), from);
        assert_eq!((lines(1).len(), lines(11).len(), lines(0).len(), lines(99).len()), (11, 5, 11, 1));
        assert_eq!(lines(1)[..2], ["Doors, lifts and ships 1 to 10 of 14:", "5 ship  \"\" status 19 known 5.0"]);
        assert_eq!(lines(1)[2], "111 door _6ke \"Bridge\" status 8 known 39.2");
        assert!(lines(11)[4].ends_with("status 8 not known NaN"), "{}", lines(11)[4]);
        assert_eq!(report(&Port::default(), World::default(), 1), ["Doors, lifts and ships 0 to 0 of 0:"]);
    }
}
