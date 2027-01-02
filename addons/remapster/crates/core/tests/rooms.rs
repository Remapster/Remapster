//! The rooms of 13-0 as both maps show them: `helpers::AREAS`. On the sheet every pixel says which place of the map it is, so a hidden
//! room is where no tile shows.
mod helpers;
use helpers::*;
use rm_core::{
    draw::Tex,
    state::{Action, Crowd, Door, Group, Kind, Moving, Name, Snapshot, Someone, World},
};

const DOORS: [Door; 3] = [Door(*b"_da0"), Door(*b"_db0"), Door(*b"_dc0")];
/// The middles of the rooms, in yalms to the east and north.
const ROOMS: [[f32; 2]; 4] = [[-272.0, 12.0], [-90.0, 12.0], [90.0, 12.0], [272.0, 12.0]];

/// How a room shows: in full, faintly or not at all.
#[derive(Clone, Copy, Debug, PartialEq)]
enum Is {
    Full,
    Faint,
    Hidden,
}
use Is::*;
const ALL: [Is; 4] = [Full; 4];

struct Player {
    g: Game,
    now: Snapshot,
    list: u32,
    who: Vec<Someone>,
}

impl Player {
    /// In this room from the first frame on, with the full map open, as that has room for all of them.
    fn new(room: usize) -> Self {
        Self::with(PAPER, room)
    }

    fn with(look: &str, room: usize) -> Self {
        let g = Game::new(look);
        let now = Snapshot { zone: 13, ..snapshot(1, 0.0, 0.0, 0.0) };
        let mut p = Self { g, now, list: 0, who: vec![] };
        p.g.moving.zone = 13;
        p.stand(ROOMS[room]);
        p.g.settle(&p.now);
        p.g.core.act(Action::ToggleFull);
        p.g.settle(&p.now);
        p.after(0.1);
        p
    }

    fn stand(&mut self, [east, north]: [f32; 2]) {
        self.now.at = World { east, north, height: 0.0 };
    }

    /// With a new list of those around them five times a second.
    fn after(&mut self, seconds: f64) -> &mut Self {
        for n in 0..(seconds * 60.0).round() as u32 {
            if n % 12 == 0 {
                self.list += 1;
                self.g.core.crowd(&Crowd { number: self.list, zone: self.now.zone, who: self.who.clone() });
            }
            self.now.number += 1;
            self.g.frame(&self.now);
        }
        self
    }

    /// To another place on foot, at 6 yalms a second.
    fn walk(&mut self, [east, north]: [f32; 2]) -> &mut Self {
        loop {
            let away = [east - self.now.at.east, north - self.now.at.north];
            let far = away[0].hypot(away[1]);
            if far < 0.1 {
                return self;
            }
            let step = (0.1 / far).min(1.0);
            self.stand([self.now.at.east + away[0] * step, self.now.at.north + away[1] * step]);
            self.after(1.0 / 60.0);
        }
    }

    /// To another floor, as the game does it: all at once.
    fn jump(&mut self, room: usize) -> &mut Self {
        self.stand(ROOMS[room]);
        self.after(0.02)
    }

    fn doors(&mut self, stand: &[(usize, bool)]) -> &mut Self {
        self.g.moving = Moving {
            zone: 13,
            doors: stand.iter().map(|(n, free)| (DOORS[*n], *free)).collect(),
            ..Default::default()
        };
        self
    }

    /// So many seconds in which the addon reads neither doors nor enemies, and the player is in this room when it reads again. Before its
    /// first frame and after its last one the game tells of the same things.
    fn event(&mut self, to: Option<[f32; 2]>, seconds: f64) -> &mut Self {
        self.now.visible = false;
        self.after(0.02);
        let (doors, who) = (std::mem::take(&mut self.g.moving.doors), std::mem::take(&mut self.who));
        self.after(0.1);
        if let Some(at) = to {
            self.stand(at);
        }
        self.after(seconds);
        self.now.visible = true;
        self.after(0.02);
        (self.g.moving.doors, self.who) = (doors, who);
        self
    }

    fn rooms(&self) -> [Is; 4] {
        ROOMS.map(|at| self.room(at))
    }

