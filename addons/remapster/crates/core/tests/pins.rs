//! Pins from the player's side: adding, editing, dragging and typing on the full map, and what both views show of them. Their file is
//! in `raster`, and who gets which key in `input`.
mod helpers;
use helpers::*;
use rm_core::{
    draw::{Tex, Vertex},
    input::{Hits, Mouse, MouseEvent, MouseKind, Typed},
    pins::{LETTERS, Look, ON_A_MAP, Pin, PinColour, Symbol},
    read::Colour,
    state::*,
    theme::rules,
    work::MapId,
};

const HERE: MapId = MapId { zone: 9, map: 0 };
/// Empty places of the map, in map units, which the window of the full map shows.
const EMPTY: [f32; 2] = [200.0, 180.0];
const OTHER: [f32; 2] = [330.0, 320.0];

struct Player {
    g: Game,
    now: Snapshot,
    hits: Hits,
    mouse: Mouse,
}

fn world(units: [f32; 2]) -> [f32; 2] {
    [(units[0] - 256.0) * 2.0, (256.0 - units[1]) * 2.0]
}

fn pin(units: [f32; 2], name: &str) -> Pin {
    Pin { map: HERE, at: Pin::place(world(units)).unwrap(), look: Look::default(), name: name.into() }
}

impl Player {
    fn new(pins: Vec<Pin>, full: bool) -> Self {
        let mut g = Game::new(PAPER);
        g.worker.start = pins;
        let mut p = Self { g, now: snapshot(1, 0.0, 0.0, 0.0), hits: Hits::default(), mouse: Mouse::default() };
        p.wait();
        if full {
            p.act(Action::ToggleFull);
            p.wait();
        }
        p
    }

    fn act(&mut self, action: Action) {
        self.g.core.act(action);
        self.frame();
    }

    fn frame(&mut self) {
        self.now.number += 1;
        self.g.frame(&self.now);
        self.g.core.hits(&mut self.hits);
    }

    fn wait(&mut self) {
        (0..90).for_each(|_| self.frame());
    }

    fn screen(&self, units: [f32; 2]) -> [f32; 2] {
        let (_, corner, scale) = self.g.renderer.view(&self.g.list).expect("no map shows");
        [0, 1].map(|i| ((units[i] - corner[i]) * scale).round())
    }

    /// True when the game does not get it.
    fn event(&mut self, kind: MouseKind, at: [f32; 2]) -> bool {
        let answer = self.mouse.event(&self.hits, MouseEvent { kind, at });
        self.now.mouse = Some(at);
        answer.action.into_iter().for_each(|a| self.g.core.act(a));
        self.frame();
        answer.used
    }

    fn click(&mut self, at: [f32; 2]) -> bool {
        self.event(MouseKind::LeftDown, at) & self.event(MouseKind::LeftUp, at)
    }

    /// Clicks what does this.
    fn press(&mut self, does: Action) {
        let mut all = self.hits.choices.iter().chain(&self.hits.buttons);
        let at = all.rfind(|b| b.does == does).unwrap_or_else(|| panic!("no {does:?}")).area.middle;
        assert!(self.click(at));
    }

    /// What a right click there offers.
    fn menu(&mut self, units: [f32; 2]) -> Vec<Action> {
        let at = self.screen(units);
        self.event(MouseKind::RightDown, at);
        self.event(MouseKind::RightUp, at);
        self.hits.choices.iter().map(|b| b.does).collect()
    }

    fn add(&mut self, units: [f32; 2]) {
        let add = self.menu(units).into_iter().find(|a| matches!(a, Action::AddPin(_)));
        self.press(add.expect("nothing to add"));
        assert!(self.is_open());
    }

    /// The window of a pin.
    fn is_open(&self) -> bool {
        self.hits.buttons.iter().any(|b| b.does == Action::PinDone)
    }

    fn write(&mut self, text: &str) {
        text.chars().for_each(|c| self.g.core.typed(Typed::Letter(c)));
        self.frame();
    }

    fn file(&mut self) -> Vec<Pin> {
        self.wait();
        self.g.worker.pins()
    }

