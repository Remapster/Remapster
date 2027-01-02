//! A frame in which nothing new is needed asks for no memory and gives none back. Counting that needs an allocator of its own,
//! which is unsafe code and so not part of the library.
mod helpers;
use helpers::*;
use rm_core::{
    input::Hits,
    scale::Scale,
    state::{Action, Crowd, Door, Eye, Hold, Lift, Ship, Snapshot, Someone},
};
use rm_core::{theme::Theme, widget::Widget, words::Words};
use std::{
    alloc::{GlobalAlloc, Layout, System},
    cell::Cell,
};

struct Counting;
thread_local! {
    static COUNT: Cell<u32> = const { Cell::new(0) };
}
fn count() {
    COUNT.with(|c| c.set(c.get() + 1));
}

// SAFETY: hands everything on to the system's allocator; the counter is a plain number of this thread.
unsafe impl GlobalAlloc for Counting {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        count();
        unsafe { System.alloc(l) }
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) {
        count();
        unsafe { System.dealloc(p, l) }
    }
    unsafe fn realloc(&self, p: *mut u8, l: Layout, size: usize) -> *mut u8 {
        count();
        unsafe { System.realloc(p, l, size) }
    }
}
#[global_allocator]
static ALLOCATOR: Counting = Counting;

/// Every one of these frames has been seen before, so nothing new is needed. Returns how often other things could be clicked.
fn quiet(g: &mut Game, frames: impl Iterator<Item = Snapshot> + Clone) -> usize {
    let (mut hits, mut changes) = (Hits::default(), 0);
    for now in frames.clone() {
        g.settle(&now);
        g.core.hits(&mut hits);
    }
    for (i, now) in frames.enumerate() {
        g.clock += 1.0 / 60.0;
        let before = COUNT.get();
        g.core.moving(&g.moving);
        g.core.frame(g.clock, g.screen, &now, &mut g.list);
        let nothing_new = g.core.wanted().is_none();
        changes += usize::from(g.core.hits(&mut hits));
        assert_eq!(COUNT.get() - before, 0, "in frame {i}");
        assert!(nothing_new && !g.list.vertices.is_empty());
    }
    changes
}

#[test]
fn a_quiet_frame_allocates_nothing() {
    // Standing still, then turning on the spot.
    let turned = |i: usize| snapshot(1, 40.0, 30.0, i as f32 * 0.05);
    assert_eq!(quiet(&mut Game::new(PAPER), (0..100).map(|_| 0).chain(0..200).map(turned)), 0);
    // On the old paper, at a corner of the map.
    let turned = |i: usize| snapshot(1, 500.0, 500.0, i as f32 * 0.05);
    assert_eq!(quiet(&mut Game::themed(PAPER), (0..200).map(turned)), 0);
}

#[test]
fn nor_does_one_of_the_full_map() {
    let mut g = Game::themed(PAPER);
    let still = snapshot(1, 40.0, 30.0, 0.0);
    g.settle(&still);
    g.core.act(Action::ToggleFull);
    // At rest, with the mouse on the map and on a button that says what it does.
    let mouse = [None, Some([800.0, 500.0]), Some([1785.0, 69.0])];
    assert_eq!(quiet(&mut g, (0..300).map(move |i| Snapshot { mouse: mouse[i / 100], ..still })), 0);
    // With the menu open, and the mouse going through its entries.
    g.core.act(Action::OpenMenu([800.0, 500.0]));
    let over = move |i: usize| Snapshot { mouse: Some([850.0, 450.0 + (i % 100) as f32 * 4.0]), ..still };
    assert_eq!(quiet(&mut g, (0..300).map(over)), 0);
    g.core.act(Action::CloseMenu);
    // Following a player who walks in circles.
    (0..4).for_each(|_| g.core.act(Action::ZoomIn));
    (0..60).for_each(|_| _ = g.frame(&still));
    let circle = |i: usize, size: f32| [(i as f32 * 0.05).sin() * size, (i as f32 * 0.05).cos() * size];
    let walked = |i: usize| {
        let [x, y] = circle(i, 60.0);
        snapshot(i as u32, 40.0 + x, 30.0 + y, i as f32 * 0.05)
    };
    assert!(quiet(&mut g, (0..400).map(walked)) > 200, "the exits move with the map");
    // Dragged in circles.
    let dragged = |i: usize| {
        let [x, y] = circle(i, 200.0);
        Snapshot { number: 400 + i as u32, mouse: Some([900.0 + x, 500.0 + y]), ..still }
    };
    g.core.act(Action::Hold(Hold::Map, [900.0, 500.0]));
    assert!(quiet(&mut g, (0..400).map(dragged)) > 200, "the exits move with the map");
}

