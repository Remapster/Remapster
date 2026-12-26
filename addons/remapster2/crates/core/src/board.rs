//! The pins as they show: those of the file with what the player did since, their pictures, and where there is room for their
//! names. What is on the maps by itself is in `labels` and `marks`.
use crate::{
    draw::{Argb, DrawList, Pixels, Rect, Tex, Upload},
    labels::{Free, Labels},
    layout::even,
    pack::{self, UNITS},
    pin_window::PinWindow,
    pins::{Change, Look, Pin, PinColour, Symbol, has_room},
    sheet::{Pictures, Sheet},
    skin::{Skin, Tint, rules},
    view::View,
    work::{Art, ArtRequest, MapId, Place},
};
use std::sync::Arc;

/// So many names get their places in one frame.
const EACH: usize = 3;
/// A symbol fills about this much of its picture.
const FILLS: f32 = 0.8;
/// Between a symbol and its name, on a screen 1080 high.
const BESIDE: f32 = 4.0;

#[derive(Default)]
pub struct Board {
    /// The last ones are on top.
    all: Vec<Own>,
    /// What is not known to be in the file yet, in its order.
    changes: Arc<Vec<Change>>,
    ids: u32,
    numbers: u32,
    /// The file was read, and is no riddle.
    good: bool,
    /// Another number for each change of `all`.
    version: u32,
    pub window: Option<PinWindow>,
    /// What a new pin looks like: as the last one that somebody chose.
    last: Look,

    /// The pictures: what they were last asked for, what `request` has, and what is in the texture.
    wants: Option<Wants>,
    asked: Keys,
    pub request: Arc<ArtRequest>,
    waiting: Option<(Pixels, Vec<Place>)>,
    there: Option<(Sheet, Keys)>,
    /// `request` is for another look or size, or its texture is lost.
    old: bool,

    /// The names that look for their places, and what those are for that have one.
    placing: Option<Placing>,
    placed: Option<Stamp>,
}

struct Own {
    /// Stays the same while the pin changes, and is never used again.
    number: u32,
    pin: Pin,
    /// The way that its name is from it, and the zoom from which on that shows.
    way: usize,
    from: f32,
}

/// The map whose pins show, whether their names do too, the colour of the symbols that can be chosen, and `Board::version`.
type Wants = (MapId, bool, Option<PinColour>, u32);
/// The map, `Labels::version` and `Board::version`.
type Stamp = (MapId, u32, u32);

/// The pictures of a sheet, in this order. Both are sorted.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Keys {
    looks: Vec<Look>,
    /// Those that have a glow: the letters of all names.
    letters: Vec<char>,
}

struct Placing {
    stamp: Stamp,
    next: usize,
    free: Free,
    /// The number of the pin, the way and the zoom.
    found: Vec<(u32, usize, f32)>,
}

/// A map in a view.
#[derive(Clone, Copy)]
pub struct Shown<'a> {
    pub view: &'a View,
    pub id: MapId,
    pub map: &'a pack::Map,
}

impl Keys {
    fn has(&self, other: &Self) -> bool {
        other.looks.iter().all(|look| self.looks.binary_search(look).is_ok())
            && other.letters.iter().all(|c| self.letters.binary_search(c).is_ok())
    }

    fn look(&self, look: &Look) -> Option<usize> {
        self.looks.binary_search(look).ok()
    }

    fn letter(&self, c: char) -> Option<usize> {
        self.letters.binary_search(&c).ok().map(|n| self.looks.len() + n)
    }
}

impl Board {
    // ---- The pins ----

