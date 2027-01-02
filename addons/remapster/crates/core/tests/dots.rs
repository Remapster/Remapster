//! Dots, marks on the rim, and markers. The first two tests are the rules of the plan: nobody from another floor, and nothing
//! about a watched name that does not show without it.
mod helpers;
use helpers::*;
use rm_core::{draw::Tex, input::Hits, state::*, work::*};

/// Of the minimap on `SCREEN`.
const MIDDLE: [f32; 2] = [1762.0, 218.0];
const RADIUS: f32 = 130.0;
const DOTS: [&str; 5] = ["dot-npc", "dot-monster", "dot-player", "dot-alliance", "dot-party"];
const BESIDE: [&str; 6] = ["above", "below", "target", "watched", "edge", "edge-target"];

struct Player {
    g: Game,
    now: Snapshot,
    list: u32,
}

impl Player {
    fn new(full: bool) -> Self {
        Self::with(PAPER, full)
    }

    /// North is up, and all layers are on.
    fn with(look: &str, full: bool) -> Self {
        let look = look
            .replace("turns = true", "turns = false")
            .replace(r#""monsters", "party","#, r#""monsters", "players", "party","#)
            .replace(
                r#"minimap = ["travel", "players", "party","#,
                r#"minimap = ["npcs", "monsters", "players", "party","#,
            );
        let mut g = Game::new(&look);
        let now = snapshot(1, 0.0, 0.0, 0.0);
        g.settle(&now);
        if full {
            g.core.act(Action::ToggleFull);
            (0..60).for_each(|_| _ = g.frame(&now));
        }
        Self { g, now, list: 0 }
    }

    fn see(&mut self, who: Vec<Someone>) {
        self.list += 1;
        self.g.core.crowd(&Crowd { number: self.list, zone: self.now.zone, who, fallen: vec![] });
    }

    /// The same list twice and time to get there, so that it is what counts.
    fn know(&mut self, who: &[Someone]) {
        for _ in 0..2 {
            self.see(who.to_vec());
            self.frames(12);
        }
    }

    fn frames(&mut self, count: u32) {
        for _ in 0..count {
            self.now.number += 1;
            self.g.frame(&self.now);
        }
    }

    /// What there is of dots and their marks, by name and place.
    fn dots(&self) -> Vec<(String, [f32; 2])> {
        let mut all = icons(&self.g.list, &self.g.wanted);
        all.retain(|(name, _)| DOTS.contains(&&name[..]) || BESIDE.contains(&&name[..]));
        all
    }

    fn names(&self) -> Vec<String> {
        self.dots().into_iter().map(|(name, _)| name).collect()
    }

    fn screen(&self, at: World) -> [f32; 2] {
        let units = [256.0 + 0.5 * at.east, 256.0 - 0.5 * at.north];
        let (_, corner, scale) = self.g.renderer.view(&self.g.list).unwrap();
        [0, 1].map(|i| (units[i] - corner[i]) * scale)
    }
}

fn someone(index: u16, kind: Kind, group: Group, east: f32, north: f32) -> Someone {
    let at = World { east, north, height: 0.0 };
    Someone { index, kind, group, at, map: Some(0), name: Name::new(&format!("Name{index}")) }
}

#[test]
fn who_is_on_another_floor_or_maybe_there_is_gone_at_once() {
    let mut p = Player::new(false);
    let mut one = someone(1, Kind::Npc, Group::None, 10.0, 0.0);
    for (map, shows) in [(None, 0), (Some(0), 1), (Some(1), 0), (Some(0), 1), (None, 0), (Some(7), 0)] {
        one.map = map;
        p.see(vec![one]);
        p.frames(12);
        assert_eq!(p.names().len(), shows, "{map:?}");
    }
}

/// Numbers that look random and are the same in every run.
fn random(seed: &mut u32, below: u32) -> u32 {
    *seed = seed.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
    (*seed >> 8) % below
}

fn anybody(seed: &mut u32, index: u16) -> Someone {
    let mut r = |below| random(seed, below);
    let kind = [Kind::Player, Kind::Npc, Kind::Monster][r(3) as usize];
    let group = [Group::Party, Group::Alliance, Group::None, Group::None][r(4) as usize];
    let at = World { east: r(100) as f32 - 50.0, north: r(100) as f32 - 50.0, height: r(30) as f32 - 15.0 };
    let map = [Some(0), Some(1), Some(2), None][r(4) as usize];
    Someone { index, kind, group, at, map, name: Name::new(&format!("Name{}", r(8))) }
}

#[test]
fn nobody_from_another_floor_shows_in_any_view() {
    let mut seed = 1;
    for full in [false, true] {
        let mut p = Player::new(full);
        for shown in [0, 1, 0] {
            p.now.map = Some(shown);
            p.frames(30);
            for _ in 0..60 {
                let who: Vec<_> = (0..30).map(|i| anybody(&mut seed, i)).collect();
                p.now.target = Some(random(&mut seed, 40) as u16);
                p.know(&who);
                let here = |s: &&Someone| s.map == Some(shown);
                let near = |s: &&Someone| full || s.at.east.hypot(s.at.north) < RADIUS - 6.0;
                let dots = p.dots();
                let count = |names: &[&str]| dots.iter().filter(|(n, _)| names.contains(&&n[..])).count();
                assert_eq!(count(&DOTS), who.iter().filter(here).filter(near).count());
                // Each where one of these is.
                for (name, at) in dots.iter().filter(|(n, _)| DOTS.contains(&&n[..])) {
                    let is_there = |s: &Someone| {
                        let to = p.screen(s.at);
                        (to[0] - at[0]).hypot(to[1] - at[1]) < 1.0
                    };
                    assert!(who.iter().filter(here).any(is_there), "{name} at {at:?}");
                }
                let target = who.iter().filter(here).filter(|s| p.now.target == Some(s.index)).count();
                assert_eq!(count(&["target", "edge-target"]), target);
            }
        }
    }
}

/// The same game twice, once with watched names. Everything that the player can see or click is the same but for the ring around
/// dots that show in both, in every look.
#[test]
fn a_watched_name_changes_only_the_look_of_a_dot_that_shows() {
    let mut seed = 7;
    for (look, full) in [(PAPER, false), (PAPER, true), (CHALK, false), (CHALK, true)] {
        let [mut plain, mut watching] = [Player::with(look, full), Player::with(look, full)];
        for name in ["name1", "NAME2", "Name5", "Nobody"] {
            watching.g.core.act(Action::Watch(Name::new(name), true));
        }
        let mut rings = 0;
        for round in 0..200 {
            let who: Vec<_> = (0..random(&mut seed, 30) as u16).map(|i| anybody(&mut seed, i)).collect();
            let target = Some(random(&mut seed, 40) as u16);
            let layer = Layer::ALL[random(&mut seed, 6) as usize];
            let mut seen = [&mut plain, &mut watching].map(|p| {
                p.now.target = target;
                if round % 5 == 0 {
                    p.g.core.act(Action::ToggleLayer(if full { ViewKind::Full } else { ViewKind::Minimap }, layer));
                }
                p.see(who.clone());
                p.frames(random(&mut seed.clone(), 20) + 1);
                let mut hits = Hits::default();
                p.g.core.hits(&mut hits);
                (icons(&p.g.list, &p.g.wanted), hits)
            });
            let ringed: Vec<_> = seen[1].0.iter().filter(|(n, _)| n == "watched").map(|(_, at)| *at).collect();
            rings += ringed.len();
            for at in ringed {
                let on =
                    |(n, to): &(String, [f32; 2])| DOTS.contains(&&n[..]) && (to[0] - at[0]).hypot(to[1] - at[1]) < 1.0;
                assert!(seen[0].0.iter().any(on), "a ring around nobody at {at:?}");
            }
            seen[1].0.retain(|(n, _)| n != "watched");
            assert_eq!(seen[0], seen[1]);
            random(&mut seed, 2);
        }
        assert!(rings > 50, "{rings}");
    }
}

#[test]
fn a_name_is_watched_until_it_is_not() {
    let mut p = Player::new(false);
    p.know(&[someone(3, Kind::Monster, Group::None, 10.0, 0.0), someone(4, Kind::Npc, Group::None, 20.0, 0.0)]);
    let rings = |p: &mut Player, name: &str, on| {
        p.g.core.act(Action::Watch(Name::new(name), on));
        p.frames(1);
        p.names().iter().filter(|n| *n == "watched").count()
    };
    assert_eq!(rings(&mut p, "", true), 0, "nobody has no name");
    assert_eq!(rings(&mut p, "name3", true), 1);
    assert_eq!(rings(&mut p, "NAME3", true), 1);
    assert_eq!(rings(&mut p, "Name4", true), 2);
    assert_eq!(rings(&mut p, "Name3", false), 1);
    assert_eq!(rings(&mut p, "Name3", true), 2);
    assert_eq!(rings(&mut p, "", false), 0);
}

#[test]
fn each_layer_has_its_dots_in_each_view() {
    let who = [
        someone(1, Kind::Npc, Group::None, 5.0, 0.0),
        someone(2, Kind::Monster, Group::None, 10.0, 0.0),
        someone(3, Kind::Player, Group::None, 15.0, 0.0),
        someone(4, Kind::Player, Group::Alliance, 20.0, 0.0),
        // A trust is a member of the party that the game counts among the characters of the zone.
        someone(5, Kind::Npc, Group::Party, 25.0, 0.0),
    ];
    let mine = |layer| match layer {
        Layer::Travel | Layer::Shops | Layer::Pins | Layer::Route => &[][..],
        Layer::Npcs => &DOTS[..1],
        Layer::Monsters => &DOTS[1..2],
        Layer::Players => &DOTS[2..3],
        Layer::Party => &DOTS[3..],
    };
    for (full, view, other) in [(false, ViewKind::Minimap, ViewKind::Full), (true, ViewKind::Full, ViewKind::Minimap)] {
        let mut p = Player::new(full);
        for layer in Layer::ALL {
            p.g.core.act(Action::ToggleLayer(other, layer));
            p.know(&who);
            assert_eq!(p.names().len(), 5, "the other view has its own switches");
            p.g.core.act(Action::ToggleLayer(view, layer));
            p.frames(1);
            let left = p.names();
            assert!(DOTS.iter().all(|d| left.contains(&d.to_string()) != mine(layer).contains(d)), "{left:?}");
            p.g.core.act(Action::ToggleLayer(view, layer));
        }
    }
}

#[test]
fn only_the_party_and_the_target_are_marked_on_the_rim() {
    let mut p = Player::new(false);
    (0..6).for_each(|_| p.g.core.act(Action::ZoomIn));
    p.frames(60);
    // All of them past the rim, one in each direction.
    let at = |i: u16| [(f32::from(i) * 0.7).sin() * 45.0, (f32::from(i) * 0.7).cos() * 45.0];
    let groups = [Group::Party, Group::Alliance, Group::None];
    let kinds = [Kind::Player, Kind::Npc, Kind::Monster];
    let who: Vec<_> =
        (0..9).map(|i| someone(i, kinds[usize::from(i % 3)], groups[usize::from(i / 3)], at(i)[0], at(i)[1])).collect();
    (0..9).for_each(|i| p.g.core.act(Action::Watch(who[i].name, true)));
    p.know(&who);
    assert_eq!(p.names(), ["edge"; 3]);
    for target in 0..9 {
        p.now.target = Some(target);
        p.frames(1);
        let marks = p.dots();
        assert_eq!(marks.len(), if target < 3 { 3 } else { 4 }, "{marks:?}");
        for i in (0..3).chain([target]) {
            let name = if i == target { "edge-target" } else { "edge" };
            // In the right direction, inside the rim.
            let there = |(n, to): &(String, [f32; 2])| {
                let [x, y] = [to[0] - MIDDLE[0], to[1] - MIDDLE[1]];
                let far = x.hypot(y);
                let off = (x / far - at(i)[0] / 45.0).hypot(-y / far - at(i)[1] / 45.0);
                n == name && off < 0.03 && far < RADIUS - 5.0 && far > RADIUS / 2.0
            };
            assert!(marks.iter().any(there), "{i} {marks:?}");
        }
    }
    // Somebody who is not in the list has no mark, and nobody when their layer is off.
    p.now.target = Some(77);
    p.g.core.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Party));
    p.frames(1);
    assert!(p.names().is_empty());

    // The same on a square map: a watched name has no mark there either.
    let mut p = Player::with(CHALK, false);
    (0..8).for_each(|_| p.g.core.act(Action::ZoomIn));
    p.frames(60);
    (0..9).for_each(|i| p.g.core.act(Action::Watch(who[i].name, true)));
    p.know(&who);
    assert_eq!(p.names(), ["edge"; 3]);
}

