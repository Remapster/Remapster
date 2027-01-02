//! The panel of the settings: what a player can change with the mouse, without a file.
use crate::{
    behaviour::{Behaviour, ConeFrom},
    draw::{Argb, Rect, WHITE},
    input::{Area, Button, Hits},
    menu::place,
    parts::{Part, Shape},
    sheet::{Icon, Pictures, faint},
    state::{Action, Layer, Layers, Tab, ViewKind},
    theme::{Theme, Tint},
    widget::{PerWidget, Widget},
    words::Word,
};

/// Between the panel and the screen's edges, and the map, on a screen 1080 high.
const AWAY: f32 = 24.0;
/// The least room for a value between its two arrows.
const VALUE: f32 = 110.0;

#[derive(Default)]
pub struct Panel {
    pub tab: Tab,
    /// Where it opened, and how large it was in the last frame. It stays there, or its buttons would run away from the mouse when
    /// the map gets larger.
    at: Option<Rect>,
    /// What it covers of that: the tab that is open can be lower than the highest.
    all: Rect,
}

/// The value of a row, between two arrows.
#[derive(Clone, Copy)]
enum Value<'a> {
    Word(Word),
    Text(&'a str),
    Number(u32),
    Percent(u32),
}

/// What the panel shows besides the look.
pub struct PanelState<'a> {
    pub behaviour: &'a Behaviour,
    /// How large the interface is on this screen, in percent.
    pub interface: f32,
    /// Of the minimap, with what the player changed.
    pub minimap: &'a Theme,
    /// The width and the height of the compass.
    pub compass: [f32; 2],
    /// What the themes are called.
    pub names: PerWidget<&'a str>,
    /// The game's own compass can be hidden.
    pub can_hide: bool,
    /// All widgets have the same one, but for those that it is not for.
    pub one: bool,
}

