//! What the mouse and the keys do to the map, decided at once on the launcher's thread from the last `Hits`.
use crate::{
    draw::{Rect, length},
    state::{Action, Chord, Hold, Key},
};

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
    pub fn of(r: Rect) -> Self {
        Self { middle: r.middle(), half: [r.w / 2.0, r.h / 2.0], round: false }
    }

    /// The box around it.
    pub fn rect(self) -> Rect {
        let [x, y] = [0, 1].map(|i| self.middle[i] - self.half[i]);
        Rect { x, y, w: 2.0 * self.half[0], h: 2.0 * self.half[1] }
    }

    pub fn has(&self, [x, y]: [f32; 2]) -> bool {
        let (x, y) = ((x - self.middle[0]) / self.half[0], (y - self.middle[1]) / self.half[1]);
        if self.round { length(x, y) < 1.0 } else { x.abs().max(y.abs()) < 1.0 && !(x + y).is_nan() }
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
#[derive(Debug, Default, PartialEq)]
pub struct Hits {
    /// The last one is on top.
    pub buttons: Vec<Button>,
    /// Under the buttons. The last one is on top.
    pub holds: Vec<(Hold, Area)>,
    /// The menu, while it is open: it lies on everything. A click anywhere else closes it and does nothing more.
    pub menu: Option<Area>,
    /// Each one that opens has another number than the one before it.
    pub menu_number: u32,
    /// It is a list that the wheel moves, and a hold in it, if there is one, is its bar.
    pub scrolls: bool,
    /// What can be chosen in it. For a list also the parts of the title, which lie beside it.
    pub choices: Vec<Button>,
    /// Clicks here are kept from the game: the full map with its border, or the minimap when it is not locked.
    pub ours: Option<Area>,
    /// The panel of the settings, or that of the edit mode. It lies over the rest, and `Action::Nothing` is a button as large as
    /// it, so nothing under it can be clicked.
    pub panel: Option<Area>,
    /// There is something else that Escape closes: that panel, or the edit mode.
    pub closes: bool,
    /// A name is typed: every key is ours, so none of them does anything else.
    pub typing: bool,
    pub full: Full,
    /// Opens and closes the full map, whether or not that would do something now.
    pub opens: Option<Chord>,
    /// The key that opens and closes the full map would do something that can be seen now. Otherwise it is the game's.
    pub toggles: bool,
    /// The windows of the game that are drawn over ours now. What is under them cannot be clicked.
    pub games: Vec<Rect>,
    /// What of ours is drawn over those again: the window of a pin, and the menu or list that is open with it.
    pub over_games: [Option<Area>; 2],
}

/// By hand, as a derived `clone_from` would not keep the memory.
impl Clone for Hits {
    fn clone(&self) -> Self {
        let mut new = Self::default();
        new.clone_from(self);
        new
    }

    fn clone_from(&mut self, from: &Self) {
        let Self { buttons, holds, choices, games, .. } = from;
        self.buttons.clone_from(buttons);
        self.holds.clone_from(holds);
        self.choices.clone_from(choices);
        self.games.clone_from(games);
        let Self { menu, menu_number, scrolls, ours, panel, closes, typing, full, opens, toggles, .. } = *from;
        (self.menu, self.menu_number, self.scrolls) = (menu, menu_number, scrolls);
        (self.ours, self.panel, self.closes) = (ours, panel, closes);
        (self.typing, self.full, self.opens, self.toggles) = (typing, full, opens, toggles);
        self.over_games = from.over_games;
    }
}

impl Hits {
    /// Nothing can be clicked. Keeps its memory, and which key it is.
    pub fn clear(&mut self) {
        self.buttons.clear();
        self.holds.clear();
        self.choices.clear();
        (self.menu, self.menu_number, self.scrolls) = (None, 0, false);
        (self.ours, self.panel, self.closes) = (None, None, false);
        (self.typing, self.full, self.toggles) = (false, Full::Hidden, false);
        self.games.clear();
        self.over_games = [None; 2];
    }

    /// Whether the player sees a window of the game here and not ours.
    pub fn covered(&self, at: [f32; 2]) -> bool {
        self.games.iter().any(|r| r.has(at)) && !self.over_games.iter().flatten().any(|a| a.has(at))
    }

    /// While the menu is open there is nothing but its choices. Of several results of a scan that lie over each other it is the
    /// nearest, whose name shows as well.
    fn button(&self, at: [f32; 2]) -> Option<Action> {
        if self.covered(at) {
            return None;
        }
        let all = if self.menu.is_some() { &self.choices } else { &self.buttons };
        let under = || all.iter().rev().filter(|b| b.area.has(at));
        let found = |b: &&Button| matches!(b.does, Action::Track(_) | Action::Ring(_));
        let far = |b: &&Button| length(b.area.middle[0] - at[0], b.area.middle[1] - at[1]);
        let top = under().next()?;
        let nearest = || under().filter(found).min_by(|a, b| far(a).total_cmp(&far(b)));
        Some(if found(&top) { nearest()? } else { top }.does)
    }

    fn hold(&self, at: [f32; 2]) -> Option<Hold> {
        self.holds.iter().rev().find(|(_, area)| area.has(at) && !self.covered(at)).map(|(hold, _)| *hold)
    }

    fn ours(&self, at: [f32; 2]) -> bool {
        self.ours.is_some_and(|m| m.has(at)) && !self.covered(at) || self.on_panel(at)
    }

    fn on_panel(&self, at: [f32; 2]) -> bool {
        self.panel.is_some_and(|p| p.has(at)) && !self.covered(at)
    }

    /// Whether Escape and the gamepad's back button do something: close the menu, the panel, or the full map if it is not pinned.
    pub fn escapes(&self) -> bool {
        !self.typing && (self.menu.is_some() || self.closes || self.full == Full::Open)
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
    /// With whether the left button is down.
    Move {
        down: bool,
    },
    /// Also the second press of a double click.
    LeftDown,
    LeftUp,
    /// Also the second press of a double click.
    RightDown,
    RightUp,
    /// Above 0 away from the player, which zooms in.
    Wheel(i32),
    /// Any other button, up or down. They are always the game's.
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

/// The same for the right button.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
enum RightPress {
    #[default]
    None,
    Game,
    Ours,
    /// On the full map, while nothing else was pressed: the release opens the menu.
    Menu,
}

#[derive(Debug, Default)]
pub struct Mouse {
    press: Press,
    right: RightPress,
    /// The menu with this number was dealt with. The drawing thread closes it at the end of its frame, and as long as `Hits` still has
    /// it every click is ours and does nothing.
    closed: Option<u32>,
}

impl Mouse {
    pub fn event(&mut self, hits: &Hits, e: MouseEvent) -> Answer {
        let mut answer = self.answer(hits, e);
        // Whoever clicks elsewhere does not type any more. The map has to hear of it, though the click may not be for it. A button
        // acts when it is let go.
        let press = matches!(e.kind, MouseKind::LeftDown | MouseKind::RightDown);
        if hits.typing && press && !matches!(self.press, Press::Button(_)) {
            answer.action = answer.action.or(Some(Action::Nothing));
        }
        answer
    }

    fn answer(&mut self, hits: &Hits, e: MouseEvent) -> Answer {
        let button = hits.button(e.at);
        let mut action = None;
        self.closed = self.closed.filter(|_| hits.menu.is_some());
        // A window of the game over our menu gets what happens there, and the menu stays.
        if hits.menu.is_some()
            && !hits.covered(e.at)
            && let Some(answer) = self.at_menu(hits, e)
        {
            return answer;
        }
        if let Press::Button(b) = self.press
            && button != Some(b)
        {
            self.press = Press::Ours;
        }
        match e.kind {
            MouseKind::LeftDown => {
                // A second press without a release: the release was lost, for example outside the window. The game may still
                // think its button is down, so it gets this one too. A press of ours it never knew about.
                let held = self.press == Press::Hold;
                if self.press != Press::Game {
                    self.press = match button {
                        Some(Action::Nothing) => Press::Ours,
                        Some(b) => Press::Button(b),
                        None if let Some(hold) = hits.hold(e.at) => {
                            action = Some(Action::Hold(hold, e.at));
                            Press::Hold
                        }
                        None if hits.ours(e.at) => Press::Ours,
                        None => Press::Game,
                    };
                    // A new hold ends the last one itself.
                    if held && action.is_none() {
                        action = Some(Action::Drop(e.at));
                    }
                }
                Answer { used: self.press != Press::Game, action }
            }
            MouseKind::LeftUp => match std::mem::take(&mut self.press) {
                Press::None | Press::Game => Answer::default(),
                Press::Ours => Answer { used: true, action: None },
                Press::Button(b) => {
                    self.closed = hits.menu.map(|_| hits.menu_number);
                    Answer { used: true, action: Some(b) }
                }
                Press::Hold => Answer { used: true, action: Some(Action::Drop(e.at)) },
            },
            // As with the left button, whoever has a press without its release gets the next one too, but only the game: a press of
            // ours it never knew about.
            MouseKind::RightDown => {
                if self.right != RightPress::Game {
                    let on_map = hits.full != Full::Hidden && hits.ours(e.at);
                    self.right = if hits.on_panel(e.at) {
                        RightPress::Ours
                    } else if !on_map {
                        RightPress::Game
                    } else if self.nothing_held() {
                        RightPress::Menu
                    } else {
                        RightPress::Ours
                    };
                }
                Answer { used: self.right != RightPress::Game, action: None }
            }
            MouseKind::RightUp => {
                let press = std::mem::take(&mut self.right);
                let opens = press == RightPress::Menu
                    && self.closed.is_none()
                    && self.nothing_held()
                    && hits.full != Full::Hidden
                    && hits.ours(e.at)
                    && !hits.on_panel(e.at);
                let used = !matches!(press, RightPress::None | RightPress::Game);
                Answer { used, action: opens.then_some(Action::OpenMenu(e.at)) }
            }
            MouseKind::Wheel(_) if hits.on_panel(e.at) => Answer { used: true, action: None },
            MouseKind::Wheel(turn) if turn != 0 && hits.ours(e.at) => {
                let closer = turn > 0;
                let action = match hits.full {
                    Full::Hidden if closer => Action::ZoomIn,
                    Full::Hidden => Action::ZoomOut,
                    Full::Open | Full::Pinned => Action::ZoomAt { closer, at: e.at },
                };
                Answer { used: true, action: Some(action) }
            }
            // The release was lost. Should it only be late, it is still ours.
            MouseKind::Move { down: false } if self.press == Press::Hold => {
                self.press = Press::Ours;
                Answer { used: false, action: Some(Action::Drop(e.at)) }
            }
            // The game's cursor has to follow the mouse, so moves pass, even during a press of ours.
            MouseKind::Move { .. } | MouseKind::Wheel(_) | MouseKind::Other => Answer::default(),
        }
    }
}

impl Mouse {
    /// The left button does nothing here. `Ours` may be a press whose release was lost outside the window.
    fn nothing_held(&self) -> bool {
        !matches!(self.press, Press::Hold | Press::Button(_))
    }

    /// What is different while the menu is open: presses anywhere are ours, and those beside it close it. A press that the game
    /// got before still belongs to it, with its release.
    fn at_menu(&mut self, hits: &Hits, e: MouseEvent) -> Option<Answer> {
        let mut inside = hits.menu.is_some_and(|m| m.has(e.at));
        let open = self.closed != Some(hits.menu_number);
        match e.kind {
            MouseKind::LeftDown if self.press != Press::Game => {
                let held = self.press == Press::Hold;
                let choice = hits.button(e.at).filter(|_| open);
                // The parts of the title are choices beside their list.
                inside |= choice.is_some();
                self.press = choice.map_or(Press::Ours, Press::Button);
                if open && choice.is_none() && inside && hits.scrolls && hits.hold(e.at) == Some(Hold::List) {
                    self.press = Press::Hold;
                    return Some(Answer { used: true, action: Some(Action::Hold(Hold::List, e.at)) });
                }
                if inside && held {
                    // The release of the bar was lost.
                    return Some(Answer { used: true, action: Some(Action::Drop(e.at)) });
                }
            }
            MouseKind::RightDown if self.right != RightPress::Game => self.right = RightPress::Ours,
            MouseKind::LeftDown | MouseKind::RightDown => {}
            // Beside it the wheel turns as always, and that closes it. On the title it is for the list that has just opened there.
            MouseKind::Wheel(turn) if inside || !open || hits.button(e.at).is_some() => {
                let action = (open && hits.scrolls && turn != 0).then_some(Action::Scroll { down: turn < 0 });
                return Some(Answer { used: true, action });
            }
            _ => return None,
        }
        let game = match e.kind {
            MouseKind::LeftDown => self.press == Press::Game,
            _ => self.right == RightPress::Game,
        };
        let closes = !inside && open;
        if closes {
            self.closed = Some(hits.menu_number);
        }
        Some(Answer { used: !game, action: closes.then_some(Action::CloseMenu) })
    }
}

/// A key for a text, after the keyboard's layout and its dead keys.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Typed {
    Letter(char),
    Left,
    Right,
    Home,
    End,
    /// Takes away the letter before the caret, and the one after it.
    Back,
    Delete,
    Enter,
    Escape,
    /// The text of the clipboard is on its way.
    Paste,
}

/// Who tells about a key. One press can come from two of them, not at the same moment, and has to get the same answer from both.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Source {
    /// Window messages.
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
    /// When, in milliseconds of a clock that may start again at 0.
    pub time: u32,
}

/// The last press of a key.
#[derive(Debug)]
struct KeyPress<K> {
    key: K,
    /// Kept from the game.
    used: bool,
    /// The sources that have told about it, one bit each, and those that say it is still down.
    told: u8,
    down: u8,
    /// One of them has said that it is up. The others may be late, or never say so: a window that loses the keyboard gets no
    /// message when the key comes up.
    ending: bool,
    /// The time of the last news about it.
    time: u32,
}

/// The last press of each key, whoever got it. The whole press belongs to them, with its release.
#[derive(Debug)]
struct Presses<K>(Vec<KeyPress<K>>);

impl<K> Default for Presses<K> {
    fn default() -> Self {
        Self(Vec::new())
    }
}

impl<K: PartialEq> Presses<K> {
    /// Whether the press that this belongs to is kept from the game. `None`: it belongs to none that is known. `source`: its bit.
    fn known(&mut self, key: &K, turn: Turn, source: u8, time: u32) -> Option<bool> {
        let press = self.0.iter_mut().find(|p| p.key == *key)?;
        // Above 0: after the last news.
        let since = time.wrapping_sub(press.time) as i32;
        let (told, down) = (press.told & source != 0, press.down & source != 0);
        // A short press can be over in one source before the other begins to tell about it.
        const LATE: i32 = 250;
        let same = match turn {
            Turn::Up => down || since <= 0,
            Turn::Pressed if told => false, // whatever became of the release
            _ => down || !press.ending || since <= if told { 0 } else { LATE },
        };
        if !same {
            return None;
        }
        if turn != Turn::Up {
            (press.told, press.down) = (press.told | source, press.down | source);
        } else if down {
            (press.down, press.ending) = (press.down & !source, true);
        }
        if since > 0 && (down || turn != Turn::Up) {
            press.time = time;
        }
        Some(press.used)
    }

    /// `sources`: one bit for each that has told about it.
    fn begin(&mut self, key: K, used: bool, sources: u8, time: u32) {
        let press = KeyPress { key, used, told: sources, down: sources, ending: false, time };
        match self.0.iter_mut().find(|p| p.key == press.key) {
            Some(last) => *last = press,
            None => self.0.push(press),
        }
    }
}

#[derive(Debug, Default)]
pub struct Keyboard {
    /// One for each key that can mean something here and has been pressed.
    presses: Presses<Key>,
}

impl Keyboard {
    /// Whether this key can mean something now, or did when it was pressed.
    pub fn cares(&self, hits: &Hits, key: Key) -> bool {
        matches!(key, Key::Escape | Key::PadBack)
            || hits.opens.is_some_and(|o| o.key == key)
            || self.presses.0.iter().any(|p| p.key == key)
    }

    /// `taken`: somebody else gets this press, such as the game's chat line.
    pub fn event(&mut self, hits: &Hits, taken: bool, e: KeyEvent) -> Answer {
        let (key, opens) = (e.chord.key, hits.opens);
        if let Some(used) = self.presses.known(&key, e.turn, 1 << e.source as u8, e.time) {
            return Answer { used, action: None };
        }
        if e.turn == Turn::Up || !(matches!(key, Key::Escape | Key::PadBack) || opens.is_some_and(|o| o.key == key)) {
            return Answer::default();
        }
        let action = if taken {
            None
        } else if opens == Some(e.chord) && hits.toggles {
            Some(Action::ToggleFull)
        } else if matches!(key, Key::Escape | Key::PadBack) && hits.escapes() {
            Some(Action::Escape)
        } else {
            None
        };
        let used = action.is_some();
        self.presses.begin(key, used, 1 << e.source as u8, e.time);
        Answer { used, action }
    }
}

/// Who gets the keys around the time when a name is typed: all of them, by their scan codes.
#[derive(Debug, Default)]
pub struct Capture(Presses<u8>);

/// Who tells `Capture` about a key: the window, or one of several devices that read the keyboard, counted from 1 to 7. The game and
/// the launcher each have their own, and one can be a frame behind the other.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Teller(pub u8);

impl Teller {
    pub const WINDOW: Self = Self(0);

    fn bit(self) -> u8 {
        1 << self.0.min(7)
    }
}

impl Capture {
    /// This key is down as the typing begins, for example because somebody walks. The game keeps it until it comes up.
    pub fn held(&mut self, code: u8, time: u32) {
        // Those that still belong to the last name stay ours.
        if !self.0.0.iter().any(|p| p.key == code && p.used && p.down != 0) {
            self.0.begin(code, false, u8::MAX, time);
        }
    }

    /// Whether the game must not get it. `typing`: a name is typed now.
    pub fn event(&mut self, typing: bool, code: u8, turn: Turn, by: Teller, time: u32) -> bool {
        if let Some(used) = self.0.known(&code, turn, by.bit(), time) {
            return used;
        }
        // A window hears of each press at once. One that goes on, but that nobody knows, began before the typing.
        let goes_on = turn == Turn::Down && by == Teller::WINDOW;
        let used = typing && !goes_on;
        if turn != Turn::Up {
            self.0.begin(code, used, by.bit(), time);
        }
        used && turn != Turn::Up
    }

    /// Whether a key that is kept from the game is still down. `down` knows how it is now: when the window loses the keyboard,
    /// nobody tells about the release.
    pub fn holds(&mut self, down: impl Fn(u8) -> bool) -> bool {
        for press in self.0.0.iter_mut().filter(|p| p.used && p.down != 0 && !down(p.key)) {
            (press.down, press.ending) = (0, true);
        }
        self.0.0.iter().any(|p| p.used && p.down != 0)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use MouseKind::{LeftDown, LeftUp, Other, RightDown, RightUp, Wheel};
    const MOVE: MouseKind = MouseKind::Move { down: true };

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
                play(&h, &[(LeftDown, LOCK), (MOVE, LOCK), (LeftUp, LOCK)]),
                (vec![MOVE], vec![Action::ToggleLock])
            );
            // Left it and came back; let go elsewhere; let go on another button.
            assert_eq!(
                play(&h, &[(LeftDown, ZOOM), (MOVE, WORLD), (MOVE, ZOOM), (LeftUp, ZOOM)]),
                (vec![MOVE; 2], vec![])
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
            toggles: true,
            ..Default::default()
        }
    }

    /// The right half of the full map lies under a window of the game.
    fn under_a_window() -> Hits {
        Hits { games: vec![Rect { x: 100.0, y: 0.0, w: 100.0, h: 200.0 }], ..full() }
    }

    #[test]
    fn a_window_of_the_game_gets_what_happens_on_it() {
        let (h, back) = (under_a_window(), [103.0, 100.0]);
        let all = [LeftDown, MOVE, LeftUp, LeftDown, LeftUp, RightDown, RightUp, Wheel(120), Wheel(-120)];
        for at in [[150.0; 2], back] {
            assert_eq!(play(&h, &all.map(|kind| (kind, at))), (all.to_vec(), vec![]), "{at:?}");
        }
        // A panel and the minimap are no different.
        let panel = Hits { panel: Some(h.ours.unwrap()), ..h.clone() };
        assert_eq!(play(&panel, &all.map(|kind| (kind, [150.0; 2]))), (all.to_vec(), vec![]));
        let minimap = Hits { games: h.games.clone(), ..hits(false) };
        for at in [ZOOM, [120.0, 100.0]] {
            assert_eq!(play(&minimap, &all.map(|kind| (kind, at))), (all.to_vec(), vec![]), "{at:?}");
        }
    }

    #[test]
    fn beside_the_window_of_the_game_the_map_works() {
        let (h, at) = (under_a_window(), [50.0; 2]);
        let hold = [Action::Hold(Hold::Map, at), Action::Drop(at)];
        assert_eq!(play(&h, &[(LeftDown, at), (LeftUp, at)]), (vec![], hold.to_vec()));
        assert_eq!(play(&h, &[(Wheel(1), at)]), (vec![], vec![Action::ZoomAt { closer: true, at }]));
        assert_eq!(play(&h, &[(RightDown, at), (RightUp, at)]), (vec![], vec![Action::OpenMenu(at)]));
        assert_eq!(play(&h, &[(LeftDown, [97.0, 100.0]), (LeftUp, [97.0, 100.0])]), (vec![], vec![Action::Back]));
    }

    #[test]
    fn a_press_stays_with_whoever_got_it_across_the_edge() {
        let (h, map, game) = (under_a_window(), [50.0; 2], [150.0; 2]);
        let drag = play(&h, &[(LeftDown, map), (MOVE, game), (LeftUp, game)]);
        assert_eq!(drag, (vec![MOVE], vec![Action::Hold(Hold::Map, map), Action::Drop(game)]));
        assert_eq!(play(&h, &[(RightDown, map), (RightUp, game)]), (vec![], vec![]));
        for (down, up) in [(LeftDown, LeftUp), (RightDown, RightUp)] {
            assert_eq!(play(&h, &[(down, game), (up, map)]), (vec![down, up], vec![]));
        }
        // The window opens over a button that is held.
        let (mut mouse, at) = (Mouse::default(), [100.0; 2]);
        assert!(mouse.event(&full(), MouseEvent { kind: LeftDown, at }).used);
        let up = mouse.event(&h, MouseEvent { kind: LeftUp, at });
        assert_eq!(up, Answer { used: true, action: None });
    }

    #[test]
    fn our_menu_stays_while_somebody_clicks_on_a_window_of_the_game() {
        let h = Hits { games: vec![Rect { x: 0.0, y: 0.0, w: 135.0, h: 200.0 }], ..with_menu() };
        for at in [[50.0; 2], [125.0, 130.0]] {
            let all = [LeftDown, LeftUp, RightDown, RightUp, Wheel(1)];
            assert_eq!(play(&h, &all.map(|kind| (kind, at))), (all.to_vec(), vec![]), "{at:?}");
        }
        assert_eq!(play(&h, &[(LeftDown, [180.0, 50.0])]), (vec![], vec![Action::CloseMenu]));
        // The one that lies over the game's window is ours again.
        let over = Hits { over_games: [h.menu, None], ..h };
        assert_eq!(play(&over, &[(LeftDown, [125.0, 130.0]), (LeftUp, [125.0, 130.0])]).0, []);
    }

    /// The menu on it, from 120 to 160 both ways, with a choice in its upper half and a dead one below.
    fn with_menu() -> Hits {
        let area = |y: f32, h: f32| Area { middle: [140.0, y], half: [20.0, h], round: false };
        Hits {
            menu: Some(area(140.0, 20.0)),
            choices: vec![Button { does: Action::ToggleLock, area: area(130.0, 10.0) }],
            ..full()
        }
    }
    const CHOICE: [f32; 2] = [140.0, 130.0];
    const DEAD: [f32; 2] = [140.0, 150.0];
    const FAR: [f32; 2] = [500.0; 2];

    #[test]
    fn a_right_click_is_ours_on_the_full_map_only() {
        let click = |at| [(RightDown, at), (RightUp, at)];
        let (at, none, both) = ([40.0; 2], vec![], vec![RightDown, RightUp]);
        for full_map in [Full::Open, Full::Pinned] {
            let h = Hits { full: full_map, ..full() };
            assert_eq!(play(&h, &click(at)), (vec![], vec![Action::OpenMenu(at)]));
            assert_eq!(play(&h, &click(FAR)), (both.clone(), none.clone()));
            // Whoever got the press gets the release, wherever that is.
            assert_eq!(play(&h, &[(RightDown, at), (RightUp, FAR)]), (vec![], none.clone()));
            assert_eq!(play(&h, &[(RightDown, FAR), (RightUp, at)]), (both.clone(), none.clone()));
        }
        // On the minimap it is the game's, locked or not, also on a button.
        for (locked, at) in [(true, MAP), (false, MAP), (true, ZOOM), (false, ZOOM)] {
            assert_eq!(play(&hits(locked), &click(at)), (both.clone(), none.clone()));
        }
        // Not while the map is dragged, and the drag goes on.
        let drag = [(LeftDown, at), (RightDown, at), (RightUp, at), (LeftUp, at)];
        assert_eq!(play(&full(), &drag), (vec![], vec![Action::Hold(Hold::Map, at), Action::Drop(at)]));
        let drag = [(RightDown, at), (LeftDown, at), (RightUp, at), (LeftUp, at)];
        assert_eq!(play(&full(), &drag), (vec![], vec![Action::Hold(Hold::Map, at), Action::Drop(at)]));
        // A drag whose release was lost outside the window is over.
        let lost = [(LeftDown, at), (MouseKind::Move { down: false }, at), (RightDown, at), (RightUp, at)];
        assert_eq!(play(&full(), &lost).1.last(), Some(&Action::OpenMenu(at)));
        // A release that was lost: the game may still think its button is down, but a press of ours it never knew about.
        assert_eq!(play(&full(), &[(RightDown, FAR), (RightDown, at)]), (vec![RightDown; 2], none.clone()));
        assert_eq!(play(&full(), &[(RightDown, at), (RightDown, FAR)]), (vec![RightDown], none));
    }

    #[test]
    fn a_click_beside_the_menu_closes_it_and_does_nothing_else() {
        let h = with_menu();
        // On the map, on a button of the window, on its border and out in the world.
        for at in [[40.0; 2], [100.0; 2], [185.0; 2], FAR] {
            for (down, up) in [(LeftDown, LeftUp), (RightDown, RightUp)] {
                assert_eq!(play(&h, &[(down, at), (up, at)]), (vec![], vec![Action::CloseMenu]), "{down:?} {at:?}");
                // Again before the drawing thread has closed it.
                let twice = [(down, at), (up, at), (down, at), (up, at)];
                assert_eq!(play(&h, &twice), (vec![], vec![Action::CloseMenu]));
            }
        }
        assert_eq!(play(&h, &[(Other, FAR)]), (vec![Other], vec![]));
    }

    #[test]
    fn a_choice_acts_once_and_nothing_under_the_menu_does() {
        let h = with_menu();
        let click = |at| [(LeftDown, at), (LeftUp, at)];
        assert_eq!(play(&h, &click(CHOICE)), (vec![], vec![Action::ToggleLock]));
        // The second click of a double click comes before the menu is gone.
        let twice = [click(CHOICE), click(CHOICE)].concat();
        assert_eq!(play(&h, &twice), (vec![], vec![Action::ToggleLock]));
        assert_eq!(play(&h, &click(DEAD)), (vec![], vec![]));
        assert_eq!(play(&h, &[(RightDown, CHOICE), (RightUp, CHOICE)]), (vec![], vec![]));
        assert_eq!(play(&h, &[(LeftDown, CHOICE), (LeftUp, FAR)]), (vec![], vec![]), "let go elsewhere");
        assert_eq!(play(&h, &[(LeftDown, CHOICE), (MOVE, DEAD), (LeftUp, CHOICE)]), (vec![MOVE], vec![]));
        assert_eq!(play(&h, &[(Wheel(1), CHOICE), (Wheel(-1), DEAD)]), (vec![], vec![]));
        let zoomed = Action::ZoomAt { closer: true, at: [40.0; 2] };
        assert_eq!(play(&h, &[(Wheel(1), [40.0; 2])]), (vec![], vec![zoomed]));
        assert_eq!(play(&h, &[(Wheel(1), FAR)]), (vec![Wheel(1)], vec![]));
    }

    /// A press from before the menu goes on as it began, and after the menu everything is as before.
    #[test]
    fn presses_around_the_menu() {
        let mut mouse = Mouse::default();
        let mut e = |hits: &Hits, kind, at| {
            let a = mouse.event(hits, MouseEvent { kind, at });
            (a.used, a.action)
        };
        let (map, menu) = (full(), with_menu());
        assert_eq!(e(&map, LeftDown, FAR), (false, None));
        assert_eq!(e(&menu, LeftUp, CHOICE), (false, None), "the game's");
        assert_eq!(e(&menu, LeftDown, FAR), (true, Some(Action::CloseMenu)));
        assert_eq!(e(&map, LeftUp, FAR), (true, None), "the menu is gone, the release is still ours");
        assert_eq!(e(&map, LeftDown, FAR), (false, None));
        assert_eq!(e(&map, LeftUp, FAR), (false, None));
        // A second menu knows nothing of the first.
        assert_eq!(e(&menu, LeftDown, CHOICE), (true, None));
        assert_eq!(e(&menu, LeftUp, CHOICE), (true, Some(Action::ToggleLock)));
        // Both buttons at once: no second menu while the first one closes, or nobody would see that it was gone.
        for (at, does) in [(FAR, vec![]), (CHOICE, vec![Action::ToggleLock])] {
            let mut mouse = Mouse::default();
            let mut all = |hits: &Hits, events: &[MouseKind]| -> Vec<Action> {
                let place = |kind: MouseKind| if matches!(kind, RightDown | RightUp) { [40.0; 2] } else { at };
                events
                    .iter()
                    .filter_map(|&kind| mouse.event(hits, MouseEvent { kind, at: place(kind) }).action)
                    .collect()
            };
            assert_eq!(all(&map, &[RightDown, RightUp, RightDown]), [Action::OpenMenu([40.0; 2])]);
            let closing = all(&menu, &[LeftDown, LeftUp, RightUp]);
            assert_eq!(closing, if does.is_empty() { vec![Action::CloseMenu] } else { does });
        }
        // It hid under a finger that is still down.
        assert_eq!(e(&map, RightUp, FAR), (false, None));
        // The details take its place and close as it does.
        let to_details = Hits { choices: vec![Button { does: Action::Details, ..menu.choices[0] }], ..menu.clone() };
        assert_eq!(e(&to_details, LeftDown, CHOICE), (true, None));
        assert_eq!(e(&to_details, LeftUp, CHOICE), (true, Some(Action::Details)));
        let details = Hits { choices: vec![], menu_number: 1, ..menu.clone() };
        assert_eq!(e(&details, LeftDown, FAR), (true, Some(Action::CloseMenu)));
        assert_eq!(e(&map, LeftUp, FAR), (true, None));
        assert_eq!(e(&menu, LeftDown, CHOICE), (true, None));
        assert_eq!(e(&Hits::default(), LeftUp, CHOICE), (true, None));
    }

    #[test]
    fn escape_belongs_to_the_menu_also_when_the_map_is_pinned() {
        for key in [Key::Escape, Key::PadBack] {
            let chord = Chord { ctrl: false, alt: false, shift: false, key };
            let e = KeyEvent { chord, turn: Turn::Pressed, source: Source::Messages, time: 0 };
            let press = |hits: &Hits, taken| Keyboard::default().event(hits, taken, e);
            let pinned = Hits { full: Full::Pinned, ..with_menu() };
            let closes = Answer { used: true, action: Some(Action::Escape) };
            assert_eq!([press(&with_menu(), false), press(&pinned, false)], [closes; 2]);
            assert_eq!(press(&Hits { menu: None, ..pinned }, false), Answer::default());
            assert_eq!(press(&with_menu(), true), Answer::default(), "the chat line's");
        }
    }

    #[test]
    fn the_full_map_is_dragged_and_zoomed_and_the_game_sees_nothing_of_it() {
        let (map, knob, border, button) = ([40.0; 2], [108.0; 2], [185.0; 2], [100.0; 2]);
        let hold = Action::Hold;
        assert_eq!(
            play(&full(), &[(LeftDown, map), (MOVE, WORLD), (LeftUp, WORLD)]),
            (vec![MOVE], vec![hold(Hold::Map, map), Action::Drop(WORLD)])
        );
        let presses = [(LeftDown, knob), (LeftUp, map), (LeftDown, border), (LeftUp, map)];
        assert_eq!(play(&full(), &presses), (vec![], vec![hold(Hold::Zoom, knob), Action::Drop(map)]));
        assert_eq!(play(&full(), &[(LeftDown, button), (LeftUp, button)]), (vec![], vec![Action::Back]));
        assert_eq!(
            play(&full(), &[(Wheel(120), map), (Wheel(-120), knob)]),
            (vec![], vec![Action::ZoomAt { closer: true, at: map }, Action::ZoomAt { closer: false, at: knob }])
        );
        // The release was lost outside the window: the next move ends it, or else the next press, whatever that is on.
        let up = MouseKind::Move { down: false };
        assert_eq!(
            play(&full(), &[(LeftDown, map), (up, WORLD), (MOVE, map), (LeftUp, map)]),
            (vec![up, MOVE], vec![hold(Hold::Map, map), Action::Drop(WORLD)])
        );
        assert_eq!(
            play(&full(), &[(LeftDown, map), (LeftDown, WORLD), (LeftUp, WORLD)]),
            (vec![LeftDown, LeftUp], vec![hold(Hold::Map, map), Action::Drop(WORLD)])
        );
        assert_eq!(
            play(&full(), &[(LeftDown, map), (LeftDown, button), (LeftUp, button)]),
            (vec![], vec![hold(Hold::Map, map), Action::Drop(button), Action::Back])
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
        Hits { full, toggles: true, opens: Some(OPENS), ..Hits::default() }
    }

    #[test]
    fn keys_open_and_close_the_full_map_and_a_whole_press_has_one_receiver() {
        use Turn::*;
        // Down twice, as held keys do, then up: what comes of it and who got the three.
        let press = |full, typing, chord: Chord| {
            let mut k = Keyboard::default();
            let source = Source::Messages;
            let first = k.event(&shows(full), typing, KeyEvent { chord, turn: Pressed, source, time: 0 });
            // By now it may have opened or closed, and the modifiers may be up.
            for full in [Full::Hidden, Full::Open] {
                let again = k.event(&shows(full), false, KeyEvent { chord, turn: Down, source, time: 500 });
                assert_eq!(again, Answer { used: first.used, action: None });
            }
            let up = KeyEvent { chord: Chord { alt: false, ..chord }, turn: Up, source, time: 501 };
            assert_eq!(k.event(&shows(Full::Open), true, up), Answer { used: first.used, action: None });
            assert_eq!(first.used, first.action.is_some());
            first.action
        };
        for full in [Full::Hidden, Full::Open, Full::Pinned] {
            assert_eq!(press(full, false, OPENS), Some(Action::ToggleFull));
            assert_eq!(press(full, true, OPENS), None, "typing");
            assert_eq!(press(full, false, chord(false, Key::Letter(b'M'))), None, "without Alt");
            assert_eq!(press(full, false, Chord { ctrl: true, ..OPENS }), None, "with one more");
        }
        let mut k = Keyboard::default();
        let cannot = Hits { toggles: false, ..shows(Full::Hidden) };
        let event = KeyEvent { chord: OPENS, turn: Pressed, source: Source::Messages, time: 0 };
        assert_eq!(k.event(&cannot, false, event), Answer::default(), "in a cutscene");
        for closes in [ESCAPE, BACK] {
            assert_eq!(press(Full::Open, false, closes), Some(Action::Escape));
            assert_eq!(press(Full::Pinned, false, closes), None);
            assert_eq!(press(Full::Hidden, false, closes), None);
        }
        assert_eq!(press(Full::Open, true, ESCAPE), None, "Escape ends the typing");
        let mut k = Keyboard::default();
        let other = KeyEvent { chord: chord(true, Key::F(3)), turn: Pressed, source: Source::Messages, time: 0 };
        assert_eq!(k.event(&Hits { opens: None, ..shows(Full::Open) }, false, other), Answer::default());
        assert!(k.presses.0.is_empty());
    }

    /// Plays turns of the key that opens the map: whether the game got any, and how often the key acted. A turn has its time.
    fn turns(turns: impl IntoIterator<Item = (Source, Turn, u32)>) -> (bool, usize) {
        let mut k = Keyboard::default();
        let play =
            |(source, turn, time)| k.event(&shows(Full::Hidden), false, KeyEvent { chord: OPENS, turn, source, time });
        let answers: Vec<Answer> = turns.into_iter().map(play).collect();
        (answers.iter().any(|a| !a.used), answers.iter().filter(|a| a.action.is_some()).count())
    }

    #[test]
    fn a_press_seen_in_two_ways_acts_once() {
        use Source::{Keyboard as K, Messages as M};
        use Turn::*;
        for order in [
            &[
                (M, Pressed, 0),
                (K, Down, 9),
                (M, Down, 600),
                (K, Down, 610),
                (M, Up, 620),
                (K, Down, 621),
                (K, Up, 640),
            ][..],
            // The keyboard is ahead of its messages: a repeat is still on its way when the key is up already.
            &[
                (K, Down, 0),
                (M, Pressed, 9),
                (K, Down, 600),
                (M, Down, 610),
                (K, Up, 620),
                (M, Down, 621),
                (M, Up, 640),
            ],
            // The keyboard tells in two ways itself, and the second has the times of the first.
            &[(M, Pressed, 0), (K, Down, 9), (K, Down, 1), (M, Up, 60), (K, Up, 70), (K, Up, 59)],
            // Shorter than a frame: it is over in one source before the other one begins.
            &[(M, Pressed, 0), (M, Up, 20), (K, Down, 1), (K, Up, 19)],
            &[(K, Down, 0), (K, Up, 20), (M, Pressed, 30), (M, Up, 31)],
        ] {
            assert_eq!(turns(order.iter().copied()), (false, 1), "{order:?}");
        }
        let twice = [(M, Pressed, 0), (M, Up, 20), (M, Pressed, 70), (M, Up, 90)];
        let late = twice.map(|(_, turn, time)| (K, if turn == Up { Up } else { Down }, time + 1));
        assert_eq!(turns(twice.into_iter().chain(late)), (false, 2), "two of them in one frame");
    }

    #[test]
    fn a_lost_release_does_not_spoil_the_next_press() {
        use Source::{Keyboard as K, Messages as M};
        use Turn::*;
        // The key came up while another window had the keyboard, so no message said so. The clock starts again meanwhile.
        for next in [[(K, Down), (M, Pressed)], [(M, Pressed), (K, Down)]] {
            for lost in [&[(M, Pressed), (K, Down), (K, Up)][..], &[(M, Pressed), (K, Down)], &[(M, Pressed)]] {
                let time = |start: u32| move |(n, &(source, turn))| (source, turn, start.wrapping_add(10 * n as u32));
                let all = lost.iter().enumerate().map(time(u32::MAX - 100));
                let all = all.chain(next.map(|(source, turn)| (source, turn, 400)));
                assert_eq!(turns(all), (false, 2), "{lost:?} {next:?}");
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
            for _ in 0..random(50) {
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
                let moved = MouseKind::Move { down };
                let kinds = [moved, moved, LeftDown, LeftUp, LeftUp, Wheel(1), Wheel(-1), Other, RightDown, RightUp];
                let kind = kinds[random(10) as usize];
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
                    MouseKind::Move { .. } | Other | RightDown | RightUp => {
                        assert_eq!(a, Answer::default(), "always the game's")
                    }
                }
            }
        }
        assert!(acted > 1000 && kept > acted, "{acted} of {kept}: the sequences do not test much");
    }

    const KEYS: Teller = Teller(1);
    const WINDOW: Teller = Teller::WINDOW;

    #[test]
    fn a_name_gets_whole_presses() {
        use Turn::{Down, Pressed, Up};
        let mut c = Capture::default();
        // Somebody walks and goes on walking.
        c.held(17, 0);
        assert!(!c.event(true, 17, Down, WINDOW, 10) && !c.event(true, 17, Down, KEYS, 11));
        assert!(!c.event(true, 17, Up, KEYS, 20) && !c.event(true, 17, Up, WINDOW, 25));
        // The next press of that key is a letter.
        assert!(c.event(true, 17, Pressed, WINDOW, 60) && c.event(true, 17, Down, KEYS, 70));
        assert!(c.holds(|_| true));
        assert!(c.event(true, 17, Up, WINDOW, 90) && c.event(true, 17, Up, KEYS, 95));
        assert!(!c.holds(|_| true));
        // Enter ends the typing. The game reads the keyboard only after that, and then again after its release.
        assert!(c.event(true, 28, Pressed, WINDOW, 100));
        assert!(c.event(false, 28, Down, KEYS, 130) && c.event(false, 28, Down, WINDOW, 600));
        assert!(c.event(false, 28, Up, WINDOW, 700) && c.event(false, 28, Up, KEYS, 710));
        // The game's again.
        assert!(!c.event(false, 28, Pressed, WINDOW, 2000) && !c.event(false, 28, Down, KEYS, 2010));
    }

    #[test]
    fn a_short_press_that_the_game_reads_late_is_not_its_own() {
        let mut c = Capture::default();
        assert!(c.event(true, 1, Turn::Pressed, WINDOW, 100) && c.event(false, 1, Turn::Up, WINDOW, 120));
        assert!(c.event(false, 1, Turn::Down, KEYS, 130), "the list of changes comes after that");
        assert!(c.event(false, 1, Turn::Up, KEYS, 140));
        assert!(!c.event(false, 1, Turn::Down, KEYS, 500));
    }

    /// As seen in the game: the launcher's keyboard still says "up" when the game's says "down", and the press goes on after Enter.
    #[test]
    fn two_devices_do_not_agree_for_a_moment() {
        use Turn::{Down, Pressed, Up};
        const LAUNCHERS: Teller = Teller(2);
        let mut c = Capture::default();
        assert!(c.event(true, 28, Pressed, WINDOW, 0) && c.event(true, 28, Down, KEYS, 3));
        assert!(!c.event(true, 28, Up, LAUNCHERS, 4));
        for time in [35, 70, 105] {
            assert!(c.event(false, 28, Down, KEYS, time) && c.event(false, 28, Down, LAUNCHERS, time + 1), "{time}");
        }
        assert!(c.event(false, 28, Up, LAUNCHERS, 130));
        assert!(c.event(false, 28, Down, KEYS, 131) && c.event(false, 28, Up, KEYS, 160) && c.holds(|_| true));
        assert!(c.event(false, 28, Up, WINDOW, 165) && !c.holds(|_| true));
    }

    #[test]
    fn a_release_that_nobody_tells_about() {
        let mut c = Capture::default();
        assert!(c.event(true, 30, Turn::Pressed, WINDOW, 0));
        assert!(c.holds(|_| true) && !c.holds(|_| false));
        assert!(!c.event(false, 30, Turn::Pressed, WINDOW, 900));
        assert!(!c.event(true, 31, Turn::Down, WINDOW, 1000), "held since before");
    }
}
