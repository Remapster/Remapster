//! The small window in which a pin gets its symbol, its colour, its number and its name. The pin changes with every choice, so there
//! is nothing to confirm.
use crate::{
    board::{self, Board},
    draw::{Argb, Rect, WHITE},
    input::{Area, Button, Hits, Typed},
    menu::place,
    pins::{LETTERS, Pin, PinColour, Symbol, writable},
    sheet::{Icon, Pictures, faint},
    state::Action,
    theme::{Theme, Tint},
    words::Word,
};

/// The width and height of a symbol's field, on a screen 1080 high. The longest names just fit into eight of them.
const CELL: f32 = 38.0;
const COLUMNS: usize = 8;
/// Between two parts of the window.
const GAP: f32 = 8.0;
/// From the edges of what it is in, and from its pin.
const EDGE: f32 = 12.0;
/// The caret is there for so many seconds and then away for as many.
const BLINK: f64 = 0.53;

pub struct PinWindow {
    /// Its number, see `Board`.
    pub pin: u32,
    /// Where it opened. It stays there, or it would run away from the mouse when the pin is dragged.
    at: Option<Rect>,
    /// While a name is typed.
    pub field: Option<Field>,
    /// While the pin is dragged: the snapshot from before the press, whose mouse does not count, and how far the pin's place is from
    /// the mouse, in map units.
    pub held: Option<(u32, [f32; 2])>,
    /// The game had no menu open since it opened. One that was there first can stay: it gets no key while a name is typed.
    pub free: bool,
}

/// A line of text with a caret.
#[derive(Debug, Default, PartialEq)]
pub struct Field {
    text: Vec<char>,
    caret: usize,
    before: String,
    /// It was clicked, and the caret goes to the mouse when it is drawn.
    clicked: bool,
    /// How much of the text is hidden at the left.
    shift: f32,
    /// When it last changed. The caret shows right after that.
    since: f64,
}

/// What became of a key.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum After {
    Same,
    Changed,
    /// Nobody types any more.
    Done,
}

impl Field {
    pub fn new(text: &str) -> Self {
        let chars: Vec<_> = text.chars().collect();
        Self { caret: chars.len(), text: chars, before: text.into(), clicked: true, ..Default::default() }
    }

    /// The caret goes to the mouse.
    pub fn click(&mut self) {
        self.clicked = true;
    }

    /// Without the spaces around it.
    pub fn text(&self) -> String {
        self.text.iter().collect::<String>().trim().into()
    }

    pub fn typed(&mut self, typed: Typed, clock: f64) -> After {
        let last = self.text.len();
        (self.since, self.clicked) = (clock, false);
        match typed {
            Typed::Letter(c) => return if self.put(c) { After::Changed } else { After::Same },
            Typed::Back if self.caret > 0 => {
                self.caret -= 1;
                self.text.remove(self.caret);
                return After::Changed;
            }
            Typed::Delete if self.caret < last => {
                self.text.remove(self.caret);
                return After::Changed;
            }
            Typed::Left => self.caret = self.caret.saturating_sub(1),
            Typed::Right => self.caret = (self.caret + 1).min(last),
            Typed::Home => self.caret = 0,
            Typed::End => self.caret = last,
            Typed::Escape => {
                self.text = self.before.chars().collect();
                return After::Done;
            }
            Typed::Enter => return After::Done,
            Typed::Back | Typed::Delete | Typed::Paste => {}
        }
        After::Same
    }

    /// The first line that says something, as far as there is room. What cannot be written is left out.
    pub fn paste(&mut self, text: &str, clock: f64) -> After {
        self.since = clock;
        let line = text.lines().map(str::trim).find(|l| !l.is_empty()).unwrap_or_default();
        let before = self.text.len();
        line.chars().map(|c| if c.is_whitespace() { ' ' } else { c }).for_each(|c| _ = self.put(c));
        if self.text.len() > before { After::Changed } else { After::Same }
    }

    fn put(&mut self, c: char) -> bool {
        let fits = writable(c) && self.text.len() < LETTERS;
        if fits {
            self.text.insert(self.caret, c);
            self.caret += 1;
        }
        fits
    }
}