    /// The middles of the pins that show, and whether all of them are upright.
    fn shown(&self) -> (Vec<[f32; 2]>, bool) {
        let of = |b: &rm_core::draw::Batch| &self.g.list.vertices[b.first as usize..(b.first + b.count) as usize];
        let all: Vec<_> = self.g.list.batches.iter().filter(|b| b.tex == Tex::Pins).flat_map(of).collect();
        let quads: Vec<_> = all.chunks(6).collect();
        let side = |q: &[&Vertex], f: fn(&Vertex) -> f32| {
            let mut all: Vec<_> = q.iter().map(|v| f(v)).collect();
            all.sort_by(f32::total_cmp);
            all.dedup();
            all
        };
        let sides: Vec<_> = quads.iter().map(|q| [side(q, |v| v.x), side(q, |v| v.y)]).collect();
        let upright = sides.iter().flatten().all(|s| s.len() == 2);
        (sides.iter().map(|s| [0, 1].map(|i| (s[i][0] + s[i].last().unwrap()) / 2.0)).collect(), upright)
    }
}

#[test]
fn a_pin_is_added_and_changes_with_every_choice() {
    let mut p = Player::new(vec![], true);
    p.add(EMPTY);
    let [first] = &p.file()[..] else { panic!("one pin") };
    let want = Pin::place(world(EMPTY)).unwrap();
    assert!((0..2).all(|i| (first.at[i] - want[i]).abs() < 100), "{first:?}");
    p.press(Action::PinSymbol(Symbol::VeryTough));
    p.press(Action::PinColour(PinColour::Blue));
    p.press(Action::PinNumber(7));
    p.press(Action::PinName);
    assert!(p.g.core.types() && p.hits.typing);
    p.write("Tôm ");
    p.g.core.paste("the Tall\nand more");
    p.g.core.typed(Typed::Enter);
    p.frame();
    assert!(!p.g.core.types() && p.is_open());
    let look = Look { symbol: Symbol::VeryTough, colour: PinColour::Blue, number: 7 };
    let at = first.at;
    assert_eq!(p.file(), [Pin { map: HERE, at, look, name: "Tôm the Tall".into() }]);
    p.press(Action::PinDone);
    assert!(!p.is_open());

    // The next one looks like it, but has no number, and the first can go.
    p.add(OTHER);
    p.act(Action::Escape);
    assert!(!p.is_open() && p.file()[1].look == Look { number: 0, ..look });
    let own = p.menu(EMPTY);
    let [Action::EditPin(n), Action::DeletePin(m)] = own[..2] else { panic!("{own:?}") };
    assert!(n == m && !own.iter().any(|a| matches!(a, Action::AddPin(_))));
    p.press(Action::DeletePin(n));
    assert_eq!(p.file().len(), 1);
    p.wait();
    assert_eq!(p.shown().0.len(), 1);
}

#[test]
fn the_window_has_every_symbol_in_the_colour_of_its_pin() {
    // The other pin has one of them in red.
    let blue = Look { symbol: Symbol::Tough, colour: PinColour::Blue, number: 3 };
    let mut p = Player::new(vec![pin(OTHER, ""), Pin { look: blue, ..pin(EMPTY, "") }], true);
    let edit = p.menu(EMPTY)[0];
    p.press(edit);
    assert!(p.is_open());
    p.wait();
    let drawn = pins(&p.g.list, &p.g.wanted.pin_art);
    let [red, own, window @ ..] = &drawn[..] else { panic!("{drawn:?}") };
    assert!(red.1 != own.1 && window.len() == Symbol::ALL.len());
    assert!(window.iter().all(|(_, colour, number)| *colour == own.1 && *number == 0), "{window:?}");
}

#[test]
fn it_can_be_dragged_only_while_its_window_is_open() {
    let start = pin(OTHER, "");
    let mut p = Player::new(vec![start.clone()], true);
    let drag = |p: &mut Player| {
        let at = p.screen(OTHER);
        p.event(MouseKind::LeftDown, at);
        p.event(MouseKind::Move { down: true }, [at[0] - 60.0, at[1]]);
        p.event(MouseKind::LeftUp, [at[0] - 60.0, at[1]]);
        p.wait();
    };
    drag(&mut p);
    assert_eq!(p.file(), std::slice::from_ref(&start), "that moved the map");
    p.act(Action::ToggleFull);
    p.act(Action::ToggleFull);
    p.wait();
    let edit = p.menu(OTHER)[0];
    p.press(edit);
    let before = p.g.renderer.view(&p.g.list);
    drag(&mut p);
    let (_, _, scale) = before.unwrap();
    let after = p.file()[0].at;
    assert!((after[0] as f32 / 100.0 - (world(OTHER)[0] - 120.0 / scale)).abs() < 0.1, "{after:?}");
    assert_eq!((after[1], p.g.renderer.view(&p.g.list)), (start.at[1], before), "the map stays");
}