/// What a tab is made of. It says what it has, and the panel measures and draws that.
enum Row<'a> {
    Rule,
    Heading(Word),
    /// What the arrows to the left and to the right do.
    Choice(Word, Icon, Value<'a>, [Action; 2]),
    /// The same for one widget, which begins farther in. Before it is an eye, open or closed, that shows the widget or not. The place of
    /// the eye stays empty for one without.
    Widget(Word, Icon, Value<'a>, [Action; 2], Option<(bool, Action)>),
    /// It is on or off, or only a button.
    One(Word, Icon, Option<bool>, Action),
    /// It would be a switch, but there is nothing that it could do.
    Not(Word, Icon),
    /// Two switches beside each other.
    Two([Option<(Word, bool, Action)>; 2]),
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
    /// How high a line across is, with what is around it.
    line: f32,
    /// The longest word that has a value: the arrows of all are in the same place.
    widest: f32,
    pad: f32,
    beside: f32,
    icon: f32,
    /// From the edge to the ground of the title, which is twice as far from the upper one.
    side: f32,
    /// From the middle of a row to the base line of its text.
    base: f32,
}

/// All that a choice can say.
const VALUES: [Word; 8] = [
    Word::Circle,
    Word::Square,
    Word::Mixed,
    Word::NorthUp,
    Word::WithYou,
    Word::WithCamera,
    Word::TheCamera,
    Word::You,
];
const TABS: [(Word, Tab); 4] = [
    (Word::General, Tab::General),
    (Word::Full, Tab::Full),
    (Word::Minimap, Tab::Minimap),
    (Word::Compass, Tab::Compass),
];
const WIDGETS: [(Word, Icon, Widget); Widget::ALL.len()] = [
    (Word::Minimap, Icon::RowMinimap, Widget::Minimap),
    (Word::Full, Icon::RowFullmap, Widget::Fullmap),
    (Word::Compass, Icon::RowCompass, Widget::Compass),
];

impl PanelState<'_> {
    /// Tells what this tab has, from top to bottom.
    fn rows(&self, tab: Tab, f: &mut dyn FnMut(Row)) {
        let b = self.behaviour;
        match tab {
            Tab::General => {
                let next = |widget| [false, true].map(|on| Action::NextTheme(widget, on));
                let all = if self.one { Value::Text(self.names[Widget::Minimap]) } else { Value::Word(Word::Mixed) };
                f(Row::Choice(Word::Theme, Icon::RowTheme, all, next(None)));
                for (word, icon, widget) in WIDGETS {
                    let on = if widget == Widget::Minimap { b.minimap } else { b.compass };
                    let eye = widget.stays().then_some((on, Action::ToggleWidget(widget)));
                    f(Row::Widget(word, icon, Value::Text(self.names[widget]), next(Some(widget)), eye));
                }
                f(Row::Rule);
                let size = Value::Percent(self.interface.round() as u32);
                f(Row::Choice(Word::InterfaceSize, Icon::RowSize, size, [false, true].map(Action::Interface)));
                f(Row::Rule);
                f(Row::One(Word::Paper, Icon::RowPaper, Some(b.paper), Action::TogglePaper));
                f(Row::One(Word::Cone, Icon::RowCone, Some(b.cone), Action::ToggleCone));
                let from = if b.cone_from == ConeFrom::Camera { Word::TheCamera } else { Word::You };
                let does = [Action::ConeFrom(b.cone_from.other()); 2];
                f(Row::Choice(Word::ConeFrom, Icon::RowConeFrom, Value::Word(from), does));
                let on = Some(b.tracking_continuity);
                f(Row::One(Word::Continuity, Icon::RowTracked, on, Action::ToggleContinuity));
                f(Row::One(Word::Rooms, Icon::RowRooms, Some(b.rooms), Action::ToggleRooms));
            }
            Tab::Full => {
                f(Row::One(Word::Maximize, Icon::RowMaximize, Some(b.maximized), Action::ToggleMaximized));
                f(Row::One(Word::WindowReset, Icon::RowReset, None, Action::ResetWindow));
                layers(ViewKind::Full, b.layers.full, f);
            }
            Tab::Minimap => {
                let stands = &self.minimap.place;
                let shape = if stands.shape == Shape::Circle { Word::Circle } else { Word::Square };
                f(Row::Choice(Word::Shape, Icon::RowShape, Value::Word(shape), [Action::ToggleShape; 2]));
                let size = Value::Number(stands.size as u32);
                f(Row::Choice(Word::Size, Icon::RowSize, size, [false, true].map(Action::Size)));
                let turns = [Word::NorthUp, Word::WithYou, Word::WithCamera][b.turns as usize];
                let does = [false, true].map(|on| Action::Turn(Some(b.turns.next(on))));
                f(Row::Choice(Word::Turning, Icon::RowRotate, Value::Word(turns), does));
                f(Row::One(Word::Lock, Icon::RowLock, Some(b.locked), Action::ToggleLock));
                f(Row::One(Word::Over, Icon::RowOver, Some(b.over), Action::ToggleOver));
                f(Row::One(Word::Fade, Icon::RowFade, Some(b.fades), Action::ToggleFade));
                f(Row::Rule);
                f(Row::Heading(Word::OnMinimap));
                // A switch for one without a place in this theme would do nothing that can be seen.
                let parts = Part::ALL.into_iter().map(|w| w.1);
                let parts = parts
                    .filter(|part| self.minimap.buttons[*part as usize].is_some())
                    .map(|part| (part_name(part), self.minimap.spot(part).is_some(), Action::TogglePart(part)));
                pairs(parts, f);
                layers(ViewKind::Minimap, b.layers.minimap, f);
            }
            Tab::Compass => {
                let [wide, high] = self.compass.map(|size| Value::Number(size.round() as u32));
                f(Row::Choice(Word::Width, Icon::RowWide, wide, [false, true].map(Action::Wide)));
                f(Row::Choice(Word::Height, Icon::RowHigh, high, [false, true].map(Action::High)));
                f(Row::One(Word::ByHeight, Icon::RowByHeight, Some(b.by_height), Action::ToggleByHeight));
                f(Row::One(Word::ByDistance, Icon::RowByDistance, Some(b.by_distance), Action::ToggleByDistance));
                f(Row::Rule);
                f(if self.can_hide {
                    let on = Some(b.hides_compass);
                    Row::One(Word::HideCompass, Icon::RowHideCompass, on, Action::ToggleHideCompass)
                } else {
                    Row::Not(Word::HideCompass, Icon::RowHideCompass)
                });
            }
        }
    }
}

/// Switches, two beside each other.
fn pairs(mut all: impl Iterator<Item = (Word, bool, Action)>, f: &mut dyn FnMut(Row)) {
    while let Some(left) = all.next() {
        f(Row::Two([Some(left), all.next()]));
    }
}

/// What shows on a map.
fn layers(view: ViewKind, on: Layers, f: &mut dyn FnMut(Row)) {
    f(Row::Rule);
    f(Row::Heading(Word::Layers));
    let all = Layer::on_map(view == ViewKind::Full);
    pairs(all.map(|layer| (Word::of_layer(layer), on.has(layer), Action::ToggleLayer(view, layer))), f);
}

