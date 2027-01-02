//! The compass: where everything is on it, who is on it, its switches, and that it never takes anything from the game.
mod helpers;
use helpers::*;
use rm_core::{
    draw::{Argb, Rect, Tex},
    input::Hits,
    packets::{Found, Packet},
    scan::Heard,
    settings::Settings,
    state::*,
    widget::Widget,
    work::Done,
};
use std::f32::consts::{FRAC_PI_2, PI, TAU};

/// On `SCREEN`: the middle of the bar, and how far it is from there to what is right beside the player.
const MIDDLE: [f32; 2] = [960.0, 32.0];
const REACH: f32 = 378.0;
const NORTH: World = World { east: 0.0, north: 20.0, height: 0.0 };

struct Player {
    g: Game,
    now: Snapshot,
    list: u32,
}

impl Player {
    /// With the compass alone, so that whatever shows is on it.
    fn new() -> Self {
        Self::with(PAPER, false)
    }

    /// The player looks south and the camera north.
    fn with(look: &str, minimap: bool) -> Self {
        let on = format!("[minimap]\non = {minimap}");
        let look = look.replacen("[minimap]", &on, 1).replacen("[layers]", "[compass]\non = true\n[layers]", 1);
        let now = Snapshot { camera: Some(0.0), ..snapshot(1, 0.0, 0.0, PI) };
        let mut p = Self { g: Game::new(&look), now, list: 0 };
        p.g.settle(&now);
        p.frames(60);
        p
    }

    fn frames(&mut self, count: u32) {
        for _ in 0..count {
            self.now.number += 1;
            self.g.frame(&self.now);
        }
    }

    /// Twice the same list, and time to get there.
    fn see(&mut self, who: &[Someone]) {
        for _ in 0..2 {
            self.list += 1;
            self.g.core.crowd(&Crowd { number: self.list, zone: self.now.zone, who: who.to_vec(), fallen: vec![] });
            self.frames(12);
        }
    }

    fn act(&mut self, action: Action) {
        self.g.core.act(action);
        self.frames(30);
    }

    fn camera(&mut self, to: f32) {
        self.now.camera = Some(to);
        self.frames(1);
    }

    fn hear(&mut self, packet: Packet) {
        let Snapshot { zone, at, .. } = self.now;
        self.g.core.hear(&Heard { packet, zone, at, jobs: Default::default() });
        self.frames(70);
    }

    fn shapes(&self) -> Vec<(String, Rect, Argb)> {
        shapes(&self.g.list, &self.g.wanted, Widget::Compass)
    }

    fn all(&self, name: &str) -> Vec<Rect> {
        self.shapes().into_iter().filter(|s| s.0 == name).map(|s| s.1).collect()
    }

    #[track_caller]
    fn one(&self, name: &str) -> Rect {
        let all = self.all(name);
        assert_eq!(all.len(), 1, "{name}: {:?}", self.names());
        all[0]
    }

    /// Those around the player and what marks them, from the bottom to the top.
    fn names(&self) -> Vec<String> {
        let marks = ["target", "watched", "tracked", "compass-end"];
        let shows = |name: &str| name.starts_with("dot-") || name.starts_with("found-") || marks.contains(&name);
        self.shapes().into_iter().map(|s| s.0).filter(|name| shows(name)).collect()
    }

    /// What is written under the bar when the mouse is here.
    fn says(&mut self, at: [f32; 2]) -> String {
        self.now.mouse = Some(at);
        self.frames(1);
        let text = self.shapes().into_iter().filter(|s| s.1.y > 47.0 && s.0 != "tip").map(|s| s.0).collect();
        self.now.mouse = None;
        text
    }
}

fn middle(r: Rect) -> [f32; 2] {
    [r.x + r.w / 2.0, r.y + r.h / 2.0]
}

#[track_caller]
fn near(a: f32, b: f32) {
    assert!((a - b).abs() <= 1.0, "{a} is not {b}");
}