/// The full map in a window of its own, at rest with the mouse on its edge, and while it is moved and resized.
#[test]
fn nor_does_one_of_a_window_that_moves() {
    use rm_core::parts::Edge;
    let mut g = Game::new(PAPER);
    let still = snapshot(1, 40.0, 30.0, 0.0);
    g.settle(&still);
    g.core.act(Action::ToggleFull);
    g.core.act(Action::ToggleMaximized);
    let mut hits = Hits::default();
    g.settle(&still);
    g.core.hits(&mut hits);
    for side in [Edge { x: 0, y: 0 }, Edge { x: 1, y: 1 }] {
        let [x, y] = hits.holds.iter().find(|(hold, _)| *hold == Hold::Frame(side)).unwrap().1.middle;
        quiet(&mut g, (0..100).map(|_| Snapshot { mouse: Some([x, y]), ..still }));
        g.core.act(Action::Hold(Hold::Frame(side), [x, y]));
        let dragged = |i: usize| {
            let turn = i as f32 * 0.05;
            Snapshot { number: 2 + i as u32, mouse: Some([x + 60.0 * turn.sin(), y + 60.0 * turn.cos()]), ..still }
        };
        assert!(quiet(&mut g, (0..200).map(dragged)) > 100, "it moves");
        g.core.act(Action::Drop([x, y]));
        g.settle(&still);
        g.core.hits(&mut hits);
    }
}

/// A bridge goes up and a ship comes, on the minimap while that turns, and on the full map.
#[test]
fn nor_does_one_with_a_bridge() {
    for (act, turns) in [(Action::Nothing, 0.05), (Action::ToggleFull, 0.0)] {
        let mut g = Game::new(PAPER);
        let still = snapshot(1, 0.0, 112.0, 0.0);
        g.settle(&still);
        g.core.act(act);
        g.settle(&still);
        let without = g.list.vertices.len();
        g.moving = bridge(false);
        g.moving.lifts.push(Lift { door: Door(*b"@9ab"), height: 0.0, rises: Some(true) });
        g.moving.ships.push(Ship { at: still.at, heading: 1.0 });
        quiet(&mut g, (0..400).rev().map(|i| Snapshot { heading: i as f32 * turns, ..still }));
        assert!(g.list.vertices.len() > without);
    }
}

/// Some rooms are hidden and some faint, on the minimap while that turns, and on the full map.
#[test]
fn nor_does_one_with_hidden_rooms() {
    for (act, turns) in [(Action::Nothing, 0.05), (Action::ToggleFull, 0.0)] {
        let mut g = Game::new(&PAPER.replace("fades = false", "fades = true"));
        let still = Snapshot { zone: 13, ..snapshot(1, -272.0, 12.0, 0.0) };
        g.settle(&still);
        g.core.act(act);
        g.moving.zone = 13;
        g.moving.doors = vec![(Door(*b"_da0"), true), (Door(*b"_db0"), false)];
        g.settle(&still);
        quiet(&mut g, (0..400).rev().map(|i| Snapshot { heading: i as f32 * turns, ..still }));
    }
}

/// The settings and the edit mode, with the mouse going over them, in both looks and with everything on the minimap.
#[test]
fn nor_does_one_with_the_settings_or_the_edit_mode() {
    use rm_core::state::{Time, Weather};
    for look in [PAPER, CHALK] {
        let mut g = Game::new(&look.replace("show = false", "show = true").replace("fades = false", "fades = true"));
        let still = Snapshot { time: Time::new(754, 6, 30), weather: Weather::new(7), ..snapshot(1, 40.0, 30.0, 0.0) };
        g.settle(&still);
        let over = move |i: usize| Snapshot {
            mouse: Some([1500.0 + (i % 20) as f32 * 20.0, (i % 100) as f32 * 10.0]),
            ..still
        };
        for open in [Action::Nothing, Action::Settings, Action::Edit] {
            g.core.act(open);
            quiet(&mut g, (0..300).map(over));
        }
    }
}