#[test]
fn an_arrow_says_who_is_above_or_below() {
    for full in [false, true] {
        let mut p = Player::new(full);
        p.now.at.height = -20.0;
        let mut one = someone(1, Kind::Npc, Group::None, 10.0, 0.0);
        for (height, mark) in [(-20.0, None), (-15.0, None), (-10.0, Some("above")), (-31.0, Some("below"))] {
            one.at.height = height;
            p.know(&[one]);
            let beside: Vec<_> = p.names().into_iter().filter(|n| n != "dot-npc").collect();
            assert_eq!(beside, Vec::from_iter(mark), "{height}");
        }
    }
}

#[test]
fn a_map_of_another_floor_shows_nobody() {
    let mut p = Player::new(true);
    let who = [0, 1].map(|map| Someone { map: Some(map), ..someone(map.into(), Kind::Player, Group::Party, 0.0, 0.0) });
    p.now.target = Some(1);
    p.know(&who);
    assert_eq!(p.names(), ["dot-party"]);
    p.g.core.act(Action::Go(MapId { zone: 9, map: 1 }));
    p.frames(60);
    assert!(p.names().is_empty(), "{:?}", p.names());
}

#[test]
fn a_dot_glides_from_list_to_list_and_never_across_the_map() {
    let mut p = Player::new(false);
    let place = |p: &Player| p.dots().first().map(|d| d.1[0]);
    let list = |p: &mut Player, east: f32, name: &str| {
        p.see(vec![Someone { name: Name::new(name), ..someone(1, Kind::Player, Group::Party, east, 0.0) }]);
    };
    (0..5).for_each(|_| {
        list(&mut p, 0.0, "Walker");
        p.frames(12);
    });
    let mut before = place(&p).unwrap();
    for i in 1..20 {
        // A yalm in 0.2 s is a pixel here.
        list(&mut p, i as f32, "Walker");
        for _ in 0..12 {
            p.frames(1);
            let now = place(&p).unwrap();
            assert!((-0.01..0.2).contains(&(now - before)), "{before} to {now}");
            before = now;
        }
        assert!((before - MIDDLE[0] - i as f32).abs() < 0.11, "{before} after {i}");
    }
    // Somebody who warps, and somebody else with the same index, are there at once.
    for (east, name) in [(-40.0, "Walker"), (-30.0, "Other")] {
        list(&mut p, east, name);
        p.frames(1);
        assert!((place(&p).unwrap() - MIDDLE[0] - east).abs() < 0.01);
    }
}