    /// How strong the tile is that shows at a place.
    fn room(&self, [east, north]: [f32; 2]) -> Is {
        let (_, corner, scale) = self.g.renderer.view(&self.g.list).expect("a part of the map shows");
        let units = [256.0 + 0.5 * east, 256.0 - 0.5 * north];
        let [x, y] = [0, 1].map(|i| (units[i] - corner[i]) * scale);
        let list = &self.g.list;
        let fans = list
            .batches
            .iter()
            .filter(|b| matches!(b.tex, Tex::Tile(_)))
            .flat_map(|b| list.vertices[b.first as usize..(b.first + b.count) as usize].as_chunks::<3>().0);
        let over = fans.filter(|t| {
            let side = |a: usize, b: usize| (t[b].x - t[a].x) * (y - t[a].y) - (t[b].y - t[a].y) * (x - t[a].x);
            let sides = [side(0, 1), side(1, 2), side(2, 0)];
            sides.iter().all(|s| *s >= 0.0) || sides.iter().all(|s| *s <= 0.0)
        });
        match over.map(|t| t[0].color >> 24).max() {
            None => Hidden,
            Some(255) => Full,
            Some(_) => Faint,
        }
    }

    /// The marks at the doors, from west to east: a bar, or dashes.
    fn marks(&self) -> Vec<String> {
        let mut all = moving_shapes(&self.g.list, &self.g.wanted);
        all.sort_by(|a, b| a.1.x.total_cmp(&b.1.x));
        let mut names: Vec<_> = all.into_iter().map(|(name, ..)| name.replace("-far", "")).collect();
        names.dedup();
        names
    }
}

fn foe(index: u16, [east, north]: [f32; 2]) -> Someone {
    let at = World { east, north, height: 0.0 };
    Someone { index, kind: Kind::Monster, group: Group::None, at, map: Some(0), name: Name::new("Foe") }
}

#[test]
fn what_is_behind_a_door_that_nobody_knows_is_faint() {
    let mut p = Player::new(1);
    assert_eq!(p.rooms(), [Faint, Full, Faint, Hidden]);
    assert_eq!(p.marks(), ["gate-unknown-rooms"], "none at the door between rooms that do not show");
    assert_eq!(p.doors(&[(0, false)]).after(1.0).rooms(), [Hidden, Full, Faint, Hidden]);
    assert_eq!(p.marks(), ["gate", "gate-unknown-rooms"]);
    assert_eq!(
        p.doors(&[(0, false), (1, true)]).after(1.0).rooms(),
        [Hidden, Full, Full, Faint],
        "and on behind the next"
    );
    assert_eq!(p.room([0.0, 200.0]), Hidden, "beyond all rooms is only paper");
}

#[test]
fn the_rooms_are_there_from_the_first_frame_on_and_without_the_minimap() {
    let off = PAPER.replacen("[minimap]", "[minimap]\non = false", 1);
    assert_eq!(Player::with(&off, 2).rooms(), [Hidden, Faint, Full, Faint]);
}

#[test]
fn a_door_stays_open_and_a_room_stays_there() {
    let mut p = Player::new(0);
    p.doors(&[(0, true)]).after(0.1);
    assert_eq!(p.rooms(), [Full, Full, Faint, Hidden]);
    // The game forgets what is far away.
    assert_eq!(p.doors(&[]).after(3.0).rooms(), [Full, Full, Faint, Hidden]);
    // A closed one that opens all the same.
    p.doors(&[(1, false)]).after(0.1);
    assert_eq!(p.rooms(), [Full, Full, Hidden, Hidden]);
    assert_eq!(p.doors(&[(1, true)]).after(0.1).rooms(), [Full, Full, Full, Faint]);
}

#[test]
fn an_enemy_shows_that_players_get_there() {
    let mut p = Player::new(0);
    p.doors(&[(0, false)]);
    p.who = vec![foe(7, ROOMS[2])];
    assert_eq!(
        p.after(0.5).rooms(),
        [Full, Faint, Full, Faint],
        "without a known way, and with what is behind its doors"
    );
    p.who.clear();
    assert_eq!(p.after(20.0).rooms(), [Full, Faint, Full, Faint]);
    p.doors(&[(1, true)]);
    assert_eq!(p.after(0.5).rooms(), [Full, Full, Full, Faint]);
}

