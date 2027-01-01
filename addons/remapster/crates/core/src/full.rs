//! The state of the full map: open or not, what it shows and the way there, and what the mouse holds. It draws nothing.
use crate::{
    input,
    pack::{Bounds, UNITS},
    state::Hold,
    view::{self, View, Zoom},
    window::Window,
    work::MapId,
};
use std::collections::VecDeque;

/// Pixels per map unit on a screen 1080 high, at the most.
pub const CLOSEST: f32 = 32.0;
/// The same for a map that opens: a tiny one does not fill the window.
const OPENING: f32 = 4.0;
/// How far a dragged map can be pulled past the window's edge, as a share of the window's shorter side.
const SLACK: f32 = 0.15;
/// What is kept free beside what is drawn, and above and below it, as shares of the same side. The names have one size at every
/// zoom and start inside. With more than `SLACK` the map would jump when it is taken hold of.
const ROOM: [f32; 2] = [SLACK, 0.06];
/// A press that moves less than this many pixels, on a screen 1080 high, does not drag the map.
pub const STILL: f32 = 3.0;
/// Steps back that are remembered.
const HISTORY: usize = 32;
/// How long "No map yet" stays after a click, in seconds, and how much of that it takes to fade.
const SAID: f32 = 2.5;
const FADE: f32 = 0.4;
/// So long a menu of the game has to stay open, in seconds, for a map that somebody asks for meanwhile to show over it. A command is
/// typed in such a menu too, and that one closes at once.
const LINGERS: f32 = 0.2;

const MIDDLE: [f32; 2] = [UNITS / 2.0; 2];

/// Where every map of the player's opens.
const OPENS: Look = Look::Player { middle: false };

#[derive(Clone, Copy, Debug, PartialEq)]
enum Look {
    /// At the player, on whichever map that is. `middle`: they are in the middle of the window. Else they are only in the window, with as much as it can hold of what is drawn.
    Player { middle: bool },
    /// At a place of a map, in map units.
    Place(MapId, [f32; 2]),
}

/// What the left button holds.
#[derive(Clone, Copy, Debug)]
struct Held {
    hold: Hold,
    /// The snapshot from before the press: where it says the mouse is does not count.
    before: u32,
    from: [f32; 2],
    moved: bool,
    /// Where it looked, for a press that turns out to be only a click.
    looked: Look,
    /// Zoom: how far from the knob's middle it was taken.
    off: f32,
}

/// Where it looked before.
#[derive(Clone, Copy, Debug)]
struct Step {
    look: Look,
    zoom: f32,
    opened: Option<MapId>,
}

/// This place of the map stays at this place of the screen.
#[derive(Clone, Copy, Debug)]
struct Fixed {
    units: [f32; 2],
    screen: [f32; 2],
    /// It is on its way to the middle of the window.
    glides: bool,
}

/// The player, for one frame. `None` for a place that is not known.
pub type Player = Option<(MapId, Option<[f32; 2]>)>;

/// The mouse, and the number of the snapshot that says so.
#[derive(Clone, Copy, Debug, Default)]
pub struct Pointer {
    pub at: Option<[f32; 2]>,
    pub number: u32,
}

#[derive(Debug)]
pub struct Full {
    open: bool,
    pinned: bool,
    look: Look,
    zoom: Zoom,
    /// The map that the zoom is for. Any other one opens with all that is drawn on it.
    opened: Option<MapId>,
    /// Somebody chose the zoom: it stays when the player takes the stairs.
    chosen: bool,
    /// The last one is the newest.
    history: VecDeque<Step>,
    held: Option<Held>,
    fixed: Option<Fixed>,
    /// On the way back to the player.
    joining: bool,
    /// Seconds for which "No map yet" still shows.
    said: f32,
    /// The last frame: which map, and how it lay on the screen.
    shown: Option<(MapId, View)>,
    number: u32,
    asked: Option<Asked>,
}