fn someone(index: u16, kind: Kind, group: Group, at: World) -> Someone {
    Someone { index, kind, group, at, map: Some(0), name: Name::new(&format!("Name{index}")) }
}

fn monster(index: u16, east: f32, north: f32, height: f32) -> Someone {
    someone(index, Kind::Monster, Group::None, World { east, north, height })
}

/// This far away in a direction.
fn around(index: u16, angle: f32, far: f32) -> Someone {
    monster(index, far * angle.sin(), far * angle.cos(), 0.0)
}

#[test]
fn the_middle_is_where_the_camera_looks() {
    let mut p = Player::new();
    near(middle(p.one("N"))[0], MIDDLE[0]);
    near(middle(p.one("NE"))[0], MIDDLE[0] + REACH / 2.0);
    near(middle(p.one("NW"))[0], MIDDLE[0] - REACH / 2.0);
    assert!(p.all("S").is_empty() && p.all("SE").is_empty());
    // Across north in both ways, however often the camera went round.
    for turns in [-3.0, -1.0, 0.0, 1.0, 5.0] {
        for by in [-0.3, -0.01, 0.0, 0.01, 0.3] {
            p.camera(turns * TAU + by);
            near(middle(p.one("N"))[0], MIDDLE[0] - by / FRAC_PI_2 * REACH);
        }
    }
    p.camera(PI);
    near(middle(p.one("S"))[0], MIDDLE[0]);
    near(middle(p.one("SW"))[0], MIDDLE[0] + REACH / 2.0);
    // Without a camera it is where the player looks.
    for camera in [None, Some(f32::NAN), Some(f32::INFINITY)] {
        (p.now.camera, p.now.heading) = (camera, FRAC_PI_2);
        p.frames(1);
        near(middle(p.one("E"))[0], MIDDLE[0]);
    }
    for camera in [f32::MAX, 1e30, -1e30, 1e7] {
        p.camera(camera);
    }
}

#[test]
fn everybody_is_in_their_direction() {
    let mut p = Player::new();
    for camera in [0.0, 1.0, 3.0, TAU - 0.2, -8.0] {
        p.camera(camera);
        for to_side in [-1.5, -0.7, 0.0, 0.2, 1.4] {
            p.see(&[around(5, camera + to_side, 30.0)]);
            let [x, y] = middle(p.one("dot-monster"));
            near(x, MIDDLE[0] + to_side / FRAC_PI_2 * REACH);
            near(y, MIDDLE[1]);
        }
        for behind in [1.7, PI, -1.7] {
            p.see(&[around(5, camera + behind, 30.0)]);
            assert_eq!(p.names(), [""; 0]);
        }
    }
    // Right where the player is, there is no direction, and nothing breaks.
    p.see(&[monster(5, 0.0, 0.0, 0.0), monster(6, f32::NAN, 0.0, 0.0), monster(7, 0.0, f32::INFINITY, 0.0)]);
}

#[test]
fn monsters_the_party_and_the_own_pet_show_and_nobody_else() {
    let mut p = Player::new();
    let who = [
        someone(1, Kind::Npc, Group::None, NORTH),
        someone(2, Kind::Player, Group::None, NORTH),
        someone(3, Kind::Player, Group::Alliance, NORTH),
        Someone { map: Some(1), ..monster(4, 0.0, 20.0, 0.0) },
        Someone { map: None, ..monster(5, 0.0, 20.0, 0.0) },
        Someone { map: Some(1), ..someone(6, Kind::Player, Group::Party, NORTH) },
    ];
    p.see(&who);
    p.g.core.act(Action::Watch(Name::new("Name1"), true));
    p.g.core.act(Action::Watch(Name::new("Name4"), true));
    p.now.target = Some(2);
    p.frames(2);
    assert_eq!(p.names(), [""; 0], "a mark shows nobody who is not there");
    let who = [
        monster(1, -9.0, 20.0, 0.0),
        someone(2, Kind::Player, Group::Party, NORTH),
        someone(3, Kind::Npc, Group::Pet, World { east: 9.0, ..NORTH }),
    ];
    p.see(&who);
    let mut names = p.names();
    names.sort();
    assert_eq!(names, ["dot-monster", "dot-party", "dot-pet", "target", "watched"]);
    // The switches of the minimap's layers are for the minimap.
    p.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Monsters));
    p.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Party));
    p.see(&who);
    assert_eq!(p.names().len(), 5);
    // Without a new list for a second nobody knows where they are.
    p.frames(70);
    assert_eq!(p.names(), [""; 0]);
}