#[test]
fn nobody_shows_who_was_there_before() {
    let who = [someone(1, Kind::Player, Group::Party, 10.0, 0.0)];
    let mut p = Player::new(false);
    p.know(&who);
    assert_eq!(p.names(), ["dot-party"]);
    p.see(Vec::new());
    p.frames(1);
    assert!(p.names().is_empty(), "gone with the first list that does not have them");
    p.know(&who);
    p.frames(70);
    assert!(p.names().is_empty(), "no new list for a second");
    p.know(&who);
    assert_eq!(p.names(), ["dot-party"]);
    p.now.visible = false;
    p.frames(1);
    p.now.visible = true;
    p.frames(1);
    assert!(p.names().is_empty(), "a cutscene");
    p.know(&who);
    p.now.zone = 10;
    p.frames(1);
    assert!(p.names().is_empty(), "another zone");
    // A list for the zone that they left comes late.
    p.g.core.crowd(&Crowd { number: 999, zone: 9, who: who.to_vec(), fallen: vec![] });
    p.frames(1);
    assert!(p.names().is_empty());
}

#[test]
fn places_that_make_no_sense_do_no_harm() {
    for full in [false, true] {
        let mut p = Player::new(full);
        let bad = [f32::NAN, f32::INFINITY, -1e30, 1e30, 49.0];
        let who: Vec<_> = (0..25)
            .map(|i| {
                let mut s = someone(i, Kind::Npc, Group::Party, bad[usize::from(i % 5)], bad[usize::from(i / 5)]);
                s.at.height = bad[usize::from(i % 4)];
                s
            })
            .collect();
        for _ in 0..3 {
            p.know(&who);
            assert!(p.g.list.vertices.iter().all(|v| v.x.is_finite() && v.y.is_finite()));
            assert_eq!(p.names().iter().filter(|n| *n == "dot-party").count(), 1);
        }
    }
}