    /// What the file has now, and which changes are in it.
    pub fn read(&mut self, mut pins: Vec<Pin>, applied: &[(u32, Option<Pin>)], good: bool) {
        let mut changes = (*self.changes).clone();
        changes.retain_mut(|change| {
            let Some((_, to)) = applied.iter().find(|(id, _)| *id == change.id) else { return true };
            let whole = *to == change.to;
            change.from.clone_from(to);
            !whole
        });
        if changes != *self.changes {
            self.changes = Arc::new(changes);
        }
        self.changes.iter().for_each(|change| change.apply(&mut pins));
        self.good = good;
        if self.all.iter().map(|own| &own.pin).eq(&pins) {
            return;
        }
        // Whoever is still there keeps the number. Most are where they were, one after the other.
        let mut old: Vec<_> = std::mem::take(&mut self.all).into_iter().map(Some).collect();
        let mut from = 0;
        for pin in pins {
            let count = old.len();
            let same = (0..count).map(|n| (from + n) % count).find(|n| old[*n].as_ref().is_some_and(|o| o.pin == pin));
            let own = same.and_then(|n| {
                from = n + 1;
                old[n].take()
            });
            let own = own.unwrap_or_else(|| self.own(pin));
            self.all.push(own);
        }
        self.version += 1;
        self.window.take_if(|w| !self.all.iter().any(|own| own.number == w.pin));
    }

    fn own(&mut self, pin: Pin) -> Own {
        self.numbers += 1;
        Own { number: self.numbers, pin, way: 0, from: f32::INFINITY }
    }

    pub fn get(&self, number: u32) -> Option<&Pin> {
        self.all.iter().find(|own| own.number == number).map(|own| &own.pin)
    }

    /// What there is to do for the tile thread.
    pub fn changes(&self) -> &Arc<Vec<Change>> {
        &self.changes
    }

    /// Whether the file can be written. If not, nothing can be changed.
    pub fn good(&self) -> bool {
        self.good
    }

    pub fn has_room(&self, map: MapId) -> bool {
        has_room(self.all.iter().map(|own| &own.pin), map)
    }

    /// A new one with its window, if there is room.
    pub fn add(&mut self, map: MapId, at: [i32; 2]) {
        if !self.good || !self.has_room(map) {
            return;
        }
        // The number is what makes this one another than the last.
        let look = Look { number: 0, ..self.last };
        let own = self.own(Pin { map, at, look, name: String::new() });
        self.note(None, Some(own.pin.clone()));
        self.window = Some(PinWindow::new(own.number));
        self.all.push(own);
        self.version += 1;
    }

    pub fn edit(&mut self, number: u32) {
        let there = self.good && self.get(number).is_some();
        self.window = there.then(|| PinWindow::new(number));
    }

    pub fn delete(&mut self, number: u32) {
        if !self.good {
            return;
        }
        self.window.take_if(|w| w.pin == number);
        if let Some(n) = self.all.iter().position(|own| own.number == number) {
            let pin = self.all.remove(n).pin;
            self.note(Some(pin), None);
            self.version += 1;
        }
    }

    /// Changes the pin whose window is open.
    pub fn change(&mut self, change: impl FnOnce(&mut Pin)) {
        let Some(number) = self.window.as_ref().filter(|_| self.good).map(|w| w.pin) else { return };
        let Some(own) = self.all.iter_mut().find(|own| own.number == number) else { return };
        let before = own.pin.clone();
        change(&mut own.pin);
        let after = own.pin.clone();
        if after != before {
            if after.look != before.look {
                self.last = after.look;
            }
            self.note(Some(before), Some(after));
            self.version += 1;
        }
    }

    /// One change that goes on where another one ended is the same one, so that a pin that is dragged is one change in all.
    fn note(&mut self, from: Option<Pin>, to: Option<Pin>) {
        let changes = Arc::make_mut(&mut self.changes);
        if let Some(last) = changes.iter_mut().rfind(|c| from.is_some() && c.to == from) {
            last.to = to;
        } else {
            self.ids += 1;
            changes.push(Change { id: self.ids, from, to });
        }
    }

    // ---- The pictures ----

