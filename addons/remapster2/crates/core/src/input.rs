//! What the mouse does to the map, decided at once on the launcher's thread from the last `Hits`.
use crate::state::Action;

/// A place that the mouse can be in, in back-buffer pixels.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Area {
    pub middle: [f32; 2],
    /// Half of its width and height.
    pub half: f32,
    /// A circle, not a square.
    pub round: bool,
}

impl Area {
    pub fn has(&self, [x, y]: [f32; 2]) -> bool {
        let (x, y) = (x - self.middle[0], y - self.middle[1]);
        if self.round { x.hypot(y) < self.half } else { x.abs().max(y.abs()) < self.half && !(x + y).is_nan() }
    }
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Button {
    pub does: Action,
    pub area: Area,
}
pub const BUTTONS: usize = 3;

/// What can be clicked now. Nothing while the map is hidden.
///
/// It goes from the drawing thread to the launcher's through a `swap::Latest`. When `put` fails, put it again in the next frame:
/// the core gives it out once for each change.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Hits {
    /// The last one is on top.
    pub buttons: [Option<Button>; BUTTONS],
    /// The map, when clicks on it are kept from the game: it is there and not locked.
    pub map: Option<Area>,
}

impl Hits {
    fn button(&self, at: [f32; 2]) -> Option<Action> {
        self.buttons.iter().rev().flatten().find(|b| b.area.has(at)).map(|b| b.does)
    }

    fn map(&self, at: [f32; 2]) -> bool {
        self.map.is_some_and(|m| m.has(at))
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
}

#[derive(Debug, Default)]
pub struct Mouse {
    press: Press,
}

impl Mouse {
    pub fn event(&mut self, hits: &Hits, e: MouseEvent) -> Answer {
        let button = hits.button(e.at);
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
                        None if hits.map(e.at) => Press::Ours,
                        None => Press::Game,
                    };
                }
                Answer { used: self.press != Press::Game, action: None }
            }
            MouseKind::LeftUp => match std::mem::take(&mut self.press) {
                Press::None | Press::Game => Answer::default(),
                Press::Ours => Answer { used: true, action: None },
                Press::Button(b) => Answer { used: true, action: Some(b) },
            },
            MouseKind::Wheel(turn) if turn != 0 && hits.map(e.at) => {
                Answer { used: true, action: Some(if turn > 0 { Action::ZoomIn } else { Action::ZoomOut }) }
            }
            // The game's cursor has to follow the mouse, so moves pass, even during a press of ours.
            MouseKind::Move | MouseKind::Wheel(_) | MouseKind::Other => Answer::default(),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use MouseKind::*;

    fn area(x: f32, y: f32, half: f32) -> Area {
        Area { middle: [x, y], half, round: true }
    }

    /// A round map with a button on its rim and one inside.
    fn hits(locked: bool) -> Hits {
        let button = |does, x| Some(Button { does, area: area(x, 100.0, 10.0) });
        Hits {
            buttons: [button(Action::ZoomIn, 150.0), button(Action::ToggleLock, 100.0), None],
            map: (!locked).then_some(area(100.0, 100.0, 50.0)),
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
                    hits = [self::hits(true), self::hits(false), Hits::default()][random(3) as usize];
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
                            game_down || a.used == (button.is_some() || hits.map(at)),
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
                        let want = hits.map(at).then_some(if turn > 0 { Action::ZoomIn } else { Action::ZoomOut });
                        assert_eq!((a.used, a.action), (want.is_some(), want));
                    }
                    Move | Other => assert_eq!(a, Answer::default(), "always the game's"),
                }
            }
        }
        assert!(acted > 1000 && kept > acted, "{acted} of {kept}: the sequences do not test much");
    }
}