/// Somebody asked for the map while a menu of the game was open, and the menu is still there.
#[derive(Debug)]
struct Asked {
    /// Seconds since then.
    waited: f32,
    /// The menu hid an open map. If that menu was only the line of the command, it was asked to close.
    was_open: bool,
}

impl Default for Full {
    fn default() -> Self {
        Self {
            open: false,
            pinned: false,
            look: OPENS,
            // The first frame sets the limits, and then what the map needs.
            zoom: Zoom::new(1.0, 1.0, 1.0),
            opened: None,
            chosen: false,
            history: VecDeque::new(),
            held: None,
            fixed: None,
            joining: false,
            said: 0.0,
            shown: None,
            number: 0,
            asked: None,
        }
    }
}

impl Full {
    /// Whether it can be seen, with or without one of the game's menus open.
    pub fn visible(&self, menu_open: bool) -> bool {
        self.open && (self.pinned || !menu_open)
    }

    /// For the keys, while it can be seen.
    pub fn keys(&self) -> input::Full {
        if self.pinned { input::Full::Pinned } else { input::Full::Open }
    }

    pub fn pinned(&self) -> bool {
        self.pinned
    }

    pub fn holding(&self) -> bool {
        self.held.is_some()
    }

    pub fn zoom_share(&self) -> f32 {
        self.zoom.share()
    }

    pub fn can_go_back(&self) -> bool {
        !self.history.is_empty()
    }

    /// False while `centre` would change nothing.
    pub fn can_centre(&self) -> bool {
        self.look != Look::Player { middle: true }
    }

    /// How strongly "No map yet" shows, 0 to 1.
    pub fn message(&self) -> f32 {
        (self.said / FADE).min(1.0)
    }

    /// Always opens the same way: the player's map, all that is drawn on it, not pinned. What becomes of one that a menu of the game
    /// hides `wait` finds out.
    pub fn toggle(&mut self, menu_open: bool) {
        let (was_open, hidden) = (self.open, self.open && !self.visible(menu_open) && self.asked.is_none());
        if !hidden {
            self.close();
            self.open = !was_open;
        }
        self.asked = (self.open && menu_open).then_some(Asked { waited: 0.0, was_open });
    }

    /// Somebody who asks for it under a menu that stays open wants to see it now: only a pinned one shows there. A menu that is gone
    /// at once was the line of the command, and before that line the map was open or not.
    pub fn wait(&mut self, passed: f32, menu_open: bool) {
        let Some(asked) = &mut self.asked else { return };
        asked.waited += passed;
        if !menu_open {
            if asked.was_open {
                self.close();
            }
            self.asked = None;
        } else if asked.waited >= LINGERS {
            (self.pinned, self.asked) = (true, None);
        }
    }

    pub fn close(&mut self) {
        *self = Self::default();
    }

    /// One that shows without being open, as the settings show it, is open from now on. Under a menu that is there only a pinned one
    /// shows. False when it was open already.
    pub fn keep(&mut self, pinned: bool) -> bool {
        let new = !self.open;
        if new {
            (self.open, self.pinned) = (true, pinned);
        }
        new
    }

    pub fn toggle_pin(&mut self) {
        self.pinned = self.open && !self.pinned;
        self.asked = None;
    }

    /// It cannot be seen now. A press that is still on it ends here, as its release may never come. Of one that is not open, which the
    /// settings have shown, nothing is left.
    pub fn hide(&mut self) {
        if !self.open {
            return self.close();
        }
        self.release();
        self.shown = None;
    }

    /// The window moves or gets another size: nothing of the map belongs to a place of the screen any more.
    pub fn let_go(&mut self) {
        self.release();
        self.fixed = None;
    }

    /// To the player, at the same zoom. `home` is their map.
    pub fn centre(&mut self, home: Option<MapId>) {
        self.release();
        // Not by what shows: the line of a command in chat hides that.
        if matches!(self.look, Look::Place(map, _) if Some(map) != home) {
            self.remember();
        }
        self.chosen = true;
        self.follow(true);
    }