    /// Asks for the pictures of what shows now, if some of them are not there. `map`: whose pins show, if any do; `names`: with their
    /// names. `files`: see `ArtRequest`.
    pub fn want(&mut self, map: Option<(MapId, bool)>, skin: &Skin, scale: f32, files: u32) {
        let Some((id, names)) = map else { return };
        let edited = self.window.as_ref().and_then(|w| self.get(w.pin)).map(|pin| pin.look.colour).filter(|_| names);
        let wants = (id, names, edited, self.version);
        if !self.old && self.wants == Some(wants) {
            return;
        }
        self.wants = Some(wants);
        let mut keys = Keys::default();
        for pin in self.all.iter().map(|own| &own.pin).filter(|p| p.map == id) {
            keys.looks.push(pin.look);
            if names {
                keys.letters.extend(pin.name.chars());
            }
        }
        if let Some(colour) = edited {
            keys.looks.extend(Symbol::ALL.map(|(_, symbol)| Look { symbol, colour, number: 0 }));
        }
        keys.looks.sort_unstable();
        keys.looks.dedup();
        keys.letters.sort_unstable();
        keys.letters.dedup();
        if !std::mem::take(&mut self.old) && self.asked.has(&keys) {
            return;
        }
        if keys == Keys::default() {
            (self.asked, self.waiting) = (keys, None);
            return;
        }
        let size = (even(skin.sizes.pins * scale) as u32).max(1);
        let looks = keys.looks.iter().map(|look| Art::Pin {
            symbol: look.symbol.name().into(),
            css: rules("pin", skin.colour(look.colour.tint())),
            number: look.number,
            size,
        });
        let width = 2.0 * skin.names.size.glow * scale;
        let glow = format!(
            r#"{} stroke="white" stroke-width="{width}" stroke-linejoin="round""#,
            skin.written(skin.text.size.weight, "white")
        );
        let letters = keys.letters.iter().map(|c| Art::Text {
            text: c.to_string(),
            size: (skin.text.size.menu * scale).max(1.0),
            style: glow.clone(),
        });
        let items = looks.chain(letters).collect();
        let version = self.request.version + 1;
        self.request = Arc::new(ArtRequest { version, files, css: skin.css(), items, ..Default::default() });
        (self.asked, self.waiting) = (keys, None);
    }

    /// Another look, or another size of the screen. `lost`: the texture is gone, or of no use.
    pub fn draw_again(&mut self, lost: bool) {
        self.old = true;
        self.placed = None;
        if lost {
            (self.there, self.waiting) = (None, None);
        }
    }

    pub fn drawn(&mut self, version: u32, sheet: Pixels, places: Vec<Place>) {
        if version == self.request.version && !self.asked.looks.is_empty() {
            self.waiting = Some((sheet, places));
        }
    }

    /// In a frame that has no other upload.
    pub fn upload(&mut self, uploads: &mut Vec<Upload>) {
        if uploads.is_empty()
            && let Some((pixels, places)) = self.waiting.take()
        {
            let size = [pixels.w as f32, pixels.h as f32];
            self.there = Some((Sheet { tex: Tex::Pins, size, places }, self.asked.clone()));
            uploads.push(Upload { to: Tex::Pins, pixels });
        }
    }

    // ---- What shows ----

