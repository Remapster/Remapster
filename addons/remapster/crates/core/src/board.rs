//! The pins as they show: those of the file with what the player did since, their pictures, and where there is room for their
//! names. What is on the maps by itself is in `labels` and `marks`.
use crate::{
    draw::{Argb, DrawList, Pixels, Rect, Tex, Upload, length},
    labels::{Free, Labels},
    map_look::Tone,
    minimap::even,
    pack::{self, UNITS},
    pin_window::PinWindow,
    pins::{Change, Look, Pin, PinColour, Symbol, has_room},
    read::Colour,
    sheet::{Pictures, Sheet},
    theme::{Theme, Tint, rules},
    view::View,
    widget::Widget,
    work::{Art, ArtRequest, MapId, OnSheet},
};
use std::sync::Arc;

/// So many names get their places in one frame.
const EACH: usize = 3;
/// A symbol fills about this much of its picture.
const FILLS: f32 = 0.8;
/// Between a symbol and its name, on a screen 1080 high.
const BESIDE: f32 = 5.5;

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

    /// The pictures: what they were last asked for, what `asked` has, and what is in the texture.
    wants: Option<Wants>,
    keys: Keys,
    of: Widget,
    pub asked: Arc<ArtRequest>,
    coming: Option<(Pixels, Vec<OnSheet>)>,
    ready: Option<(Sheet, Keys)>,
    /// `asked` is for another look or size, or its texture is lost.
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
    /// The letters of all names: the glow of each, and after those the letters themselves.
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

    fn glow(&self, c: char) -> Option<usize> {
        self.letters.binary_search(&c).ok().map(|n| self.looks.len() + n)
    }

    fn letter(&self, c: char) -> Option<usize> {
        self.glow(c).map(|n| n + self.letters.len())
    }

    fn wide(&self, sheet: &Sheet, name: &str) -> f32 {
        name.chars().filter_map(|c| Some(sheet.places.get(self.letter(c)?)?.advance)).sum()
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
    /// names. `of`: whose pictures, and `ArtRequest::files` and `tone` of those.
    pub fn want(&mut self, map: Option<(MapId, bool)>, of: (Widget, u32, Tone), theme: &Theme, scale: f32) {
        let Some((id, names)) = map else { return };
        self.old |= std::mem::replace(&mut self.of, of.0) != of.0;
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
        if !std::mem::take(&mut self.old) && self.keys.has(&keys) {
            return;
        }
        if keys == Keys::default() {
            (self.keys, self.coming) = (keys, None);
            return;
        }
        let size = (even(theme.sizes.pins * scale) as u32).max(1);
        let looks = keys.looks.iter().map(|look| Art::Pin {
            symbol: look.symbol.name().into(),
            css: rules("pin", theme.map_colour(look.colour.tint())),
            number: look.number,
            size,
        });
        let (width, on_map) = (2.0 * theme.names.size.glow * scale, theme.on_map());
        let plain = on_map.written(on_map.text.size.weight, "white");
        let glow = format!(r#"{plain} stroke="white" stroke-width="{width}" stroke-linejoin="round""#);
        let letters = [glow, plain].into_iter().flat_map(|style| {
            let size = (on_map.text.size.menu * scale).max(1.0);
            keys.letters.iter().map(move |c| Art::Text { text: c.to_string(), size, style: style.clone() })
        });
        let items = looks.chain(letters).collect();
        let version = self.asked.version + 1;
        self.asked = Arc::new(ArtRequest {
            version,
            widget: of.0,
            files: of.1,
            tone: of.2,
            css: theme.map_css(), // of the letters
            map_css: theme.map_css(),
            items,
            ..Default::default()
        });
        (self.keys, self.coming) = (keys, None);
    }

    /// Another look, or another size of the screen. `lost`: the texture is gone, or of no use.
    pub fn draw_again(&mut self, lost: bool) {
        self.old = true;
        self.placed = None;
        if lost {
            (self.ready, self.coming) = (None, None);
        }
    }

    pub fn drawn(&mut self, version: u32, sheet: Pixels, places: Vec<OnSheet>) {
        if version == self.asked.version && !self.keys.looks.is_empty() {
            self.coming = Some((sheet, places));
        }
    }

    /// In a frame that has no other upload.
    pub fn upload(&mut self, uploads: &mut Vec<Upload>) {
        if uploads.is_empty()
            && let Some((pixels, places)) = self.coming.take()
        {
            let size = [pixels.w as f32, pixels.h as f32];
            self.ready = Some((Sheet::new(Tex::Pins, size, places, &[], &Default::default()), self.keys.clone()));
            (self.placed, self.placing) = (None, None); // the letters of a new name have a width now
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
        self.ready
            .as_ref()
            .and_then(|(sheet, _)| sheet.places.iter().find(|p| p.w > 0))
            .map_or(0.0, |p| p.w as f32 / 2.0)
    }

    /// `holds`: whether something with this half shows at a place of the screen.
    pub fn draw(&self, list: &mut DrawList, clip: Rect, s: Shown, holds: impl Fn([f32; 2], f32) -> bool) {
        let Some((sheet, keys)) = &self.ready else { return };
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

    /// The names of those that have room for them at this zoom.
    pub fn draw_names(&self, list: &mut DrawList, clip: Rect, s: Shown, theme: &Theme, scale: f32) {
        let Some((sheet, keys)) = &self.ready else { return };
        let size = theme.on_map().text.size.menu * scale;
        let half = self.half();
        let edited = self.window.as_ref().map(|w| w.pin);
        let shown = || {
            let near = |at: [f32; 2]| at[1] > clip.y - 3.0 * half && at[1] < clip.y + clip.h + 3.0 * half;
            self.on(s).filter(move |(own, at)| !own.pin.name.is_empty() && self.beside(own, s) && near(*at))
        };
        // All that lies around the letters first, so that it covers none of them.
        let start = |own: &Own, at: [f32; 2]| {
            // Above it, out of the way of the window, while that is open.
            let way = if edited == Some(own.number) { ABOVE } else { own.way };
            let place = ways(keys.wide(sheet, &own.pin.name), size, half, scale)[way].moved(at);
            [place.x, place.y + place.h * 0.78]
        };
        let [paper, letters] = [theme.colour(Tint::Paper), theme.pin_names()].map(Colour::premultiplied);
        let mut p = Pictures { list, clip, sheet };
        for (own, at) in shown() {
            p.spell(&own.pin.name, start(own, at), paper, |c| keys.glow(c));
        }
        for (own, at) in shown() {
            p.spell(&own.pin.name, start(own, at), letters, |c| keys.letter(c));
        }
    }

    /// Whether its name shows beside it. That of the one with the window always does.
    fn beside(&self, own: &Own, s: Shown) -> bool {
        own.from <= s.view.pixels_per_unit || self.window.as_ref().is_some_and(|w| w.pin == own.number)
    }

    /// The pin here, the one on top, with its place on the screen.
    pub fn at(&self, s: Shown, [x, y]: [f32; 2]) -> Option<(u32, [f32; 2])> {
        let near = self.half() * 0.9;
        let all = self.on(s).filter(|(_, at)| length(at[0] - x, at[1] - y) < near);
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
    pub fn place_names(&mut self, labels: &Labels, s: Shown, theme: &Theme, scale: f32) {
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
        let (Some(placing), Some((sheet, keys))) = (&mut self.placing, &self.ready) else { return };
        let mut left = EACH;
        while let Some(own) = self.all.get(placing.next) {
            placing.next += 1;
            if own.pin.map != s.id || own.pin.name.is_empty() {
                continue;
            }
            if let Some(of) = of(own) {
                let ways = ways(keys.wide(sheet, &own.pin.name), theme.on_map().text.size.menu * scale, half, scale);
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

    /// The pictures of the symbols that can be chosen, in this colour, or in another until that is there.
    pub fn symbols(&self, colour: PinColour) -> Option<(&Sheet, impl Fn(Symbol) -> Option<usize>)> {
        let (sheet, keys) = self.ready.as_ref()?;
        let find = move |symbol| {
            let exact = keys.look(&Look { symbol, colour, number: 0 });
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

/// The colour of a swatch in the window.
pub fn colour(theme: &Theme, colour: PinColour) -> Argb {
    theme.map_colour(colour.tint()).premultiplied()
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
        let theme = Theme::ours(Widget::Fullmap);
        let ask = |board: &mut Board, map, names| {
            board.want(Some((map, names)), (Widget::Fullmap, 1, Tone::Normal), &theme, 1.0);
            (board.asked.version, board.asked.items.len())
        };
        assert_eq!(ask(&mut board, MapId { zone: 2, map: 0 }, true), (0, 0));
        assert_eq!(ask(&mut board, MAP, false), (1, 2));
        assert_eq!(ask(&mut board, MAP, true), (2, 2 + 2 * 2), "each letter and its glow");
        assert_eq!(ask(&mut board, MAP, false), (2, 6), "all of it is there");
        board.edit(board.all[1].number);
        // Both pins, all symbols in blue, and two letters with their glow.
        assert_eq!(ask(&mut board, MAP, true), (3, 2 + 15 + 2 * 2));
        board.draw_again(true);
        assert_eq!(ask(&mut board, MAP, true).0, 4);
    }
}