#[test]
fn nobody_else_does() {
    let mut p = Player::new(0);
    let all = [
        (Kind::Npc, Group::None), // also chests, lamps, the Rune, and the pets of others
        (Kind::Npc, Group::Party),
        (Kind::Player, Group::None),
        (Kind::Player, Group::Party),
        (Kind::Player, Group::Alliance),
        (Kind::Npc, Group::Pet),
        (Kind::Monster, Group::Pet),
        (Kind::Monster, Group::Party),
    ];
    p.who = (20..).zip(all).map(|(index, (kind, group))| Someone { kind, group, ..foe(index, ROOMS[3]) }).collect();
    // On another map, or nobody knows on which.
    p.who.extend([Some(1), None].into_iter().zip(40..).map(|(map, index)| Someone { map, ..foe(index, ROOMS[3]) }));
    assert_eq!(p.after(2.0).rooms(), [Full, Faint, Hidden, Hidden]);
}

#[test]
fn an_enemy_between_two_rooms_is_in_neither() {
    let mut p = Player::new(0);
    // The line from 344 to 348 is from 176 to 184 yalms.
    p.who = vec![foe(7, [178.0, 12.0]), foe(8, [183.0, 30.0]), foe(9, [0.0, 300.0])];
    assert_eq!(p.after(1.0).rooms(), [Full, Faint, Hidden, Hidden]);
    p.who = vec![foe(7, [186.0, 12.0])];
    assert_eq!(p.after(1.0).rooms(), [Full, Faint, Faint, Full], "a step further it is in one");
}

#[test]
fn another_floor_starts_anew() {
    let mut p = Player::new(0);
    p.doors(&[(0, true), (1, true), (2, true)]).after(0.5);
    assert_eq!(p.rooms(), ALL);
    // For a while the game still knows what was there before, which says nothing about this floor.
    p.who = vec![foe(7, ROOMS[1])];
    p.after(1.0).jump(3);
    assert_eq!(p.rooms(), [Hidden, Hidden, Faint, Full]);
    assert_eq!(p.after(2.5).rooms(), [Hidden, Hidden, Faint, Full]);
    // Then the new ones come: the same door stands in another way, and the same number is somebody else.
    p.doors(&[]).who.clear();
    p.after(0.2).doors(&[(2, false)]).who = vec![foe(7, ROOMS[0])];
    assert_eq!(p.after(1.0).rooms(), [Full, Faint, Hidden, Full]);
}

#[test]
fn old_things_count_when_they_stay() {
    // An enemy with the number of an old one, without a list between in which it was not there.
    let mut p = Player::new(0);
    p.who = vec![foe(7, ROOMS[1])];
    p.after(1.0).jump(3).after(2.0);
    p.who = vec![foe(7, ROOMS[0])];
    assert_eq!(p.after(0.5).rooms(), [Full, Faint, Faint, Full]);
    // A door and an enemy that the game does not forget for so long are of this floor.
    let mut p = Player::new(0);
    p.who = vec![foe(7, ROOMS[1])];
    p.doors(&[(2, true)]).after(1.0).jump(3);
    assert_eq!(p.after(7.0).rooms(), [Hidden, Hidden, Faint, Full]);
    assert_eq!(p.after(2.0).rooms(), [Faint, Full, Full, Full]);
}

/// The floor changes also in a menu or a scene, when nothing shows.
#[test]
fn it_counts_while_nothing_shows() {
    let mut p = Player::new(0);
    p.doors(&[(0, true)]).after(0.5);
    p.now.visible = false;
    p.after(0.5).doors(&[]).jump(3).after(3.0);
    p.now.visible = true;
    assert_eq!(p.after(0.5).rooms(), [Hidden, Hidden, Faint, Full]);
}

/// The floor changes in an event, and when that is over the game still tells of the floor before.
#[test]
fn old_things_after_an_event_do_not_count() {
    for seconds in [0.1, 0.5, 1.0, 1.6, 2.0, 2.5] {
        let mut p = Player::new(0);
        p.who = vec![foe(7, ROOMS[1])];
        p.doors(&[(1, true), (2, false)]).after(1.0).event(Some(ROOMS[2]), seconds);
        assert_eq!(p.after(2.8 - seconds).rooms(), [Hidden, Faint, Full, Faint], "{seconds}");
        p.who.clear();
        p.doors(&[]).after(0.3).doors(&[(1, false), (2, false)]);
        assert_eq!(p.after(0.1).rooms(), [Hidden, Hidden, Full, Hidden], "{seconds}");
        assert_eq!(p.after(20.0).rooms(), [Hidden, Hidden, Full, Hidden], "{seconds}");
    }
}