/// Where it is and what is around it.
pub struct Around {
    pub scale: f32,
    /// It stays in here.
    pub within: Rect,
    /// The pin on the screen, which it does not cover when it opens.
    pub over: Rect,
    pub mouse: Option<[f32; 2]>,
    pub clock: f64,
}

impl PinWindow {
    pub fn new(pin: u32) -> Self {
        Self { pin, at: None, field: None, held: None, free: false }
    }

    /// Whether the mouse is on it.
    pub fn has(&self, at: [f32; 2]) -> bool {
        self.at.is_some_and(|r| Area::of(r).has(at))
    }

    /// Another size of the screen: it looks for a new place.
    pub fn forget(&mut self) {
        (self.at, self.held) = (None, None);
    }

    /// `p`: with the main sheet. `board`: for the pictures of the symbols.
    pub fn draw(&mut self, p: &mut Pictures, board: &Board, pin: &Pin, theme: &Theme, a: &Around, hits: &mut Hits) {
        let px = |size: f32| (size * a.scale).round();
        let (row, gap, pad, cell) = (px(theme.menu.row), px(GAP), px(theme.menu.pad + 4.0), px(CELL));
        let wide = cell * COLUMNS as f32;
        let tall = 2.0 * cell;
        let size = [wide + 2.0 * pad, 2.0 * pad + 5.0 * row + tall + 5.0 * gap];
        let edge = px(EDGE);
        let within = a.within.grown(-edge);
        let start = self.at.unwrap_or_else(|| place(a.over, size, within, edge));
        let into = |v: f32, size: f32, from: f32, room: f32| v.min(from + room - size).max(from).round();
        let (x, y) = (into(start.x, size[0], within.x, within.w), into(start.y, size[1], within.y, within.h));
        let all = Rect { x, y, w: size[0], h: size[1] };
        self.at = Some(all);

        hits.panel = Some(Area::of(all));
        hits.closes = true;
        hits.typing = self.field.is_some();
        hits.buttons.push(Button { does: Action::Nothing, area: Area::of(all) });
        p.stretch(Icon::Menu, all, false, WHITE);

        let (left, base) = (all.x + pad, (row / 2.0 + theme.text.size.menu * a.scale * 0.35).round());
        let gold = theme.colour(Tint::Gold).premultiplied();
        let thin = px(2.0).max(1.0);
        let mut d = Draw { p, hits, mouse: a.mouse, gold, thin };
        let icon = d.p.size(Icon::Check);
        let beside = px(theme.menu.beside);

        // The title, with the cross.
        let mut y = all.y + pad;
        let middle = |y: f32| y + (row / 2.0).round();
        d.p.icon(Icon::RowEditPin, [(left + icon / 2.0).round(), middle(y)], 0.0, WHITE);
        // What a monster stands for takes the title's place while the mouse is on it: a note would cover its neighbours.
        let cells = Rect { x: left, y: y + row + gap, w: wide, h: tall };
        let cell_of = |n: usize| {
            let (column, line) = ((n % COLUMNS) as f32, (n / COLUMNS) as f32);
            Rect { x: cells.x + column * cell, y: cells.y + line * cell, w: cell, h: cell }
        };
        let under = |n: usize| a.mouse.is_some_and(|m| Area::of(cell_of(n)).has(m));
        let pointed = Symbol::ALL.into_iter().enumerate().find(|(n, _)| under(*n)).and_then(|(_, (_, s))| s.word());
        d.p.entry(pointed.unwrap_or(Word::EditPin), [left + icon + beside, y + base], WHITE);
        let close = Rect { x: left + wide - row, y, w: row, h: row };
        d.button(close, Action::PinDone, false);
        d.p.icon(Icon::RowClose, close.middle().map(f32::round), 0.0, WHITE);
        y += row + gap;

        // The symbols lie on the maps' paper, as they will there.
        d.p.fill(cells, theme.colour(Tint::Paper).premultiplied());
        let [ink, on_ink] = [Tint::Ink, Tint::OnInk].map(|tint| theme.colour(tint).premultiplied());
        for (n, (_, symbol)) in Symbol::ALL.into_iter().enumerate() {
            let at = cell_of(n);
            d.framed(at, Action::PinSymbol(symbol), pin.look.symbol == symbol, ink);
            if let Some((sheet, find)) = board.symbols(pin.look.colour)
                && let Some(n) = find(symbol)
            {
                let clip = d.p.clip;
                Pictures { list: d.p.list, clip, sheet }.picture(n, at.middle().map(f32::round));
            }
        }
        y += tall + gap;

        let part = wide / PinColour::ALL.len() as f32;
        for (n, (_, colour)) in PinColour::ALL.into_iter().enumerate() {
            let x = (left + n as f32 * part).round();
            let at = Rect { x, y, w: (left + (n + 1) as f32 * part).round() - x, h: row };
            d.p.fill(at.grown(-px(5.0)), board::colour(theme, colour));
            d.button(at, Action::PinColour(colour), pin.look.colour == colour);
        }
        y += row + gap;

        let part = wide / 10.0;
        for n in 0..10_u8 {
            let x = (left + f32::from(n) * part).round();
            let at = Rect { x, y, w: (left + f32::from(n + 1) * part).round() - x, h: row };
            d.button(at, Action::PinNumber(n), pin.look.number == n);
            let digit = [b'0' + n];
            let text = if n == 0 { "-" } else { std::str::from_utf8(&digit).unwrap_or_default() };
            let start = at.middle()[0] - d.p.written(text) / 2.0;
            d.p.write(text, [start, y + base], theme.colour(Tint::Text).premultiplied());
        }
        y += row + gap;

        let line = Rect { x: left, y, w: wide, h: row };
        d.p.fill(line, ink);
        let clicked = d.button(line, Action::PinName, self.field.is_some());
        let inside = Rect { x: line.x + beside, w: wide - 2.0 * beside, ..line };
        let clip = d.p.clip;
        d.p.clip = inside.and(clip);
        match &mut self.field {
            Some(field) => {
                if std::mem::take(&mut field.clicked) && clicked {
                    field.caret = a.mouse.map_or(field.caret, |m| field.near(d.p, m[0] - inside.x));
                }
                field.draw(d.p, inside, y + base, thin, a.clock, on_ink);
            }
            None if pin.name.is_empty() => _ = d.p.entry(Word::Name, [inside.x, y + base], faint(WHITE, 0.45)),
            None => d.p.write(&pin.name, [inside.x, y + base], on_ink),
        }
        d.p.clip = clip;
        y += row + gap;

        let half = (wide / 2.0).round();
        for (n, (word, icon, does)) in [
            (Word::DeletePin, Icon::RowDeletePin, Action::DeletePin(self.pin)),
            (Word::Done, Icon::Check, Action::PinDone),
        ]
        .into_iter()
        .enumerate()
        {
            let at = Rect { x: left + n as f32 * half, y, w: if n == 0 { half } else { wide - half }, h: row };
            d.button(at, does, false);
            let size = d.p.size(icon);
            let from = (at.x + (at.w - size - beside - d.p.entry_width(word)) / 2.0).round();
            d.p.icon(icon, [(from + size / 2.0).round(), middle(y)], 0.0, WHITE);
            d.p.entry(word, [from + size + beside, y + base], WHITE);
        }
    }
}