    /// The pins of this map with their places on the screen, on whole pixels, the one with the window last.
    fn on<'a>(&'a self, s: Shown<'a>) -> impl Iterator<Item = (&'a Own, [f32; 2])> {
        let edited = self.window.as_ref().map(|w| w.pin);
        let all = move |last: bool| self.all.iter().filter(move |own| (Some(own.number) == edited) == last);
        let here = all(false).chain(all(true)).filter(move |own| own.pin.map == s.id);
        here.filter_map(move |own| Some((own, s.view.place(s.map.place(own.pin.world())?).map(f32::round))))
    }

    /// Half the width of a symbol, 0 before there is one.
    fn half(&self) -> f32 {
        self.there
            .as_ref()
            .and_then(|(sheet, _)| sheet.places.iter().find(|p| p.w > 0))
            .map_or(0.0, |p| p.w as f32 / 2.0)
    }

    /// `holds`: whether something with this half shows at a place of the screen.
    pub fn draw(&self, list: &mut DrawList, clip: Rect, s: Shown, holds: impl Fn([f32; 2], f32) -> bool) {
        let Some((sheet, keys)) = &self.there else { return };
        let (half, mut p) = (self.half(), Pictures { list, clip, sheet });
        for (own, at) in self.on(s).filter(|(_, at)| holds(*at, half)) {
            // Until the picture with the new number or colour is there, the same symbol as it was.
            let look = keys.look(&own.pin.look);
            let near = || keys.looks.iter().position(|look| look.symbol == own.pin.look.symbol);
            if let Some(n) = look.or_else(near) {
                p.picture(n, at);
            }
        }
    }

    /// The names of those that have room for them at this zoom. `main`: the sheet with the letters.
    pub fn draw_names(&self, list: &mut DrawList, clip: Rect, main: &Sheet, s: Shown, skin: &Skin, scale: f32) {
        let Some((sheet, keys)) = &self.there else { return };
        let size = skin.text.size.menu * scale;
        let half = self.half();
        let edited = self.window.as_ref().map(|w| w.pin);
        let shown = || {
            let near = |at: [f32; 2]| at[1] > clip.y - 3.0 * half && at[1] < clip.y + clip.h + 3.0 * half;
            self.on(s).filter(move |(own, at)| !own.pin.name.is_empty() && self.beside(own, s) && near(*at))
        };
        // All that lies around the letters first, so that it covers none of them.
        let start = |p: &Pictures, own: &Own, at: [f32; 2]| {
            // Above it, out of the way of the window, while that is open.
            let way = if edited == Some(own.number) { ABOVE } else { own.way };
            let place = moved(ways(p.written(&own.pin.name), size, half, scale)[way], at);
            [place.x, place.y + place.h * 0.78]
        };
        let [paper, ink] = [Tint::Paper, Tint::Ink].map(|tint| skin.colour(tint).premultiplied());
        for (own, at) in shown() {
            let start = start(&Pictures { list, clip, sheet: main }, own, at);
            Pictures { list, clip, sheet }.spell(&own.pin.name, start, paper, |c| keys.letter(c));
        }
        let mut p = Pictures { list, clip, sheet: main };
        for (own, at) in shown() {
            let start = start(&p, own, at);
            p.write(&own.pin.name, start, ink);
        }
    }

    /// Whether its name shows beside it. That of the one with the window always does.
    fn beside(&self, own: &Own, s: Shown) -> bool {
        own.from <= s.view.pixels_per_unit || self.window.as_ref().is_some_and(|w| w.pin == own.number)
    }

    /// The pin here, the one on top, with its place on the screen.
    pub fn at(&self, s: Shown, [x, y]: [f32; 2]) -> Option<(u32, [f32; 2])> {
        let near = self.half() * 0.9;
        let all = self.on(s).filter(|(_, at)| (at[0] - x).hypot(at[1] - y) < near);
        all.last().map(|(own, at)| (own.number, at))
    }

    /// The name of the pin under the mouse, if it does not show beside it.
    pub fn tip(&self, s: Shown, mouse: [f32; 2]) -> Option<(&str, [f32; 2])> {
        let (number, at) = self.at(s, mouse)?;
        let own = self.all.iter().find(|own| own.number == number)?;
        (!own.pin.name.is_empty() && !self.beside(own, s)).then_some((&*own.pin.name, at))
    }

    /// Finds room for the names, a few in each frame. Those that are there stay until all have their places, and while a window is
    /// open nothing moves.
    pub fn place_names(&mut self, labels: &Labels, main: &Pictures, s: Shown, skin: &Skin, scale: f32) {
        let half = self.half();
        let stamp = (s.id, labels.version(), self.version);
        if self.window.is_some() || self.placed == Some(stamp) || half <= 0.0 {
            return;
        }
        let of = |own: &Own| s.map.place(own.pin.world());
        if self.placing.as_ref().is_none_or(|p| p.stamp != stamp) {
            let mut free = Free::default();
            let solid = half * FILLS;
            for own in self.all.iter().filter(|own| own.pin.map == s.id) {
                let covers = Rect { x: -solid, y: -solid, w: 2.0 * solid, h: 2.0 * solid };
                of(own).into_iter().for_each(|of| free.keep(of, covers));
            }
            self.placing = Some(Placing { stamp, next: 0, free, found: Vec::new() });
        }
        let Some(placing) = &mut self.placing else { return };
        let mut left = EACH;
        while let Some(own) = self.all.get(placing.next) {
            placing.next += 1;
            if own.pin.map != s.id || own.pin.name.is_empty() {
                continue;
            }
            if let Some(of) = of(own) {
                let ways = ways(main.written(&own.pin.name), skin.text.size.menu * scale, half, scale);
                let (way, from) = labels.room(&mut placing.free, of, ways);
                placing.found.push((own.number, way, from));
            }
            left -= 1;
            if left == 0 {
                return;
            }
        }
        for (number, way, from) in std::mem::take(&mut placing.found) {
            if let Some(own) = self.all.iter_mut().find(|own| own.number == number) {
                (own.way, own.from) = (way, from);
            }
        }
        (self.placed, self.placing) = (Some(stamp), None);
    }

    /// The pictures of the symbols that can be chosen, for the window: in the colour of its pin, or in another until that is there.
    pub fn symbols(&self) -> Option<(&Sheet, impl Fn(Symbol) -> Option<usize>)> {
        let (sheet, keys) = self.there.as_ref()?;
        let colour = self.window.as_ref().and_then(|w| self.get(w.pin)).map(|pin| pin.look.colour);
        let find = move |symbol| {
            let exact = colour.and_then(|colour| keys.look(&Look { symbol, colour, number: 0 }));
            exact.or_else(|| keys.looks.iter().position(|look| look.symbol == symbol && look.number == 0))
        };
        Some((sheet, find))
    }

    /// On the map, wherever the mouse is.
    pub fn drag(&mut self, map: &pack::Map, units: [f32; 2]) {
        if let Some(at) = Pin::place(map.world(units.map(|v| v.clamp(0.0, UNITS)))) {
            self.change(|pin| pin.at = at);
        }
    }
}