/// Or the event lasts until the doors and the enemies of the new floor are there. A door that stands as before counts a little later.
#[test]
fn new_things_after_an_event_count() {
    let mut p = Player::new(0);
    p.who = vec![foe(7, ROOMS[1])];
    p.doors(&[(1, true), (2, true)]).after(1.0).event(Some(ROOMS[3]), 4.0);
    p.who = vec![foe(7, ROOMS[0]), foe(8, ROOMS[3])];
    p.doors(&[(1, false), (2, true)]);
    assert_eq!(p.after(0.5).rooms(), [Full, Faint, Faint, Full]);
    assert_eq!(p.after(4.0).rooms(), [Full, Faint, Full, Full]);
}

/// A start 14 yalms from a door of which the game tells at once and without a break.
#[test]
fn a_door_near_the_start_is_not_missing() {
    for known_before in [false, true] {
        let mut p = Player::new(3);
        if known_before {
            p.doors(&[(0, false)]);
        }
        p.after(1.0).stand([-195.0, 12.0]);
        p.doors(&[(0, false)]);
        assert_eq!(p.after(7.0).rooms(), [Full, Faint, Hidden, Hidden]);
        assert_eq!(p.after(60.0).rooms(), [Full, Hidden, Hidden, Hidden]);
    }
}

/// Nobody can tell of a door in an event, however long it is.
#[test]
fn no_door_is_missing_in_an_event() {
    let mut p = Player::new(3);
    p.event(Some([-195.0, 12.0]), 20.0);
    assert_eq!(p.after(3.0).rooms(), [Full, Faint, Hidden, Hidden]);
    assert_eq!(p.event(None, 20.0).doors(&[(0, false)]).after(9.0).rooms(), [Full, Hidden, Hidden, Hidden]);
}

/// The next floor may begin where the player stands, without a jump. What tells of it is an open door that closed.
#[test]
fn an_open_door_that_closes_ends_the_floor() {
    let mut p = Player::new(1);
    p.who = vec![foe(7, ROOMS[3])];
    p.doors(&[(0, true), (1, false)]).after(1.0);
    assert_eq!(p.rooms(), [Full, Full, Faint, Full]);
    p.event(Some([-85.0, 12.0]), 1.0).doors(&[(0, false), (1, false)]);
    assert_eq!(p.after(0.5).rooms(), [Faint, Full, Faint, Hidden], "the last word of the old floor");
    p.who.clear();
    p.doors(&[]).after(2.0).doors(&[(0, false), (1, true)]);
    assert_eq!(p.after(0.5).rooms(), [Hidden, Full, Full, Faint]);
}

/// As the game does it, with the times of the retail server: an open door closes, 3 seconds later the player is on the next floor, and after
/// 2.5 more its doors and enemies are there.
#[test]
fn floor_after_floor() {
    let mut p = Player::new(0);
    // The start, the open door, and what shows.
    let floors = [
        (0, 0, [Full, Full, Hidden, Hidden]),
        (3, 2, [Hidden, Hidden, Full, Full]),
        (1, 1, [Hidden, Full, Full, Hidden]),
        (2, 2, [Hidden, Hidden, Full, Full]),
        (0, 1, [Full, Hidden, Hidden, Hidden]),
    ];
    for event in [None, Some(3.5), Some(5.0), Some(6.0)] {
        for (start, open, shows) in floors {
            let old = (p.g.moving.doors.clone(), p.who.clone());
            match event {
                Some(seconds) => _ = p.event(None, 2.9).event(Some(ROOMS[start]), seconds - 3.0),
                None => _ = p.jump(start),
            }
            let since = event.map_or(0.0, |seconds| seconds - 3.0);
            if since < 2.5 {
                (p.g.moving.doors, p.who) = old;
                p.after(2.3 - since).doors(&[]).who.clear();
                p.after(0.2);
            }
            let stand = [0, 1, 2].map(|n| (n, n == open));
            p.doors(&stand).who = vec![foe(7, ROOMS[start])];
            assert_eq!(p.after(8.0).rooms(), shows, "{event:?}, start {start}");
            p.after(5.0).doors(&[0, 1, 2].map(|n| (n, false)));
        }
    }
}