#[test]
fn the_typing_ends_with_everything_that_closes_the_window() {
    type End = (&'static str, fn(&mut Player));
    let ends: [End; 9] = [
        ("Escape", |p| p.g.core.typed(Typed::Escape)),
        ("another zone", |p| p.now.zone = 10),
        ("a cutscene", |p| p.now.visible = false),
        ("a menu of the game", |p| p.now.menu_open = true),
        ("the other map", |p| p.act(Action::Go(MapId { zone: 10, map: 0 }))),
        ("closing", |p| p.act(Action::CloseFull)),
        ("the button", |p| p.press(Action::PinDone)),
        ("a click into the game", |p| assert!(!p.click([2.0, 2.0]))),
        ("no keys", |p| p.g.core.cannot_type()),
    ];
    for (why, end) in ends {
        let mut p = Player::new(vec![pin(OTHER, "Old")], true);
        let edit = p.menu(OTHER)[0];
        p.press(edit);
        p.press(Action::PinName);
        p.write("er");
        assert!(p.g.core.types() && !p.hits.toggles && !p.hits.escapes(), "every key is for the name");
        end(&mut p);
        p.frame();
        assert!(!p.g.core.types() && !p.hits.typing, "{why}");
        let stays = ["Escape", "a click into the game", "no keys"].contains(&why);
        assert_eq!(p.is_open(), stays, "{why}");
        assert_eq!(p.file()[0].name, if why == "Escape" { "Old" } else { "Older" }, "{why}");
    }
}

/// Whoever adds a pin writes its name at once. The game would open its chat with the first letter, and say the rest to everybody.
#[test]
fn a_new_pin_waits_for_its_name() {
    let mut p = Player::new(vec![pin(OTHER, "Old")], true);
    p.add(EMPTY);
    assert!(p.g.core.types() && p.hits.typing);
    p.write("Test pin");
    p.g.core.typed(Typed::Enter);
    p.frame();
    assert!(!p.g.core.types() && p.is_open() && p.hits.escapes(), "the keys are the game's again");
    assert_eq!(p.file()[1].name, "Test pin");
    // One that is there already is most often opened for something else.
    p.press(Action::PinDone);
    let edit = p.menu(OTHER)[0];
    p.press(edit);
    assert!(p.is_open() && !p.g.core.types());
}

/// A menu that was open first stays, and the name is typed over it. The map lies under it, but the window does not.
#[test]
fn a_name_can_be_typed_over_a_menu_of_the_game() {
    let mut p = Player::new(vec![pin(OTHER, "Old")], true);
    p.act(Action::TogglePin); // or the menu would hide the map
    p.now.menu_open = true;
    // The menu lies elsewhere, and later over all of the map.
    p.g.core.games_windows(Some(&[]));
    p.frame();
    assert!(p.g.list.over.is_empty());
    p.add(EMPTY);
    p.g.core.games_windows(None);
    p.write("Test pin");
    p.wait();
    assert!(p.g.core.types() && p.hits.typing && p.is_open());
    assert!(!p.g.core.on_top(&p.now), "the map stays under the menu");
    // So the window gets its clicks, and the map around it does not.
    let window = p.hits.panel.unwrap().middle;
    assert!(!p.hits.covered(window) && p.hits.covered([window[0], 2.0]));
    // Nothing but the window is in the part that lies over it.
    let done = p.hits.buttons.iter().find(|b| b.does == Action::PinDone).unwrap().area.middle;
    let over = p.g.list.batches[p.g.list.over.clone()].iter();
    let all: Vec<_> = over.flat_map(|b| &p.g.list.vertices[b.first as usize..(b.first + b.count) as usize]).collect();
    let [x, y] = [|v: &Vertex| v.x, |v: &Vertex| v.y].map(|f| {
        let values = all.iter().map(|v| f(v));
        [values.clone().fold(f32::MAX, f32::min), values.fold(f32::MIN, f32::max)]
    });
    assert!(x[0] < done[0] && done[0] < x[1] && y[0] < done[1] && done[1] < y[1], "{x:?} {y:?} {done:?}");
    assert!(x[1] - x[0] < 400.0 && y[1] - y[0] < 400.0, "{x:?} {y:?}");
    assert_eq!(p.g.list.over.end, p.g.list.batches.len());
    p.g.core.typed(Typed::Enter);
    p.frame();
    assert!(!p.g.core.types() && p.is_open(), "the keys are the menu's again");
    p.press(Action::PinDone);
    assert!(!p.is_open() && p.g.list.over.is_empty());
    // The name of an older pin too.
    p.g.core.games_windows(Some(&[]));
    p.frame();
    let edit = p.menu(OTHER)[0];
    p.press(edit);
    p.g.core.games_windows(None);
    p.press(Action::PinName);
    p.write("er");
    // The game closes its menu, and later another one asks for something.
    p.now.menu_open = false;
    p.wait();
    assert!(p.g.core.types());
    p.now.menu_open = true;
    p.frame();
    assert!(!p.is_open() && !p.g.core.types());
    assert_eq!(p.file().iter().map(|pin| &*pin.name).collect::<Vec<_>>(), ["Older", "Test pin"]);
}

/// In ink, as always, and on a dark map in the colour of the map's own names.
#[test]
fn a_name_can_be_read_on_every_map() {
    let of = |look: &str| {
        let mut p = Player::new(vec![pin(OTHER, "Zq")], true);
        p.g = Game::new(look);
        p.g.worker.start = vec![pin(OTHER, "Zq")];
        p.wait();
        p.act(Action::ToggleFull);
        p.wait();
        let request = &p.g.wanted.pin_art;
        // The letters are white pictures, which get their colour when they are drawn.
        assert!(request.css.contains(&rules("white", Colour([0xFF; 4]))));
        pin_letters(&p.g.list, request).into_iter().map(|(_, colour)| colour).collect::<Vec<_>>()
    };
    assert_eq!(of(PAPER), [0xFF33261B; 2]);
    let dark = "[colours]\npaper = \"#161b33\"\nname = \"#dbe4f8\"\n";
    assert_eq!(of(&format!("{PAPER}{MAP_LOOK}{dark}")), [0xFFDBE4F8; 2]);
}

#[test]
fn the_name_has_an_end() {
    let mut p = Player::new(vec![], true);
    p.add(EMPTY);
    p.press(Action::PinName);
    p.write(&"x".repeat(100));
    assert_eq!(p.file()[0].name.len(), LETTERS);
}

#[test]
fn there_is_no_room_for_more_than_so_many() {
    let all = (0..ON_A_MAP).map(|n| pin([150.0 + (n % 20) as f32, 400.0 + (n / 20) as f32], "")).collect();
    let mut p = Player::new(all, true);
    let entries = p.menu(EMPTY);
    assert!(!entries.iter().any(|a| matches!(a, Action::AddPin(_))), "{entries:?}");
    p.act(Action::AddPin(EMPTY));
    assert_eq!(p.file().len(), ON_A_MAP);
}

#[test]
fn a_file_that_cannot_be_read_is_left_alone() {
    let mut p = Player::new(vec![], true);
    p.g = Game::new(PAPER);
    p.g.worker.bad_pins = true;
    p.g.worker.start = vec![pin(OTHER, "")];
    p.wait();
    p.act(Action::ToggleFull);
    p.wait();
    assert_eq!(p.shown().0.len(), 1, "what was read shows");
    assert!(!p.menu(EMPTY).iter().any(|a| matches!(a, Action::AddPin(_))));
    p.act(Action::CloseMenu);
    assert!(!p.menu(OTHER).iter().any(|a| matches!(a, Action::EditPin(_) | Action::DeletePin(_))));
}

/// Turned or not, the minimap shows a pin upright at its place and leaves out what is beyond the rim.
#[test]
fn the_minimap_shows_pins_and_has_none_at_its_rim() {
    let near = [256.0 + 10.0, 256.0 - 5.0];
    let mut p = Player::new(vec![pin(near, ""), pin([480.0, 256.0], "")], false);
    for heading in [0.0, 0.7, 2.0, 4.0] {
        p.now.heading = heading;
        p.wait();
        let (all, upright) = p.shown();
        assert!(all.len() == 1 && upright, "{heading}: {all:?}");
    }
    assert!(!p.hits.buttons.iter().any(|b| matches!(b.does, Action::EditPin(_))), "nothing to edit there");
    assert!(!p.hits.holds.iter().any(|(h, _)| *h == Hold::Pin));
    p.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Pins));
    p.wait();
    assert!(p.shown().0.is_empty());
    p.act(Action::ToggleFull);
    p.wait();
    assert_eq!(p.shown().0.len(), 2, "the full map has its own switch");
}

