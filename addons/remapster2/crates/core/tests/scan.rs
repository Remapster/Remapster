//! The widescan on both views: the button, whom it finds, the circle, tracking, and what goes to the server.
mod stand_in;
use rm_core::{
    draw::Tex,
    input::{Hits, Mouse, MouseEvent, MouseKind},
    packets::{Found, Order, Packet},
    scan::Heard,
    state::*,
    work::*,
};
use stand_in::*;

struct Player {
    g: Game,
    now: Snapshot,
    list: u32,
    mouse: Mouse,
    hits: Hits,
    sent: Vec<Order>,
}

impl Player {
    fn new(full: bool) -> Self {
        let skin = SKIN.replace("turns = true", "turns = false").replace(
            r#"minimap = ["travel", "players", "party"]"#,
            r#"minimap = ["npcs", "monsters", "players", "party"]"#,
        );
        let now = Snapshot { can_scan: true, ..snapshot(1, 0.0, 0.0, 0.0) };
        let mut p =
            Self { g: Game::new(&skin), now, list: 0, mouse: Mouse::default(), hits: Hits::default(), sent: vec![] };
        p.g.settle(&now);
        if full {
            p.g.core.act(Action::ToggleFull);
        }
        p.frames(60);
        p
    }

    fn frames(&mut self, count: u32) {
        for _ in 0..count {
            self.now.number += 1;
            self.g.frame(&self.now);
            self.g.core.hits(&mut self.hits);
            while let Some(order) = self.g.core.order() {
                self.sent.push(order);
                // As the launchers do.
                self.hear(Packet::Sent(order));
            }
        }
    }

    fn wait(&mut self, seconds: f64) {
        self.g.clock += seconds;
        self.frames(2);
    }

    fn hear(&mut self, packet: Packet) {
        let Snapshot { zone, at, .. } = self.now;
        self.g.core.hear(&Heard { packet, zone, at, jobs: Default::default() });
    }

    /// The list that the server sends after a scan.
    fn results(&mut self, all: &[(u16, Kind, f32, f32)]) {
        self.hear(Packet::List(true));
        for &(index, kind, east, north) in all {
            self.hear(Packet::Found(Found { index, level: 7, kind, away: [east, north], ..Default::default() }));
        }
        self.hear(Packet::List(false));
        self.g.core.name(|index| Some(Name::new(&format!("Name{index}"))));
        self.frames(1);
    }

    fn see(&mut self, who: &[Someone]) {
        for _ in 0..2 {
            self.list += 1;
            self.g.core.crowd(&Crowd { number: self.list, zone: self.now.zone, who: who.to_vec() });
            self.frames(12);
        }
    }

    fn click(&mut self, at: [f32; 2]) {
        for kind in [MouseKind::LeftDown, MouseKind::LeftUp] {
            let answer = self.mouse.event(&self.hits, MouseEvent { kind, at });
            answer.action.into_iter().for_each(|a| self.g.core.act(a));
        }
        self.frames(2);
    }

    /// Where the button is, whatever it does now.
    fn button(&self) -> [f32; 2] {
        let all = icons(&self.g.list, &self.g.wanted.art, Tex::Sheet);
        // The disc under it is one of the two beside the zoom, on the left of the one back to the player.
        let centre = all.iter().find(|(name, _)| name == "centre").unwrap().1;
        [centre[0] - 60.0, centre[1]]
    }

    fn icons(&self, names: &[&str]) -> Vec<(String, [f32; 2])> {
        let mut all = icons(&self.g.list, &self.g.wanted.art, Tex::Sheet);
        all.retain(|(name, _)| names.contains(&&name[..]));
        all
    }

    fn count(&self, name: &str) -> usize {
        self.icons(&[name]).len()
    }

    fn screen(&self, east: f32, north: f32) -> [f32; 2] {
        let (_, corner, scale) = self.g.renderer.view(&self.g.list).unwrap();
        [(256.0 + 0.5 * east - corner[0]) * scale, (256.0 - 0.5 * north - corner[1]) * scale]
    }

    /// Whether something with this name is drawn there.
    fn has(&self, name: &str, east: f32, north: f32) -> bool {
        let to = self.screen(east, north);
        self.icons(&[name]).iter().any(|(_, at)| (at[0] - to[0]).hypot(at[1] - to[1]) < 1.5)
    }
}

