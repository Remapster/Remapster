//! A ship: its decks have maps of their own, but the game says the same number on each. So the place says which one it is.
mod helpers;
use helpers::*;
use rm_core::{input::Hits, pack::Deck, state::*, widget::Widget, work::*};
use std::sync::Arc;

const MAIN: MapId = MapId { zone: 9, map: 0 };
const LOWER: MapId = MapId { zone: 9, map: 101 };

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

struct Player {
    g: Game,
    now: Snapshot,
}

impl Player {
    fn new(height: f32) -> Self {
        let mut p = Self { g: Game::new(PAPER), now: snapshot(1, 0.0, 0.0, 0.0) };
        p.g.core.done(ship());
        p.climb(height);
        p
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
        self.g.core.crowd(&Crowd { number: self.now.number, zone: 9, who });
        self.g.settle(&self.now);
        icons(&self.g.list, &self.g.wanted).iter().filter(|(name, _)| name == "dot-npc").count()
    }

    /// The letters in the strip of the full map, from the top to the bottom.
    fn strip(&self) -> String {
        let [left, right] = [self.g.screen[0] as f32 * 0.01, self.g.screen[0] as f32 * 0.06];
        let mut all = shapes(&self.g.list, &self.g.wanted, of_widget(&self.g.wanted));
        all.retain(|(text, at, _)| text.chars().count() == 1 && at.x > left && at.x + at.w < right && at.y > 500.0);
        all.into_iter().map(|(text, ..)| text).collect()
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
    assert_eq!(p.strip(), "MainDeckLowerDeck");
    let mut hits = Hits::default();
    p.g.core.hits(&mut hits);
    assert!(hits.buttons.iter().any(|b| b.does == Action::Go(LOWER)));
    p.g.core.act(Action::Go(MapId { zone: 12, map: 1 }));
    p.climb(8.0);
    assert_eq!(p.strip(), "012", "a zone without decks stays as it is");
}
