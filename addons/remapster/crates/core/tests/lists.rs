//! The title of the full map and the lists that open from it: what is in them, and what the mouse and the keys do to them.
mod helpers;
use helpers::*;
use rm_core::{
    draw::{Rect, Tex},
    input::{Hits, Mouse, MouseEvent, MouseKind},
    pack::{Area, Index, Region},
    state::*,
    widget::Widget,
    work::*,
};
use std::sync::Arc;

const HERE: MapId = MapId { zone: 9, map: 0 };
const UPSTAIRS: MapId = MapId { zone: 9, map: 1 };
const JEUNO: MapId = MapId { zone: 10, map: 0 };
const REGION: Action = Action::List(Choose::Region);
const ZONE: Action = Action::List(Choose::Zone(0));
const MAP: Action = Action::List(Choose::Map);
const OUTSIDE: [f32; 2] = [1500.0, 900.0];

struct Player {
    g: Game,
    now: Snapshot,
    mouse: Mouse,
    hits: Hits,
}

impl Player {
    fn new() -> Self {
        Self::with(|_| {}, SCREEN)
    }

    /// In a pack that is a little different.
    fn with(change: impl FnOnce(&mut Index), screen: [u32; 2]) -> Self {
        let Done::Index(index) = index() else { panic!("no index") };
        let mut index = Arc::unwrap_or_clone(index);
        change(&mut index);
        let g = Game::new(PAPER);
        let mut p = Self { g, now: snapshot(1, 0.0, 0.0, 0.0), mouse: Mouse::default(), hits: Hits::default() };
        p.g.screen = screen;
        p.g.core.done(Done::Index(Arc::new(index)));
        p.frames(9);
        p.act(Action::ToggleFull);
        p.frames(60);
        p
    }

    fn frames(&mut self, count: u32) {
        for _ in 0..count {
            self.now.number += 1;
            self.g.frame(&self.now);
            self.g.core.hits(&mut self.hits);
        }
    }

    fn act(&mut self, action: Action) {
        self.g.core.act(action);
        self.frames(3);
    }

    /// Whether the event is kept from the game.
    fn event(&mut self, kind: MouseKind, at: [f32; 2]) -> bool {
        self.now.mouse = Some(at);
        let answer = self.mouse.event(&self.hits, MouseEvent { kind, at });
        answer.action.into_iter().for_each(|a| self.g.core.act(a));
        answer.used
    }

    fn click(&mut self, at: [f32; 2]) {
        assert!(self.event(MouseKind::LeftDown, at) & self.event(MouseKind::LeftUp, at), "the game got a click");
        self.frames(30);
    }

    /// Where something can be clicked, in the open list if there is one.
    fn place(&self, does: Action) -> Option<[f32; 2]> {
        let all = if self.hits.menu.is_some() { &self.hits.choices } else { &self.hits.buttons };
        all.iter().find(|b| b.does == does).map(|b| b.area.middle)
    }

    fn click_on(&mut self, does: Action) {
        self.click(self.place(does).unwrap_or_else(|| panic!("no {does:?}")));
    }

    /// The open list.
    fn list(&self) -> Option<Rect> {
        self.hits.menu.map(|menu| menu.rect())
    }

    fn choices(&self) -> Vec<Action> {
        let menu = self.hits.menu.expect("no list is open");
        self.hits.choices.iter().filter(|c| menu.has(c.area.middle)).map(|c| c.does).collect()
    }

    fn shows(&self) -> MapId {
        self.g.renderer.view(&self.g.list).expect("no map shows").0
    }

    fn is_open(&self) -> bool {
        self.hits.full != rm_core::input::Full::Hidden
    }

    /// What is written in the open list, line by line.
    fn lines(&self) -> Vec<String> {
        let menu = self.list().expect("no list is open");
        let mut lines: Vec<(f32, String)> = Vec::new();
        // The list comes last, so what was behind it comes before its first line.
        let of = if self.g.wanted.art[Widget::Fullmap].items.is_empty() { Widget::Minimap } else { Widget::Fullmap };
        for (text, at, _) in shapes(&self.g.list, &self.g.wanted, of) {
            if at.and(menu) == at {
                match lines.last_mut() {
                    Some((y, line)) if (at.y - *y).abs() < 9.0 => line.push_str(&text),
                    _ => lines.push((at.y, text)),
                }
            }
        }
        lines.into_iter().map(|(_, line)| line).collect()
    }
}