#[test]
fn higher_is_further_up_and_closer_is_larger() {
    let mut p = Player::new();
    let at = |p: &mut Player, height: f32| {
        p.see(&[monster(5, 0.0, 20.0, height)]);
        middle(p.one("dot-monster"))[1]
    };
    let [low, below, level, above, high, far] = [-10.0, -4.0, 0.0, 4.0, 10.0, 500.0].map(|h| at(&mut p, h));
    assert!(low > below + 1.0 && below > level + 1.0 && level > above + 1.0 && above > high + 1.0, "{low} {high}");
    assert_eq!(high, far);
    near(level, MIDDLE[1]);
    p.act(Action::ToggleByHeight);
    near(at(&mut p, 10.0), MIDDLE[1]);
    let size = |p: &mut Player, far: f32| {
        p.see(&[monster(5, 0.0, far, 0.0)]);
        p.one("dot-monster").w
    };
    let [here, some, there, gone] = [1.0, 25.0, 50.0, 90.0].map(|far| size(&mut p, far));
    assert!(here > some + 2.0 && some > there + 2.0 && (there - gone).abs() < 0.01, "{here} {some} {there} {gone}");
    p.act(Action::ToggleByDistance);
    let [here, there] = [1.0, 90.0].map(|far| size(&mut p, far));
    assert!(here == there && here < 20.0);
    // All of a dot stays on the bar, also one with a mark.
    p.act(Action::ToggleByHeight);
    p.act(Action::ToggleByDistance);
    p.now.target = Some(5);
    for height in [-99.0, 99.0] {
        p.see(&[monster(5, 0.0, 1.0, height)]);
        for r in [p.one("dot-monster"), p.one("target")] {
            assert!(r.y >= 16.0 && r.y + r.h <= 48.0, "{height} {r:?}");
        }
    }
}

#[test]
fn who_is_marked_lies_above_the_others_and_then_who_is_closer() {
    let mut p = Player::new();
    let who = [around(1, 0.0, 10.0), around(2, 0.0, 40.0), around(3, 0.0, 25.0)];
    p.see(&who);
    let sizes: Vec<_> = p.all("dot-monster").iter().map(|r| r.w).collect();
    assert!(sizes.is_sorted() && sizes.len() == 3, "{sizes:?}");
    assert_eq!(p.says(MIDDLE), "Name1");
    p.now.target = Some(2);
    p.frames(1);
    assert_eq!(p.names(), ["dot-monster", "dot-monster", "dot-monster", "target"]);
    assert!(p.all("dot-monster").is_sorted_by(|a, b| a.w != b.w) && p.all("dot-monster")[2].w == sizes[0]);
    assert_eq!(p.says(MIDDLE), "Name2");
    // Both marks at once, each with a size of its own.
    p.act(Action::Watch(Name::new("Name2"), true));
    p.see(&who);
    let ring = p.one("watched");
    assert_eq!(middle(ring), middle(p.one("target")));
    p.hear(Packet::At { index: 2, at: World { north: 40.0, ..NORTH } });
    p.see(&who);
    assert_eq!(p.names()[3..], ["watched", "tracked", "target"]);
    assert!(p.one("watched").w > p.one("tracked").w + 2.0);
}