/// Of the ways, the one above.
const ABOVE: usize = 3;

/// What a name covers to the right of its pin, to the left, below and above, from the middle of that.
fn ways(width: f32, size: f32, half: f32, scale: f32) -> [Rect; 4] {
    let (w, h, away) = (width.ceil(), (size * 0.95).round(), (half * FILLS + BESIDE * scale).round());
    let (x, y) = ((-w / 2.0).round(), (-h / 2.0).round());
    [[away, y], [-away - w, y], [x, away], [x, -away - h]].map(|[x, y]| Rect { x, y, w, h })
}

fn moved(r: Rect, [x, y]: [f32; 2]) -> Rect {
    Rect { x: r.x + x, y: r.y + y, ..r }
}

/// The colour of a swatch in the window.
pub fn colour(skin: &Skin, colour: PinColour) -> Argb {
    skin.colour(colour.tint()).premultiplied()
}

#[cfg(test)]
mod tests {
    use super::*;

    const MAP: MapId = MapId { zone: 1, map: 0 };

    fn pin(east: i32) -> Pin {
        Pin { map: MAP, at: [east, 0], look: Look::default(), name: String::new() }
    }

    fn board(pins: &[i32]) -> Board {
        let mut board = Board::default();
        board.read(pins.iter().map(|e| pin(*e)).collect(), &[], true);
        board
    }

    fn easts(board: &Board) -> Vec<i32> {
        board.all.iter().map(|own| own.pin.at[0]).collect()
    }