/// So many zones in the first region, each with a map; 9 is in the middle by its name.
fn many(count: u16) -> impl Fn(&mut Index) {
    move |index| {
        let one = index.zones[&10].clone();
        index.names.insert(9, format!("Zone {:03}", count / 2));
        let zones = (0..count).map(|n| if n == count / 2 { 9 } else { 300 + n });
        index.regions =
            vec![Area { name: "All".into(), regions: vec![Region { name: "Many".into(), zones: zones.collect() }] }];
        for n in (0..count).filter(|n| *n != count / 2) {
            index.zones.insert(300 + n, one.clone());
            index.names.insert(300 + n, format!("Zone {n:03}"));
        }
    }
}

#[test]
fn a_region_leads_to_its_zones_and_a_zone_to_its_first_map() {
    let mut p = Player::new();
    let closed = p.g.list.vertices.len();
    assert!(p.list().is_none() && p.hits.choices.is_empty());
    p.click_on(REGION);
    assert_eq!(p.choices(), [0, 1, 2].map(|n| Action::List(Choose::Zone(n))));
    p.click_on(Action::List(Choose::Zone(1)));
    assert_eq!(p.shows(), HERE, "the region alone changes nothing");
    // Zone 11 has no map and cannot be chosen.
    assert_eq!(p.choices(), [Action::GoZone(10)]);
    p.click_on(Action::GoZone(10));
    assert!(p.shows() == JEUNO && p.list().is_none());
    assert!(p.place(MAP).is_none() && p.place(Action::List(Choose::Zone(1))).is_some());
    // Back is where it was before, also after a choice here.
    p.act(Action::Back);
    p.frames(60);
    assert_eq!((p.shows(), p.g.list.vertices.len()), (HERE, closed));
}

#[test]
fn the_maps_of_a_zone_are_a_list_only_when_there_are_several() {
    let mut p = Player::new();
    p.click_on(MAP);
    assert_eq!(p.choices(), [Action::Go(HERE), Action::Go(UPSTAIRS)]);
    p.click_on(Action::Go(UPSTAIRS));
    assert_eq!(p.shows(), UPSTAIRS);
    // The zone of the player leads to the player.
    p.click_on(ZONE);
    p.click_on(Action::GoZone(9));
    assert_eq!(p.shows(), HERE);
}

#[test]
fn maps_are_in_the_order_of_their_names_and_numbers() {
    let mut p = Player::with(
        |index| {
            let one = index.zones[&9].maps[&0].clone();
            let maps = &mut index.zones.get_mut(&9).unwrap().maps;
            for (id, number) in [(0, 12), (1, 3), (2, 7), (3, 2)] {
                maps.insert(id, rm_core::pack::Map { file: format!("m{id}"), number: Some(number), ..one.clone() });
            }
        },
        SCREEN,
    );
    p.act(MAP);
    assert_eq!(p.choices(), [3, 1, 2, 0].map(|map| Action::Go(MapId { zone: 9, map })));
    p.act(Action::Escape);
    // Somebody elsewhere comes to the one with the lowest number.
    p.act(Action::GoZone(10));
    (p.now.zone, p.now.map) = (10, Some(0));
    p.frames(9);
    p.act(Action::GoZone(9));
    p.frames(9);
    assert_eq!(p.shows(), MapId { zone: 9, map: 3 });
}

#[test]
fn whatever_is_not_in_the_list_closes_it_and_the_game_gets_none_of_it() {
    let mut p = Player::new();
    for close in 0..5 {
        p.click_on(REGION);
        assert!(p.list().is_some(), "{close}");
        match close {
            0 => p.click(OUTSIDE),
            1 => p.click_on(REGION),
            2 => assert!(p.event(MouseKind::RightDown, OUTSIDE) & p.event(MouseKind::RightUp, OUTSIDE)),
            3 => p.act(Action::Escape),
            _ => p.act(Action::ToggleLayer(ViewKind::Full, Layer::Npcs)),
        }
        p.frames(3);
        assert!(p.list().is_none() && p.is_open() && p.shows() == HERE, "{close}");
    }
    // Another part of the title opens at once.
    p.click_on(REGION);
    p.click_on(ZONE);
    assert_eq!(p.choices(), [Action::GoZone(9)]);
    // Escape closes the list first and then the map.
    p.act(Action::Escape);
    assert!(p.list().is_none() && p.is_open());
    p.act(Action::Escape);
    assert!(!p.is_open());
}

#[test]
fn clicks_that_are_faster_than_the_frames_do_no_harm() {
    let mut p = Player::new();
    p.click_on(REGION);
    let (region, entry) = (p.place(REGION).unwrap(), p.place(Action::List(Choose::Zone(1))).unwrap());
    // Everything here happens before the next frame.
    for at in [region, region, entry, entry, OUTSIDE, OUTSIDE] {
        assert!(p.event(MouseKind::LeftDown, at) && p.event(MouseKind::LeftUp, at));
    }
    assert!(p.event(MouseKind::Wheel(120), entry));
    p.frames(3);
    assert!(p.is_open() && p.list().is_none(), "the first click closed it, and the others were for that list");
    p.click(region);
    assert!(p.list().is_some());
}