#[test]
fn the_mouse_finds_names_and_the_game_keeps_every_click() {
    let mut p = Player::new();
    p.see(&[
        around(1, 0.0, 10.0),
        around(2, 0.5, 10.0),
        someone(3, Kind::Player, Group::Party, World { east: -20.0, ..NORTH }),
    ]);
    let x = |to_side: f32| MIDDLE[0] + to_side / FRAC_PI_2 * REACH;
    assert_eq!(p.says([x(0.0), 30.0]), "Name1");
    assert_eq!(p.says([x(0.5) + 3.0, 34.0]), "Name2");
    assert_eq!(p.says([x(-PI / 4.0), 32.0]), "Name3");
    for nobody in [[x(0.25), 32.0], [x(0.0), 80.0], [x(0.0), 5.0], [f32::NAN, 32.0], [100.0, 32.0]] {
        assert_eq!(p.says(nobody), "", "{nobody:?}");
    }
    let mut hits = Hits::default();
    p.g.core.hits(&mut hits);
    let nothing = hits.buttons.is_empty() && hits.holds.is_empty() && hits.ours.is_none() && hits.panel.is_none();
    assert!(nothing && !hits.closes, "{hits:?}");
}

/// The compass needs no picture of the map, and many zones have none yet.
#[test]
fn a_zone_without_a_map_in_the_pack() {
    let mut p = Player::new();
    p.now.zone = 100;
    p.see(&[around(1, 0.4, 10.0), Someone { map: Some(1), ..around(2, 0.8, 10.0) }]);
    assert_eq!(p.names(), ["dot-monster"]);
    p.now.map = Some(1);
    p.see(&[around(1, 0.4, 10.0), Someone { map: Some(1), ..around(2, 0.8, 10.0) }]);
    assert_eq!(p.names(), ["dot-monster"]);
    near(middle(p.one("dot-monster"))[0], MIDDLE[0] + 0.8 / FRAC_PI_2 * REACH);
    p.see(&[Someone { map: None, ..around(1, 0.4, 10.0) }]);
    assert!(p.names().is_empty());
}

#[test]
fn only_the_tracked_one_waits_at_an_end() {
    let mut p = Player::new();
    let far = |angle: f32| World { east: 300.0 * angle.sin(), north: 300.0 * angle.cos(), height: 0.0 };
    p.hear(Packet::List(true));
    p.hear(Packet::At { index: 7, at: far(0.4) });
    p.g.core.name(|_| Some(Name::new("Leaping Lizzy")));
    p.frames(1);
    assert_eq!(p.names(), ["found-monster", "tracked"]);
    near(middle(p.one("tracked"))[0], MIDDLE[0] + 0.4 / FRAC_PI_2 * REACH);
    assert_eq!(p.says(middle(p.one("tracked"))), "Leaping Lizzy");
    for (camera, side) in [(0.4 + 1.7, -1.0), (0.4 - 1.7, 1.0), (0.4 + 3.0, -1.0), (0.4 - 3.0, 1.0)] {
        p.camera(camera);
        assert_eq!(p.names(), ["found-monster", "tracked", "compass-end"], "{camera}");
        let [end, dot] = ["compass-end", "tracked"].map(|name| (middle(p.one(name))[0] - MIDDLE[0]) * side);
        assert!(end > REACH && end < 404.0 && dot < end && dot > 0.9 * REACH, "{camera}: {end} {dot}");
    }
    // The game uses an index again, and another name is somebody else.
    p.see(&[around(7, 0.4, 45.0), around(8, 0.4, 45.0)]);
    assert_eq!(p.names(), ["found-monster", "tracked", "compass-end"]);
    // Its own dot takes the place, and nobody else waits there.
    p.see(&[Someone { name: Name::new("Leaping Lizzy"), ..around(7, 0.4, 45.0) }, around(8, 0.4, 45.0)]);
    assert_eq!(p.names(), ["dot-monster", "tracked", "compass-end"]);
}