    /// Glides to the player when the map stays the same one; `frame` knows.
    fn follow(&mut self, middle: bool) {
        (self.look, self.fixed, self.joining) = (Look::Player { middle }, None, true);
    }

    /// The way back leads to what shows now.
    fn remember(&mut self) {
        if self.history.len() == HISTORY {
            self.history.pop_front();
        }
        self.history.push_back(self.step());
    }

    /// Shows a map, all that is drawn on it; `None` when there is no such map yet. `home` is the player's.
    pub fn go(&mut self, map: Option<MapId>, home: Option<MapId>) {
        let Some(map) = map else {
            self.said = SAID;
            return;
        };
        if self.shown.is_some_and(|(shown, _)| shown == map) {
            return;
        }
        self.release();
        self.remember();
        // `frame` finds the place, as it does for every map that opens.
        self.look = if Some(map) == home { OPENS } else { Look::Place(map, MIDDLE) };
        (self.fixed, self.joining, self.said, self.chosen) = (None, false, 0.0, false);
    }

    pub fn back(&mut self) {
        self.release();
        if let Some(before) = self.history.pop_back() {
            self.step_back(before);
        }
    }

    fn step(&self) -> Step {
        Step { look: self.look, zoom: self.zoom.now(), opened: self.opened }
    }

    fn step_back(&mut self, to: Step) {
        (self.look, self.opened, self.chosen) = (to.look, to.opened, false);
        (self.fixed, self.joining, self.said) = (None, false, 0.0);
        self.zoom.jump(to.zoom);
    }

    /// One step, about the middle of the window.
    pub fn zoom(&mut self, closer: bool) {
        self.fixed = self.fixed.filter(|_| self.holding());
        self.chosen = true;
        self.zoom.step(closer);
    }

    /// One step, about this place of the screen. So it does not follow the player any more, whose place would be the middle.
    pub fn zoom_at(&mut self, closer: bool, at: [f32; 2]) {
        let before = self.zoom.target();
        self.chosen = true;
        self.zoom.step(closer);
        if self.zoom.target() != before && !self.holding() && finite(at) {
            self.fix(at);
        }
    }

    fn fix(&mut self, screen: [f32; 2]) {
        if let Some((map, view)) = self.shown {
            self.look = Look::Place(map, view.at);
            self.fixed = Some(Fixed { units: view.units(screen), screen, glides: false });
            self.joining = false;
        }
    }

    /// What shows now.
    pub fn shown(&self) -> Option<(MapId, View)> {
        self.shown
    }

    /// This place of the map that shows glides to the middle of the window. It does not follow the player any more.
    pub fn centre_on(&mut self, units: [f32; 2]) {
        self.release();
        if let Some((_, view)) = self.shown.filter(|_| finite(units)) {
            self.fix(view.place(units));
            self.fixed.iter_mut().for_each(|f| f.glides = true);
            self.chosen = true;
        }
    }

    pub fn hold(&mut self, hold: Hold, at: [f32; 2], window: &Window) {
        self.release();
        if self.shown.is_none() || !finite(at) {
            return;
        }
        let looked = self.look;
        let off = at[1] - window.knob(self.zoom.share())[1];
        // Anywhere else on its line the knob comes to the mouse.
        let off = if off.abs() < window.knob_size() / 2.0 { off } else { 0.0 };
        self.held = Some(Held { hold, before: self.number, from: at, moved: false, looked, off });
        match hold {
            Hold::Map => self.fix(at),
            Hold::Move(_) | Hold::Corner(..) | Hold::Part(_) | Hold::Pin | Hold::List | Hold::Frame(_) => {
                self.held = None
            }
            Hold::Zoom => {
                self.fixed = None;
                self.drag(at, window);
            }
        }
    }

