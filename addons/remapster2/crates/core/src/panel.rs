//! The panel of the settings: what a player can change with the mouse, without a file.
use crate::{
    behaviour::Behaviour,
    draw::{Rect, WHITE},
    input::{Area, Button, Hits},
    menu::place,
    places::{Part, Shape},
    sheet::{Icon, Pictures, faint},
    state::Action,
    theme::{Theme, Tint},
    widget::{PerWidget, Widget},
    window::area,
    words::Word,
};

/// Between the panel and the screen's edges, and the map, on a screen 1080 high.
const AWAY: f32 = 24.0;
/// The least room for a value between its two arrows.
const VALUE: f32 = 110.0;

#[derive(Default)]
pub struct Panel {
    /// Where it opened, and how large it was in the last frame. It stays there, or its buttons would run away from the mouse when
    /// the map gets larger.
    at: Option<Rect>,
}

/// The value of a row, between two arrows.
#[derive(Clone, Copy)]
enum Value<'a> {
    Word(Word),
    Text(&'a str),
    Number(u32),
}

/// What the panel shows besides the look.
pub struct Now<'a> {
    pub behaviour: &'a Behaviour,
    /// Of the minimap, with what the player changed.
    pub minimap: &'a Theme,
    /// What the themes are called.
    pub names: PerWidget<&'a str>,
    /// All widgets have the same.
    pub one: bool,
}

/// Draws one row after the other.
struct Rows<'a, 'b> {
    p: &'a mut Pictures<'b>,
    hits: &'a mut Hits,
    mouse: Option<[f32; 2]>,
    theme: &'a Theme,
    all: Rect,
    /// Where the next row starts.
    y: f32,
    high: f32,
    pad: f32,
    beside: f32,
    icon: f32,
    /// From the middle of a row to the base line of its text.
    base: f32,
}

/// The switches of the map, from top to bottom.
const SWITCHES: [(Word, Icon, Action); 6] = [
    (Word::Rotate, Icon::RowRotate, Action::ToggleRotate),
    (Word::Lock, Icon::RowLock, Action::ToggleLock),
    (Word::Over, Icon::RowOver, Action::ToggleOver),
    (Word::Fade, Icon::RowFade, Action::ToggleFade),
    (Word::Paper, Icon::RowPaper, Action::TogglePaper),
    (Word::Continuity, Icon::RowTracked, Action::ToggleContinuity),
];
/// The theme of all widgets, and then of each.
const THEMES: [(Word, Icon, Option<Widget>); 1 + Widget::ALL.len()] = [
    (Word::Theme, Icon::RowTheme, None),
    (Word::Minimap, Icon::RowMinimap, Some(Widget::Minimap)),
    (Word::Full, Icon::RowFullmap, Some(Widget::Fullmap)),
];
const CHOICES: [(Word, Icon); 2] = [(Word::Shape, Icon::RowShape), (Word::Size, Icon::RowSize)];
const ENDS: [(Word, Icon, Action); 3] = [
    (Word::Edit, Icon::RowEdit, Action::Edit),
    (Word::Share, Icon::RowShare, Action::Share),
    (Word::Reset, Icon::RowReset, Action::Reset),
];

/// What a part is called in the panel and beside the mouse.
pub fn part_name(part: Part) -> Word {
    match part {
        Part::ZoomIn => Word::ZoomIn,
        Part::ZoomOut => Word::ZoomOut,
        Part::Layers => Word::Layers,
        Part::Lock => Word::DoLock,
        Part::Full => Word::Full,
        Part::Settings => Word::Settings,
        Part::North => Word::North,
        Part::Position => Word::Position,
        Part::Clock => Word::Clock,
        Part::Day => Word::Day,
        Part::Weather => Word::Weather,
    }
}

impl Panel {
    /// Whether the mouse is on it.
    pub fn has(&self, at: [f32; 2]) -> bool {
        self.at.is_some_and(|r| area(r).has(at))
    }

    /// Another size of the screen: it looks for a new place.
    pub fn forget(&mut self) {
        self.at = None;
    }

