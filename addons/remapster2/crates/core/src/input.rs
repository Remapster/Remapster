//! What the mouse and the keys do to the map, decided at once on the launcher's thread from the last `Hits`.
use crate::state::{Action, Chord, Hold, Key};

/// A place that the mouse can be in, in back-buffer pixels.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Area {
    pub middle: [f32; 2],
    /// Half of its width and height.
    pub half: [f32; 2],
    /// An ellipse, not a box.
    pub round: bool,
}

impl Area {
    pub fn has(&self, [x, y]: [f32; 2]) -> bool {
        let (x, y) = ((x - self.middle[0]) / self.half[0], (y - self.middle[1]) / self.half[1]);
        if self.round { x.hypot(y) < 1.0 } else { x.abs().max(y.abs()) < 1.0 && !(x + y).is_nan() }
    }
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Button {
    pub does: Action,
    pub area: Area,
}

/// Whether the full map can be seen now, for the keys.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Full {
    #[default]
    Hidden,
    Open,
    Pinned,
}

/// What can be clicked now. Nothing while everything is hidden.
///
/// It goes from the drawing thread to the launcher's through a `swap::Latest`. When `put` fails, put it again in the next frame:
/// the core gives it out once for each change.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Hits {
    /// The last one is on top.
    pub buttons: Vec<Button>,
    /// Under the buttons. The last one is on top.
    pub holds: Vec<(Hold, Area)>,
    /// Clicks here are kept from the game: the full map with its border, or the minimap when it is not locked.
    pub ours: Option<Area>,
    pub full: Full,
}

impl Hits {
    /// Nothing can be clicked. Keeps its memory.
    pub fn clear(&mut self) {
        self.buttons.clear();
        self.holds.clear();
        (self.ours, self.full) = (None, Full::Hidden);
    }

    fn button(&self, at: [f32; 2]) -> Option<Action> {
        self.buttons.iter().rev().find(|b| b.area.has(at)).map(|b| b.does)
    }

    fn hold(&self, at: [f32; 2]) -> Option<Hold> {
        self.holds.iter().rev().find(|(_, area)| area.has(at)).map(|(hold, _)| *hold)
    }

    fn ours(&self, at: [f32; 2]) -> bool {
        self.ours.is_some_and(|m| m.has(at))
    }
}

/// The mouse's place in back-buffer pixels: each launcher part converts its own.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct MouseEvent {
    pub kind: MouseKind,
    pub at: [f32; 2],
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum MouseKind {
    Move,
    /// Also the second press of a double click.
    LeftDown,
    LeftUp,
    /// Above 0 away from the player, which zooms in.
    Wheel(i32),
    /// The other buttons, up or down. They are always the game's.
    Other,
}

#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Answer {
    /// Keep the event from the game.
    pub used: bool,
    pub action: Option<Action>,
}

/// Who got the left button's press. The release belongs to them, wherever it happens.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
enum Press {
    #[default]
    None,
    Game,
    /// On the map, or on a button that the mouse has left since: nothing will come of it.
    Ours,
    Button(Action),
    Hold,
}

#[derive(Debug, Default)]
pub struct Mouse {
    press: Press,
}

impl Mouse {
    pub fn event(&mut self, hits: &Hits, e: MouseEvent) -> Answer {
        let button = hits.button(e.at);
        let mut action = None;
        if let Press::Button(b) = self.press
            && button != Some(b)
        {
            self.press = Press::Ours;
        }
        match e.kind {
            MouseKind::LeftDown => {
                // A second press without a release: the release was lost, for example outside the window. The game may still
                // think its button is down, so it gets this one too. A press of ours it never knew about.
                if self.press != Press::Game {
                    self.press = match button {
                        Some(b) => Press::Button(b),
                        None if let Some(hold) = hits.hold(e.at) => {
                            action = Some(Action::Hold(hold, e.at));
                            Press::Hold
                        }
                        None if hits.ours(e.at) => Press::Ours,
                        None => Press::Game,
                    };
                }
                Answer { used: self.press != Press::Game, action }
            }
            MouseKind::LeftUp => match std::mem::take(&mut self.press) {
                Press::None | Press::Game => Answer::default(),
                Press::Ours => Answer { used: true, action: None },
                Press::Button(b) => Answer { used: true, action: Some(b) },
                Press::Hold => Answer { used: true, action: Some(Action::Drop(e.at)) },
            },
            MouseKind::Wheel(turn) if turn != 0 && hits.ours(e.at) => {
                let closer = turn > 0;
                let action = match hits.full {
                    Full::Hidden if closer => Action::ZoomIn,
                    Full::Hidden => Action::ZoomOut,
                    Full::Open | Full::Pinned => Action::ZoomAt { closer, at: e.at },
                };
                Answer { used: true, action: Some(action) }
            }
            // The game's cursor has to follow the mouse, so moves pass, even during a press of ours.
            MouseKind::Move | MouseKind::Wheel(_) | MouseKind::Other => Answer::default(),
        }
    }
}

