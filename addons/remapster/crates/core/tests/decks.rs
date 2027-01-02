//! Floors where the game's number is not right, so the place says which map it is: the decks of a ship, which are all 0 to the game, and
//! a floor at the foot of a lift, in a zone whose other maps have their numbers.
mod helpers;
use helpers::*;
use rm_core::{pack::Deck, state::*, widget::Widget, work::*};
use std::sync::Arc;

const MAIN: MapId = MapId { zone: 9, map: 0 };
const LOWER: MapId = MapId { zone: 9, map: 101 };
const UPSTAIRS: MapId = MapId { zone: 9, map: 4 };

/// Zone 9 is the ship, with the lower deck from 0 to 5 yalms up. Zone 12 has names, but no decks.
fn ship() -> Done {
    let Done::Index(index) = index() else { panic!("no index") };
    let mut index = Arc::unwrap_or_clone(index);
    let zone = index.zones.get_mut(&9).unwrap();
    let lower = zone.maps.remove(&1).unwrap();
    zone.maps.insert(101, lower);
    zone.decks = vec![Deck { map: 101, x: [None; 2], n: [Some(-50.0), Some(50.0)], h: [Some(0.0), Some(5.0)] }];
    for (zone, map, name) in [(9, 0, "Main Deck"), (9, 101, "Lower Deck"), (12, 0, "The Cellar")] {
        index.zones.get_mut(&zone).unwrap().maps.get_mut(&map).unwrap().name = Some(name.into());
    }
    Done::Index(Arc::new(index))
}

/// Zone 9 has no map 0, but the maps 3 and 4, and 101 at the foot of a lift, with a box from 50 to 40 yalms below.
fn tower() -> Done {
    let Done::Index(index) = index() else { panic!("no index") };
    let mut index = Arc::unwrap_or_clone(index);
    let zone = index.zones.get_mut(&9).unwrap();
    let [low, high] = [0, 1].map(|n| zone.maps.remove(&n).unwrap());
    zone.maps.extend([(3, high.clone()), (4, high), (101, low)]);
    zone.decks = vec![Deck { map: 101, x: [Some(-20.0), Some(20.0)], n: [None; 2], h: [Some(-50.0), Some(-40.0)] }];
    Done::Index(Arc::new(index))
}

struct Player {
    g: Game,
    now: Snapshot,
}

impl Player {
    fn new(height: f32) -> Self {
        Self::within(ship(), 0, height)
    }

    fn within(index: Done, said: u8, height: f32) -> Self {
        let mut p = Self { g: Game::new(PAPER), now: snapshot(1, 0.0, 0.0, 0.0) };
        p.g.core.done(index);
        p.stand(said, height);
        p
    }

    /// Another snapshot, in which the game says this number.
    fn stand(&mut self, said: u8, height: f32) -> Option<MapId> {
        self.now.map = Some(said);
        self.climb(height)
    }

    /// Another snapshot from this height.
    fn climb(&mut self, height: f32) -> Option<MapId> {
        self.now.number += 1;
        self.now.at.height = height;
        self.g.settle(&self.now);
        self.g.wanted.map
    }

    fn dots(&mut self, who: Vec<Someone>) -> usize {
        self.now.number += 1;
        self.g.core.crowd(&Crowd { number: self.now.number, zone: 9, who, fallen: vec![] });
        self.g.settle(&self.now);
        icons(&self.g.list, &self.g.wanted).iter().filter(|(name, _)| name == "dot-npc").count()
    }
}

fn of_widget(wanted: &Wanted) -> Widget {
    if wanted.art[Widget::Fullmap].items.is_empty() { Widget::Minimap } else { Widget::Fullmap }
}

#[test]
fn the_place_chooses_the_deck_when_two_snapshots_say_it() {
    let mut p = Player::new(8.0);
    assert_eq!(p.g.wanted.map, Some(MAIN));
    assert_eq!(p.climb(2.0), Some(MAIN), "on the edge for one snapshot");
    assert_eq!(p.climb(8.0), Some(MAIN));
    assert_eq!(p.climb(2.0), Some(MAIN));
    assert_eq!(p.climb(2.0), Some(LOWER));
    // The bow, where the game says a map that the ship does not have, and a place where it says none.
    for said in [Some(6), None] {
        p.now.map = said;
        assert_eq!([p.climb(8.0), p.climb(8.0)], [Some(LOWER), Some(MAIN)]);
        assert_eq!([p.climb(2.0), p.climb(2.0)], [Some(MAIN), Some(LOWER)]);
    }
}