impl Field {
    /// The caret's place that is the nearest to this many pixels from the left.
    fn near(&self, p: &Pictures, x: f32) -> usize {
        let far = |n: &usize| (self.width(p, *n) - self.shift - x).abs();
        (0..=self.text.len()).min_by(|a, b| far(a).total_cmp(&far(b))).unwrap_or(0)
    }

    /// Of the first letters.
    fn width(&self, p: &Pictures, count: usize) -> f32 {
        self.text[..count].iter().map(|c| p.written(c.encode_utf8(&mut [0; 4]))).sum()
    }

    fn draw(&mut self, p: &mut Pictures, inside: Rect, base: f32, thin: f32, clock: f64, color: Argb) {
        let caret = self.width(p, self.caret);
        let hidden = (self.width(p, self.text.len()) + thin - inside.w).max(0.0);
        self.shift = self.shift.clamp(caret + thin - inside.w, caret.max(0.0)).clamp(0.0, hidden).round();
        let mut start = inside.x - self.shift;
        for c in &self.text {
            let mut one = [0; 4];
            let one = c.encode_utf8(&mut one);
            p.write(one, [start, base], color);
            start += p.written(one);
        }
        if (((clock - self.since) / BLINK) as u64).is_multiple_of(2) {
            let (high, x) = ((inside.h * 0.62).round(), (inside.x - self.shift + caret).round());
            p.fill(Rect { x, y: inside.y + ((inside.h - high) / 2.0).round(), w: thin, h: high }, color);
        }
    }
}