    #[test]
    fn a_pin_that_is_dragged_is_one_change_and_stays_while_the_file_is_written() {
        let mut board = board(&[1, 2, 3]);
        let number = board.all[1].number;
        board.edit(number);
        for east in 20..90 {
            board.change(|pin| pin.at[0] = east);
        }
        let changes = |board: &Board| {
            let one = |p: &Option<Pin>| p.as_ref().map(|p| p.at[0]);
            board.changes().iter().map(|c| (c.id, one(&c.from), one(&c.to))).collect::<Vec<_>>()
        };
        assert_eq!(changes(&board), [(1, Some(2), Some(89))]);
        // The file has it as it was in the middle of that.
        board.read(vec![pin(1), pin(40), pin(3)], &[(1, Some(pin(40)))], true);
        assert_eq!((easts(&board), changes(&board)), (vec![1, 89, 3], vec![(1, Some(40), Some(89))]));
        assert!(board.window.is_some() && board.all[1].number == number);
        board.read(vec![pin(1), pin(3), pin(89)], &[(1, Some(pin(89)))], true);
        assert_eq!((easts(&board), changes(&board)), (vec![1, 3, 89], vec![]));
        assert_eq!(board.all[2].number, number);
        // Another game deletes it.
        board.read(vec![pin(1), pin(3)], &[], true);
        assert!(board.window.is_none() && easts(&board) == [1, 3]);
    }

    #[test]
    fn what_is_not_in_the_file_yet_goes_on_top_of_what_is() {
        let mut board = board(&[1]);
        board.add(MAP, [5, 0]);
        board.delete(board.all[0].number);
        // Another game has added one meanwhile, and the file does not know of ours.
        board.read(vec![pin(1), pin(7)], &[], true);
        assert_eq!(easts(&board), [7, 5]);
        // Added and deleted before anybody wrote it.
        board.delete(board.all[1].number);
        assert_eq!(board.changes().iter().filter(|c| c.to.is_none()).count(), 2);
        board.read(vec![pin(7)], &[(1, None), (2, None)], true);
        assert!(easts(&board) == [7] && board.changes().is_empty());
    }

    #[test]
    fn nothing_changes_while_the_file_cannot_be_read() {
        let mut board = board(&[1]);
        board.edit(board.all[0].number);
        board.read(vec![pin(1)], &[], false);
        board.change(|pin| pin.at[0] = 9);
        board.add(MAP, [5, 0]);
        board.delete(board.all[0].number);
        assert!(easts(&board) == [1] && board.changes().is_empty());
        assert!(Board::default().window.is_none() && !Board::default().good());
    }

    #[test]
    fn only_the_pictures_that_show_are_asked_for() {
        let mut board = board(&[1, 2]);
        board.all[1].pin.look = Look { symbol: Symbol::Tough, colour: PinColour::Blue, number: 3 };
        board.all[1].pin.name = "abba".into();
        let skin = Skin::paper();
        let ask = |board: &mut Board, map, names| {
            board.want(Some((map, names)), &skin, 1.0, 1);
            (board.request.version, board.request.items.len())
        };
        assert_eq!(ask(&mut board, MapId { zone: 2, map: 0 }, true), (0, 0));
        assert_eq!(ask(&mut board, MAP, false), (1, 2));
        assert_eq!(ask(&mut board, MAP, true), (2, 4));
        assert_eq!(ask(&mut board, MAP, false), (2, 4), "all of it is there");
        board.edit(board.all[1].number);
        // Both pins, all symbols in blue, and two letters.
        assert_eq!(ask(&mut board, MAP, true), (3, 2 + 15 + 2));
        // The window has them in the colour of its pin, also a circle, which another pin has in red.
        board.there = Some((Sheet { tex: Tex::Pins, size: [1.0; 2], places: Vec::new() }, board.asked.clone()));
        let found = Symbol::ALL.map(|(_, symbol)| board.symbols().unwrap().1(symbol).map(|n| board.asked.looks[n]));
        assert_eq!(found, Symbol::ALL.map(|(_, symbol)| Some(Look { symbol, colour: PinColour::Blue, number: 0 })));
        board.draw_again(true);
        assert_eq!(ask(&mut board, MAP, true).0, 4);
    }
}
