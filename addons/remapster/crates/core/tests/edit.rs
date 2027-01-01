//! What a player changes with the mouse: the settings, the edit mode, and what is kept of it. And that the game always has its
//! mouse back.
mod helpers;
use helpers::*;
use rm_core::{
    Core,
    behaviour::{ConeFrom, Turning},
    draw::{Rect, Tex},
    input::{Area, Full, Hits, Mouse, MouseEvent, MouseKind},
    parts::{Part, Shape},
    settings::{Choice, Moved, Settings},
    state::*,
    widget::{PerWidget, Widget},
    work::{Art, Done, Files, Pack, Wanted, Worn},
};
use std::sync::Arc;

/// The minimap of our theme.
const MIDDLE: [f32; 2] = [1762.0, 218.0];
const MOVE: Hold = Hold::Move(Widget::Minimap);
const EMPTY: [f32; 2] = [300.0, 800.0];

/// The core with somebody at the mouse, and the game behind it that gets what is left.
struct Desk {
    g: Game,
    now: Snapshot,
    mouse: Mouse,
    hits: Hits,
    did: Vec<Action>,
}

impl Desk {
    fn new(look: &str) -> Self {
        let now = snapshot(1, 0.0, 0.0, 0.0);
        let mut d = Self { g: Game::new(look), now, mouse: Mouse::default(), hits: Hits::default(), did: vec![] };
        d.wait();
        d
    }

    fn frame(&mut self) {
        self.now.number += 1;
        self.g.frame(&self.now);
        self.g.core.hits(&mut self.hits);
    }

    fn wait(&mut self) {
        (0..60).for_each(|_| self.frame());
    }

    fn act(&mut self, action: Action) {
        self.g.core.act(action);
        self.frame();
    }

    /// True when the game does not get it.
    fn event(&mut self, kind: MouseKind, at: [f32; 2]) -> bool {
        self.now.mouse = Some(at);
        let answer = self.mouse.event(&self.hits, MouseEvent { kind, at });
        self.did.extend(answer.action);
        answer.action.into_iter().for_each(|a| self.g.core.act(a));
        answer.used
    }

    /// Whether both halves of a click were ours, or both the game's.
    #[track_caller]
    fn click(&mut self, at: [f32; 2]) -> bool {
        self.event(MouseKind::Move { down: false }, at);
        self.frame();
        let down = self.event(MouseKind::LeftDown, at);
        self.frame();
        let up = self.event(MouseKind::LeftUp, at);
        self.frame();
        assert_eq!(down, up, "half a click at {at:?}");
        down
    }

    #[track_caller]
    fn press(&mut self, does: Action) {
        let at = self.button(does).unwrap_or_else(|| panic!("no button for {does:?}"));
        assert!(self.click(at));
    }

    fn button(&self, does: Action) -> Option<[f32; 2]> {
        // The settings have some that the full map under them has too. What is on top comes last.
        self.hits.choices.iter().chain(&self.hits.buttons).rfind(|b| b.does == does).map(|b| b.area.middle)
    }

    fn drag(&mut self, from: [f32; 2], to: [f32; 2]) {
        assert!(self.event(MouseKind::LeftDown, from));
        for i in 1..=10 {
            let at = [0, 1].map(|n| from[n] + (to[n] - from[n]) * i as f32 / 10.0);
            self.event(MouseKind::Move { down: true }, at);
            self.frame();
        }
        assert!(self.event(MouseKind::LeftUp, to));
        self.frame();
    }

    fn hold(&self, hold: Hold) -> Area {
        self.hits.holds.iter().find(|h| h.0 == hold).unwrap().1
    }

    fn own(&self) -> &Settings {
        &self.g.wanted.keep.own
    }

    fn icons(&self) -> Vec<String> {
        icons(&self.g.list, &self.g.wanted).into_iter().map(|i| i.0).collect()
    }
}

fn boxed(done: Done) -> Box<Files> {
    match done {
        Done::Files(files) => files,
        other => panic!("{other:?}"),
    }
}

#[test]
fn everything_in_the_settings_does_what_it_says() {
    for look in [PAPER, CHALK] {
        let mut d = Desk::new(look);
        d.act(Action::Settings);
        assert!(d.hits.panel.is_some() && d.hits.escapes());
        for to in [Tab::Compass, Tab::General, Tab::Full, Tab::Minimap] {
            let tabs =
                |d: &Desk| [Tab::General, Tab::Full, Tab::Minimap, Tab::Compass].map(|tab| d.button(Action::Tab(tab)));
            let before = tabs(&d);
            d.press(Action::Tab(to));
            assert_eq!(tabs(&d), before, "they stay under the mouse");
            let panel = d.hits.panel.unwrap();
            let rows = d.hits.buttons.iter().filter(|b| panel.has(b.area.middle)).map(|b| b.area);
            let below = |a: Area| panel.middle[1] + panel.half[1] - a.middle[1] - a.half[1];
            let last = rows.filter(|a| a.half != panel.half).map(below).fold(f32::INFINITY, f32::min);
            assert!((4.0..20.0).contains(&last), "{to:?}: the last row is {last} from the lower edge");
        }
        for (_, part) in Part::ALL {
            let shows = |d: &Desk| d.own().shows[part as usize];
            assert_eq!(shows(&d), None);
            d.press(Action::TogglePart(part));
            let on = shows(&d).unwrap();
            d.press(Action::TogglePart(part));
            assert_eq!(shows(&d), Some(!on), "as in this theme again, but the next one may have it the other way");
        }
        d.press(Action::ToggleShape);
        let square = look == PAPER;
        let of = if square { Choice::default() } else { choice("chalk/chalk") };
        assert_eq!(d.own().buttons[&of].shape, Some(if square { Shape::Square } else { Shape::Circle }));
        d.press(Action::ToggleShape);
        assert!(d.own().buttons.is_empty(), "the shape is the theme's");
        let size = |d: &Desk| d.own().stands[Widget::Minimap].size;
        d.press(Action::Size(true));
        assert_eq!(size(&d), Some(if square { 270.0 } else { 330.0 }));
        d.press(Action::Size(false));
        let compass = |d: &Desk| (d.own().stands[Widget::Compass].size, d.own().stands[Widget::Compass].high);
        let [wide, high] = if square { [808.0, 30.0] } else { [1000.0, 44.0] };
        d.press(Action::Tab(Tab::Compass));
        d.press(Action::Wide(true));
        d.press(Action::High(false));
        assert_eq!(compass(&d), (Some(if square { 820.0 } else { wide + 20.0 }), Some(high - 2.0)));
        for (tab, does) in [
            (Tab::Minimap, Action::ToggleLock),
            (Tab::Minimap, Action::ToggleOver),
            (Tab::Minimap, Action::ToggleFade),
            (Tab::Compass, Action::ToggleByHeight),
            (Tab::Compass, Action::ToggleByDistance),
            (Tab::Compass, Action::ToggleHideCompass),
            (Tab::Minimap, Action::ToggleLayer(ViewKind::Minimap, Layer::Shops)),
            (Tab::Full, Action::ToggleLayer(ViewKind::Full, Layer::Shops)),
            (Tab::Full, Action::ToggleMaximized),
            (Tab::General, Action::ToggleWidget(Widget::Compass)),
            (Tab::General, Action::ToggleWidget(Widget::Minimap)),
            (Tab::General, Action::TogglePaper),
            (Tab::General, Action::ToggleContinuity),
            (Tab::General, Action::ToggleCone),
        ] {
            d.press(Action::Tab(tab));
            let before = d.own().clone();
            d.press(does);
            assert_ne!(*d.own(), before, "{does:?}");
            d.press(does);
            assert_eq!(*d.own(), before);
        }
        // The three ways to turn go round, forward and back, and the cone has two starts.
        d.press(Action::Tab(Tab::Minimap));
        let first = if look == PAPER { 1 } else { 0 };
        let ways = |n: usize| [Turning::North, Turning::You, Turning::Camera][(first + n) % 3];
        for n in [1, 2, 3, 2, 1, 0] {
            d.press(Action::Turn(Some(ways(n))));
            assert_eq!(d.own().turns, (n % 3 != 0).then_some(ways(n)));
        }
        d.press(Action::Tab(Tab::General));
        for (from, kept) in [(ConeFrom::You, Some(ConeFrom::You)), (ConeFrom::Camera, None)] {
            d.press(Action::ConeFrom(from));
            assert_eq!(d.own().cone_from, kept);
        }
        // Beside the buttons, and with the right button or the wheel, nothing goes through to the game.
        let panel = d.hits.panel.unwrap();
        assert!(d.click([panel.middle[0], panel.middle[1] - panel.half[1] + 3.0]));
        for kind in [MouseKind::RightDown, MouseKind::RightUp, MouseKind::Wheel(120)] {
            assert!(d.event(kind, panel.middle));
        }
        d.did.clear();
        d.press(Action::Settings);
        assert!(d.hits.panel.is_none() && !d.click(panel.middle));
    }
}