struct Draw<'a, 'b> {
    p: &'a mut Pictures<'b>,
    hits: &'a mut Hits,
    mouse: Option<[f32; 2]>,
    gold: Argb,
    thin: f32,
}

impl Draw<'_, '_> {
    /// A field that can be clicked, with a line around it when it is `chosen`. Says whether the mouse is on it.
    fn button(&mut self, at: Rect, does: Action, chosen: bool) -> bool {
        self.framed(at, does, chosen, self.gold)
    }

    fn framed(&mut self, at: Rect, does: Action, chosen: bool, colour: Argb) -> bool {
        let over = self.mouse.is_some_and(|m| Area::of(at).has(m));
        self.hits.buttons.push(Button { does, area: Area::of(at) });
        if chosen || over {
            let (t, color) = (self.thin, faint(colour, if chosen { 1.0 } else { 0.55 }));
            for line in [
                Rect { h: t, ..at },
                Rect { y: at.y + at.h - t, h: t, ..at },
                Rect { y: at.y + t, w: t, h: at.h - 2.0 * t, ..at },
                Rect { x: at.x + at.w - t, y: at.y + t, w: t, h: at.h - 2.0 * t },
            ] {
                self.p.fill(line, color);
            }
        }
        over
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_name_is_typed() {
        let mut field = Field::new("Gat");
        let mut keys = |keys: &[Typed]| keys.iter().map(|k| field.typed(*k, 0.0)).collect::<Vec<_>>();
        use After::*;
        assert_eq!(
            keys(&[Typed::Letter('e'), Typed::Home, Typed::Back, Typed::Delete]),
            [Changed, Same, Same, Changed]
        );
        assert_eq!(keys(&[Typed::Letter('g'), Typed::End, Typed::Delete, Typed::Right]), [Changed, Same, Same, Same]);
        assert_eq!(keys(&[Typed::Letter('\u{3042}'), Typed::Letter('\t')]), [Same, Same]);
        assert_eq!(
            keys(&[Typed::Left, Typed::Letter('\u{e4}'), Typed::Back, Typed::Enter]),
            [Same, Changed, Changed, Done]
        );
        assert_eq!(field.text(), "gate");
        assert_eq!((field.typed(Typed::Escape, 0.0), field.text()), (Done, "Gat".into()));
    }

    #[test]
    fn a_name_has_an_end() {
        let mut field = Field::new("");
        for _ in 0..LETTERS {
            assert_eq!(field.typed(Typed::Letter('x'), 0.0), After::Changed);
        }
        assert_eq!(field.typed(Typed::Letter('x'), 0.0), After::Same);
        assert_eq!(field.paste("y", 0.0), After::Same);
        assert_eq!(field.text().len(), LETTERS);
    }

    #[test]
    fn of_what_is_pasted_the_first_line_counts() {
        let mut field = Field::new("ab");
        field.typed(Typed::Left, 0.0);
        assert_eq!(field.paste(" \r\n  one\ttw\u{3042}o \r\nthree", 0.0), After::Changed);
        assert_eq!((field.text(), field.caret), ("aone twob".into(), 8));
        assert_eq!(field.paste("", 0.0), After::Same);
    }
}
