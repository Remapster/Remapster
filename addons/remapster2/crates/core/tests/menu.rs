//! The menu of a right click on the full map: what it has, where it is, and what closes it. Who gets which click is in `input`.
mod stand_in;
use rm_core::{
    behaviour::Turning,
    input::{Area, Full, Hits, Mouse, MouseEvent, MouseKind},
    state::*,
    work::MapId,
};
use stand_in::*;

const TURNS: [Action; 3] =
    [Action::Turn(Some(Turning::North)), Action::Turn(Some(Turning::You)), Action::Turn(Some(Turning::Camera))];
const JEUNO: MapId = MapId { zone: 10, map: 0 };
/// What the test map 9-0 has, in map units: a named exit to Jeuno, an icon to a zone without a map, a marker of each layer.
const WAY: [f32; 2] = [350.0, 200.0];
const NOWHERE: [f32; 2] = [300.0, 200.0];
const HOME: [f32; 2] = [240.0, 300.0];
const INN: [f32; 2] = [280.0, 300.0];
/// On all screens inside the window, with nothing there.
const EMPTY: [f32; 2] = [200.0, 180.0];

struct Player {
    g: Game,
    now: Snapshot,
    hits: Hits,
    crowd: Crowd,
}

impl Player {
    fn new(look: &str, screen: [u32; 2]) -> Self {
        let now = snapshot(1, 0.0, 0.0, 0.0);
        let mut p =
            Self { g: Game::new(look), now, hits: Hits::default(), crowd: Crowd { zone: 9, ..Default::default() } };
        p.g.screen = screen;
        p.wait();
        p.act(Action::ToggleFull);
        p.wait();
        p
    }

    fn act(&mut self, action: Action) {
        self.g.core.act(action);
    }

    fn frame(&mut self) {
        self.now.number += 1;
        self.crowd.number += 1;
        self.g.core.crowd(&self.crowd);
        self.g.frame(&self.now);
        self.g.core.hits(&mut self.hits);
    }

    fn wait(&mut self) {
        (0..90).for_each(|_| self.frame());
    }

    fn after(&mut self, action: Action) -> &mut Self {
        self.act(action);
        self.frame();
        self
    }

    /// Where a place of the map is on the screen.
    fn screen(&self, units: [f32; 2]) -> [f32; 2] {
        let (_, corner, scale) = self.g.renderer.view(&self.g.list).expect("no map shows");
        [0, 1].map(|i| ((units[i] - corner[i]) * scale).round())
    }

    /// A right click there: what can be chosen for this thing, and always.
    fn click(&mut self, units: [f32; 2]) -> (Vec<Action>, Vec<Action>) {
        let at = self.screen(units);
        self.after(Action::OpenMenu(at));
        assert!(self.is_open());
        let all: Vec<_> = self.hits.choices.iter().map(|b| b.does).collect();
        let (own, always) = all.split_at(all.len() - 12);
        (own.to_vec(), always.to_vec())
    }

    fn is_open(&self) -> bool {
        assert!(self.hits.menu.is_some() || self.hits.choices.is_empty());
        self.hits.menu.is_some()
    }

    fn shows(&self) -> MapId {
        self.g.renderer.view(&self.g.list).unwrap().0
    }

    fn icons(&self) -> Vec<String> {
        icons(&self.g.list, &self.g.wanted).into_iter().map(|(name, _)| name).collect()
    }

    /// Somebody at this place of the map.
    fn meet(&mut self, name: &str, index: u16, kind: Kind, units: [f32; 2]) {
        let at = World { east: (units[0] - 256.0) * 2.0, north: (256.0 - units[1]) * 2.0, height: 0.0 };
        self.crowd.who.push(Someone { index, kind, at, map: Some(0), name: Name::new(name), ..Default::default() });
        self.wait();
    }
}

fn player() -> Player {
    Player::new(PAPER, SCREEN)
}

fn layer(layer: Layer) -> Action {
    Action::ToggleLayer(ViewKind::Full, layer)
}

fn watch(name: &str, on: bool) -> Action {
    Action::Watch(Name::new(name), on)
}

fn sides(a: Area) -> [f32; 4] {
    let ([x, y], [w, h]) = (a.middle, a.half);
    [x - w, y - h, x + w, y + h]
}