    pub fn drop(&mut self, at: [f32; 2], window: &Window) {
        self.drag(at, window);
        self.release();
    }

    /// The mouse is here, with the button down.
    fn drag(&mut self, at: [f32; 2], window: &Window) {
        let Some(held) = self.held.as_mut().filter(|_| finite(at)) else { return };
        let still = STILL * window.screen_scale;
        held.moved |= (at[0] - held.from[0]).abs().max((at[1] - held.from[1]).abs()) >= still;
        match held.hold {
            Hold::Map => {
                if let Some(fixed) = &mut self.fixed {
                    fixed.screen = at;
                }
            }
            Hold::Zoom => {
                self.chosen = true;
                self.zoom.jump_to_share(window.share(at[1] - held.off));
            }
            Hold::Move(_) | Hold::Corner(..) | Hold::Part(_) | Hold::Pin | Hold::List | Hold::Frame(_) => {}
        }
    }

    /// Nothing is held any more. What was only a click on the map lets it go on following the player.
    fn release(&mut self) {
        if let Some(held) = self.held.take()
            && held.hold == Hold::Map
            && !held.moved
            && let Look::Player { middle } = held.looked
        {
            self.follow(middle);
        }
    }

    /// Which map to show and where it lies on the screen; `None` when the player's own cannot be shown. `there` has what is
    /// drawn on a map, or `None` when it cannot be shown.
    pub fn frame(
        &mut self,
        seconds: f32,
        window: &Window,
        player: Player,
        pointer: Pointer,
        there: impl Fn(MapId) -> Option<Bounds>,
    ) -> Option<(MapId, View)> {
        self.said = (self.said - seconds).max(0.0);
        // Damaged, which shows only when somebody tries to draw it: as if nobody had ever gone there.
        while let Look::Place(map, _) = self.look
            && there(map).is_none()
        {
            self.release();
            let before = self.history.pop_back();
            self.step_back(before.unwrap_or(Step { look: OPENS, ..self.step() }));
            self.said = SAID;
        }

        let [w, h] = [window.map.w, window.map.h];
        let fit = w.min(h) / (UNITS * window.screen_scale);
        self.zoom.limit(fit, CLOSEST.max(fit));
        self.number = pointer.number;
        if let (Some(at), Some(held)) = (pointer.at, self.held)
            && pointer.number != held.before
        {
            self.drag(at, window);
        }

        let before = self.shown.take();
        let map = match self.look {
            Look::Player { .. } => player.map(|(map, _)| map),
            Look::Place(map, _) => Some(map),
        };
        let Some((map, drawn)) = map.and_then(|map| Some((map, there(map)?))) else {
            self.held = None;
            return None;
        };
        let opens = self.opened.replace(map) != Some(map);
        if opens && !self.chosen {
            self.zoom.jump(opening(window, drawn));
        }
        let zoom = self.zoom.advance(seconds) * window.screen_scale;
        let before = before.filter(|(shown, _)| *shown == map).map(|(_, view)| view);
        let last = before.map(|view| view.at);
        let middle = window.map.middle();
        // A map that is smaller than the window stays inside it, a larger one fills it, both but for the slack.
        let far = |zoom: f32| [w, h].map(|side| ((side - UNITS * zoom).abs() / 2.0 + SLACK * w.min(h)) / zoom);
        // With the player in the middle it can be farther out. From there it goes on without a jump, and not farther.
        let out = before.map_or([0.0; 2], |view| {
            let far = far(view.pixels_per_unit);
            [0, 1].map(|i| ((view.at[i] - MIDDLE[i]).abs() - far[i]).max(0.0))
        });
        let near = |at: [f32; 2]| {
            let far = far(zoom);
            [0, 1].map(|i| at[i].clamp(MIDDLE[i] - far[i] - out[i], MIDDLE[i] + far[i] + out[i]))
        };
        let at = match self.look {
            Look::Player { middle } => {
                let player = player.and_then(|(_, at)| at).or(last);
                let to = match player.filter(|at| middle && finite(*at)) {
                    Some(at) => at.map(|v| v.clamp(0.0, UNITS)),
                    None => framed(window, zoom, drawn, player),
                };
                self.joined(last, to, seconds, zoom)
            }
            Look::Place(_, at) => {
                if let Some(f) = self.fixed.as_mut().filter(|f| f.glides) {
                    let left = (-view::SPEED * seconds).exp();
                    f.screen = [0, 1].map(|i| middle[i] + (f.screen[i] - middle[i]) * left);
                    if [0, 1].iter().all(|i| (f.screen[*i] - middle[*i]).abs() < 0.5) {
                        (f.screen, f.glides) = (middle, false);
                    }
                }
                let at = if opens { framed(window, zoom, drawn, None) } else { at };
                let at = match self.fixed {
                    Some(f) => [0, 1].map(|i| f.units[i] - (f.screen[i] - middle[i]) / zoom),
                    None => at,
                };
                let at = near(at);
                self.look = Look::Place(map, at);
                at
            }
        };
        if !self.holding() && self.zoom.now() == self.zoom.target() && !self.fixed.is_some_and(|f| f.glides) {
            self.fixed = None;
        }
        self.shown = Some((map, View::new(at, middle, zoom, 0.0)));
        self.shown
    }