fn someone(index: u16, east: f32, north: f32) -> Someone {
    let at = World { east, north, height: 0.0 };
    let name = Name::new(&format!("Name{index}"));
    Someone { index, kind: Kind::Monster, group: Group::None, at, map: Some(0), name }
}

const TWO: [(u16, Kind, f32, f32); 2] = [(1, Kind::Monster, 40.0, 20.0), (2, Kind::Npc, -30.0, 10.0)];

#[test]
fn the_button_scans_once_and_rests() {
    let mut p = Player::new(true);
    assert_eq!(p.count("scan"), 1);
    let button = p.button();
    (0..3).for_each(|_| p.click(button));
    assert_eq!(p.sent, [Order::Scan]);
    assert_eq!(p.count("scan"), 0, "the seconds are in its place");
    p.wait(9.5);
    p.click(button);
    assert_eq!(p.sent.len(), 1);
    // Closing the map and going to another zone do not help.
    p.g.core.act(Action::CloseFull);
    p.hear(Packet::Zone);
    p.now.zone = 10;
    p.frames(3);
    p.g.core.act(Action::ToggleFull);
    p.frames(3);
    p.click(button);
    assert_eq!(p.sent.len(), 1);
    p.wait(1.0);
    p.click(button);
    assert_eq!(p.sent.len(), 2);
}

#[test]
fn there_is_no_scan_where_the_game_allows_none() {
    let mut p = Player::new(true);
    let button = p.button();
    p.now.can_scan = false;
    p.frames(2);
    p.click(button);
    p.g.core.act(Action::Scan);
    // While everything hides, and with the full map closed.
    (p.now.can_scan, p.now.visible) = (true, false);
    p.frames(2);
    p.click(button);
    p.g.core.act(Action::Scan);
    p.now.visible = true;
    p.g.core.act(Action::CloseFull);
    p.frames(2);
    p.g.core.act(Action::Scan);
    p.frames(2);
    // On a map that nobody has drawn.
    p.now.map = Some(7);
    p.g.core.act(Action::ToggleFull);
    p.frames(5);
    p.g.core.act(Action::Scan);
    p.frames(2);
    assert_eq!(p.sent, []);
    p.now.map = Some(0);
    p.frames(5);
    p.click(button);
    assert_eq!(p.sent, [Order::Scan]);
}

#[test]
fn a_scan_on_another_map_goes_back_to_the_player() {
    let mut p = Player::new(true);
    let button = p.button();
    p.g.core.act(Action::Go(MapId { zone: 10, map: 0 }));
    p.frames(60);
    p.click(button);
    p.frames(60);
    assert_eq!(p.g.renderer.view(&p.g.list).unwrap().0, MapId { zone: 9, map: 0 });
}

/// In both views, also from the game's own menu, and where the player was then.
#[test]
fn what_a_scan_finds_stays_where_it_was() {
    for full in [false, true] {
        let mut p = Player::new(full);
        p.hear(Packet::Sent(Order::Scan));
        // The answer takes a while, and the player walks on.
        p.now.at.east = 5.0;
        p.frames(2);
        let vertices = p.g.list.vertices.len();
        p.results(&TWO);
        assert!(p.has("found-monster", 40.0, 20.0) && p.has("found-npc", -30.0, 10.0));
        assert!(p.g.list.vertices.len() > vertices);
        p.now.at.east = 15.0;
        p.frames(60);
        assert!(p.has("found-monster", 40.0, 20.0) && p.has("found-npc", -30.0, 10.0));
        // On its own map only.
        p.now.map = Some(1);
        p.frames(60);
        assert_eq!(p.count("found-monster"), 0);
        p.now.map = Some(0);
        p.frames(60);
        assert_eq!(p.count("found-monster"), 1);
        let view = if full { ViewKind::Full } else { ViewKind::Minimap };
        p.g.core.act(Action::ToggleLayer(view, Layer::Monsters));
        p.frames(1);
        assert_eq!((p.count("found-monster"), p.count("found-npc")), (0, 1), "a layer that is off");
        p.wait(60.0);
        assert_eq!(p.count("found-npc"), 0);
        assert_eq!(p.sent, []);
    }
}