#[test]
fn each_thing_has_its_own_entries_and_the_switches_are_always_there() {
    let mut p = player();
    let always: Vec<_> =
        Layer::ALL.into_iter().map(layer).chain(TURNS).chain([Action::ToggleLock, Action::Settings]).collect();
    let (own, rest) = p.click(EMPTY);
    assert_eq!(rest, always);
    let [Action::AddPin(_), Action::CentreOn(at), Action::Copy(cell)] = own[..] else { panic!("{own:?}") };
    assert!((0..2).all(|i| (at[i] - EMPTY[i]).abs() < 0.5), "{at:?}");
    assert_eq!(cell.to_string(), "(F-6)");
    for (thing, own) in [
        (WAY, vec![Action::Go(JEUNO)]),
        // Nobody has a map of it: the entry is there, but dead.
        (NOWHERE, vec![]),
        (HOME, vec![Action::Details, layer(Layer::Travel)]),
        (INN, vec![Action::Details, layer(Layer::Shops)]),
    ] {
        assert_eq!(p.click(thing), (own, always.clone()), "{thing:?}");
        assert_eq!(p.icons().contains(&"open-map".to_string()), thing == WAY || thing == NOWHERE);
    }
    // Outside the grid there is no position to copy.
    let beside = p.click([-60.0, 200.0]).0;
    assert!(matches!(beside[..], [Action::AddPin(_), Action::CentreOn(_)]), "{beside:?}");
    // The strip with the numbers is no place of the map.
    let at = p.screen([14.0, 200.0]);
    assert!(!p.after(Action::CloseMenu).after(Action::OpenMenu(at)).is_open());
}

#[test]
fn a_switch_that_is_on_has_a_check() {
    let mut p = player();
    let checks = |p: &mut Player| {
        p.click(EMPTY);
        p.icons().iter().filter(|name| *name == "check").count()
    };
    // Six layers and the minimap's two.
    assert_eq!(checks(&mut p), 8);
    p.after(layer(Layer::Shops)).after(Action::ToggleLock);
    assert_eq!(checks(&mut p), 6);
}

#[test]
fn a_name_can_be_watched_only_at_a_dot_that_shows() {
    let mut p = player();
    let at = [220.0, 260.0];
    p.meet("Mighty Rarab", 7, Kind::Monster, at);
    assert_eq!(p.click(at).0, [watch("Mighty Rarab", true)]);
    assert_eq!(p.after(watch("Mighty Rarab", true)).click(at).0, [watch("Mighty Rarab", false)]);
    p.after(watch("mighty rarab", false));
    // The nearest of two.
    p.meet("Rabbit", 3, Kind::Npc, [222.0, 260.0]);
    assert_eq!(p.click([222.5, 260.0]).0, [watch("Rabbit", true)]);
    assert_eq!(p.click(at).0, [watch("Mighty Rarab", true)]);
    let is_map = |own: Vec<Action>| matches!(own[..], [Action::AddPin(_), Action::CentreOn(_), Action::Copy(_)]);
    // Beside it, with its layer off, on another floor, on the map of another zone, and when it is gone.
    assert!(is_map(p.click([212.0, 260.0]).0));
    p.after(layer(Layer::Monsters)).after(layer(Layer::Npcs));
    assert!(is_map(p.click(at).0));
    p.after(layer(Layer::Monsters)).after(layer(Layer::Npcs));
    p.crowd.who.iter_mut().for_each(|s| s.map = Some(1));
    p.wait();
    assert!(is_map(p.click(at).0));
    p.crowd.who.iter_mut().for_each(|s| s.map = Some(0));
    p.wait();
    assert_eq!(p.click(at).0.len(), 1);
    p.after(Action::Go(JEUNO)).wait();
    assert!(is_map(p.click(at).0));
    p.after(Action::Back).crowd.who.clear();
    p.wait();
    assert!(is_map(p.click(at).0));
    // Somebody without a name cannot be watched: an empty name would mean everybody.
    p.meet("", 9, Kind::Npc, at);
    assert!(is_map(p.click(at).0));
}

#[test]
fn a_choice_does_what_it_says_and_closes_the_menu() {
    let mut p = player();
    for n in 0..p.click(EMPTY).1.len() + 2 {
        p.click(EMPTY);
        let does = p.hits.choices[n].does;
        assert!(!p.after(does).is_open(), "{does:?}");
    }
    p.act(Action::Centre);
    p.wait();
    p.click(WAY);
    p.after(Action::Go(JEUNO)).wait();
    assert!(!p.is_open() && p.shows() == JEUNO);
    // Copying changes nothing here.
    p.after(Action::Back).wait();
    let before = p.g.list.vertices.clone();
    p.click([330.0, 320.0]);
    let copy = p.hits.choices[2].does;
    assert!(matches!(copy, Action::Copy(_)));
    p.after(copy).frame();
    assert!(p.g.list.vertices == before);
}

#[test]
fn the_details_of_a_marker_stay_until_a_click() {
    let mut p = player();
    p.click(HOME);
    let entries = p.hits.menu.unwrap();
    p.after(Action::Details).wait();
    assert!(p.is_open() && p.hits.choices.is_empty() && p.hits.menu.unwrap().half[1] < entries.half[1]);
    assert!(!p.after(Action::CloseMenu).is_open());
    // Nothing else has any.
    p.click(EMPTY);
    assert!(!p.after(Action::Details).is_open());
    assert!(!p.after(Action::Details).is_open());
}

