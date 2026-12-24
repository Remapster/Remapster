//! The state of the full map: open or not, what it shows and the way there, and what the mouse holds. It draws nothing.
use crate::{
    input,
    pack::UNITS,
    skin,
    state::Hold,
    view::{self, View, Zoom},
    window::Window,
    work::MapId,
};
use std::collections::VecDeque;

/// Pixels per map unit on a screen 1080 high, at the most.
const CLOSEST: f32 = 16.0;
/// How far a dragged map can be pulled past the window's edge, as a share of the window's shorter side.
const SLACK: f32 = 0.15;
/// A press that moves less than this many pixels, on a screen 1080 high, does not drag the map.
const STILL: f32 = 3.0;
/// Steps back that are remembered.
const HISTORY: usize = 32;
/// How long "No map yet" stays after a click, in seconds, and how much of that it takes to fade.
const SAID: f32 = 2.5;
const FADE: f32 = 0.4;

const MIDDLE: [f32; 2] = [UNITS / 2.0; 2];

#[derive(Clone, Copy, Debug, PartialEq)]
enum Look {
    /// At the player, on whichever map that is.
    Player,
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

/// This place of the map stays at this place of the screen.
#[derive(Clone, Copy, Debug)]
struct Fixed {
    units: [f32; 2],
    screen: [f32; 2],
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
    /// Where it looked before, and how close. The last one is the newest.
    history: VecDeque<(Look, f32)>,
    held: Option<Held>,
    fixed: Option<Fixed>,
    /// On the way back to the player.
    joining: bool,
    /// Seconds for which "No map yet" still shows.
    said: f32,
    /// The last frame: which map, and how it lay on the screen.
    shown: Option<(MapId, View)>,
    number: u32,
}

impl Default for Full {
    fn default() -> Self {
        Self {
            open: false,
            pinned: false,
            look: Look::Player,
            // The first frame sets the limits, and then all of the map shows.
            zoom: Zoom::new(skin::Zoom { min: 1.0, max: 1.0, start: 1.0 }),
            history: VecDeque::new(),
            held: None,
            fixed: None,
            joining: false,
            said: 0.0,
            shown: None,
            number: 0,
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
        self.look != Look::Player || self.can_go_back()
    }

    /// How strongly "No map yet" shows, 0 to 1.
    pub fn message(&self) -> f32 {
        (self.said / FADE).min(1.0)
    }

    /// Always opens the same way: at the player, all of the map, not pinned.
    pub fn toggle(&mut self) {
        let open = !self.open;
        self.close();
        self.open = open;
    }

    pub fn close(&mut self) {
        *self = Self::default();
    }

    pub fn toggle_pin(&mut self) {
        self.pinned = self.open && !self.pinned;
    }

    /// It cannot be seen now. A press that is still on it ends here, as its release may never come.
    pub fn hide(&mut self) {
        self.release();
        self.shown = None;
    }

    pub fn centre(&mut self) {
        self.release();
        self.history.clear();
        self.follow();
    }

    /// Glides to the player when the map stays the same one; `frame` knows.
    fn follow(&mut self) {
        (self.look, self.fixed, self.joining) = (Look::Player, None, true);
    }

    /// Shows a map, all of it; `None` when there is no such map yet. `home` is the player's.
    pub fn go(&mut self, map: Option<MapId>, home: Option<MapId>) {
        if !self.open {
            return;
        }
        let Some(map) = map else {
            self.said = SAID;
            return;
        };
        if self.shown.is_some_and(|(shown, _)| shown == map) {
            return;
        }
        self.release();
        if self.history.len() == HISTORY {
            self.history.pop_front();
        }
        self.history.push_back((self.look, self.zoom.now()));
        self.look = if Some(map) == home { Look::Player } else { Look::Place(map, MIDDLE) };
        (self.fixed, self.joining, self.said) = (None, false, 0.0);
        self.zoom.fit();
    }

    pub fn back(&mut self) {
        self.release();
        if let Some(before) = self.history.pop_back() {
            self.step_back(before);
        }
    }

    fn step_back(&mut self, (look, zoom): (Look, f32)) {
        (self.look, self.fixed, self.joining, self.said) = (look, None, false, 0.0);
        self.zoom.jump(zoom);
    }

    /// One step, about the middle of the window.
    pub fn zoom(&mut self, closer: bool) {
        self.fixed = self.fixed.filter(|_| self.holding());
        self.zoom.step(closer);
    }

    /// One step, about this place of the screen. So it does not follow the player any more, whose place would be the middle.
    pub fn zoom_at(&mut self, closer: bool, at: [f32; 2]) {
        let before = self.zoom.target();
        self.zoom.step(closer);
        if self.zoom.target() != before && !self.holding() && finite(at) {
            self.fix(at);
        }
    }

    fn fix(&mut self, screen: [f32; 2]) {
        if let Some((map, view)) = self.shown {
            self.look = Look::Place(map, view.at);
            self.fixed = Some(Fixed { units: view.units(screen), screen });
            self.joining = false;
        }
    }

    pub fn hold(&mut self, hold: Hold, at: [f32; 2], window: &Window) {
        self.release();
        if self.shown.is_none() || !finite(at) {
            return;
        }
        let looked = self.look;
        let off = at[0] - window.knob(self.zoom.share())[0];
        // Anywhere else on its line the knob comes to the mouse.
        let off = if off.abs() < window.knob_size() / 2.0 { off } else { 0.0 };
        self.held = Some(Held { hold, before: self.number, from: at, moved: false, looked, off });
        match hold {
            Hold::Map => self.fix(at),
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
        let still = STILL * window.scale;
        held.moved |= (at[0] - held.from[0]).abs().max((at[1] - held.from[1]).abs()) >= still;
        match held.hold {
            Hold::Map => {
                if let Some(fixed) = &mut self.fixed {
                    fixed.screen = at;
                }
            }
            Hold::Zoom => self.zoom.jump_to_share(window.share(at[0] - held.off)),
        }
    }

    /// Nothing is held any more. What was only a click on the map lets it go on following the player.
    fn release(&mut self) {
        if let Some(held) = self.held.take()
            && held.hold == Hold::Map
            && !held.moved
            && held.looked == Look::Player
        {
            self.follow();
        }
    }

    /// Which map to show and where it lies on the screen; `None` when the player's own cannot be shown. `there` says whether a
    /// map can be drawn.
    pub fn frame(
        &mut self,
        seconds: f32,
        window: &Window,
        player: Player,
        pointer: Pointer,
        there: impl Fn(MapId) -> bool,
    ) -> Option<(MapId, View)> {
        self.said = (self.said - seconds).max(0.0);
        // Damaged, which shows only when somebody tries to draw it: as if nobody had ever gone there.
        while let Look::Place(map, _) = self.look
            && !there(map)
        {
            self.release();
            let before = self.history.pop_back();
            self.step_back(before.unwrap_or((Look::Player, self.zoom.now())));
            self.said = SAID;
        }

        let [w, h] = [window.map.w, window.map.h];
        let fit = w.min(h) / (UNITS * window.scale);
        self.zoom.limit(fit, CLOSEST.max(fit));
        self.number = pointer.number;
        if let (Some(at), Some(held)) = (pointer.at, self.held)
            && pointer.number != held.before
        {
            self.drag(at, window);
        }
        let zoom = self.zoom.after(seconds) * window.scale;

        let before = self.shown.take();
        let map = match self.look {
            Look::Player => player.map(|(map, _)| map),
            Look::Place(map, _) => Some(map),
        };
        let Some(map) = map else {
            self.held = None;
            return None;
        };
        let last = before.filter(|(shown, _)| *shown == map).map(|(_, view)| view.at);
        // As far from the middle of the map as the window may look. A map that is smaller than the window stays inside it, a
        // larger one fills it, both but for the slack.
        let limited = |at: [f32; 2], slack: f32| {
            let far = [w, h].map(|side| ((side - UNITS * zoom).abs() / 2.0 + slack) / zoom);
            [0, 1].map(|i| at[i].clamp(MIDDLE[i] - far[i], MIDDLE[i] + far[i]))
        };
        let middle = window.map.middle();
        let at = match self.look {
            Look::Player => {
                let at = player.and_then(|(_, at)| at).or(last).unwrap_or(MIDDLE);
                // All of a small map shows, also when the player is at its edge.
                let to = [0, 1].map(|i| if UNITS * zoom <= [w, h][i] { MIDDLE[i] } else { limited(at, 0.0)[i] });
                self.joined(last, to, seconds, zoom)
            }
            Look::Place(_, at) => {
                let at = match self.fixed {
                    Some(f) => [0, 1].map(|i| f.units[i] - (f.screen[i] - middle[i]) / zoom),
                    None => at,
                };
                let at = limited(at, SLACK * w.min(h));
                self.look = Look::Place(map, at);
                at
            }
        };
        if !self.holding() && self.zoom.now() == self.zoom.target() {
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

fn finite(at: [f32; 2]) -> bool {
    at.iter().all(|v| v.is_finite())
}