    /// Where to look on the way back to the player at `to`.
    fn joined(&mut self, last: Option<[f32; 2]>, to: [f32; 2], seconds: f32, zoom: f32) -> [f32; 2] {
        let Some(last) = last.filter(|_| self.joining) else {
            self.joining = false;
            return to;
        };
        let left = (-view::SPEED * seconds).exp();
        let at = [0, 1].map(|i| to[i] + (last[i] - to[i]) * left);
        self.joining = [0, 1].iter().any(|i| (at[*i] - to[*i]).abs() * zoom > 0.5);
        if self.joining { at } else { to }
    }
}

fn room(window: &Window) -> [f32; 2] {
    ROOM.map(|share| share * window.map.w.min(window.map.h))
}

/// The zoom at which what is drawn fills the window, with room around it.
fn opening(window: &Window, [left, top, right, bottom]: Bounds) -> f32 {
    let [x, y] = room(window);
    let closest = ((window.map.w - 2.0 * x) / (right - left)).min((window.map.h - 2.0 * y) / (bottom - top));
    (closest / window.screen_scale).min(OPENING)
}

/// Where to look to have the player in the window, and of what is drawn as much as it can hold: when that is all, the view
/// stands still while the player walks.
fn framed(window: &Window, zoom: f32, drawn: Bounds, player: Option<[f32; 2]>) -> [f32; 2] {
    let (room, sides) = (room(window), [window.map.w, window.map.h]);
    [0, 1].map(|i| {
        let (side, room) = (sides[i] / zoom, room[i] / zoom);
        let (start, end) = (drawn[i], drawn[i + 2]);
        let player = player.map_or((start + end) / 2.0, |at| at[i].clamp(0.0, UNITS));
        // Beside the floor, where nothing is drawn, the arrow should show too.
        let (from, to) = (start.min(player), end.max(player));
        let hidden = (to - from - side).max(0.0);
        let far = (hidden / 2.0 + room.min(hidden)).max(0.0);
        let at = player.clamp((from + to) / 2.0 - far, (from + to) / 2.0 + far);
        // No more empty space past the sheet's edge than the names need.
        let (from, to) = ((from - room).min(0.0), (to + room).max(UNITS));
        let far = (to - from - side).abs() / 2.0;
        at.clamp((from + to) / 2.0 - far, (from + to) / 2.0 + far)
    })
}

fn finite(at: [f32; 2]) -> bool {
    at.iter().all(|v| v.is_finite())
}