/// By the mouse, with the answers going back and forth as in the game.
#[test]
fn a_click_beside_the_details_closes_them() {
    let mut p = player();
    let mut mouse = Mouse::default();
    let mut click = |p: &mut Player, [down, up]: [MouseKind; 2], at| {
        [down, up].map(|kind| {
            let answer = mouse.event(&p.hits, MouseEvent { kind, at });
            answer.action.into_iter().for_each(|a| p.act(a));
            p.frame();
            p.frame();
            answer.used
        })
    };
    let (left, right) = ([MouseKind::LeftDown, MouseKind::LeftUp], [MouseKind::RightDown, MouseKind::RightUp]);
    for beside in [left, right] {
        let home = p.screen(HOME);
        click(&mut p, right, home);
        let details = p.hits.choices.iter().find(|c| c.does == Action::Details).unwrap().area.middle;
        click(&mut p, left, details);
        assert!(p.is_open() && p.hits.choices.is_empty());
        assert_eq!(click(&mut p, beside, [5.0; 2]), [true; 2]);
        assert!(!p.is_open());
        assert_eq!(click(&mut p, beside, [5.0; 2]), [false; 2], "the game's again");
    }
}

#[test]
fn nobody_has_a_name_on_a_map_that_is_not_drawn_yet() {
    let mut p = player();
    p.meet("Leaping Lizzy", 7, Kind::Monster, EMPTY);
    // The player and the monster take the stairs, and the tiles of that floor take long.
    p.g.slow = 100_000;
    p.now.map = Some(1);
    (p.crowd.who[0].map, p.crowd.who[0].at) = (Some(1), p.now.at);
    p.wait();
    assert!(p.g.renderer.view(&p.g.list).is_none() && p.hits.full == Full::Open);
    let middle = p.hits.holds[0].1.middle;
    for n in -40..=40 {
        // The player is in the middle, and the monster with them.
        p.after(Action::OpenMenu([middle[0] + 4.0 * n as f32, middle[1]]));
        assert!(p.is_open() && matches!(p.hits.choices[0].does, Action::AddPin(_)), "{:?}", p.hits.choices);
        p.after(Action::CloseMenu);
    }
}

#[test]
fn escape_closes_the_menu_and_then_the_map() {
    let mut p = player();
    p.click(EMPTY);
    // Two at once, before the launcher's thread could see that the first one did something.
    p.act(Action::Escape);
    assert!(!p.after(Action::ZoomIn).is_open() && p.hits.full == Full::Open);
    p.click(EMPTY);
    p.act(Action::Escape);
    assert_eq!(p.after(Action::Escape).hits.full, Full::Hidden);
    // A pinned map stays.
    p.after(Action::ToggleFull).after(Action::TogglePin).wait();
    p.click(EMPTY);
    assert!(!p.after(Action::Escape).is_open());
    assert_eq!(p.after(Action::Escape).hits.full, Full::Pinned);
}

#[test]
fn it_goes_with_the_map_that_it_was_opened_on() {
    let again = |p: &mut Player| {
        assert!(!p.is_open());
        p.wait();
        assert!(!p.is_open(), "it does not come back");
        p.click(EMPTY);
    };
    let mut p = player();
    p.click(EMPTY);
    // The game's own menu hides the map for a while.
    p.now.menu_open = true;
    p.frame();
    assert!(!p.is_open());
    p.now.menu_open = false;
    p.frame();
    again(&mut p);
    // A cutscene.
    p.now.visible = false;
    p.frame();
    assert!(!p.is_open());
    p.now.visible = true;
    p.frame();
    again(&mut p);
    // The key that closes the map.
    p.after(Action::ToggleFull);
    assert!(!p.is_open() && p.hits.full == Full::Hidden);
    p.after(Action::ToggleFull);
    again(&mut p);
    // The player takes the stairs.
    p.now.map = Some(1);
    p.frame();
    p.frame();
    p.frame();
    again(&mut p);
    // Another size of screen.
    p.g.screen = [1280, 720];
    p.frame();
    again(&mut p);
    // Nothing opens for later.
    p.after(Action::CloseMenu).after(Action::CloseFull).after(Action::OpenMenu([800.0, 500.0]));
    assert!(!p.after(Action::ToggleFull).is_open());
}