#[test]
fn markers_and_exits_show_on_the_minimap_with_their_layers() {
    let mut p = Player::new(false);
    let marks = |p: &Player| {
        let mut all = icons(&p.g.list, &p.g.wanted);
        all.retain(|(n, _)| ["exit", "home", "bed"].contains(&&n[..]));
        all.sort_by(|a, b| a.0.cmp(&b.0));
        all
    };
    // The bed is 24 units right of the player and 44 below them.
    let two = |all: Vec<(String, [f32; 2])>| all.into_iter().map(|(n, at)| (n, at.map(f32::round))).collect::<Vec<_>>();
    let [bed, home] = [("bed", 48.0), ("home", -32.0)].map(|(n, x)| (n.to_string(), [MIDDLE[0] + x, MIDDLE[1] + 88.0]));
    assert_eq!(two(marks(&p)), [bed.clone(), home.clone()]);
    p.g.core.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Shops));
    p.frames(1);
    assert_eq!(two(marks(&p)), [home]);
    p.g.core.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Travel));
    p.g.core.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Shops));
    p.frames(1);
    assert_eq!(two(marks(&p)), [bed]);
    p.g.core.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Travel));
    p.now.at.east = 100.0;
    p.now.at.north = 100.0;
    p.frames(2);
    assert!(marks(&p).iter().any(|(n, _)| n == "exit"));
    p.now.map = Some(1);
    p.frames(60);
    assert!(marks(&p).is_empty(), "those of the other floor");
}