#[test]
fn a_pin_lies_over_the_others_and_under_the_party_and_the_target() {
    let at = [256.0 + 20.0, 256.0];
    for full in [false, true] {
        let mut p = Player::new(vec![pin(at, "")], full);
        let spot = World { east: world(at)[0], north: world(at)[1], height: 0.0 };
        let who = |index, kind, group| Someone { index, kind, group, at: spot, map: Some(0), name: Name::new("X") };
        p.now.target = Some(3);
        let npc = who(1, Kind::Npc, Group::None);
        let who = vec![npc, who(2, Kind::Player, Group::Party), who(3, Kind::Monster, Group::None)];
        for number in 1..3 {
            let who = who.clone();
            p.g.core.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Npcs));
            p.g.core.crowd(&Crowd { number, zone: 9, who, fallen: vec![] });
            (0..12).for_each(|_| p.frame());
        }
        let pins = p.g.list.batches.iter().position(|b| b.tex == Tex::Pins).unwrap();
        let (under, over) = (&p.g.list.batches[..pins], &p.g.list.batches[pins..]);
        let names = |batches: &[rm_core::draw::Batch]| {
            let list = rm_core::draw::DrawList {
                vertices: p.g.list.vertices.clone(),
                batches: batches.to_vec(),
                uploads: vec![],
                over: 0..0,
            };
            icons(&list, &p.g.wanted).into_iter().map(|(n, _)| n).collect::<Vec<_>>()
        };
        let over = names(over);
        assert!(["dot-party", "dot-monster", "target"].iter().all(|n| over.contains(&n.to_string())), "{over:?}");
        assert!(!over.contains(&"dot-npc".into()) && (!full || names(under).contains(&"dot-npc".into())));
    }
}