#[test]
fn it_is_inside_the_window_and_beside_the_thing_on_every_screen() {
    for screen in [[1280, 720], [1920, 1080], [3840, 2160], [3440, 1440], [1024, 768], [1280, 1024], [640, 480]] {
        let mut p = Player::new(PAPER, screen);
        let window = sides(p.hits.ours.unwrap());
        let map = sides(p.hits.holds[0].1);
        let mut opened = 0;
        for n in 0..=30 * 20 {
            let (x, y) = ((n % 30) as f32 / 29.0, (n / 30) as f32 / 20.0);
            let at = [map[0] + 1.0 + (map[2] - map[0] - 2.0) * x, map[1] + 1.0 + (map[3] - map[1] - 2.0) * y];
            p.after(Action::OpenMenu(at));
            // Not over the zoom and the button beside it.
            let Some(menu) = p.hits.menu else { continue };
            opened += 1;
            let m = sides(menu);
            assert!(m[0] >= window[0] && m[1] >= window[1] && m[2] <= window[2] && m[3] <= window[3], "{at:?}: {m:?}");
            assert!(!menu.has(at), "{screen:?}: {m:?} covers {at:?}");
            assert!(p.hits.choices.iter().all(|c| {
                let c = sides(c.area);
                c[0] >= m[0] && c[1] >= m[1] && c[2] <= m[2] && c[3] <= m[3]
            }));
        }
        assert!(opened > 500, "{opened}");
        // And not over any part of an exit's name.
        p.act(Action::CloseMenu);
        p.frame();
        let way = p.hits.buttons.iter().find(|b| b.does == Action::Go(JEUNO)).unwrap().area;
        p.after(Action::OpenMenu(way.middle));
        let (m, w) = (sides(p.hits.menu.unwrap()), sides(way));
        assert!(m[0] >= w[2] || m[2] <= w[0] || m[1] >= w[3] || m[3] <= w[1], "{m:?} covers {w:?}");
    }
}

#[test]
fn nothing_opens_where_something_of_the_window_lies() {
    let mut p = player();
    let [left, top, right, bottom] = sides(p.hits.ours.unwrap());
    let map = sides(p.hits.holds[0].1);
    let zoom = p.hits.holds[1].1.middle;
    for at in
        [zoom, [left + 20.0, 400.0], [900.0, top + 20.0], [right + 5.0, 400.0], [800.0, bottom - 2.0], [f32::NAN; 2]]
    {
        assert!(!p.after(Action::OpenMenu(at)).is_open(), "{at:?}");
    }
    assert!(p.after(Action::OpenMenu([map[0] + 30.0, map[1] + 30.0])).is_open());
}

#[test]
fn centre_here_brings_the_place_to_the_middle_without_a_jump() {
    let mut p = player();
    (0..4).for_each(|_| p.act(Action::ZoomIn));
    p.wait();
    let middle = p.hits.holds[0].1.middle;
    let place = [230.0, 240.0];
    let off = |p: &Player| {
        let at = p.screen(place);
        (at[0] - middle[0]).hypot(at[1] - middle[1])
    };
    let start = off(&p);
    assert!(start > 100.0);
    let mut last = start;
    p.act(Action::CentreOn(place));
    for _ in 0..90 {
        p.frame();
        let now = off(&p);
        assert!(now <= last + 1.5 && last - now < start * 0.35, "from {last} to {now}");
        last = now;
    }
    assert!(last <= 1.5, "{last}");
    // It stays there while the player walks away, and the button takes the map back to them.
    p.now.at.east += 40.0;
    p.wait();
    assert!(off(&p) <= 1.5);
    p.act(Action::Centre);
    p.wait();
    assert!(off(&p) > 100.0);
    // On the way there somebody takes hold of the map: it follows the mouse from where it was.
    p.after(Action::CentreOn(place)).frame();
    let before = off(&p);
    p.now.mouse = Some(middle);
    p.after(Action::Hold(Hold::Map, middle)).wait();
    assert!((off(&p) - before).abs() < 2.0);
}

#[test]
fn the_theme_says_what_is_in_it_and_in_which_order() {
    let mut lines: Vec<_> = PAPER.lines().map(String::from).collect();
    for (start, new) in [
        ("map =", r#"map = ["copy", "lock"]"#),
        ("dot =", "dot = []"),
        ("marker =", r#"marker = ["hide", "centre"]"#),
        ("always =", r#"always = ["party", "travel"]"#),
    ] {
        *lines.iter_mut().find(|l| l.starts_with(start)).unwrap() = new.into();
    }
    let mut p = Player::new(&lines.join("\n"), SCREEN);
    let mut all = |units| {
        let at = p.screen(units);
        p.after(Action::OpenMenu(at)).hits.choices.iter().map(|b| b.does).collect::<Vec<_>>()
    };
    let always = [layer(Layer::Party), layer(Layer::Travel)];
    assert!(matches!(all(EMPTY)[..], [Action::Copy(_), Action::ToggleLock, a, b] if [a, b] == always));
    assert_eq!(all(HOME), [layer(Layer::Travel), Action::CentreOn(HOME), always[0], always[1]]);
}