/// With "Stop tracking when in sight" the compass is a sight too.
#[test]
fn tracking_ends_where_the_dot_shows() {
    for wants in [false, true] {
        let mut p = Player::new();
        if wants {
            p.act(Action::ToggleContinuity);
        }
        p.hear(Packet::At { index: 7, at: NORTH });
        p.g.core.name(|_| Some(Name::new("Name7")));
        p.camera(PI);
        p.see(&[around(7, 0.0, 20.0)]);
        assert_eq!(p.names(), ["dot-monster", "tracked", "compass-end"], "behind the player nobody sees it");
        assert_eq!(p.g.core.order(), None);
        p.camera(0.3);
        p.frames(2);
        assert_eq!(p.names()[1], if wants { "watched" } else { "tracked" });
        assert_eq!(p.g.core.order().is_some(), wants);
    }
}

#[test]
fn somebody_whom_a_scan_has_found_shows_only_while_tracked() {
    let mut p = Player::new();
    p.hear(Packet::Sent(rm_core::packets::Order::Scan));
    p.hear(Packet::List(true));
    for (index, kind) in [(1, Kind::Npc), (2, Kind::Monster)] {
        p.hear(Packet::Found(Found { index, level: 7, kind, away: [0.0, 90.0], ..Default::default() }));
    }
    p.hear(Packet::List(false));
    assert_eq!(p.names(), [""; 0]);
    p.hear(Packet::Sent(rm_core::packets::Order::Track(1)));
    assert_eq!(p.names(), ["found-npc", "tracked"]);
    p.see(&[someone(1, Kind::Npc, Group::None, NORTH), someone(2, Kind::Npc, Group::None, NORTH)]);
    assert_eq!(p.names(), ["dot-npc", "tracked"], "somebody has asked for this one");
}

#[test]
fn each_of_the_two_is_there_or_not() {
    let sheets = |p: &Player| Widget::ALL.map(|w| !shapes(&p.g.list, &p.g.wanted, w).is_empty());
    let mut p = Player::with(PAPER, true);
    assert_eq!(sheets(&p), [true, false, true]);
    assert!(p.g.core.needs_camera());
    // The compass lies over the game's interface, and nothing else does.
    let over = |p: &Player| -> Vec<Tex> { p.g.list.batches[p.g.list.over.clone()].iter().map(|b| b.tex).collect() };
    assert_eq!(over(&p), [Tex::Sheet(Widget::Compass)]);
    assert_eq!(p.g.list.batches.iter().filter(|b| b.tex == Tex::Sheet(Widget::Compass)).count(), 1);
    p.act(Action::ToggleWidget(Widget::Minimap));
    assert_eq!(sheets(&p), [false, false, true]);
    assert!(p.g.wanted.tiles.is_empty());
    p.act(Action::ToggleWidget(Widget::Compass));
    assert!(p.g.list.vertices.is_empty() && p.g.list.batches.is_empty() && !p.g.core.needs_camera());
    assert!(p.g.wanted.art[Widget::Compass].items.is_empty(), "it has no pictures while it is off");
    let own = p.g.wanted.keep.own.clone();
    assert_eq!((own.on[Widget::Minimap], own.on[Widget::Compass]), (Some(false), Some(false)));
    // Nothing can be moved, and chat says why. The settings and the full map still open.
    p.act(Action::Edit);
    assert!(p.g.core.chat().unwrap().contains("compass") && p.g.list.vertices.is_empty());
    p.act(Action::Settings);
    assert!(!p.g.list.vertices.is_empty());
    p.act(Action::Settings);
    p.act(Action::ToggleFull);
    p.frames(60);
    assert!(!p.g.list.vertices.is_empty());
    p.act(Action::ToggleWidget(Widget::Compass));
    assert_eq!((over(&p).len(), sheets(&p)[2]), (0, false), "the full map is alone");
    p.act(Action::ToggleFull);
    assert_eq!(sheets(&p), [false, false, true]);
    p.act(Action::ToggleWidget(Widget::Minimap));
    p.frames(60);
    assert_eq!(sheets(&p), [true, false, true]);
    p.now.visible = false;
    p.frames(1);
    assert!(p.g.list.vertices.is_empty());
}