    /// `over`: what it must not cover when it opens, if there is anything.
    #[allow(clippy::too_many_arguments)]
    pub fn draw(
        &mut self,
        p: &mut Pictures,
        theme: &Theme,
        now: &Now,
        [scale, screen_w, screen_h]: [f32; 3],
        over: Option<Rect>,
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let px = |size: f32| (size * scale).round();
        let (menu, stands, b) = (&theme.menu, &now.minimap.place, now.behaviour);
        let (pad, beside, icon) = (px(menu.pad), px(menu.beside), p.size(Icon::Check));
        let line = 2.0 * px(menu.gap) + px(1.0).max(1.0);
        // A switch for one without a place in this theme would do nothing that can be seen.
        let parts = || Part::ALL.into_iter().map(|w| w.1).filter(|w| now.minimap.buttons[*w as usize].is_some());

        let widest = |p: &Pictures, words: &mut dyn Iterator<Item = Word>| {
            words.map(|word| p.entry_width(word)).fold(0.0, f32::max)
        };
        let values = now.names.iter().map(|(_, n)| p.written(n)).fold(px(VALUE), f32::max);
        let values = widest(p, &mut [Word::Circle, Word::Square, Word::Mixed].into_iter()).max(values);
        let wide = widest(p, &mut choices()) + values + 2.0 * icon + 4.0 * beside;
        let single = widest(p, &mut SWITCHES.iter().chain(&ENDS).map(|c| c.0)) + icon + 2.0 * beside;
        let half = widest(p, &mut parts().map(part_name)) + icon + 2.0 * beside;
        let w = (2.0 * pad + (icon + beside + wide.max(single)).max(2.0 * half)).round();
        let count = 2 + choices().count() + SWITCHES.len() + parts().count().div_ceil(2) + ENDS.len();
        let away = px(AWAY);
        let room = screen_h - 2.0 * (away + pad) - 3.0 * line;
        let high = px(menu.row).min((room / count as f32).floor());
        let h = 2.0 * pad + 3.0 * line + count as f32 * high;

        let within = Rect { x: away, y: away, w: screen_w - 2.0 * away, h: screen_h - 2.0 * away };
        // With a longer name it grows to the left, and never gets smaller, so that the arrows at the right stay under the mouse.
        let w = self.at.map_or(w, |at| w.max(at.w));
        let start = self.at.map(|at| Rect { x: at.x + at.w - w, ..at }).unwrap_or_else(|| match over {
            Some(over) => place(over, [w, h], within, away),
            None => Rect { x: (screen_w - w) / 2.0, y: (screen_h - h) / 2.0, w, h },
        });
        let into = |v: f32, size: f32, from: f32, room: f32| v.min(from + room - size).max(from).round();
        let (x, y) = (into(start.x, w, within.x, within.w), into(start.y, h, within.y, within.h));
        let all = Rect { x, y, w, h };
        self.at = Some(all);

        hits.panel = Some(area(all));
        hits.buttons.push(Button { does: Action::Nothing, area: area(all) });
        p.stretch(Icon::Menu, all, false, WHITE);
        let base = theme.text.size.menu * scale * 0.35;
        let mut rows = Rows { p, hits, mouse, theme, all, y: all.y + pad, high, pad, beside, icon, base };
        rows.title();
        rows.rule(line);
        for (word, icon, widget) in THEMES {
            let value = match widget {
                Some(widget) => Value::Text(now.names[widget]),
                None if now.one => Value::Text(now.names[Widget::Minimap]),
                None => Value::Word(Word::Mixed),
            };
            rows.choice(word, icon, value, [false, true].map(|on| Action::NextTheme(widget, on)));
        }
        let shape = if stands.shape == Shape::Circle { Word::Circle } else { Word::Square };
        let values = [Value::Word(shape), Value::Number(stands.size as u32)];
        let does: [fn(bool) -> Action; 2] = [|_| Action::ToggleShape, Action::Size];
        for (((word, icon), value), does) in CHOICES.into_iter().zip(values).zip(does) {
            rows.choice(word, icon, value, [does(false), does(true)]);
        }
        let on = [b.turns, b.locked, b.over, b.fades, b.paper, b.tracking_continuity];
        for ((word, icon, does), on) in SWITCHES.into_iter().zip(on) {
            rows.row(word, Some(icon), Some(on), does, None);
        }
        rows.rule(line);
        rows.heading(Word::OnMinimap);
        for (n, part) in parts().enumerate() {
            let on = now.minimap.spot(part).is_some();
            rows.row(part_name(part), None, Some(on), Action::TogglePart(part), Some(n % 2 == 1));
        }
        if parts().count() % 2 == 1 {
            rows.y += high;
        }
        rows.rule(line);
        for (word, icon, does) in ENDS {
            rows.row(word, Some(icon), None, does, None);
        }
    }
}

/// What the rows with a value are called.
fn choices() -> impl Iterator<Item = Word> {
    THEMES.iter().map(|c| c.0).chain(CHOICES.iter().map(|c| c.0))
}

impl Rows<'_, '_> {
    fn middle(&self) -> f32 {
        self.y + (self.high / 2.0).round()
    }

    fn button(&mut self, at: Rect, does: Action) {
        let area = area(at);
        if self.mouse.is_some_and(|m| area.has(m)) {
            self.p.stretch(Icon::MenuRow, at, false, WHITE);
        }
        self.hits.buttons.push(Button { does, area });
    }