#[test]
fn a_long_list_opens_at_the_chosen_entry_and_every_other_one_can_be_reached() {
    for screen in [SCREEN, [1280, 720], [640, 480], [3840, 2160]] {
        let mut p = Player::with(many(150), screen);
        p.act(ZONE);
        let (window, list) = (p.hits.ours.unwrap().rect().grown(0.1), p.list().unwrap());
        assert!(list.and(window) == list && list.h > 0.7 * window.h, "{list:?} in {window:?}");
        // It is in the middle.
        let own = p.place(Action::GoZone(9)).expect("the zone that shows");
        assert!((own[1] - list.middle()[1]).abs() < 0.05 * window.h, "{own:?} in {list:?}");
        let (at, zoom) = (list.middle(), p.g.renderer.view(&p.g.list));
        let mut seen = std::collections::BTreeSet::new();
        for turn in [120, -120] {
            for _ in 0..80 {
                assert!(p.event(MouseKind::Wheel(turn), at));
                p.frames(1);
                assert_eq!(p.list(), Some(list));
                seen.extend(p.choices().into_iter().map(|does| format!("{does:?}")));
            }
            let end = if turn > 0 { 300 } else { 449 };
            assert!(p.choices().contains(&Action::GoZone(end)), "the end of it");
        }
        assert_eq!(seen.len(), 150);
        assert_eq!(p.g.renderer.view(&p.g.list), zoom, "the wheel is for the list");
        // Nothing of it is drawn beside it.
        for b in p.g.list.batches.iter().filter(|b| matches!(b.tex, Tex::Sheet(_))) {
            for v in &p.g.list.vertices[b.first as usize..(b.first + b.count) as usize] {
                assert!(v.x >= window.x && v.x <= window.x + window.w && v.y >= window.y && v.y <= window.y + window.h);
            }
        }
    }
}

#[test]
fn the_wheel_over_the_title_is_for_the_list_that_opened_there() {
    let mut p = Player::with(many(150), SCREEN);
    p.click_on(ZONE);
    let (title, zoom) = (p.place(ZONE).unwrap(), p.g.renderer.view(&p.g.list));
    let first = p.choices()[0];
    assert!(p.event(MouseKind::Wheel(-120), title));
    p.frames(3);
    assert!(p.choices()[0] != first && p.g.renderer.view(&p.g.list) == zoom);
}

#[test]
fn the_bar_of_a_long_list_goes_with_the_mouse() {
    let mut p = Player::with(many(150), SCREEN);
    p.act(ZONE);
    let list = p.list().unwrap();
    let (hold, bar) = *p.hits.holds.last().unwrap();
    assert_eq!(hold, Hold::List);
    let x = bar.middle[0];
    // It is taken in the middle, where its knob is, and nothing moves.
    let before = p.choices();
    assert!(p.event(MouseKind::LeftDown, bar.middle));
    p.frames(2);
    assert_eq!(p.choices(), before);
    for (y, end) in [(list.y - 500.0, 300), (list.y + list.h + 500.0, 449), (-9e9, 300)] {
        p.now.mouse = Some([x - 700.0, y]);
        p.frames(2);
        assert!(p.choices().contains(&Action::GoZone(end)), "{end}: {:?}", p.choices());
    }
    assert!(p.event(MouseKind::LeftUp, [x, list.y]) && p.list().is_some());
    p.now.mouse = Some([x, list.y + list.h]);
    p.frames(3);
    assert!(p.choices().contains(&Action::GoZone(300)), "nobody holds it any more");
    // A press beside the knob brings that there.
    p.click([x, list.y + list.h - 12.0]);
    assert!(p.choices().contains(&Action::GoZone(449)));
    // The release is lost, and then somebody chooses.
    p.event(MouseKind::LeftDown, bar.middle);
    p.frames(2);
    let to = p.place(p.choices()[3]).unwrap();
    p.event(MouseKind::LeftDown, to);
    p.frames(2);
    let there = p.choices();
    p.now.mouse = Some([x, list.y + list.h]);
    p.frames(3);
    assert_eq!(p.choices(), there, "still held");
}