/// What shows of the minimap, the full map and the compass.
fn seen(d: &Desk) -> [bool; 3] {
    let map = d.g.renderer.view(&d.g.list).is_some();
    let full = d.hits.full != Full::Hidden;
    [map && !full, full, d.icons().iter().any(|name| name == "compass-notch")]
}

const ALONE: [(Tab, [bool; 3]); 3] =
    [(Tab::Full, [false, true, false]), (Tab::Minimap, [true, false, false]), (Tab::Compass, [false, false, true])];

/// With each of the minimap and the compass on and off: a tab shows its widget alone, whatever the player has, and "General" all as
/// the player has it. Nothing of this is kept, and however the settings end, all is as before.
#[test]
fn a_tab_shows_its_widget_alone_and_changes_nothing() {
    type End = (&'static str, fn(&mut Desk));
    let ends: [End; 7] = [
        ("settings", |d| d.act(Action::Settings)),
        ("the cross", |d| {
            // The one of the window, not that of the full map.
            let panel = d.hits.panel.unwrap();
            let cross = d.hits.buttons.iter().rfind(|b| b.does == Action::Settings && panel.has(b.area.middle));
            let at = cross.unwrap().area.middle;
            assert!(d.click(at));
        }),
        ("escape", |d| d.act(Action::Escape)),
        ("general", |d| d.press(Action::Tab(Tab::General))),
        ("a menu of the game", |d| {
            d.now.menu_open = true;
            d.wait();
            d.now.menu_open = false;
        }),
        ("a zone", |d| {
            d.now.visible = false;
            d.wait();
            d.now.visible = true;
        }),
        ("the full map, opened and closed", |d| {
            d.act(Action::ToggleFull);
            d.wait();
            d.act(Action::CloseFull);
        }),
    ];
    for [minimap, compass] in [[true, false], [true, true], [false, false], [false, true]] {
        for (tab, alone) in ALONE {
            for (how, end) in ends {
                let mut d = Desk::new(PAPER);
                if !minimap {
                    d.act(Action::ToggleWidget(Widget::Minimap));
                }
                if compass {
                    d.act(Action::ToggleWidget(Widget::Compass));
                }
                d.wait();
                let (own, before) = (d.own().clone(), seen(&d));
                let say = format!("minimap {minimap}, compass {compass}, {tab:?}, then {how}");
                assert_eq!(before, [minimap, false, compass], "{say}");
                d.act(Action::Settings);
                d.wait();
                assert_eq!(seen(&d), before, "{say}: \"General\" is as the player has it");
                d.press(Action::Tab(tab));
                d.wait();
                assert_eq!(seen(&d), alone, "{say}");
                assert_eq!(*d.own(), own, "{say}: nothing is kept that a crash could leave behind");
                end(&mut d);
                d.wait();
                assert_eq!(seen(&d), before, "{say}");
                assert_eq!(*d.own(), own, "{say}");
            }
        }
    }
}

/// The full map that was open comes back with "General", and a click on its own button or key does what it says.
#[test]
fn an_open_full_map_is_open_again_after_the_tabs() {
    for tab in [Tab::Minimap, Tab::Compass, Tab::Full] {
        let mut d = Desk::new(PAPER);
        d.act(Action::ToggleFull);
        d.act(Action::Settings);
        d.press(Action::Tab(tab));
        d.wait();
        assert_eq!(seen(&d), ALONE.iter().find(|a| a.0 == tab).unwrap().1);
        d.act(Action::Settings);
        d.wait();
        assert_eq!(seen(&d), [false, true, false], "{tab:?}");
    }
    // It shows in its tab and the key for it is pressed: it goes, and does not stay open behind the minimap.
    let mut d = Desk::new(PAPER);
    d.act(Action::Settings);
    d.press(Action::Tab(Tab::Full));
    d.wait();
    d.act(Action::ToggleFull);
    d.wait();
    assert_eq!(seen(&d), [true, false, false]);
    // And from the tab of the minimap it opens.
    d.act(Action::Settings);
    d.press(Action::Tab(Tab::Minimap));
    d.act(Action::ToggleFull);
    d.wait();
    assert_eq!(seen(&d), [false, true, false]);
}

/// The full map shows only because its tab is open. Who works with it there keeps it, when that ends the settings.
#[test]
fn work_on_the_full_map_of_the_tab_keeps_it() {
    let pin = |d: &Desk| d.g.worker.pins().len();
    type Work = (&'static str, fn(&mut Desk));
    let works: [Work; 5] = [
        ("region", |d| d.act(Action::List(Choose::Region))),
        ("map", |d| d.act(Action::List(Choose::Map))),
        ("add a pin", |d| d.act(Action::AddPin([300.0, 300.0]))),
        ("edit a pin", |d| {
            // By its number, which is one of the first.
            let found = (0..9).any(|pin| {
                d.act(Action::EditPin(pin));
                d.button(Action::PinDone).is_some()
            });
            assert!(found);
        }),
        ("pin it", |d| {
            d.press(Action::TogglePin);
            d.act(Action::Settings);
        }),
    ];
    for (what, work) in works {
        let mut d = Desk::new(PAPER);
        if what == "edit a pin" {
            d.act(Action::ToggleFull);
            d.wait();
            d.act(Action::AddPin([300.0, 300.0]));
            d.act(Action::PinDone);
            d.act(Action::ToggleFull);
            d.wait();
        }
        let before = pin(&d);
        d.act(Action::Settings);
        d.press(Action::Tab(Tab::Full));
        d.wait();
        work(&mut d);
        d.wait();
        assert_eq!(seen(&d), [false, true, false], "{what}");
        assert!(d.hits.panel.is_none() || what.contains("a pin"), "{what}");
        match what {
            "region" | "map" => assert!(!d.hits.choices.is_empty(), "{what}"),
            "pin it" => assert!(d.own().maximized.is_none()),
            _ => assert!(d.button(Action::PinDone).is_some(), "{what}: its window is open"),
        }
        assert_eq!(pin(&d), before + usize::from(what == "add a pin"), "{what}");
    }
}

/// A menu of the game ends the settings, and what was open on the full map of their tab goes in the same frame.
#[test]
fn a_menu_of_the_game_ends_all_on_the_full_map_of_the_tab() {
    for pinned in [false, true] {
        let mut d = Desk::new(PAPER);
        d.act(Action::Settings);
        d.press(Action::Tab(Tab::Full));
        d.wait();
        if pinned {
            d.press(Action::TogglePin);
        }
        d.act(Action::OpenMenu([900.0, 600.0]));
        assert!(d.hits.menu.is_some());
        d.now.menu_open = true;
        d.frame();
        assert_eq!((d.hits.panel.is_some(), d.hits.full != Full::Hidden), (false, pinned));
        d.wait();
        d.now.menu_open = false;
        d.wait();
        assert_eq!(seen(&d), [!pinned, pinned, false], "only a pinned one stays");
    }
}

/// The eyes on the page "General" are the switches of the minimap and the compass, and the only ones. The full map has none.
#[test]
fn the_eyes_switch_the_minimap_and_the_compass() {
    let mut d = Desk::new(PAPER);
    d.act(Action::Settings);
    d.wait();
    for (widget, shown) in [(Widget::Compass, [true, false, true]), (Widget::Minimap, [false, false, true])] {
        d.press(Action::ToggleWidget(widget));
        d.wait();
        assert_eq!(seen(&d), shown);
        assert_eq!(d.own().on[widget], Some(widget == Widget::Compass));
    }
    assert!(d.button(Action::ToggleWidget(Widget::Fullmap)).is_none());
    // Left of the picture of the row, one below the other.
    let eyes = [Widget::Minimap, Widget::Compass].map(|w| d.button(Action::ToggleWidget(w)).unwrap());
    let arrow = d.button(Action::NextTheme(Some(Widget::Minimap), false)).unwrap();
    assert!(eyes[0][0] == eyes[1][0] && eyes[0][0] < arrow[0] && eyes[0][1] == arrow[1]);
    for tab in [Tab::Full, Tab::Minimap, Tab::Compass] {
        d.press(Action::Tab(tab));
        for widget in Widget::ALL {
            assert!(d.button(Action::ToggleWidget(widget)).is_none(), "{tab:?} has a second switch for {widget:?}");
        }
    }
}

/// "Move and resize" on the page of a widget that is off: it can be moved all the same, and is off again after that.
#[test]
fn the_edit_mode_shows_the_widget_that_it_was_opened_for() {
    let mut d = Desk::new(PAPER);
    d.act(Action::Settings);
    d.press(Action::Tab(Tab::Compass));
    d.wait();
    d.press(Action::Edit);
    d.wait();
    assert_eq!(seen(&d), [true, false, true]);
    let middle = d.hold(Hold::Move(Widget::Compass)).middle;
    d.drag(middle, [middle[0], middle[1] + 300.0]);
    assert!(d.own().stands[Widget::Compass].place.is_some() && d.own().on[Widget::Compass].is_none());
    d.act(Action::Edit);
    d.wait();
    assert_eq!(seen(&d), [true, false, false]);
}

/// On every screen, over the minimap and over the full map: all of a tab is on the screen, no button is under another, and each
/// is large enough to be hit.
#[test]
fn every_setting_can_be_reached_on_every_screen() {
    let screens = [[640, 480], [800, 600], [1024, 768], [1280, 720], [1920, 1080], [2560, 1080], [3840, 2160]];
    for look in [PAPER, CHALK] {
        for (screen, full) in screens.into_iter().flat_map(|s| [(s, false), (s, true)]) {
            let mut d = Desk::new(look);
            d.g.screen = screen;
            d.wait();
            if full {
                d.act(Action::ToggleFull);
                d.wait();
            }
            d.act(Action::Settings);
            for tab in [Tab::General, Tab::Full, Tab::Minimap, Tab::Compass] {
                let say = format!("{tab:?} on {screen:?}, full map {full}");
                d.press(Action::Tab(tab));
                let panel = d.hits.panel.unwrap();
                let edge = |a: &Area, n: usize| [a.middle[n] - a.half[n], a.middle[n] + a.half[n]];
                let from = d.hits.buttons.iter().rposition(|b| b.does == Action::Nothing).unwrap();
                let rows: Vec<Area> = d.hits.buttons[from + 1..].iter().map(|b| b.area).collect();
                assert!(rows.len() > 10, "{say}");
                for (i, a) in rows.iter().enumerate() {
                    for n in [0, 1] {
                        let ([low, high], [least, most]) = (edge(a, n), edge(&panel, n));
                        assert!(
                            low >= least && high <= most && least >= 0.0 && most <= screen[n] as f32,
                            "{say}: {a:?}"
                        );
                        assert!(high - low >= 8.0, "{say}: {a:?}");
                    }
                    let apart =
                        |b: &Area| (0..2).any(|n| edge(a, n)[1] <= edge(b, n)[0] || edge(b, n)[1] <= edge(a, n)[0]);
                    // The cross of the title is as high as its picture, whatever a row has.
                    assert!(i == 0 || rows[i + 1..].iter().all(apart), "{say}: something is under {a:?}");
                }
            }
        }
    }
}

/// It belongs to the player: not to a theme, nor to whether our own compass or anything of ours shows.
#[test]
fn the_games_compass_is_hidden_only_when_the_player_says_so() {
    let mut d = Desk::new(PAPER);
    assert!(!d.g.core.hides_compass());
    d.act(Action::ToggleHideCompass);
    assert!(d.g.core.hides_compass() && d.own().hides_compass == Some(true));
    let said = d.g.core.chat().unwrap();
    assert!(said.contains("\"Clock\"") && said.contains("\"Minimap\""), "{said}");
    assert!(!said.contains("\"Position\"") && !said.contains("\"General\""), "these are on already: {said}");
    assert_eq!(d.own().shows[Part::Clock as usize], None, "ours is not switched on for them");
    for a in [Action::ToggleWidget(Widget::Compass), Action::ToggleWidget(Widget::Minimap), Action::Show(false)] {
        d.act(a);
        assert!(d.g.core.hides_compass(), "{a:?}");
    }
    d.act(Action::ToggleHideCompass);
    assert!(!d.g.core.hides_compass() && *d.own() != Settings::default());
    d.act(Action::ToggleHideCompass);
    assert_eq!(d.g.core.chat(), None, "it is said once");

    // With our clock on there is nothing to say.
    let mut d = Desk::new(PAPER);
    d.act(Action::TogglePart(Part::Clock));
    d.act(Action::ToggleHideCompass);
    assert!(d.g.core.hides_compass() && d.g.core.chat().is_none());
    // It is on, but on a minimap that is not there.
    d.act(Action::ToggleHideCompass);
    d.act(Action::ToggleWidget(Widget::Minimap));
    d.act(Action::ToggleHideCompass);
    let said = d.g.core.chat().unwrap();
    assert!(said.contains("\"General\"") && !said.contains("\"Clock\""), "{said}");
    // Another character comes, whose settings are not there yet.
    d.now.me = Name::new("Other");
    d.frame();
    assert!(!d.g.core.hides_compass());
}

#[test]
fn a_compass_that_cannot_be_hidden() {
    let mut d = Desk::new(PAPER);
    let row = |d: &Desk| d.button(Action::ToggleHideCompass).is_some();
    d.act(Action::Settings);
    d.press(Action::Tab(Tab::Compass));
    assert!(row(&d));
    d.g.core.can_hide_compass(false);
    d.frame();
    assert!(!row(&d));
    d.act(Action::ToggleHideCompass);
    assert!(d.g.core.chat().is_some() && d.own().hides_compass.is_none());
    // What the player chose stays for later, and they can still take it back.
    d.g.core.can_hide_compass(true);
    d.act(Action::ToggleHideCompass);
    d.g.core.can_hide_compass(false);
    d.frame();
    assert!(d.own().hides_compass == Some(true) && d.g.core.hides_compass());
    d.act(Action::ToggleHideCompass);
    assert_eq!(d.own().hides_compass, None);
}

#[test]
fn the_edit_mode_moves_and_resizes_with_the_mouse_alone() {
    let mut d = Desk::new(PAPER);
    assert!(d.hits.holds.is_empty(), "the minimap cannot be moved by accident");
    d.act(Action::Settings);
    d.press(Action::Edit);
    assert!(d.hits.panel.is_some() && d.icons().contains(&"handle".into()), "it shows that it is on");
    d.drag(MIDDLE, [1000.0, 600.0]);
    let map = d.hold(MOVE);
    assert!((map.middle[0] - 1000.0).abs() <= 2.0 && (map.middle[1] - 600.0).abs() <= 2.0, "{map:?}");
    let corner = d.hold(Hold::Corner(Widget::Minimap, true, true)).middle;
    d.drag(corner, [corner[0] + 40.0, corner[1] + 40.0]);
    assert_eq!(d.own().stands[Widget::Minimap].size, Some(300.0));
    let zoom = d.hold(Hold::Part(Part::ZoomIn)).middle;
    d.drag(zoom, d.hold(MOVE).middle);
    let moved: &Moved = &d.own().buttons[&Choice::default()];
    assert!(moved.at[Part::ZoomIn as usize].is_some());
    // A drag with the right button is the camera's.
    let map = d.hold(MOVE).middle;
    assert!(!d.event(MouseKind::RightDown, map) && !d.event(MouseKind::RightUp, map));
    d.press(Action::Undo);
    assert_eq!(*d.own(), Settings::default());
    d.drag(MIDDLE, [1000.0, 600.0]);
    d.press(Action::Edit);
    assert!(d.hits.holds.is_empty() && d.hits.panel.is_none() && d.own().stands[Widget::Minimap].place.is_some());
    assert!(!d.click([1000.0, 600.0]), "locked: the map lets clicks through");
}

const ON: Rect = Rect { x: 0.0, y: 0.0, w: SCREEN[0] as f32, h: SCREEN[1] as f32 };

/// Where the four handles can be grabbed, from the middle of the widget. What is on the screen of them is drawn just there.
fn handles(d: &Desk, widget: Widget) -> [[f32; 2]; 4] {
    let drawn: Vec<_> = icons(&d.g.list, &d.g.wanted).into_iter().filter(|i| i.0 == "handle").map(|i| i.1).collect();
    let middle = d.hold(Hold::Move(widget)).middle;
    [(false, false), (true, false), (true, true), (false, true)].map(|(right, below)| {
        let at = d.hold(Hold::Corner(widget, right, below)).middle;
        let seen = Rect { x: at[0], y: at[1], w: 0.0, h: 0.0 }.grown(11.0).and(ON);
        let there = |i: &[f32; 2]| (i[0] - seen.middle()[0]).hypot(i[1] - seen.middle()[1]) < 1.0;
        // One that only touches the edge of the screen has a picture with no width.
        if at.iter().zip([ON.w, ON.h]).any(|(at, end)| *at == end + 11.0 || *at == -11.0) {
            return [at[0] - middle[0], at[1] - middle[1]];
        }
        assert_eq!(drawn.iter().any(there), seen.w * seen.h > 0.0, "{widget:?} {at:?}: {drawn:?}");
        [at[0] - middle[0], at[1] - middle[1]]
    })
}

#[test]
fn the_handles_go_off_the_screen_with_what_they_are_on() {
    for widget in [Widget::Minimap, Widget::Compass] {
        let mut d = Desk::new(PAPER);
        if widget == Widget::Compass {
            d.act(Action::ToggleWidget(widget));
        }
        d.act(Action::Edit);
        let middle = |d: &Desk| d.hold(Hold::Move(widget)).middle;
        // Away from the window in the middle, with room on all sides.
        d.drag(middle(&d), [600.0, 800.0]);
        let free = handles(&d, widget);
        for to in [[1919.0, 800.0], [0.0, 800.0], [600.0, 0.0], [600.0, 1079.0], [1919.0, 0.0], [0.0, 1079.0]] {
            d.drag(middle(&d), to);
            assert_eq!(handles(&d, widget), free, "{widget:?} at {to:?}");
            let at = middle(&d);
            let on = |h: &[f32; 2]| ON.has([at[0] + h[0], at[1] + h[1]]);
            assert!(ON.has(at) && free.iter().any(on), "{widget:?} is lost at {to:?}");
            assert!(!free.iter().all(on), "{widget:?} is not at the edge: {to:?}");
            d.drag(at, [600.0, 800.0]);
            assert_eq!(handles(&d, widget), free, "{widget:?} back from {to:?}");
        }
    }
}

/// The settings, the edit mode in the middle of a drag, the menu of the layers: whatever ends them, the game has its mouse and
/// its keys back.
#[test]
fn nothing_keeps_the_mouse_when_it_ends() {
    let clock = PAPER.replace("layers = { at = 270, show = false }", "layers = 270");
    type Step = (&'static str, fn(&mut Desk));
    let opens: [Step; 4] = [
        ("settings", |d| d.act(Action::Settings)),
        ("edit", |d| d.act(Action::Edit)),
        ("drag", |d| {
            d.act(Action::Edit);
            assert!(d.event(MouseKind::LeftDown, MIDDLE));
            d.event(MouseKind::Move { down: true }, [1500.0, 500.0]);
            d.frame();
        }),
        ("layers", |d| d.press(Action::OpenLayers)),
    ];
    let ends: [Step; 8] = [
        ("zone", |d| d.now.visible = false),
        ("menu", |d| d.now.menu_open = true),
        ("hide", |d| d.act(Action::Show(false))),
        ("escape", |d| d.act(Action::Escape)),
        ("full map", |d| {
            d.act(Action::ToggleFull);
            d.act(Action::CloseFull);
        }),
        ("another character", |d| d.now.me = Name::new("Other")),
        ("reset", |d| {
            d.act(Action::Reset);
            d.act(Action::Escape);
        }),
        ("no screen", |d| d.g.screen = [0, 0]),
    ];
    for (what, open) in opens {
        for (how, end) in ends {
            let mut d = Desk::new(&clock);
            open(&mut d);
            assert!(d.hits.escapes(), "{what} is open");
            d.frame();
            end(&mut d);
            d.frame();
            d.frame();
            let say = format!("{what}, then {how}");
            assert!(d.hits.panel.is_none() && d.hits.menu.is_none() && d.hits.holds.is_empty(), "{say}");
            assert!(!d.hits.escapes() && d.hits.full == Full::Hidden, "{say}");
            if what == "drag" {
                assert!(d.event(MouseKind::LeftUp, EMPTY), "{say}: the release belongs to the press");
            }
            for at in [EMPTY, [960.0, 540.0], MIDDLE, [1500.0, 300.0]] {
                assert!(!d.click(at), "{say}: a click at {at:?}");
                assert!(!d.event(MouseKind::RightDown, at) && !d.event(MouseKind::RightUp, at), "{say}");
                assert!(!d.event(MouseKind::Wheel(120), at), "{say}");
            }
            // Nothing of a drag that was cut off comes back later.
            let own = d.own().clone();
            (d.now.visible, d.now.menu_open, d.g.screen) = (true, false, SCREEN);
            d.act(Action::Show(true));
            d.event(MouseKind::Move { down: false }, [400.0, 400.0]);
            d.frame();
            assert_eq!(*d.own(), own, "{say}");
        }
    }
}

/// The command for them is typed in the game's chat line, which counts as a menu.
#[test]
fn they_open_while_the_command_is_typed() {
    for open in [Action::Settings, Action::Edit] {
        let mut d = Desk::new(PAPER);
        d.now.menu_open = true;
        d.act(open);
        d.frame();
        d.now.menu_open = false;
        d.frame();
        assert!(d.hits.panel.is_some(), "{open:?}");
        d.now.menu_open = true;
        d.frame();
        assert!(d.hits.panel.is_none(), "{open:?} makes room for a menu of the game");
    }
}

#[test]
fn it_fades_without_the_mouse_and_is_whole_under_it() {
    let mut d = Desk::new(&PAPER.replace("fades = false", "fades = true"));
    let strongest = |d: &Desk| d.g.list.vertices.iter().map(|v| v.color >> 24).max().unwrap();
    d.now.mouse = Some(EMPTY);
    d.wait();
    assert_eq!(strongest(&d), 128);
    d.now.mouse = Some(MIDDLE);
    d.wait();
    assert_eq!(strongest(&d), 255);
    d.now.mouse = Some(EMPTY);
    d.act(Action::Edit);
    d.wait();
    assert_eq!(strongest(&d), 255, "all of it shows while it is moved");
}

#[test]
fn each_kind_of_zone_has_its_own_zoom() {
    let mut d = Desk::new(&PAPER.replace("turns = true", "turns = false"));
    // Pixels for a unit of the map, on the screen itself.
    let zoom = |d: &mut Desk| {
        d.wait();
        d.g.renderer.view(&d.g.list).unwrap().2
    };
    assert!((zoom(&mut d) - 2.0).abs() < 0.01);
    (0..4).for_each(|_| d.act(Action::ZoomIn));
    let near = zoom(&mut d);
    let mine = d.own().zoom;
    assert!(mine[2].is_some_and(|z| z > 2.0) && mine[3].is_none(), "zone 9 is a dungeon: {mine:?}");
    d.now.zone = 10;
    assert!((zoom(&mut d) - 2.0).abs() < 0.01, "a city is as at the start");
    (0..2).for_each(|_| d.act(Action::ZoomOut));
    let both = d.own().zoom;
    assert!(both[2] == mine[2] && both[0].is_some_and(|z| z < 2.0), "{both:?}");
    d.now.zone = 9;
    assert!((zoom(&mut d) - near).abs() < 0.01 && near > 2.5, "{near}");
}

/// From the start on each step is as large as the next, eight of them until it is as close as the full map.
#[test]
fn the_minimap_comes_as_close_as_the_full_map() {
    let mut d = Desk::new(PAPER);
    for step in 0..10 {
        d.wait();
        let zoom = d.g.renderer.view(&d.g.list).unwrap().2;
        assert!((zoom / 2.0f32.powf(1.0 + step.min(8) as f32 / 2.0) - 1.0).abs() < 0.01, "{step}: {zoom}");
        d.act(Action::ZoomIn);
    }
}

/// While Spalose saves, the old theme stays until the new one is whole, and there is no frame without a map.
#[test]
fn another_theme_comes_without_a_hole() {
    let mut d = Desk::new(PAPER);
    d.g.slow = 7;
    for (n, look) in [CHALK, PAPER, CHALK].into_iter().enumerate() {
        let mut files = boxed(files(look));
        files.worn.iter_mut().for_each(|(_, worn)| worn.pictures = n as u32 + 2);
        d.g.core.done(Done::Files(files));
        let mut seen = Vec::new();
        for _ in 0..90 {
            d.frame();
            assert!(d.g.list.vertices.len() > 60, "a frame without the map");
            seen.push(d.hits.buttons.len());
        }
        let count = if look == CHALK { 6 } else { 5 };
        assert_eq!(*seen.last().unwrap(), count, "{seen:?}");
    }
}

/// Two widgets with the same look have one texture. When one of them gets another look both change at once, as each knows where
/// its pictures are on its own.
#[test]
fn one_sheet_becomes_two_and_one_again() {
    let mut d = Desk::new(PAPER);
    let empty = |d: &Desk| d.g.wanted.art[Widget::Fullmap].items.is_empty();
    assert!(empty(&d));
    d.g.slow = 5;
    for (n, (minimap, fullmap)) in
        [(PAPER, CHALK), (CHALK, CHALK), (CHALK, PAPER), (PAPER, PAPER)].into_iter().enumerate()
    {
        let mut new = read(minimap, fullmap);
        let pictures = PerWidget::new(|w| if [minimap, fullmap, fullmap][w as usize] == PAPER { 1 } else { 2 });
        new.worn.iter_mut().for_each(|(w, worn)| worn.pictures = pictures[w]);
        d.g.core.done(Done::Files(Box::new(new)));
        let mut sheets = Vec::new();
        for _ in 0..90 {
            d.frame();
            assert!(d.g.list.vertices.len() > 60, "a frame without the map");
            sheets.push(Widget::MAPS.map(|w| d.g.renderer.came.contains(&Tex::Sheet(w))));
        }
        assert_eq!(empty(&d), n % 2 == 1);
        sheets.retain(|s| *s != [false; 2]);
        assert!(sheets.iter().all(|s| *s == [true; 2]) && sheets.len() == 1, "{n}: {sheets:?}");
    }
}

/// Nothing is missing then, and the old pictures stay until both are there.
#[test]
fn what_does_not_fit_on_one_sheet_for_both_gets_two() {
    let mut d = Desk::new(PAPER);
    let of = |d: &Desk, w| d.g.wanted.art[w].items.iter().filter(|art| **art != Art::None).count();
    let [full, both] = [Widget::Fullmap, Widget::Minimap].map(|w| of(&d, w));
    assert_eq!(full, 0);
    d.g.worker.room = both - 1;
    // The same in larger.
    let larger = PAPER.replace("buttons = 30", "buttons = 34");
    assert_ne!(larger, PAPER);
    d.g.core.done(files(&larger));
    let mut sheets = Vec::new();
    for _ in 0..90 {
        d.frame();
        assert!(d.g.list.vertices.len() > 60, "a frame without the map");
        sheets.push(Widget::MAPS.map(|w| d.g.renderer.came.contains(&Tex::Sheet(w))));
    }
    sheets.retain(|s| *s != [false; 2]);
    assert_eq!(sheets, [[true; 2]]);
    assert!(Widget::MAPS.iter().all(|w| (1..both).contains(&of(&d, *w)) && !d.g.wanted.art[*w].joined));
    // It stays so, and is asked for only once.
    let version = d.g.wanted.art[Widget::Minimap].version;
    d.wait();
    assert_eq!(d.g.wanted.art[Widget::Minimap].version, version);
    // Others that fit are together again.
    d.g.worker.room = 0;
    d.g.core.done(files(PAPER));
    d.wait();
    assert_eq!([Widget::Fullmap, Widget::Minimap].map(|w| of(&d, w)), [0, both]);
}

/// Such as one that only moves something.
#[test]
fn a_theme_that_needs_no_other_pictures_counts_too() {
    let mut d = Desk::new(PAPER);
    d.act(Action::ToggleFull);
    d.wait();
    let window = |d: &Desk| d.hits.ours.unwrap().half;
    let (before, version) = (window(&d), d.g.wanted.art[Widget::Minimap].version);
    d.g.core.done(Done::Files(Box::new(read(PAPER, &PAPER.replace("margin = 43", "margin = 90")))));
    d.wait();
    assert_eq!(d.g.wanted.art[Widget::Minimap].version, version);
    assert!(window(&d)[0] < before[0] && window(&d)[1] < before[1]);
}

#[test]
fn nothing_shows_and_nothing_is_kept_before_the_settings_are_known() {
    let mut core = Core::new();
    let mut list = Default::default();
    let me = Name::new("Tester");
    let now = Snapshot { me, ..snapshot(1, 0.0, 0.0, 0.0) };
    let mut frame = |core: &mut Core, now: &Snapshot| {
        core.frame(1.0, SCREEN, now, &mut list);
        list.vertices.len()
    };
    assert_eq!(frame(&mut core, &now), 0);
    core.done(files(PAPER));
    core.done(index());
    core.act(Action::ToggleLock);
    core.act(Action::Reset);
    core.act(Action::Settings);
    assert_eq!(frame(&mut core, &now), 0);
    let wanted = core.wanted().unwrap();
    assert_eq!((wanted.me, wanted.keep.version), (me, 0), "there is nothing to write over a file that nobody has read");

    // Now they come, and count at once.
    let mut read = boxed(files(PAPER));
    read.own = Some((me, Settings { locked: Some(false), ..Default::default() }));
    core.done(Done::Files(read));
    frame(&mut core, &now);
    core.act(Action::Size(true));
    let keep = core.wanted().unwrap().keep;
    assert_eq!((keep.who, keep.own.locked, keep.own.stands[Widget::Minimap].size), (me, Some(false), Some(270.0)));

    // Another character: nothing of this one is written down for them.
    let other = Snapshot { me: Name::new("Other"), ..now };
    frame(&mut core, &other);
    core.act(Action::Size(true));
    let keep = core.wanted().unwrap().keep;
    assert_eq!((keep.who, keep.own.stands[Widget::Minimap].size), (me, Some(270.0)));
}

#[test]
fn what_counts_for_all_characters_goes_under_what_is_of_one() {
    let mut d = Desk::new(PAPER);
    d.act(Action::Size(true));
    d.act(Action::Watch(Name::new("Lizzy"), true));
    d.act(Action::Share);
    let keep = d.g.wanted.keep.clone();
    assert_eq!((keep.shared.stands[Widget::Minimap].size, keep.own.stands[Widget::Minimap].size), (Some(270.0), None));
    assert!(keep.shared.watched.is_none() && keep.own.watched.is_some(), "whom somebody watches stays theirs");
    d.act(Action::Size(false));
    assert_eq!(d.own().stands[Widget::Minimap].size, Some(260.0), "the theme's own size is a change now");
    d.act(Action::Reset);
    let keep = d.g.wanted.keep.clone();
    assert_eq!(
        (keep.shared.stands[Widget::Minimap].size, &keep.own, keep.resets),
        (Some(270.0), &Settings::default(), 1)
    );
    d.act(Action::ResetAll);
    assert_eq!(d.g.wanted.keep.shared, Settings::default());
}

/// A pack in its place in the list.
fn pack(name: &str, has: [bool; 3]) -> Pack {
    let (package, pack) = name.split_once('/').unwrap();
    Pack { package: Name::new(package), name: Name::new(pack), has: PerWidget::new(|w| has[w as usize]) }
}

fn theme(d: &Desk, widget: Widget) -> Option<String> {
    d.own().themes[widget].map(|of| of.to_string())
}

#[test]
fn a_theme_is_chosen_by_name_for_one_widget_or_for_all() {
    let mut d = Desk::new(PAPER);
    let mut more = boxed(files(PAPER));
    let packs = [
        pack("paper/paper", [true; 3]),
        pack("Chalk/chalk", [true; 3]),
        pack("moon/night", [true, false, false]),
        pack("moon/paper", [true, true, false]),
    ];
    more.packs = Arc::new(packs);
    d.g.core.done(Done::Files(more));
    let all = |d: &Desk| Widget::ALL.map(|w| theme(d, w));
    let one = |name: &str| Some(name.to_string());
    d.act(Action::UseTheme(None, None, Name::new("CHALK")));
    assert_eq!(all(&d), ["chalk/chalk"; 3].map(one));
    d.act(Action::UseTheme(Some(Widget::Fullmap), Some(Name::new("Moon")), Name::new("paper")));
    assert_eq!(all(&d), ["chalk/chalk", "moon/paper", "chalk/chalk"].map(one));
    assert_eq!(d.g.core.chat(), None);
    // One that has nothing for the full map and the compass leaves them as they are.
    d.act(Action::UseTheme(None, None, Name::new("night")));
    assert_eq!(all(&d), ["moon/night", "moon/paper", "chalk/chalk"].map(one));
    d.act(Action::UseTheme(None, Some(Name::new("paper")), Name::new("paper")));
    assert_eq!(all(&d), [const { None }; 3], "ours is what there is without a choice");
    d.g.core.chat();
    // Nothing changes for a name that nobody has, that two have, or that has no theme for this widget.
    for (widget, name, says) in [
        (None, "chalc", "\"chalc\""),
        (None, "paper", "moon/paper"),
        (Some(Widget::Fullmap), "night", "full map"),
        (Some(Widget::Compass), "night", "compass"),
    ] {
        d.act(Action::UseTheme(widget, None, Name::new(name)));
        let said = d.g.core.chat().unwrap_or_default();
        assert!(said.contains(says), "{name}: {said}");
        assert_eq!(all(&d), [const { None }; 3]);
    }
}

#[test]
fn the_pickers_go_through_all_that_a_widget_can_have() {
    let mut d = Desk::new(PAPER);
    let mut more = boxed(files(PAPER));
    more.packs = Arc::new([
        pack("paper/paper", [true; 3]),
        pack("a/minimap-only", [true, false, false]),
        pack("b/two", [true, true, false]),
    ]);
    d.g.core.done(Done::Files(more.clone()));
    d.act(Action::Settings);
    let mut seen = |does: Action, of: Widget| {
        (0..3)
            .map(|_| {
                d.press(does);
                // As the tile thread does, which reads it and says what there is now.
                let mut files = more.clone();
                files.worn =
                    PerWidget::new(|w| Worn { of: d.own().themes[w].unwrap_or_default(), ..more.worn[w].clone() });
                d.g.core.done(Done::Files(files));
                d.wait();
                theme(&d, of).unwrap_or_else(|| "ours".into())
            })
            .collect::<Vec<_>>()
    };
    assert_eq!(
        seen(Action::NextTheme(Some(Widget::Minimap), true), Widget::Minimap),
        ["a/minimap-only", "b/two", "ours"]
    );
    assert_eq!(seen(Action::NextTheme(Some(Widget::Fullmap), true), Widget::Fullmap), ["b/two", "ours", "b/two"]);
    assert_eq!(seen(Action::NextTheme(None, false), Widget::Fullmap), ["b/two", "b/two", "ours"]);
}

/// Also when some are for one widget only, and leave the other as it is.
#[test]
fn the_picker_for_everything_never_gets_stuck() {
    let packs = [
        ("paper/paper", [true; 3]),
        ("a/full", [false, true, false]),
        ("b/mini", [true, false, false]),
        ("c/bar", [true, true, true]),
    ];
    for on in [true, false] {
        let mut d = Desk::new(PAPER);
        let mut more = boxed(files(PAPER));
        more.packs = Arc::new(packs.map(|(name, has)| pack(name, has)));
        d.g.core.done(Done::Files(more));
        d.act(Action::Settings);
        let mut order: Vec<_> = (0..8).map(|n| packs[(n + 1) % 4]).collect();
        if !on {
            order = (0..8).map(|n| packs[(7 - n) % 4]).collect();
        }
        for (name, has) in order {
            d.press(Action::NextTheme(None, on));
            for (widget, _) in Widget::ALL.into_iter().zip(has).filter(|(_, has)| *has) {
                let now = theme(&d, widget).unwrap_or_else(|| "paper/paper".into());
                assert_eq!(now, name, "{on}");
            }
        }
    }
}

/// Akaden's rule: what somebody switched stays that way in all themes, and where the parts are is each theme's own.
#[test]
fn another_theme_keeps_what_shows_and_not_where_it_is() {
    let mut d = Desk::new(PAPER);
    let on = |d: &mut Desk| {
        d.act(Action::Edit);
        let part = |h: &(Hold, Area)| if let Hold::Part(part) = h.0 { Some(part) } else { None };
        let all: Vec<_> = d.hits.holds.iter().filter_map(part).collect();
        d.act(Action::Edit);
        all
    };
    assert!(!on(&mut d).contains(&Part::Clock) && on(&mut d).contains(&Part::ZoomIn));
    d.act(Action::TogglePart(Part::ZoomIn));
    d.act(Action::Edit);
    let lock = d.hold(Hold::Part(Part::Lock)).middle;
    d.drag(lock, MIDDLE);
    d.act(Action::Edit);
    d.g.core.done(files(CHALK));
    d.wait();
    // It has all of them, and the one that was switched off stays away.
    let all = on(&mut d);
    assert!(all.contains(&Part::Clock) && all.contains(&Part::Lock) && !all.contains(&Part::ZoomIn), "{all:?}");
    let moved = &d.own().buttons;
    assert!(moved.len() == 1 && moved[&Choice::default()].at[Part::Lock as usize].is_some(), "{moved:?}");
}

/// 10,000 sequences of both buttons, moves and the wheel, while everything opens, closes, moves and zones: the game never gets
/// half a click, no button acts that was not pressed, and in the end the mouse is the game's.
#[test]
fn the_game_never_gets_half_a_click() {
    let mut seed = 0x9E37_79B9_7F4A_7C15_u64;
    let mut random = move |below: usize| {
        seed ^= seed << 13;
        seed ^= seed >> 7;
        seed ^= seed << 17;
        // The same on 32 bits, so that it plays the same everywhere.
        ((seed >> 20) % below as u64) as usize
    };
    let looks = [PAPER.replace("show = false", "show = true"), CHALK.to_string()];
    let (mut presses, mut edits, mut panels) = (0, 0, 0);
    for look in looks {
        let mut d = Desk::new(&look);
        for _ in 0..6000 {
            // Who has each button now: `Some(true)` is us. And what the left one was pressed on, while it has not left that.
            let mut held: [Option<bool>; 2] = [None; 2];
            let mut pressed: Option<Action> = None;
            let mut at = EMPTY;
            for _ in 0..4 + random(16) {
                // While a button is down the hand often stays where it is.
                if held[0].is_none() || random(3) == 0 {
                    at = place(&d.hits, &mut random);
                }
                let under = top(&d.hits, at);
                if pressed != under {
                    pressed = None;
                }
                d.did.clear();
                match random(12) {
                    0..=2 if held[0].is_none() => {
                        let ours = d.event(MouseKind::LeftDown, at);
                        held[0] = Some(ours);
                        // Beside an open menu, and on what is not a button, a press does nothing.
                        pressed = under.filter(|does| ours && *does != Action::Nothing);
                        let fine = |a: &Action| matches!(a, Action::Hold(..) | Action::CloseMenu);
                        assert!(d.did.iter().all(fine), "{:?}", d.did);
                    }
                    0..=3 if held[0].is_some() => {
                        let ours = d.event(MouseKind::LeftUp, at);
                        assert_eq!(Some(ours), held[0].take(), "half a click of the left button at {at:?}");
                        let did: Vec<_> = d.did.iter().filter(|a| !matches!(a, Action::Drop(_))).copied().collect();
                        assert!(did.iter().all(|a| Some(*a) == pressed.take()), "{did:?} at {at:?}");
                        presses += did.len();
                    }
                    4 | 5 if held[1].is_none() => held[1] = Some(d.event(MouseKind::RightDown, at)),
                    4..=6 if held[1].is_some() => {
                        let ours = d.event(MouseKind::RightUp, at);
                        assert_eq!(Some(ours), held[1].take(), "half a click of the right button at {at:?}");
                        assert!(d.did.iter().all(|a| matches!(a, Action::OpenMenu(_))));
                    }
                    7 => _ = d.event(MouseKind::Wheel(if random(2) == 0 { 120 } else { -120 }), at),
                    8 => assert!(!d.event(MouseKind::Other, at)),
                    _ => assert!(!d.event(MouseKind::Move { down: held[0].is_some() }, at), "moves are the game's"),
                }
                // The drawing thread is not always there between two events.
                if random(3) != 0 {
                    match random(40) {
                        0 => d.now.menu_open = !d.now.menu_open,
                        1 => d.now.visible = !d.now.visible,
                        2 => d.g.core.act(Action::Escape),
                        3 => d.g.core.act(Action::ToggleFull),
                        4 | 5 => d.g.core.act(Action::Settings),
                        6 | 7 => d.g.core.act(Action::Edit),
                        8 => d.g.screen = [[1280, 720], SCREEN][random(2)],
                        9 => (d.now.visible, d.now.menu_open) = (true, false),
                        _ => {}
                    }
                    d.frame();
                    edits += usize::from(!d.hits.holds.is_empty() && d.hits.full == Full::Hidden);
                    panels += usize::from(d.hits.panel.is_some());
                }
            }
            // All fingers up, and everything closed by a new zone.
            for (n, kind) in [MouseKind::LeftUp, MouseKind::RightUp].into_iter().enumerate() {
                if let Some(ours) = held[n] {
                    assert_eq!(d.event(kind, EMPTY), ours);
                }
            }
            let before = d.now.visible;
            d.now.visible = false;
            d.frame();
            let at = place(&Hits::default(), &mut random);
            assert!(!d.click(at) && !d.event(MouseKind::RightDown, at) && !d.event(MouseKind::RightUp, at));
            d.now.visible = before || random(4) != 0;
            d.frame();
        }
    }
    assert!(presses > 1000 && edits > 5000 && panels > 5000, "{presses} presses, {edits} frames of editing, {panels}");
}

/// On something that can be clicked, near its edge, or anywhere.
fn place(hits: &Hits, random: &mut impl FnMut(usize) -> usize) -> [f32; 2] {
    let areas: Vec<_> = hits
        .buttons
        .iter()
        .chain(&hits.choices)
        .map(|b| b.area)
        .chain(hits.holds.iter().map(|h| h.1))
        .chain(hits.panel)
        .chain(hits.menu)
        .chain(hits.ours)
        .collect();
    if areas.is_empty() || random(4) == 0 {
        return [random(1920) as f32, random(1080) as f32];
    }
    let area = areas[random(areas.len())];
    [0, 1].map(|n| area.middle[n] + area.half[n] * (random(23) as f32 / 10.0 - 1.1))
}

/// What a click here is on, found without the code that decides it: the last one that covers the place.
fn top(hits: &Hits, [x, y]: [f32; 2]) -> Option<Action> {
    let has = |a: &Area| {
        let [dx, dy] = [(x - a.middle[0]).abs() / a.half[0], (y - a.middle[1]).abs() / a.half[1]];
        if a.round { dx * dx + dy * dy < 1.0 } else { dx < 1.0 && dy < 1.0 }
    };
    let all = if hits.menu.is_some() { &hits.choices } else { &hits.buttons };
    all.iter().rfind(|b| has(&b.area)).map(|b| b.does)
}

#[test]
fn the_minimap_has_a_menu_of_its_own() {
    let mut d = Desk::new(CHALK);
    d.press(Action::OpenLayers);
    let choices: Vec<_> = d.hits.choices.iter().map(|b| b.does).collect();
    let turns = [Turning::North, Turning::You, Turning::Camera].map(|to| Action::Turn(Some(to)));
    let layers = Layer::on_map(false).map(|l| Action::ToggleLayer(ViewKind::Minimap, l));
    assert_eq!(choices, layers.chain(turns).collect::<Vec<_>>());
    d.press(choices[1]);
    assert!(d.own().layers[0].is_some_and(|l| l.has(Layer::Shops)) && d.hits.menu.is_none());
    d.press(Action::OpenLayers);
    d.press(turns[2]);
    assert_eq!((d.own().turns, d.hits.menu.is_none()), (Some(Turning::Camera), true));
}

/// What the core wants is what the tile thread gets, also of the settings.
#[test]
fn a_change_is_handed_on_once() {
    let mut d = Desk::new(PAPER);
    d.g.core.act(Action::ToggleLock);
    d.g.core.frame(d.g.clock, SCREEN, &d.now, &mut d.g.list);
    let wanted: Wanted = d.g.core.wanted().unwrap();
    assert_eq!(wanted.keep.own.locked, Some(false));
    assert!(d.g.core.wanted().is_none());
}

/// What the edit mode could undo is not the player's own any more.
#[test]
fn sharing_ends_the_edit_mode() {
    let mut d = Desk::new(PAPER);
    d.act(Action::Edit);
    assert!(!d.hits.holds.is_empty());
    d.act(Action::Share);
    assert!(d.hits.holds.is_empty());
}

/// Not even the full map, which comes back after a cutscene.
#[test]
fn nothing_stays_open_for_another_character() {
    for open in [Action::ToggleFull, Action::Settings, Action::Edit] {
        let mut d = Desk::new(PAPER);
        d.wait();
        let shows = |d: &Desk| (d.hits.full != Full::Hidden, d.hits.closes, d.hits.holds.is_empty());
        let before = shows(&d);
        d.act(open);
        assert_ne!(shows(&d), before, "{open:?}");
        d.now.me = Name::new("Other");
        let own = Some((d.now.me, Settings::default()));
        d.g.core.done(Done::Files(Box::new(Files { own, ..read(PAPER, PAPER) })));
        d.wait();
        assert_eq!(shows(&d), before, "{open:?}");
    }
}