/// What the tabs have below their own.
fn ends(tab: Tab, f: &mut dyn FnMut(Row)) {
    f(Row::Rule);
    // The full map is moved and resized as a window.
    if tab != Tab::Full {
        f(Row::One(Word::Edit, Icon::RowEdit, None, Action::Edit));
    }
    f(Row::One(Word::Share, Icon::RowShare, None, Action::Share));
    f(Row::One(Word::Reset, Icon::RowReset, None, Action::Reset));
}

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
        self.at.is_some() && Area::of(self.all).has(at)
    }

    /// Another size of the screen: it looks for a new place.
    pub fn forget(&mut self) {
        self.at = None;
    }

    /// The interface is `by` times as large as before: what is under the mouse stays there, such as the arrow that did it.
    pub fn grow(&mut self, by: f32, mouse: Option<[f32; 2]>) {
        if let Some(at) = &mut self.at {
            let [x, y] = mouse.filter(|m| Area::of(self.all).has(*m)).unwrap_or(at.middle());
            *at = Rect { x: x + (at.x - x) * by, y: y + (at.y - y) * by, w: at.w * by, h: at.h * by };
        }
    }

    /// `over`: where the minimap is or would be, and whether it shows. The panel opens beside it, or in the middle of the screen when it
    /// does not show and would not lie under the panel in its tab.
    #[allow(clippy::too_many_arguments)]
    pub fn draw(
        &mut self,
        p: &mut Pictures,
        theme: &Theme,
        now: &PanelState,
        [scale, screen_w, screen_h]: [f32; 3],
        (over, shows): (Rect, bool),
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let px = |size: f32| (size * scale).round();
        let menu = &theme.menu;
        let (pad, beside, icon) = (px(menu.pad), px(menu.beside), p.size(Icon::Check));
        let line = 2.0 * px(menu.gap) + px(1.0).max(1.0);

        // It is as wide as the widest of all tabs needs, and has its place by the highest: nothing moves away from the mouse when
        // somebody goes to another tab.
        let words = |words: &[Word]| words.iter().map(|word| p.entry_width(*word)).fold(0.0, f32::max);
        let named = now.names.iter().map(|(_, n)| p.written(n)).fold(px(VALUE), f32::max);
        let values = words(&VALUES).max(named) + 2.0 * icon + 2.0 * beside;
        let (mut choice, mut single, mut half) = (0.0f32, 0.0f32, 0.0f32);
        let mut measure = |row: Row| match row {
            Row::Rule => {}
            Row::Heading(word) => single = single.max(p.entry_width(word)),
            Row::Choice(word, ..) => choice = choice.max(p.entry_width(word)),
            Row::Widget(word, ..) => choice = choice.max(p.entry_width(word) + icon + beside),
            Row::One(word, ..) => single = single.max(p.entry_width(word) + icon + 2.0 * beside),
            Row::Not(word, _) => {
                single = single.max(words(&[word]) + icon + 3.0 * beside + words(&[Word::NotAvailable]));
            }
            Row::Two(two) => two.iter().flatten().for_each(|(word, ..)| half = half.max(p.entry_width(*word))),
        };
        for (_, tab) in TABS {
            now.rows(tab, &mut measure);
            ends(tab, &mut measure);
        }
        let row = icon + beside + (choice + 2.0 * beside + values).max(single);
        let one = words(&TABS.map(|t| t.0)) + 2.0 * beside;
        let w = (2.0 * pad + row.max(2.0 * (half + icon + 2.0 * beside)).max(TABS.len() as f32 * one)).round();

        // The rows and the lines across, with the title, the tabs and the line below them.
        let measured = |tab: Tab| {
            let (mut rows, mut rules) = (2.0, 1.0);
            let mut count = |row: Row| *if matches!(row, Row::Rule) { &mut rules } else { &mut rows } += 1.0;
            now.rows(tab, &mut count);
            ends(tab, &mut count);
            (rows, rules)
        };
        let away = px(AWAY);
        let room = |rules: f32| screen_h - 2.0 * (away + pad) - rules * line;
        let fits = |tab: Tab| {
            let (rows, rules) = measured(tab);
            (room(rules) / rows).floor()
        };
        let high = TABS.iter().map(|(_, tab)| fits(*tab)).fold(px(menu.row), f32::min);
        let height = |tab: Tab| {
            let (rows, rules) = measured(tab);
            2.0 * pad + rules * line + rows * high
        };
        let h = TABS.iter().map(|(_, tab)| height(*tab)).fold(0.0, f32::max);

        let within = Rect { x: away, y: away, w: screen_w - 2.0 * away, h: screen_h - 2.0 * away };
        // With a longer name it grows to the left, and never gets smaller, so that the arrows at the right stay under the mouse.
        let w = self.at.map_or(w, |at| w.max(at.w));
        let start = self.at.map(|at| Rect { x: at.x + at.w - w, ..at }).unwrap_or_else(|| {
            let middle = Rect { x: (screen_w - w) / 2.0, y: (screen_h - h) / 2.0, w, h };
            let both = middle.and(over);
            if shows || both.w * both.h > 0.0 { place(over, [w, h], within, away) } else { middle }
        });
        let into = |v: f32, size: f32, from: f32, room: f32| v.min(from + room - size).max(from).round();
        let (x, y) = (into(start.x, w, within.x, within.w), into(start.y, h, within.y, within.h));
        self.at = Some(Rect { x, y, w, h });
        let all = Rect { x, y, w, h: height(self.tab) };
        self.all = all;

        hits.panel = Some(Area::of(all));
        hits.buttons.push(Button { does: Action::Nothing, area: Area::of(all) });
        p.window(Icon::Menu, all, WHITE);
        let base = theme.text.size.menu * scale * 0.35;
        let widest = choice;
        let (y, side) = (all.y + pad, px(2.0));
        let mut rows = Rows { p, hits, mouse, theme, all, y, high, line, widest, pad, beside, icon, side, base };
        rows.title();
        rows.tabs(self.tab);
        rows.rule();
        now.rows(self.tab, &mut |row| rows.draw(row));
        ends(self.tab, &mut |row| rows.draw(row));
    }
}