#[test]
fn who_walks_through_a_door_has_both_rooms() {
    let mut p = Player::new(0);
    p.doors(&[(0, false)]).walk([-182.0, 12.0]);
    assert_eq!(p.rooms(), [Full, Hidden, Hidden, Hidden], "in the doorway, and nobody knows whether they go on");
    assert_eq!(p.walk(ROOMS[1]).rooms(), [Full, Full, Faint, Hidden]);
}

#[test]
fn without_word_of_the_doors_the_whole_map_shows() {
    let mut p = Player::new(0);
    p.walk([-190.0, 12.0]);
    assert_eq!(p.rooms(), [Full, Faint, Hidden, Hidden]);
    assert_eq!(p.after(4.0).rooms()[2], Hidden, "the game may need a moment");
    assert_eq!(p.after(3.0).rooms(), ALL);
    assert_eq!(p.walk(ROOMS[0]).rooms(), ALL, "on this floor it stays so");
    assert_eq!(p.jump(3).after(3.0).rooms(), [Hidden, Hidden, Faint, Full], "the next one may go better");
    // With word of it all is well.
    let mut p = Player::new(0);
    p.doors(&[(0, false)]).walk([-190.0, 12.0]);
    assert_eq!(p.after(30.0).rooms(), [Full, Hidden, Hidden, Hidden]);
}

#[test]
fn who_is_beyond_all_rooms_sees_all_of_them() {
    let mut p = Player::new(0);
    p.stand([-272.0, -98.0]);
    assert_eq!(p.after(0.1).rooms(), ALL, "a jump, to where the map has no room");
    let some = [Full, Faint, Hidden, Hidden];
    assert_eq!(p.walk([-272.0, 0.0]).rooms(), some);
    p.walk([-272.0, -90.0]);
    assert_eq!(p.after(0.5).rooms(), some, "a step beyond the wall");
    assert_eq!(p.after(1.0).rooms(), ALL);
}

#[test]
fn the_switch_shows_the_whole_map_and_forgets_nothing() {
    let mut p = Player::new(0);
    let some = [Full, Faint, Hidden, Hidden];
    p.g.core.act(Action::ToggleRooms);
    assert_eq!(p.after(0.5).rooms(), ALL);
    assert_eq!(p.marks(), ["gate-unknown"], "as in every other zone");
    p.g.core.act(Action::ToggleRooms);
    assert_eq!(p.after(0.5).rooms(), some);
    let off = PAPER.replacen("[minimap]", "[maps]\nrooms = false\n[minimap]", 1);
    assert_eq!(Player::with(&off, 0).rooms(), ALL);
}

/// It is drawn of pieces of the tiles, which have to be where they always are. The minimap does the same while it turns.
#[test]
fn what_shows_is_where_it_always_is() {
    let at = |p: &Player, n: usize| {
        let (_, corner, scale) = p.g.renderer.view(&p.g.list).unwrap();
        let units = [256.0 + 0.5 * ROOMS[n][0], 256.0 - 0.5 * ROOMS[n][1]];
        let (.., found) = p.g.renderer.shown(&p.g.list, [0, 1].map(|i| (units[i] - corner[i]) * scale)).unwrap();
        assert!((0..2).all(|i| (found[i] - units[i]).abs() < 0.3), "{found:?} and {units:?}");
        (corner, scale)
    };
    let mut p = Player::new(1);
    let some = [0, 1, 2].map(|n| at(&p, n));
    p.g.core.act(Action::ToggleRooms);
    p.after(0.5);
    let whole = at(&p, 0);
    assert!(some.iter().all(|s| (s.1 / whole.1 - 1.0).abs() < 1e-3 && (s.0[0] - whole.0[0]).abs() < 0.3));
}