#[test]
fn a_live_dot_takes_the_place_of_a_result() {
    for full in [false, true] {
        let mut p = Player::new(full);
        p.hear(Packet::Sent(Order::Scan));
        p.results(&TWO);
        p.see(&[someone(1, 44.0, 20.0)]);
        assert_eq!((p.count("found-monster"), p.count("dot-monster")), (0, 1));
        // Somebody else with its number, and one on another floor.
        let other = Someone { name: Name::new("Other"), ..someone(1, 44.0, 20.0) };
        p.see(&[other]);
        assert_eq!(p.count("found-monster"), 1);
        p.see(&[Someone { map: Some(1), ..someone(1, 44.0, 20.0) }]);
        assert_eq!(p.count("found-monster"), 1);
    }
}

/// Name watch is for those whom the game shows, and changes nothing here.
#[test]
fn a_watched_name_changes_nothing_of_a_scan() {
    for full in [false, true] {
        let seen = [false, true].map(|watches| {
            let mut p = Player::new(full);
            if watches {
                p.g.core.act(Action::Watch(Name::new("Name1"), true));
            }
            p.hear(Packet::Sent(Order::Scan));
            p.results(&TWO);
            p.hear(Packet::Sent(Order::Track(1)));
            p.frames(3);
            (p.icons(&["found-monster", "found-npc", "watched", "tracked", "edge-tracked"]), p.hits)
        });
        assert!(!seen[0].0.is_empty() && seen[0].0.iter().all(|(name, _)| name != "watched"));
        assert_eq!(seen[0], seen[1]);
    }
}

#[test]
fn a_click_on_a_result_tracks_it_until_another_one() {
    let mut p = Player::new(true);
    p.hear(Packet::Sent(Order::Scan));
    p.results(&TWO);
    let at = p.screen(40.0, 20.0);
    p.click(at);
    assert_eq!(p.sent, [Order::Track(1)]);
    assert!(p.has("tracked", 40.0, 20.0));
    p.hear(Packet::At { index: 1, at: World { east: 50.0, north: 20.0, height: 20.0 } });
    p.frames(80);
    assert!(p.has("tracked", 50.0, 20.0) && p.has("found-monster", 50.0, 20.0) && p.count("above") == 1);
    // On the minimap too, and on its rim when it is farther away.
    p.g.core.act(Action::CloseFull);
    p.frames(3);
    assert_eq!((p.count("tracked"), p.count("edge-tracked")), (1, 0));
    p.hear(Packet::At { index: 1, at: World { east: 400.0, north: 0.0, height: 0.0 } });
    p.frames(3);
    assert_eq!((p.count("tracked"), p.count("edge-tracked")), (0, 1));
    // Longer than the scan shows.
    p.wait(70.0);
    p.g.core.act(Action::ToggleFull);
    p.frames(60);
    assert_eq!((p.count("found-npc"), p.count("tracked")), (0, 1));
    let at = p.screen(400.0, 0.0);
    p.click(at);
    assert_eq!(p.sent, [Order::Track(1), Order::Stop]);
    assert_eq!(p.count("tracked"), 0);
    p.click(at);
    assert_eq!(p.sent.len(), 2);
}

#[test]
fn a_click_takes_the_one_whose_name_shows() {
    let mut p = Player::new(true);
    p.hear(Packet::Sent(Order::Scan));
    // Each of them lies on the other one's button.
    p.results(&[(1, Kind::Monster, 40.0, 20.0), (2, Kind::Monster, 44.0, 20.0)]);
    let ([x, y], [x2, _]) = (p.screen(40.0, 20.0), p.screen(44.0, 20.0));
    assert!(x2 - x > 1.0 && x2 - x < 8.0, "{x} {x2}");
    p.click([x, y]);
    p.click([x + 0.1, y]);
    p.click([x2, y]);
    assert_eq!(p.sent, [Order::Track(1), Order::Stop, Order::Track(2)]);
}

#[test]
fn tracking_that_is_older_than_the_addon_shows() {
    let mut p = Player::new(true);
    let here = Packet::At { index: 1, at: World { east: 50.0, north: 20.0, height: 0.0 } };
    p.hear(here);
    p.frames(5);
    assert!(p.has("tracked", 50.0, 20.0) && p.has("found-monster", 50.0, 20.0));
    let at = p.screen(50.0, 20.0);
    p.click(at);
    // What was on its way brings nothing back.
    p.hear(here);
    p.frames(5);
    assert_eq!((p.sent.as_slice(), p.count("tracked")), (&[Order::Stop][..], 0));
    p.hear(Packet::Sent(Order::Track(1)));
    p.hear(here);
    p.frames(5);
    assert_eq!((p.sent.len(), p.count("tracked")), (1, 1));
}