impl Rows<'_, '_> {
    fn middle(&self) -> f32 {
        self.y + (self.high / 2.0).round()
    }

    /// The colour of what is on it.
    fn button(&mut self, at: Rect, does: Action, bar: bool) -> Argb {
        let area = Area::of(at);
        self.hits.buttons.push(Button { does, area });
        self.p.entry_ground(at, bar, self.mouse.is_some_and(|m| area.has(m)))
    }

    fn title(&mut self) {
        let (y, right) = (self.middle(), self.all.x + self.all.w - self.pad);
        let icon = |x: f32| (x + self.icon / 2.0).round();
        let side = self.side;
        self.p.title_ground(Rect {
            x: self.all.x + side,
            w: self.all.w - 2.0 * side,
            y: self.all.y + 2.0 * side,
            h: self.y + self.high - self.all.y - 2.0 * side,
        });
        let [left, close] = [icon(self.all.x + self.pad), icon(right - self.icon)];
        self.button(
            Rect { x: right - self.icon, y: y - self.icon / 2.0, w: self.icon, h: self.icon },
            Action::Settings,
            false,
        );
        self.p.icon(Icon::RowSettings, [left, y], 0.0, WHITE);
        self.p.icon(Icon::RowClose, [close, y], 0.0, WHITE);
        self.p.entry(Word::Settings, [self.all.x + self.pad + self.icon + self.beside, y + self.base], WHITE);
        self.y += self.high;
    }

    fn tabs(&mut self, open: Tab) {
        let w = ((self.all.w - 2.0 * self.pad) / TABS.len() as f32).floor();
        for (n, (word, tab)) in TABS.into_iter().enumerate() {
            let at = Rect { x: self.all.x + self.pad + n as f32 * w, y: self.y, w, h: self.high };
            let color = self.button(at, Action::Tab(tab), true);
            let look = if tab == open { 1.0 } else { self.theme.window.quiet.max(0.6) };
            let start = [(at.x + (w - self.p.entry_width(word)) / 2.0).round(), self.middle() + self.base];
            self.p.entry(word, start, faint(color, look));
            if tab == open {
                let h = (self.high / 12.0).round().max(2.0);
                let gold = self.p.sheet.game.map_or(self.theme.colour(Tint::Gold), |game| game.chosen).premultiplied();
                self.p.fill(Rect { x: at.x + self.beside, y: at.y + at.h - h, w: w - 2.0 * self.beside, h }, gold);
            }
        }
        self.y += self.high;
    }