/// The pieces of a turned map neither leave a gap nor lie on each other.
#[test]
fn a_pixel_of_the_minimap_has_one_piece() {
    let mut g = Game::new(&PAPER.replace("fades = false", "fades = true"));
    let now = Snapshot { zone: 13, ..snapshot(1, ROOMS[1][0], ROOMS[1][1], 0.7) };
    g.moving = Moving { zone: 13, ..Default::default() };
    g.settle(&now);
    (0..120).for_each(|_| _ = g.frame(&now));
    let list = &g.list;
    let all: Vec<_> = list.batches.iter().filter(|b| matches!(b.tex, Tex::Tile(_))).collect();
    let fans =
        || all.iter().flat_map(|b| list.vertices[b.first as usize..(b.first + b.count) as usize].as_chunks::<3>().0);
    for x in 0..60 {
        for y in 0..60 {
            let [x, y] = [1720.0 + x as f32 * 1.37, 180.0 + y as f32 * 1.31];
            let over = fans().filter(|t| {
                let side = |a: usize, b: usize| (t[b].x - t[a].x) * (y - t[a].y) - (t[b].y - t[a].y) * (x - t[a].x);
                let sides = [side(0, 1), side(1, 2), side(2, 0)];
                sides.iter().all(|s| *s > 0.0) || sides.iter().all(|s| *s < 0.0)
            });
            assert!(over.count() <= 1, "{x} {y}");
        }
    }
}

#[test]
fn other_maps_are_whole() {
    let mut p = Player::new(0);
    // The player on a map without rooms of its zone, and in another zone.
    p.now.map = Some(1);
    p.g.settle(&p.now);
    assert_eq!(p.after(1.0).rooms(), ALL);
    // From there also the map that they came from.
    p.g.core.act(Action::Go(rm_core::work::MapId { zone: 13, map: 0 }));
    p.g.settle(&p.now);
    assert_eq!(p.after(0.5).rooms(), ALL);
    (p.now.zone, p.now.map, p.g.moving.zone) = (9, Some(0), 9);
    p.g.settle(&p.now);
    assert_eq!(p.after(1.0).rooms(), ALL);
    // Back again nothing is left of what was known.
    (p.now.zone, p.g.moving.zone) = (13, 13);
    p.g.settle(&p.now);
    assert_eq!(p.after(1.0).rooms(), [Full, Faint, Hidden, Hidden]);
}

/// With as many boxes as the largest map of Nyzul Isle has, 309.
/// cargo test --release -p rm-core --test rooms -- --ignored --nocapture
#[test]
#[ignore = "measures, checks nothing"]
fn time_of_hidden_rooms() {
    for (full, hides) in [(false, false), (false, true), (true, false), (true, true)] {
        let mut g = Game::new(&PAPER.replace("fades = false", "fades = true"));
        let text = AREAS
            .replace("[0, 300, 512, 212]", &cut([0, 300, 512, 212], 101))
            .replace("[76, 200, 88, 100]", &cut([76, 200, 88, 100], 66));
        let text = text
            .replace("[168, 200, 86, 100]", &cut([168, 200, 86, 100], 66))
            .replace("[258, 200, 86, 100]", &cut([258, 200, 86, 100], 66));
        g.core.done(index_with_rooms(&text));
        if !hides {
            g.core.act(Action::ToggleRooms);
        }
        g.moving.zone = 13;
        g.moving.doors = vec![(DOORS[0], false)];
        let now = |i: u32| Snapshot { zone: 13, ..snapshot(i, -90.0, 12.0, if full { 0.0 } else { i as f32 * 0.01 }) };
        g.settle(&now(0));
        if full {
            g.core.act(Action::ToggleFull);
            (0..60).for_each(|_| _ = g.frame(&now(0)));
        }
        let mut times = Vec::new();
        for i in 0..6000 {
            g.clock += 1.0 / 60.0;
            let start = std::time::Instant::now();
            g.core.moving(&g.moving);
            g.core.frame(g.clock, g.screen, &now(i), &mut g.list);
            times.push(start.elapsed().as_nanos() as f32 / 1000.0);
            g.core.wanted();
        }
        times.sort_by(f32::total_cmp);
        let corners = g.list.vertices.len();
        println!(
            "full {full}, hides {hides}: median {:.1} us, 99% {:.1} us, {corners} corners",
            times[3000], times[5940]
        );
    }
}

/// A box as so many rows.
fn cut([x, y, w, h]: [u16; 4], rows: u16) -> String {
    let high = f32::from(h) / f32::from(rows);
    (0..rows)
        .map(|n| format!("[{x}, {}, {w}, {high}]", f32::from(y) + high * f32::from(n)))
        .collect::<Vec<_>>()
        .join(", ")
}