#[test]
fn places_that_make_no_sense_do_not_move_a_list() {
    let mut p = Player::with(many(150), SCREEN);
    p.act(ZONE);
    let before = p.choices();
    for at in [[f32::NAN; 2], [f32::INFINITY, f32::NEG_INFINITY]] {
        p.act(Action::Hold(Hold::List, at));
        p.now.mouse = Some(at);
        p.frames(2);
        p.act(Action::Drop(at));
        assert_eq!(p.choices(), before, "{at:?}");
    }
    p.act(Action::Escape);
    // Late, when it is gone.
    p.act(Action::Scroll { down: true });
    p.act(Action::Hold(Hold::List, [100.0; 2]));
    p.act(Action::Drop([100.0; 2]));
    assert!(p.list().is_none() && p.is_open());
}

#[test]
fn a_list_ends_with_what_it_is_for() {
    let ends: [fn(&mut Player); 6] = [
        |p| p.act(Action::ToggleFull),
        |p| p.now.menu_open = true,
        |p| p.now.visible = false,
        |p| (p.now.zone, p.now.map) = (10, Some(0)),
        |p| p.g.screen = [1280, 720],
        |p| p.g.core.done(index()),
    ];
    for (n, end) in ends.into_iter().enumerate() {
        let mut p = Player::new();
        p.act(ZONE);
        assert!(p.list().is_some());
        end(&mut p);
        p.frames(9);
        assert!(p.list().is_none() && p.hits.choices.is_empty(), "{n}");
        (p.now.menu_open, p.now.visible) = (false, true);
        p.frames(9);
        assert!(p.list().is_none(), "{n}: it came back");
    }
    // A list and the settings are never there together.
    let mut p = Player::new();
    p.act(Action::Settings);
    p.act(ZONE);
    assert!(p.hits.panel.is_none() && p.list().is_some());
    p.act(Action::Settings);
    assert!(p.hits.panel.is_some() && p.list().is_none());
}

#[test]
fn an_older_pack_without_regions_has_a_title_all_the_same() {
    let mut p = Player::with(|index| index.regions.clear(), SCREEN);
    let lists = |p: &Player| p.hits.buttons.iter().filter(|b| matches!(b.does, Action::List(_))).count();
    assert!(lists(&p) == 1 && p.place(MAP).is_some());
    for nothing in [REGION, ZONE, Action::List(Choose::Zone(u16::MAX))] {
        p.act(nothing);
        assert!(p.list().is_none(), "{nothing:?}");
    }
    p.click_on(MAP);
    p.click_on(Action::Go(UPSTAIRS));
    assert_eq!(p.shows(), UPSTAIRS);
}

#[test]
fn an_entry_says_where_you_are_and_what_has_no_map() {
    let mut p = Player::new();
    p.act(REGION);
    let lines = p.lines();
    let has = |line: &str| lines.iter().any(|l| l.ends_with(line));
    assert!(has("Quon") && has("FauregandiYou are here") && has("Elsewhere") && has("Jeuno"), "{lines:?}");
    // The title has another region than the list of its zones.
    p.act(Action::List(Choose::Zone(1)));
    let lines = p.lines();
    let end = &lines[lines.len() - 2..];
    assert!(end[0].ends_with("Jeuno") && end[1] == "NowhereNo map yet", "{lines:?}");
}

#[test]
fn zones_with_one_name_and_the_same_maps_are_one_entry() {
    let same = |index: &mut Index| {
        let ship = index.zones[&10].clone();
        index.zones.insert(400, ship);
        index.names.insert(400, "Jeuno".into());
        index.regions[1].regions[0].zones.push(400);
    };
    let mut p = Player::with(same, SCREEN);
    p.act(Action::List(Choose::Zone(1)));
    assert_eq!(p.choices(), [Action::GoZone(10)]);
    // Whoever is on the second one stays there.
    (p.now.zone, p.now.map) = (400, Some(0));
    p.frames(9);
    p.act(Action::List(Choose::Zone(1)));
    assert_eq!(p.choices(), [Action::GoZone(400)]);
}

/// cargo test --release -p rm-core --test lists -- --ignored --nocapture
#[test]
#[ignore = "measures, checks nothing"]
fn time_of_a_list() {
    for open in [None, Some(MAP), Some(ZONE)] {
        let mut p = Player::with(many(150), SCREEN);
        open.into_iter().for_each(|open| p.act(open));
        let mut times: Vec<_> = (0..6000)
            .map(|_| {
                p.now.number += 1;
                p.g.clock += 1.0 / 60.0;
                let start = std::time::Instant::now();
                p.g.core.frame(p.g.clock, p.g.screen, &p.now, &mut p.g.list);
                p.g.core.wanted();
                p.g.core.hits(&mut p.hits);
                start.elapsed().as_nanos() as f32 / 1000.0
            })
            .collect();
        times.sort_by(f32::total_cmp);
        println!(
            "{open:?}: median {:.1} us, 99% {:.1} us, {} vertices",
            times[3000],
            times[5940],
            p.g.list.vertices.len()
        );
    }
}