/// Whoever never switches it on has what they had before.
#[test]
fn it_is_off_at_the_start() {
    let mut g = Game::new(PAPER);
    let now = snapshot(1, 0.0, 0.0, 0.0);
    g.settle(&now);
    assert!(g.wanted.art[Widget::Compass].items.is_empty());
    g.core.act(Action::ToggleCone);
    assert!(!g.core.needs_camera());
    assert!(g.list.over.is_empty() && !g.list.vertices.is_empty());
    assert!(!g.list.batches.iter().any(|b| b.tex == Tex::Sheet(Widget::Compass)));
}

#[test]
fn it_is_faint_under_a_menu_of_the_game() {
    let mut p = Player::new();
    let strong = |p: &Player| p.shapes().iter().find(|s| s.0 == "compass").unwrap().2 >> 24;
    assert_eq!(strong(&p), 255);
    p.now.menu_open = true;
    p.frames(1);
    assert!((78..255).contains(&strong(&p)), "it fades");
    p.frames(60);
    assert_eq!(strong(&p), 77);
    p.see(&[around(1, 0.0, 10.0)]);
    assert_eq!(p.says(middle(p.one("dot-monster"))), "", "a name would be as strong as ever");
    assert!(!p.g.list.over.is_empty());
    p.act(Action::Settings);
    p.frames(1);
    assert!(p.g.list.over.is_empty(), "the panel lies over it");
    p.act(Action::Settings);
    p.see(&[]);
    p.now.menu_open = false;
    p.frames(60);
    assert_eq!(strong(&p), 255);
}

#[test]
fn width_and_height_are_the_players_in_every_theme() {
    let mut p = Player::new();
    let bar = |p: &Player| {
        let all = p.all("compass");
        let ends = |f: fn(&Rect) -> f32| all.iter().map(f).fold(f32::NEG_INFINITY, f32::max);
        [ends(|r| r.x + r.w) + ends(|r| -r.x), ends(|r| r.y + r.h) + ends(|r| -r.y)]
    };
    assert_eq!(bar(&p), [808.0, 30.0]);
    let letter = p.one("N").h;
    p.act(Action::Wide(true));
    p.act(Action::High(true));
    assert_eq!(bar(&p), [820.0, 32.0]);
    (0..60).for_each(|_| p.g.core.act(Action::High(true)));
    p.frames(60);
    assert_eq!(bar(&p), [820.0, 80.0]);
    assert!(p.one("N").h > 2.0 * letter, "what is on it grows with it");
    // Only the theme is another one.
    let Done::Files(mut chalk) = files(CHALK) else { panic!() };
    chalk.shared = None;
    p.g.core.done(Done::Files(chalk));
    p.frames(60);
    assert_eq!(bar(&p), [820.0, 80.0]);
    (0..200).for_each(|_| p.g.core.act(Action::Wide(false)));
    (0..60).for_each(|_| p.g.core.act(Action::High(false)));
    p.frames(60);
    assert_eq!(bar(&p), [200.0, 16.0]);
    p.act(Action::Reset);
    assert_eq!(p.g.wanted.keep.own, Settings::default());
}

/// There every step to larger or smaller can be seen.
#[test]
fn it_is_never_wider_than_the_screen() {
    let mut p = Player::new();
    p.g.screen = [1440, 1080];
    let width = |p: &Player| p.all("compass").iter().map(|r| r.x + r.w).fold(0.0, f32::max) * 2.0 - 1440.0;
    (0..90).for_each(|_| p.g.core.act(Action::Wide(true)));
    p.frames(60);
    assert_eq!(width(&p), 1440.0);
    p.act(Action::Wide(false));
    p.frames(60);
    assert_eq!(width(&p), 1420.0);
}