#[test]
fn a_live_dot_that_the_last_scan_found_can_be_tracked() {
    let mut p = Player::new(true);
    let all = [someone(1, 42.0, 20.0), someone(3, 20.0, 20.0)];
    p.see(&all);
    let (found, other) = (p.screen(42.0, 20.0), p.screen(20.0, 20.0));
    p.click(found);
    p.click(other);
    assert_eq!(p.sent, [], "no scan has found them");
    p.hear(Packet::Sent(Order::Scan));
    p.results(&TWO);
    p.see(&all);
    p.click(other);
    assert_eq!(p.sent, [], "the scan has not found this one");
    p.click(found);
    assert_eq!(p.sent, [Order::Track(1)]);
    assert!(p.has("tracked", 42.0, 20.0));
    p.click(found);
    assert_eq!(p.sent, [Order::Track(1), Order::Stop]);
    assert_eq!((p.count("tracked"), p.count("watched")), (0, 0));
    // The scan has faded, but it was the last one.
    for _ in 0..70 {
        p.wait(1.0);
        p.see(&all);
    }
    assert_eq!(p.count("found-npc"), 0);
    p.click(found);
    assert_eq!(p.sent[2..], [Order::Track(1)]);
    p.click(found);
    // Somebody else has that index now.
    p.see(&[Someone { name: Name::new("Else"), ..all[0] }]);
    p.click(found);
    assert_eq!(p.sent.len(), 4);
    // A new scan that does not find it, and a new zone.
    for (last, faded) in [(Packet::Sent(Order::Scan), false), (Packet::Zone, false), (Packet::Zone, true)] {
        p.hear(Packet::Sent(Order::Scan));
        p.results(&TWO);
        if faded {
            p.wait(70.0);
        }
        p.see(&all);
        assert!(p.hits.buttons.iter().any(|b| b.does == Action::Track(1)));
        p.hear(last);
        p.frames(2);
        p.click(found);
        assert_eq!(p.sent.len(), 4, "{last:?}");
    }
}

#[test]
fn a_click_in_sight_sends_nothing_when_tracking_ends_there() {
    let mut p = Player::new(true);
    p.g.core.act(Action::ToggleContinuity);
    p.hear(Packet::Sent(Order::Scan));
    p.results(&TWO);
    // Two of the same name.
    let twin = Someone { name: Name::new("Name1"), ..someone(3, 20.0, 20.0) };
    p.see(&[someone(1, 42.0, 20.0), twin]);
    let at = p.screen(42.0, 20.0);
    p.click(at);
    assert_eq!((p.count("watched"), p.count("tracked")), (1, 0));
    assert!(p.has("watched", 42.0, 20.0));
    p.click(at);
    assert_eq!(p.count("watched"), 0);
    p.click(at);
    assert_eq!(p.count("watched"), 1);
    // Whoever is out of sight is tracked as ever, and the ring stays where it is.
    let far = p.screen(TWO[1].2, TWO[1].3);
    assert_eq!(p.sent, []);
    p.click(far);
    assert_eq!((p.sent.as_slice(), p.count("watched"), p.count("tracked")), (&[Order::Track(2)][..], 1, 1));
    p.see(&[twin]);
    assert_eq!(p.count("watched"), 0, "gone is gone");
    assert_eq!(p.g.wanted.keep.own.watched, None);
    // Turned off, there is no ring that no click takes away.
    p.see(&[someone(1, 42.0, 20.0), twin]);
    p.click(at);
    assert_eq!(p.count("watched"), 1);
    p.g.core.act(Action::ToggleContinuity);
    p.frames(2);
    assert_eq!((p.count("watched"), p.sent.len()), (0, 1));
}