/// Who tells about a key. One press can come from two of them, not at the same moment, and has to get the same answer from both.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Source {
    /// Window messages, or the launcher's own event.
    Messages,
    /// What the game reads from the keyboard itself.
    Keyboard,
    XInput,
    DirectInput,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Turn {
    /// It went down just now.
    Pressed,
    /// It is down, perhaps since long ago: a held key goes down again and again.
    Down,
    Up,
}

/// A key or button, with the modifiers that are down now.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct KeyEvent {
    pub chord: Chord,
    pub turn: Turn,
    pub source: Source,
}

/// A press that is not over yet.
#[derive(Debug)]
struct Held {
    key: Key,
    /// Kept from the game.
    used: bool,
    /// The sources that say it is down, one bit each.
    sources: u8,
    /// One of them has said that it is up. The others may be late, or never say so: a window that loses the keyboard gets no
    /// message when the key comes up.
    ending: bool,
}

#[derive(Debug, Default)]
pub struct Keyboard {
    /// Only keys that can mean something here.
    down: Vec<Held>,
}

impl Keyboard {
    /// `opens`: the core's `full_key`. `typing`: the game's chat line or another text field has the keys.
    pub fn event(&mut self, hits: &Hits, opens: Option<Chord>, typing: bool, e: KeyEvent) -> Answer {
        let key = e.chord.key;
        let source = 1 << e.source as u8;
        if let Some(n) = self.down.iter().position(|p| p.key == key) {
            let press = &mut self.down[n];
            let known = press.sources & source != 0;
            let used = press.used;
            if e.turn == Turn::Up {
                press.sources &= !source;
                press.ending |= known;
                if press.sources == 0 {
                    self.down.swap_remove(n);
                }
                return Answer { used, action: None };
            }
            let new = if known { e.turn == Turn::Pressed } else { press.ending };
            if !new {
                press.sources |= source;
                return Answer { used, action: None };
            }
            self.down.swap_remove(n); // the end of the last press was lost
        }
        if e.turn == Turn::Up || !(matches!(key, Key::Escape | Key::PadBack) || opens.is_some_and(|o| o.key == key)) {
            return Answer::default();
        }
        let action = if typing {
            None
        } else if opens == Some(e.chord) {
            Some(Action::ToggleFull)
        } else if matches!(key, Key::Escape | Key::PadBack) && hits.full == Full::Open {
            Some(Action::CloseFull)
        } else {
            None
        };
        self.down.push(Held { key, used: action.is_some(), sources: source, ending: false });
        Answer { used: action.is_some(), action }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use MouseKind::*;

    fn area(x: f32, y: f32, half: f32) -> Area {
        Area { middle: [x, y], half: [half; 2], round: true }
    }

    /// A round map with a button on its rim and one inside.
    fn hits(locked: bool) -> Hits {
        let button = |does, x| Button { does, area: area(x, 100.0, 10.0) };
        Hits {
            buttons: vec![button(Action::ZoomIn, 150.0), button(Action::ToggleLock, 100.0)],
            ours: (!locked).then_some(area(100.0, 100.0, 50.0)),
            ..Default::default()
        }
    }
    const ZOOM: [f32; 2] = [150.0, 100.0];
    const LOCK: [f32; 2] = [100.0, 100.0];
    const MAP: [f32; 2] = [100.0, 130.0];
    const WORLD: [f32; 2] = [10.0, 10.0];

    /// What the game gets to see of these events, and the actions.
    fn play(hits: &Hits, events: &[(MouseKind, [f32; 2])]) -> (Vec<MouseKind>, Vec<Action>) {
        let (mut mouse, mut game, mut actions) = (Mouse::default(), vec![], vec![]);
        for &(kind, at) in events {
            let a = mouse.event(hits, MouseEvent { kind, at });
            if !a.used {
                game.push(kind);
            }
            actions.extend(a.action);
        }
        (game, actions)
    }

    #[test]
    fn a_button_acts_when_the_press_stays_on_it() {
        for locked in [false, true] {
            let h = hits(locked);
            assert_eq!(play(&h, &[(LeftDown, ZOOM), (LeftUp, ZOOM)]), (vec![], vec![Action::ZoomIn]));
            assert_eq!(
                play(&h, &[(LeftDown, LOCK), (Move, LOCK), (LeftUp, LOCK)]),
                (vec![Move], vec![Action::ToggleLock])
            );
            // Left it and came back; let go elsewhere; let go on another button.
            assert_eq!(
                play(&h, &[(LeftDown, ZOOM), (Move, WORLD), (Move, ZOOM), (LeftUp, ZOOM)]),
                (vec![Move; 2], vec![])
            );
            assert_eq!(play(&h, &[(LeftDown, ZOOM), (LeftUp, WORLD)]), (vec![], vec![]));
            assert_eq!(play(&h, &[(LeftDown, ZOOM), (LeftUp, LOCK)]), (vec![], vec![]));
            // Pressed elsewhere: the release is the game's, even on a button.
            assert_eq!(play(&h, &[(LeftDown, WORLD), (LeftUp, ZOOM)]), (vec![LeftDown, LeftUp], vec![]));
        }
    }

    #[test]
    fn the_map_takes_clicks_and_the_wheel_unless_it_is_locked() {
        let events = [(LeftDown, MAP), (LeftUp, WORLD), (Wheel(120), MAP), (Wheel(-120), MAP), (Wheel(120), WORLD)];
        assert_eq!(play(&hits(false), &events), (vec![Wheel(120)], vec![Action::ZoomIn, Action::ZoomOut]));
        assert_eq!(play(&hits(true), &events), (events.map(|e| e.0).to_vec(), vec![]));
        assert_eq!(play(&hits(false), &[(Other, MAP), (Other, ZOOM)]), (vec![Other; 2], vec![]));
    }

    /// The full map: the map itself with a knob and a button on it, and a border that does nothing.
    fn full() -> Hits {
        let area = |half| Area { middle: [100.0; 2], half: [half; 2], round: false };
        Hits {
            buttons: vec![Button { does: Action::Back, area: area(5.0) }],
            holds: vec![(Hold::Map, area(80.0)), (Hold::Zoom, area(10.0))],
            ours: Some(area(90.0)),
            full: Full::Open,
        }
    }

    #[test]
    fn the_full_map_is_dragged_and_zoomed_and_the_game_sees_nothing_of_it() {
        let (map, knob, border, button) = ([40.0; 2], [108.0; 2], [185.0; 2], [100.0; 2]);
        let hold = Action::Hold;
        assert_eq!(
            play(&full(), &[(LeftDown, map), (Move, WORLD), (LeftUp, WORLD)]),
            (vec![Move], vec![hold(Hold::Map, map), Action::Drop(WORLD)])
        );
        let presses = [(LeftDown, knob), (LeftUp, map), (LeftDown, border), (LeftUp, map)];
        assert_eq!(play(&full(), &presses), (vec![], vec![hold(Hold::Zoom, knob), Action::Drop(map)]));
        assert_eq!(play(&full(), &[(LeftDown, button), (LeftUp, button)]), (vec![], vec![Action::Back]));
        assert_eq!(
            play(&full(), &[(Wheel(120), map), (Wheel(-120), knob)]),
            (vec![], vec![Action::ZoomAt { closer: true, at: map }, Action::ZoomAt { closer: false, at: knob }])
        );
        // Closed by a key while it is held: the core still hears of the end.
        let mut m = Mouse::default();
        m.event(&full(), MouseEvent { kind: LeftDown, at: map });
        let up = m.event(&Hits::default(), MouseEvent { kind: LeftUp, at: map });
        assert_eq!(up, Answer { used: true, action: Some(Action::Drop(map)) });
    }

    const fn chord(alt: bool, key: Key) -> Chord {
        Chord { ctrl: false, alt, shift: false, key }
    }
    const OPENS: Chord = chord(true, Key::Letter(b'M'));
    const ESCAPE: Chord = chord(false, Key::Escape);
    const BACK: Chord = chord(false, Key::PadBack);

    fn shows(full: Full) -> Hits {
        Hits { full, ..Hits::default() }
    }

    #[test]
    fn keys_open_and_close_the_full_map_and_a_whole_press_has_one_receiver() {
        use Turn::*;
        // Down twice, as held keys do, then up: what comes of it and who got the three.
        let press = |full, typing, chord: Chord| {
            let mut k = Keyboard::default();
            let source = Source::Messages;
            let first = k.event(&shows(full), Some(OPENS), typing, KeyEvent { chord, turn: Pressed, source });
            // By now it may have opened or closed, and the modifiers may be up.
            for full in [Full::Hidden, Full::Open] {
                let again = k.event(&shows(full), Some(OPENS), false, KeyEvent { chord, turn: Down, source });
                assert_eq!(again, Answer { used: first.used, action: None });
            }
            let up = KeyEvent { chord: Chord { alt: false, ..chord }, turn: Up, source };
            assert_eq!(k.event(&shows(Full::Open), Some(OPENS), true, up), Answer { used: first.used, action: None });
            assert!(k.down.is_empty());
            assert_eq!(first.used, first.action.is_some());
            first.action
        };
        for full in [Full::Hidden, Full::Open, Full::Pinned] {
            assert_eq!(press(full, false, OPENS), Some(Action::ToggleFull));
            assert_eq!(press(full, true, OPENS), None, "typing");
            assert_eq!(press(full, false, chord(false, Key::Letter(b'M'))), None, "without Alt");
            assert_eq!(press(full, false, Chord { ctrl: true, ..OPENS }), None, "with one more");
        }
        for closes in [ESCAPE, BACK] {
            assert_eq!(press(Full::Open, false, closes), Some(Action::CloseFull));
            assert_eq!(press(Full::Pinned, false, closes), None);
            assert_eq!(press(Full::Hidden, false, closes), None);
        }
        assert_eq!(press(Full::Open, true, ESCAPE), None, "Escape ends the typing");
        let mut k = Keyboard::default();
        let other = KeyEvent { chord: chord(true, Key::F(3)), turn: Pressed, source: Source::Messages };
        assert_eq!(k.event(&shows(Full::Open), None, false, other), Answer::default());
        assert!(k.down.is_empty());
    }

    /// Plays turns of the key that opens the map: who got them, and how often it acted.
    fn turns(turns: &[(Source, Turn)]) -> (Vec<bool>, usize) {
        let mut k = Keyboard::default();
        let play =
            |&(source, turn)| k.event(&Hits::default(), Some(OPENS), false, KeyEvent { chord: OPENS, turn, source });
        let answers: Vec<Answer> = turns.iter().map(play).collect();
        (answers.iter().map(|a| a.used).collect(), answers.iter().filter(|a| a.action.is_some()).count())
    }

    #[test]
    fn a_press_seen_in_two_ways_acts_once() {
        use Source::{Keyboard as K, Messages as M};
        use Turn::*;
        for order in [
            [(M, Pressed), (K, Down), (M, Down), (K, Down), (M, Up), (K, Down), (K, Up)],
            // The keyboard is ahead of its messages: a repeat is still on its way when the key is up already.
            [(K, Down), (M, Pressed), (K, Down), (M, Down), (K, Up), (M, Down), (M, Up)],
        ] {
            assert_eq!(turns(&order), (vec![true; 7], 1), "{order:?}");
        }
    }

    #[test]
    fn a_lost_release_does_not_spoil_the_next_press() {
        use Source::{Keyboard as K, Messages as M};
        use Turn::*;
        // The key came up while another window had the keyboard, so no message said so.
        for next in [[(K, Down), (M, Pressed)], [(M, Pressed), (K, Down)]] {
            for lost in [&[(M, Pressed), (K, Down), (K, Up)][..], &[(M, Pressed), (K, Down)], &[(M, Pressed)]] {
                let all = [lost, &next].concat();
                assert_eq!(turns(&all), (vec![true; all.len()], 2), "{all:?}");
            }
        }
    }

    #[test]
    fn a_map_that_hides_during_a_press_still_gets_the_release() {
        let mut m = Mouse::default();
        assert!(m.event(&hits(false), MouseEvent { kind: LeftDown, at: ZOOM }).used);
        let up = m.event(&Hits::default(), MouseEvent { kind: LeftUp, at: ZOOM });
        assert_eq!(up, Answer { used: true, action: None });
        assert!(!m.event(&Hits::default(), MouseEvent { kind: LeftDown, at: ZOOM }).used);
    }

    #[test]
    fn a_place_that_is_no_number_is_nowhere() {
        for at in [[f32::NAN, 100.0], [100.0, f32::NAN], [f32::INFINITY, f32::NEG_INFINITY]] {
            assert_eq!(play(&hits(false), &[(LeftDown, at), (LeftUp, at)]), (vec![LeftDown, LeftUp], vec![]));
            assert!(!Area { round: false, ..area(100.0, 100.0, 50.0) }.has(at));
        }
    }

    /// 10,000 random sequences, some with lost releases and with a map that locks, unlocks or hides on the way.
    #[test]
    fn the_game_never_gets_half_a_click() {
        // xorshift64, always the same numbers.
        let mut seed = 0x9E37_79B9_7F4A_7C15_u64;
        let mut random = |n: u64| {
            seed ^= seed << 13;
            seed ^= seed >> 7;
            seed ^= seed << 17;
            seed % n
        };
        let places = [ZOOM, LOCK, MAP, WORLD, [140.5, 100.0], [139.5, 100.0], [100.0, 149.0], [100.0, 151.0]];
        let (mut acted, mut kept) = (0, 0);
        for _ in 0..10_000 {
            let mut mouse = Mouse::default();
            let mut hits = hits(random(2) == 0);
            // What a careful onlooker remembers: is the button down, did the game see the press, on which button of ours was
            // it and has the mouse been there ever since.
            let (mut down, mut game_down, mut held) = (false, false, None);
            let mut at = WORLD;
            for _ in 0..random(30) {
                if random(8) == 0 {
                    hits = match random(3) {
                        0 => Hits::default(),
                        n => self::hits(n == 1),
                    };
                }
                // Mostly where it was, or hardly any press would end on its button.
                if random(4) == 0 {
                    at = places[random(places.len() as u64) as usize];
                }
                let kind = [Move, Move, LeftDown, LeftUp, LeftUp, Wheel(1), Wheel(-1), Other][random(8) as usize];
                let button = hits.button(at);
                let a = mouse.event(&hits, MouseEvent { kind, at });
                if button != held {
                    held = None;
                }
                match kind {
                    LeftDown => {
                        assert!(!(game_down && a.used), "the game waits for a release and gets nothing");
                        assert!(
                            game_down || a.used == (button.is_some() || hits.ours(at)),
                            "the press went to the wrong one"
                        );
                        assert_eq!(a.action, None);
                        held = if a.used { button } else { None };
                        (down, game_down) = (true, !a.used);
                    }
                    LeftUp => {
                        assert_eq!(a.used, down && !game_down, "the release went to the other one");
                        assert_eq!(a.action, held, "a button acts when the press never left it, and only then");
                        acted += usize::from(a.action.is_some());
                        kept += usize::from(a.used);
                        (down, game_down, held) = (false, false, None);
                    }
                    Wheel(turn) => {
                        let want = hits.ours(at).then_some(if turn > 0 { Action::ZoomIn } else { Action::ZoomOut });
                        assert_eq!((a.used, a.action), (want.is_some(), want));
                    }
                    Move | Other => assert_eq!(a, Answer::default(), "always the game's"),
                }
            }
        }
        assert!(acted > 1000 && kept > acted, "{acted} of {kept}: the sequences do not test much");
    }
}