/// A name shows for a dot of the minimap too, and the game keeps the click while that is locked.
#[test]
fn names_on_the_minimap() {
    let mut p = Player::with(PAPER, true);
    p.now.heading = 0.0;
    p.see(&[
        monster(5, 20.0, 0.0, 0.0),
        someone(6, Kind::Npc, Group::Pet, World { east: -20.0, ..Default::default() }),
    ]);
    for (dot, name) in [("dot-monster", "Name5"), ("dot-pet", "Name6")] {
        let all = shapes(&p.g.list, &p.g.wanted, Widget::Minimap);
        let at = middle(all.iter().find(|s| s.0 == dot).unwrap().1);
        let written = |p: &Player| {
            let all = shapes(&p.g.list, &p.g.wanted, Widget::Minimap);
            let from = all.iter().rposition(|s| s.0 == "tip").map_or(all.len(), |n| n + 1);
            all[from..].iter().map(|s| s.0.as_str()).collect::<String>()
        };
        assert_eq!(written(&p), "");
        p.now.mouse = Some(at);
        p.frames(1);
        assert_eq!(written(&p), name);
        let mut hits = Hits::default();
        p.g.core.hits(&mut hits);
        assert!(hits.ours.is_none() && !hits.buttons.iter().any(|b| b.area.has(at)));
        p.now.mouse = None;
        p.frames(1);
    }
}

/// The pet stands beside its player all the time, so its dot must not come and go with the doubts about the floor.
#[test]
fn the_pet_does_not_flicker() {
    let mut p = Player::new();
    let pet = |map| [Someone { map, ..someone(3, Kind::Npc, Group::Pet, NORTH) }];
    p.see(&pet(Some(0)));
    for _ in 0..3 {
        p.see(&pet(None));
        assert_eq!(p.names(), ["dot-pet"]);
    }
    p.see(&pet(Some(1)));
    assert_eq!(p.names(), [""; 0], "it is on another floor");
}

/// cargo test --release -p rm-core --test compass -- --ignored --nocapture
#[test]
#[ignore = "measures, checks nothing"]
fn time_of_a_crowd() {
    for (what, minimap, compass) in
        [("off", false, false), ("compass", false, true), ("minimap", true, false), ("both", true, true)]
    {
        let mut p = Player::with(PAPER, minimap);
        if !compass {
            p.act(Action::ToggleWidget(Widget::Compass));
        }
        p.now.target = Some(9);
        let (mut times, mut hits) = (Vec::new(), Hits::default());
        for i in 0..6000_u32 {
            let turn = i as f32 / 600.0;
            let who = (0..200).map(|n| around(n, f32::from(n) * 0.1 + turn, 5.0 + f32::from(n) / 5.0)).collect();
            let list = (i % 12 == 0).then_some(Crowd { number: 100 + i, zone: 9, who, fallen: vec![] });
            (p.now.number, p.now.camera, p.g.clock) = (p.now.number + 1, Some(turn), p.g.clock + 1.0 / 60.0);
            let start = std::time::Instant::now();
            list.iter().for_each(|l| p.g.core.crowd(l));
            p.g.core.frame(p.g.clock, p.g.screen, &p.now, &mut p.g.list);
            p.g.core.wanted();
            p.g.core.hits(&mut hits);
            times.push(start.elapsed().as_nanos() as f32 / 1000.0);
        }
        times.sort_by(f32::total_cmp);
        let [median, late, most] = [3000, 5940, 5999].map(|n| times[n]);
        println!("{what}: median {median:.1} us, 99% {late:.1} us, most {most:.1} us");
    }
}