#[test]
fn tracking_ends_when_the_game_says_so() {
    for end in [Packet::Lost(1), Packet::Zone, Packet::Sent(Order::Stop)] {
        let mut p = Player::new(false);
        p.hear(Packet::Sent(Order::Scan));
        p.results(&TWO);
        p.hear(Packet::Sent(Order::Track(1)));
        p.frames(2);
        assert_eq!(p.count("tracked"), 1);
        p.hear(end);
        p.frames(2);
        assert_eq!((p.count("tracked"), p.sent.len()), (0, 0), "{end:?}");
    }
}

#[test]
fn the_dot_of_the_tracked_one_ends_tracking_only_with_the_setting() {
    for full in [false, true] {
        for on in [false, true] {
            let mut p = Player::new(full);
            if on {
                p.g.core.act(Action::ToggleContinuity);
            }
            p.hear(Packet::Sent(Order::Scan));
            p.results(&TWO);
            p.hear(Packet::Sent(Order::Track(1)));
            p.frames(5);
            assert_eq!(p.sent, [], "it does not show yet");
            // On another floor it does not show either.
            p.see(&[Someone { map: Some(1), ..someone(1, 40.0, 20.0) }]);
            assert_eq!(p.sent, []);
            // Two of the same name.
            let twin = Someone { name: Name::new("Name1"), ..someone(3, 20.0, 20.0) };
            p.see(&[someone(1, 42.0, 20.0), twin]);
            let ring = p.icons(&["watched"]);
            if !on {
                assert_eq!((p.sent.len(), ring.len(), p.count("tracked")), (0, 0, 1));
                assert_eq!(p.count("found-monster"), 0, "one dot is enough");
                assert!(p.has("tracked", 42.0, 20.0));
                continue;
            }
            assert_eq!(p.sent, [Order::Stop], "once");
            assert_eq!((ring.len(), p.count("tracked")), (1, 0));
            assert!(p.has("watched", 42.0, 20.0));
            // It is in no list of names.
            assert_eq!(p.g.wanted.keep.own.watched, None);
            assert_eq!(p.g.wanted.keep.own.tracking_continuity, Some(true));
            // Gone is gone.
            p.see(&[twin]);
            p.see(&[someone(1, 42.0, 20.0), twin]);
            assert_eq!((p.count("watched"), p.sent.len(), p.count("tracked")), (0, 1, 0));
        }
    }
}

#[test]
fn no_result_takes_a_click_from_the_controls() {
    let mut p = Player::new(true);
    let button = p.button();
    let (_, corner, scale) = p.g.renderer.view(&p.g.list).unwrap();
    let units = [0, 1].map(|n| button[n] / scale + corner[n]);
    let under = (3, Kind::Monster, (units[0] - 256.0) * 2.0 + 0.0, (256.0 - units[1]) * 2.0);
    p.hear(Packet::Sent(Order::Scan));
    p.results(&[under]);
    p.wait(11.0);
    p.click(button);
    assert_eq!(p.sent, [Order::Scan]);
    assert!(!p.hits.buttons.iter().any(|b| b.does == Action::Track(3)));
}

/// cargo test --release -p rm-core --test scan -- --ignored --nocapture
#[test]
#[ignore = "measures, checks nothing"]
fn time_of_a_scan() {
    for (full, count) in [(false, 0), (false, 300), (true, 0), (true, 300)] {
        let mut p = Player::new(full);
        let mut times = Vec::new();
        for i in 0..6000_u32 {
            // Never old enough to fade away.
            if i % 600 == 0 && count > 0 {
                p.hear(Packet::Sent(Order::Scan));
                let far = |n: u16| (f32::from(n % 20) * 6.0 - 60.0, f32::from(n / 20) * 8.0 - 60.0);
                let all: Vec<_> = (1..=count).map(|n| (n, Kind::Monster, far(n).0, far(n).1)).collect();
                p.results(&all);
                p.hear(Packet::Sent(Order::Track(5)));
            }
            p.now.number += 1;
            p.g.clock += 1.0 / 60.0;
            let start = std::time::Instant::now();
            p.g.core.frame(p.g.clock, p.g.screen, &p.now, &mut p.g.list);
            p.g.core.wanted();
            p.g.core.hits(&mut p.hits);
            times.push(start.elapsed().as_nanos() as f32 / 1000.0);
        }
        times.sort_by(f32::total_cmp);
        let [median, late, most] = [3000, 5940, 5999].map(|n| times[n]);
        println!("full {full}, {count}: median {median:.1} us, 99% {late:.1} us, most {most:.1} us");
    }
}