    fn draw(&mut self, row: Row) {
        match row {
            Row::Rule => return self.rule(),
            Row::Heading(word) => self.heading(word),
            Row::Choice(word, icon, value, does) => self.choice(word, icon, value, does, 0.0),
            Row::Widget(word, icon, value, does, eye) => {
                let w = self.icon + self.beside;
                if let Some((on, does)) = eye {
                    let x = self.all.x + self.pad;
                    let color = self.button(Rect { x, y: self.y, w, h: self.high }, does, false);
                    let (icon, look) =
                        if on { (Icon::RowWatch, 1.0) } else { (Icon::RowHide, self.theme.window.quiet.max(0.6)) };
                    self.p.icon(icon, [(x + self.icon / 2.0).round(), self.middle()], 0.0, faint(color, look));
                }
                self.choice(word, icon, value, does, w);
            }
            Row::One(word, icon, on, does) => {
                self.row(word, Some(icon), on, does, self.all.x + self.pad, self.all.w - 2.0 * self.pad);
            }
            Row::Not(word, icon) => {
                let (x, look) = (self.all.x + self.pad, faint(WHITE, self.theme.window.quiet.max(0.6)));
                let (y, right) = (self.middle(), self.all.x + self.all.w - self.pad - self.beside);
                self.p.icon(icon, [(x + self.icon / 2.0).round(), y], 0.0, look);
                self.p.entry(word, [x + self.icon + self.beside, y + self.base], look);
                let start = (right - self.p.entry_width(Word::NotAvailable)).round();
                self.p.entry(Word::NotAvailable, [start, y + self.base], look);
            }
            Row::Two(two) => {
                let half = ((self.all.w - 2.0 * self.pad) / 2.0).floor();
                for (n, (word, on, does)) in two.into_iter().enumerate().filter_map(|(n, one)| Some((n, one?))) {
                    self.row(word, None, Some(on), does, self.all.x + self.pad + n as f32 * half, half);
                }
            }
        }
        self.y += self.high;
    }

    fn heading(&mut self, word: Word) {
        let start = [self.all.x + self.pad + self.beside, self.middle() + self.base];
        self.p.entry(word, start, faint(WHITE, self.theme.text.size.second));
    }

    fn rule(&mut self) {
        let line = self.line;
        let gold = faint(self.theme.colour(Tint::Gold).premultiplied(), self.theme.window.rule);
        let thin = (line - 2.0 * (line / 2.0 - 0.5).floor()).max(1.0);
        let (x, w) = (self.all.x + self.beside, self.all.w - 2.0 * self.beside);
        self.p.fill(Rect { x, y: self.y + ((line - thin) / 2.0).round(), w, h: thin }, gold);
        self.y += line;
    }

    /// All of it is one button. `on`: it is a switch.
    fn row(&mut self, word: Word, icon: Option<Icon>, on: Option<bool>, does: Action, x: f32, w: f32) {
        let color = self.button(Rect { x, y: self.y, w, h: self.high }, does, on.is_none());
        let (y, look) =
            (self.middle(), faint(color, if on == Some(false) { self.theme.window.quiet.max(0.6) } else { 1.0 }));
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
    }

    /// `inset`: so much farther in it begins. The arrows are where those of the others are.
    fn choice(&mut self, word: Word, icon: Icon, value: Value, does: [Action; 2], inset: f32) {
        let (x, y, right) = (self.all.x + self.pad, self.middle(), self.all.x + self.all.w - self.pad);
        self.p.icon(icon, [(x + inset + self.icon / 2.0).round(), y], 0.0, WHITE);
        let start = x + self.icon + self.beside;
        self.p.entry(word, [start + inset, y + self.base], WHITE);
        let left = (start + self.widest + self.beside).round();
        for (x, icon, does) in [(left, Icon::Left, does[0]), (right - self.icon, Icon::Right, does[1])] {
            let color = self.button(Rect { x, y: self.y, w: self.icon, h: self.high }, does, false);
            self.p.icon(icon, [(x + self.icon / 2.0).round(), y], 0.0, color);
        }
        let middle = (left + self.icon + right - self.icon) / 2.0;
        let (mut digits, percent) = ([0; 10], if matches!(value, Value::Percent(_)) { "%" } else { "" });
        let text = match value {
            Value::Word(word) => {
                self.p.entry(word, [middle - self.p.entry_width(word) / 2.0, y + self.base], WHITE);
                return;
            }
            Value::Text(text) => text,
            Value::Number(n) | Value::Percent(n) => written(n, &mut digits),
        };
        let color = self.theme.colour(Tint::Text).premultiplied();
        let [number, sign] = [text, percent].map(|text| self.p.written(text));
        let start = middle - (number + sign) / 2.0;
        self.p.write(text, [start, y + self.base], color);
        self.p.write(percent, [start + number, y + self.base], color);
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