    fn title(&mut self) {
        let (y, right) = (self.middle(), self.all.x + self.all.w - self.pad);
        let icon = |x: f32| (x + self.icon / 2.0).round();
        let [left, close] = [icon(self.all.x + self.pad), icon(right - self.icon)];
        self.button(
            Rect { x: right - self.icon, y: y - self.icon / 2.0, w: self.icon, h: self.icon },
            Action::Settings,
        );
        self.p.icon(Icon::RowSettings, [left, y], 0.0, WHITE);
        self.p.icon(Icon::RowClose, [close, y], 0.0, WHITE);
        self.p.entry(Word::Settings, [self.all.x + self.pad + self.icon + self.beside, y + self.base], WHITE);
        self.y += self.high;
    }

    fn heading(&mut self, word: Word) {
        let start = [self.all.x + self.pad + self.beside, self.middle() + self.base];
        self.p.entry(word, start, faint(WHITE, self.theme.text.size.second));
        self.y += self.high;
    }

    fn rule(&mut self, line: f32) {
        let gold = faint(self.theme.colour(Tint::Gold).premultiplied(), self.theme.window.rule);
        let thin = (line - 2.0 * (line / 2.0 - 0.5).floor()).max(1.0);
        let (x, w) = (self.all.x + self.beside, self.all.w - 2.0 * self.beside);
        self.p.fill(Rect { x, y: self.y + ((line - thin) / 2.0).round(), w, h: thin }, gold);
        self.y += line;
    }

    /// All of it is one button. `on`: it is a switch. `right`: which half of the panel it has; the right one ends the row.
    fn row(&mut self, word: Word, icon: Option<Icon>, on: Option<bool>, does: Action, right: Option<bool>) {
        let half = ((self.all.w - 2.0 * self.pad) / 2.0).floor();
        let w = if right.is_some() { half } else { self.all.w - 2.0 * self.pad };
        let x = self.all.x + self.pad + if right == Some(true) { half } else { 0.0 };
        self.button(Rect { x, y: self.y, w, h: self.high }, does);
        let (y, look) =
            (self.middle(), faint(WHITE, if on == Some(false) { self.theme.window.quiet.max(0.6) } else { 1.0 }));
        let mut text = x + self.beside;
        if let Some(icon) = icon {
            self.p.icon(icon, [(x + self.icon / 2.0).round(), y], 0.0, look);
            text = x + self.icon + self.beside;
        }
        self.p.entry(word, [text, y + self.base], look);
        if let Some(on) = on {
            let icon = if on { Icon::SwitchOn } else { Icon::SwitchOff };
            self.p.icon(icon, [(x + w - self.icon / 2.0).round(), y], 0.0, WHITE);
        }
        if right != Some(false) {
            self.y += self.high;
        }
    }

    fn choice(&mut self, word: Word, icon: Icon, value: Value, does: [Action; 2]) {
        let (x, y, right) = (self.all.x + self.pad, self.middle(), self.all.x + self.all.w - self.pad);
        self.p.icon(icon, [(x + self.icon / 2.0).round(), y], 0.0, WHITE);
        let start = x + self.icon + self.beside;
        let end = self.p.entry(word, [start, y + self.base], WHITE);
        // The same place for the arrows of all.
        let widest = choices().map(|word| self.p.entry_width(word)).fold(end - start, f32::max);
        let left = (start + widest + self.beside).round();
        for (x, icon, does) in [(left, Icon::Left, does[0]), (right - self.icon, Icon::Right, does[1])] {
            self.button(Rect { x, y: self.y, w: self.icon, h: self.high }, does);
            self.p.icon(icon, [(x + self.icon / 2.0).round(), y], 0.0, WHITE);
        }
        let middle = (left + self.icon + right - self.icon) / 2.0;
        let mut digits = [0; 10];
        let text = match value {
            Value::Word(word) => {
                self.p.entry(word, [middle - self.p.entry_width(word) / 2.0, y + self.base], WHITE);
                self.y += self.high;
                return;
            }
            Value::Text(text) => text,
            Value::Number(n) => written(n, &mut digits),
        };
        self.p.write(text, [middle - self.p.written(text) / 2.0, y + self.base], WHITE);
        self.y += self.high;
    }
}

/// A number as text, without memory of its own, as this runs in every frame.
pub fn written(mut n: u32, digits: &mut [u8; 10]) -> &str {
    let mut from = digits.len();
    loop {
        from -= 1;
        digits[from] = b'0' + (n % 10) as u8;
        n /= 10;
        if n == 0 {
            break;
        }
    }
    std::str::from_utf8(&digits[from..]).unwrap_or_default()
}

/// Around something small, for a hit.
pub fn around(middle: [f32; 2], half: f32) -> Area {
    Area { middle, half: [half; 2], round: false }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn numbers_are_written() {
        for n in [0, 7, 60, 260, 600, u32::MAX] {
            assert_eq!(written(n, &mut [0; 10]), n.to_string());
        }
    }
}