#[test]
fn markers_show_on_the_full_map_and_say_what_they_are() {
    let mut p = Player::new(true);
    p.g.settle(&p.now.clone());
    let marks = |p: &Player| {
        let mut all = icons_of(&p.g.list, &p.g.wanted.labels, Tex::Labels);
        all.retain(|(n, _)| ["exit", "home", "bed"].contains(&&n[..]));
        all.dedup();
        all
    };
    let names = |p: &Player| marks(p).into_iter().map(|m| m.0).collect::<Vec<_>>();
    assert_eq!(names(&p), ["home", "exit", "bed"]);
    let quiet = p.g.list.vertices.len();
    p.now.mouse = Some(marks(&p)[0].1);
    p.frames(1);
    assert!(p.g.list.vertices.len() > quiet + 6, "it is brighter and has a tooltip");
    p.now.mouse = None;
    for (layer, left) in [(Layer::Shops, &["home", "exit"][..]), (Layer::Travel, &[]), (Layer::Shops, &["bed"])] {
        p.g.core.act(Action::ToggleLayer(ViewKind::Full, layer));
        p.frames(1);
        assert_eq!(names(&p), left);
    }
}

/// cargo test --release -p rm-core --test dots -- --ignored --nocapture
#[test]
#[ignore = "measures, checks nothing"]
fn time_of_a_crowd() {
    for (full, count) in [(false, 0), (false, 200), (true, 0), (true, 200)] {
        let mut p = Player::new(full);
        let (mut times, mut hits) = (Vec::new(), Hits::default());
        for i in 0..6000_u32 {
            let who = (i % 12 == 0).then(|| crowd(count, i as f32 / 60.0));
            p.now.number += 1;
            p.now.target = Some(990);
            let list = who.map(|who| Crowd { number: i + 1, zone: 9, who, fallen: vec![] });
            p.g.clock += 1.0 / 60.0;
            let start = std::time::Instant::now();
            list.iter().for_each(|l| p.g.core.crowd(l));
            p.g.core.frame(p.g.clock, p.g.screen, &p.now, &mut p.g.list);
            p.g.core.wanted();
            p.g.core.hits(&mut hits);
            times.push(start.elapsed().as_nanos() as f32 / 1000.0);
        }
        times.sort_by(f32::total_cmp);
        let [median, late, most] = [3000, 5940, 5999].map(|n| times[n]);
        println!("full {full}, {count}: median {median:.1} us, 99% {late:.1} us, most {most:.1} us");
    }
}