#[test]
fn a_lift_changes_the_map_once_on_its_way() {
    let mut p = Player::within(tower(), 4, 0.0);
    assert_eq!(p.g.wanted.map, Some(UPSTAIRS));
    // Down the shaft the game has no floor in reach, and no box begins yet.
    assert!((1..40).all(|n| p.stand(0, -n as f32) == Some(UPSTAIRS)));
    assert_eq!([p.stand(0, -40.0), p.stand(0, -41.0)], [Some(UPSTAIRS), Some(LOWER)]);
    // At the bottom, with a jump. Then up again, out of the box, until the game has a number.
    assert!([-50.0, -47.0, -50.0].map(|at| p.stand(0, at)).iter().all(|map| *map == Some(LOWER)));
    assert!((1..50).all(|n| p.stand(0, n as f32 - 50.0) == Some(LOWER)));
    assert_eq!([p.stand(4, 0.0), p.stand(4, 0.0)], [Some(LOWER), Some(UPSTAIRS)]);
    // Back and forth over the end of the box: the map changes at most once.
    let mut seen: Vec<_> = (0..20).map(|n| p.stand(0, if n % 2 == 0 { -39.9 } else { -40.1 })).collect();
    seen.dedup();
    assert_eq!(seen, [Some(UPSTAIRS), Some(LOWER)]);
}

/// At the foot of one lift of Pso'Xja the game was seen to say the number of a floor above for over a second.
#[test]
fn a_wrong_number_changes_nothing_in_a_box() {
    let mut p = Player::within(tower(), 0, -45.0);
    assert!((0..60).all(|n| p.stand(if n % 12 < 9 { 4 } else { 0 }, -45.0) == Some(LOWER)));
    // Out of the box the number counts.
    assert_eq!([p.stand(4, 0.0), p.stand(4, 0.0)], [Some(LOWER), Some(UPSTAIRS)]);
}

#[test]
fn who_is_at_the_foot_of_the_lift_has_a_dot_only_there() {
    let someone = |height, said| Someone {
        index: 1,
        kind: Kind::Npc,
        at: World { east: 10.0, north: 5.0, height },
        map: Some(said),
        name: Name::new("Goblin"),
        ..Default::default()
    };
    let mut p = Player::within(tower(), 4, 0.0);
    assert_eq!([(0.0, 4), (-45.0, 0), (0.0, 3)].map(|(at, said)| p.dots(vec![someone(at, said)])), [1, 0, 0]);
    p.stand(0, -45.0);
    p.stand(0, -45.0);
    assert_eq!([(0.0, 4), (-45.0, 0), (0.0, 3)].map(|(at, said)| p.dots(vec![someone(at, said)])), [0, 1, 0]);
}

#[test]
fn only_who_is_on_the_same_deck_has_a_dot() {
    let mut p = Player::new(8.0);
    let one = |height, map| Someone {
        index: 1,
        kind: Kind::Npc,
        at: World { east: 10.0, north: 5.0, height },
        map,
        name: Name::new("Sailor"),
        ..Default::default()
    };
    for said in [Some(0), Some(6), None] {
        assert_eq!([p.dots(vec![one(8.0, said)]), p.dots(vec![one(2.0, said)])], [1, 0], "from the main deck");
    }
    p.climb(2.0);
    p.climb(2.0);
    for said in [Some(0), Some(6), None] {
        assert_eq!([p.dots(vec![one(8.0, said)]), p.dots(vec![one(2.0, said)])], [0, 1], "from the lower deck");
    }
}

#[test]
fn the_full_map_lists_the_decks_by_their_names_and_other_floors_by_number() {
    let mut p = Player::new(8.0);
    p.g.core.act(Action::ToggleFull);
    p.climb(8.0);
    // Behind it the map goes on, and what is there comes first.
    let mut open = |zone: u16| {
        p.g.core.act(Action::GoZone(zone));
        p.climb(8.0);
        p.g.core.act(Action::List(Choose::Map));
        p.climb(8.0);
        let menu = p.g.hits().unwrap().menu.unwrap();
        let mut all = shapes(&p.g.list, &p.g.wanted, of_widget(&p.g.wanted));
        all.retain(|(text, at, _)| text.chars().count() == 1 && menu.has(at.middle()));
        all.into_iter().map(|(text, ..)| text).collect::<String>()
    };
    assert!(open(9).ends_with("Lower DeckMain Deck"));
    assert!(open(12).ends_with("Map 1Map 2The Cellar"));
}