/// With the most pins that a map can have, nothing changes and nothing is asked for while nobody does anything.
#[test]
fn pins_ask_for_nothing_when_nothing_happens() {
    let all = (0..ON_A_MAP)
        .map(|n| Pin {
            look: Look { symbol: Symbol::ALL[n % 15].1, colour: PinColour::ALL[n % 4].1, number: (n % 10) as u8 },
            ..pin([100.0 + (n % 20) as f32 * 15.0, 120.0 + (n / 20) as f32 * 25.0], "A name of some length")
        })
        .collect();
    let mut p = Player::new(all, true);
    p.wait();
    for _ in 0..30 {
        p.now.number += 1;
        assert!(!p.g.frame(&p.now));
    }
}

#[test]
fn a_click_beside_the_field_ends_the_typing_and_a_hidden_layer_the_window() {
    let mut p = Player::new(vec![], true);
    p.add(EMPTY);
    p.press(Action::PinName);
    let field = p.hits.buttons.iter().rfind(|b| b.does == Action::PinName).unwrap().area.middle;
    p.click(field);
    assert!(p.g.core.types());
    // The title, which is no button.
    let window = p.hits.buttons.iter().rfind(|b| b.does == Action::Nothing).unwrap().area;
    assert!(p.click([window.middle[0], window.middle[1] - window.half[1] + 8.0]));
    assert!(!p.g.core.types() && p.is_open());
    p.act(Action::ToggleLayer(ViewKind::Minimap, Layer::Pins));
    assert!(p.is_open());
    p.act(Action::ToggleLayer(ViewKind::Full, Layer::Pins));
    assert!(!p.is_open());
    // So Escape closes the map, and no window that nobody sees.
    p.act(Action::Escape);
    p.act(Action::ToggleFull);
    p.act(Action::ToggleLayer(ViewKind::Full, Layer::Pins));
    assert!(!p.is_open());
}