/// The camera turns, with a crowd and somebody tracked, and the mouse goes along the compass.
#[test]
fn nor_does_the_compass() {
    use rm_core::{packets::Packet, scan::Heard};
    let look = PAPER.replacen("[layers]", "[compass]\non = true\n[layers]", 1);
    for look in [look.replacen("[minimap]", "[minimap]\non = false", 1), look] {
        let mut g = Game::new(&look);
        let still = Snapshot { camera: Some(0.0), target: Some(980), ..snapshot(1, 0.0, 0.0, 0.0) };
        g.settle(&still);
        let packet = Packet::At { index: 7, at: rm_core::state::World { east: 300.0, ..still.at } };
        g.core.hear(&Heard { packet, zone: 9, at: still.at, jobs: Default::default() });
        let list = |number| Crowd { number, zone: 9, who: crowd(200, 0.0), fallen: vec![] };
        // The first round is that of a list that nobody has seen.
        for round in 0..3 {
            g.core.crowd(&list(round));
            for i in 0..50 {
                let camera = Some(i as f32 * 0.13);
                let now = Snapshot { camera, mouse: Some([560.0 + 16.0 * i as f32, 32.0]), ..still };
                g.clock += 1.0 / 60.0;
                let before = COUNT.get();
                g.core.frame(g.clock, g.screen, &now, &mut g.list);
                g.core.wanted();
                assert!(round < 2 || COUNT.get() == before, "in frame {i}");
                assert!(!g.list.over.is_empty());
                g.renderer.draw(&mut g.list, usize::MAX);
            }
        }
    }
}

/// The camera goes round, and the cone with it, with each way to turn, on both maps.
#[test]
fn nor_does_the_view_cone() {
    let mut g = Game::new(PAPER);
    let turned = |i: usize| {
        let to = i as f32 * 0.05;
        let still = snapshot(1, 40.0, 30.0, 1.0);
        Snapshot { camera: Some(to), eye: Some(Eye { at: still.at, half: 0.4 + 0.3 * to.sin() }), ..still }
    };
    for act in [Action::Nothing, Action::Turn(None), Action::Turn(None), Action::ToggleFull] {
        g.core.act(act);
        assert_eq!(quiet(&mut g, (0..200).map(turned)), 0);
    }
}

/// With a new list of 200 characters five times a second, who all walk, and some of them to another floor.
#[test]
fn nor_does_a_crowd() {
    let list = |i: usize| Crowd { number: i as u32, zone: 9, who: crowd(200, i as f32 * 0.2), fallen: vec![] };
    let lists: Vec<_> = (0..60).map(list).collect();
    let who: Vec<&[Someone]> = lists.iter().map(|l| &l.who[..]).collect();
    assert!(who.windows(2).all(|w| w[0] != w[1]));
    for full in [false, true] {
        let mut g = Game::new(PAPER);
        let now = |i: usize| Snapshot { target: Some(100 + (i / 50) as u16), ..snapshot(i as u32, 40.0, 30.0, 0.0) };
        g.settle(&now(0));
        if full {
            g.core.act(Action::ToggleFull);
        }
        g.core.act(Action::Watch(lists[0].who[3].name, true));
        let round = |g: &mut Game, count: bool| {
            for i in 0..12 * lists.len() {
                g.clock += 1.0 / 60.0;
                let before = COUNT.get();
                if i % 12 == 0 {
                    g.core.crowd(&lists[i / 12]);
                }
                g.core.frame(g.clock, g.screen, &now(i), &mut g.list);
                g.core.wanted();
                if count {
                    assert_eq!(COUNT.get() - before, 0, "in frame {i}");
                }
            }
        };
        (0..60).for_each(|_| _ = g.frame(&now(0)));
        round(&mut g, false);
        round(&mut g, true);
    }
}

/// The last scan while it fades, with the mouse on one that it has found, and another one tracked.
#[test]
fn nor_does_a_scan() {
    use rm_core::{
        packets::{Found, Order, Packet},
        scan::Heard,
        state::{Kind, Name},
    };
    for full in [false, true] {
        let mut g = Game::new(PAPER);
        let still = Snapshot { can_scan: true, ..snapshot(1, 40.0, 30.0, 0.0) };
        g.settle(&still);
        if full {
            g.core.act(Action::ToggleFull);
            (0..60).for_each(|_| _ = g.frame(&still));
        }
        let one =
            |index| Found { index, level: 42, kind: Kind::Monster, away: [f32::from(index); 2], ..Default::default() };
        let packets = [Packet::Sent(Order::Scan), Packet::List(true)].into_iter();
        for packet in packets.chain((1..300).map(|n| Packet::Found(one(n)))).chain([Packet::Sent(Order::Track(50))]) {
            g.core.hear(&Heard { packet, zone: 9, at: still.at, jobs: Default::default() });
        }
        g.core.name(|_| Some(Name::new("Leaping Lizzy")));
        let over = move |i: usize| Snapshot { mouse: Some([900.0 + (i % 100) as f32 * 4.0, 400.0]), ..still };
        quiet(&mut g, (0..300).map(over));
    }
}

#[test]
fn names_that_were_drawn_once_allocate_nothing() {
    use rm_core::{
        draw::{DrawList, Rect},
        labels::Labels,
        pack::{Exit, Index, Label, Leader, Line, MapData},
        view::View,
        work::{MapId, OnSheet},
    };
    let at = |i: u16| [f32::from(i % 6) * 80.0, f32::from(i / 6) * 80.0];
    let name = |i: u16| Label {
        id: i.to_string(),
        class: String::new(),
        anchor: "start".into(),
        rotate: 0.0,
        opacity: 1.0,
        style: Default::default(),
        colour: "name".into(),
        lines: vec![Line { text: "Name".into(), x: at(i)[0], y: at(i)[1], font_size: None }],
        priority: 1,
    };
    let leader = |i: u16| Leader {
        label: i.to_string(),
        points: vec![[256.0; 2], at(i)],
        opacity: 1.0,
        width: 0.5,
        start: None,
    };
    let exit = |i: u16| Exit {
        label: i.is_multiple_of(2).then(|| i.to_string()),
        kind: None,
        x: 40.0,
        y: 40.0,
        zone: i,
        map: None,
        arrow: None,
    };
    let data = MapData {
        labels: (0..36).map(name).collect(),
        leaders: (0..3).map(leader).collect(),
        exits: (0..9).map(exit).collect(),
        ..Default::default()
    };
    let mut labels = Labels::new(
        MapId { zone: 1, map: 0 },
        &data,
        &Index::default(),
        Scale::new(1080.0, 100.0),
        &Theme::ours(Widget::Fullmap),
        &Words::ours(),
    );
    let place = OnSheet { w: 30, h: 12, advance: 30.0, ..Default::default() };
    let places = vec![place; labels.request(1, Widget::Fullmap, "", "").items.len()];
    labels.drawn([256.0; 2], places);
    let clip = Rect { x: 0.0, y: 0.0, w: 1000.0, h: 1000.0 };
    let (mut list, mut buttons) = (DrawList::default(), Vec::new());
    let mut draw = |i: u16| {
        let view = View::new([256.0; 2], clip.middle(), 1.0 + f32::from(i % 50) * 0.02, 0.0);
        list.clear();
        buttons.clear();
        // Over the names and icons, so that tooltips come and go.
        let mouse = [f32::from(i) * 5.0, 288.0];
        labels.draw(&mut list, &view, clip, Some(mouse), &mut buttons);
        labels.draw_tip(&mut list, None, &view, clip, mouse);
        assert!(!list.vertices.is_empty() && !buttons.is_empty());
    };
    (0..200).for_each(&mut draw);
    let before = COUNT.get();
    (0..200).for_each(&mut draw);
    assert_eq!(COUNT.get() - before, 0);
}
