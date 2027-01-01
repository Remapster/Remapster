//! The menu of a right click on the open full map, and the one of the minimap: what it has, where it is, and how it is
//! drawn. The theme says which entries there are for each thing, in which order, and how they look.
//!
//! It is made when it opens and does not change until it closes, which every action does. Nothing here runs while it is closed.
use crate::{
    behaviour::Turning,
    draw::{Rect, WHITE},
    input::{Area, Button, Hits},
    parts::{Entries, Entry},
    sheet::{Icon, Pictures, faint},
    state::{Action, Cell, Layer, Layers, Name, ViewKind},
    theme::{Theme, Tint},
    words::Word,
    work::MapId,
};

/// From the window's edges, on a screen 1080 high.
const INSET: f32 = 8.0;

/// What was clicked.
#[derive(Clone, Debug, PartialEq)]
pub enum Thing {
    Map,
    /// With what a click on it does. `None`: there is no map of where it leads, or that is the one that shows.
    Exit(Option<Action>),
    Marker(Layer),
    /// And whether its name is watched.
    Dot(Name, bool),
    /// With its number.
    Pin(u32),
}

pub struct Menu {
    /// `None`: it is of the minimap.
    pub map: Option<MapId>,
    /// The thing on the screen, or the mouse.
    over: Rect,
    thing: Thing,
    /// Empty when there is nothing to say.
    title: String,
    /// Such as "(H-8)", empty beside the grid.
    position: String,
    rows: Vec<Row>,
    /// So many of them are for this thing, and the rest are always there.
    own: usize,
    /// It shows what is known of the thing in place of the entries.
    details: bool,
}

struct Row {
    word: Word,
    icon: Icon,
    /// `None`: nothing now.
    does: Option<Action>,
    /// A switch that is on.
    on: bool,
}

/// What the entries depend on.
pub struct MenuState {
    pub layers: Layers,
    /// Whether the map has a hand-drawn way.
    pub route: bool,
    pub turns: Turning,
    pub locked: bool,
    /// Whether a pin can be added, or why not.
    pub pins: Pins,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Pins {
    Room,
    Full,
    /// Their file cannot be read, so nothing can be changed.
    Closed,
}

impl Row {
    fn of_layer(view: ViewKind, layer: Layer, on: Layers) -> Self {
        let ([_, icon], does) = (Icon::of_layer(layer), Some(Action::ToggleLayer(view, layer)));
        Self { word: Word::of_layer(layer), icon, does, on: on.has(layer) }
    }
}

/// One for each way that the minimap can turn, with a mark at the one that it has.
fn turnings(now: Turning) -> [Row; 3] {
    let row = |word, icon, to| Row { word, icon, does: Some(Action::Turn(Some(to))), on: now == to };
    [
        row(Word::RotateNorth, Icon::RowNorth, Turning::North),
        row(Word::Rotate, Icon::RowTurnYou, Turning::You),
        row(Word::RotateCamera, Icon::RowTurnCamera, Turning::Camera),
    ]
}

impl Menu {
    /// `at`: the thing's place on the map, in map units.
    pub fn new(
        lists: &Entries,
        now: &MenuState,
        map: MapId,
        thing: Thing,
        title: String,
        over: Rect,
        at: [f32; 2],
    ) -> Self {
        let cell = Cell::of(at);
        let row = |entry: &Entry| {
            let one = |word, icon, does| Some(Row { word, icon, does, on: false });
            match (*entry, &thing) {
                (Entry::Centre, _) => one(Word::CentreHere, Icon::RowCentre, Some(Action::CentreOn(at))),
                (Entry::Copy, _) => one(Word::Copy, Icon::RowCopy, cell.map(Action::Copy)),
                (Entry::Open, Thing::Exit(does)) => one(Word::Open, Icon::RowOpen, *does),
                (Entry::Details, Thing::Marker(_)) => one(Word::Details, Icon::RowDetails, Some(Action::Details)),
                (Entry::Hide, Thing::Marker(layer)) => {
                    let word = if *layer == Layer::Shops { Word::HideShops } else { Word::HideTravel };
                    one(word, Icon::RowHide, Some(Action::ToggleLayer(ViewKind::Full, *layer)))
                }
                (Entry::Watch, Thing::Dot(name, watched)) => {
                    let (word, icon) =
                        if *watched { (Word::Unwatch, Icon::RowHide) } else { (Word::Watch, Icon::RowWatch) };
                    one(word, icon, Some(Action::Watch(*name, !watched)))
                }
                (Entry::AddPin, Thing::Map) => match now.pins {
                    Pins::Room => one(Word::AddPin, Icon::RowAddPin, Some(Action::AddPin(at))),
                    Pins::Full => one(Word::NoRoom, Icon::RowAddPin, None),
                    Pins::Closed => one(Word::NoPins, Icon::RowAddPin, None),
                },
                (Entry::EditPin | Entry::DeletePin, Thing::Pin(_)) if now.pins == Pins::Closed => {
                    (*entry == Entry::EditPin).then(|| one(Word::NoPins, Icon::RowEditPin, None))?
                }
                (Entry::EditPin, Thing::Pin(pin)) => one(Word::EditPin, Icon::RowEditPin, Some(Action::EditPin(*pin))),
                (Entry::DeletePin, Thing::Pin(pin)) => {
                    one(Word::DeletePin, Icon::RowDeletePin, Some(Action::DeletePin(*pin)))
                }
                (Entry::Layer(Layer::Route), _) if !now.route => None,
                (Entry::Layer(layer), _) => Some(Row::of_layer(ViewKind::Full, layer, now.layers)),
                (Entry::Lock, _) => {
                    let does = Some(Action::ToggleLock);
                    Some(Row { word: Word::Lock, icon: Icon::RowLock, does, on: now.locked })
                }
                (Entry::Settings, _) => one(Word::Settings, Icon::RowSettings, Some(Action::Settings)),
                // The theme has none of these for another thing.
                _ => None,
            }
        };
        let own = match &thing {
            Thing::Map => &lists.map,
            Thing::Exit(_) => &lists.exit,
            Thing::Marker(_) => &lists.marker,
            Thing::Dot(..) => &lists.dot,
            Thing::Pin(_) => &lists.pin,
        };
        let rows = |entries: &[Entry]| {
            let mut rows = Vec::new();
            for entry in entries {
                match entry {
                    Entry::Rotate => rows.extend(turnings(now.turns)),
                    entry => rows.extend(row(entry)),
                }
            }
            rows
        };
        let mut all = rows(own);
        let own = all.len();
        all.extend(rows(&lists.always));
        let position = cell.map_or(String::new(), |c| c.to_string());
        Self { map: Some(map), over, thing, title, position, rows: all, own, details: false }
    }

    /// Of the minimap, beside the button for it: its layers, and how it turns.
    pub fn of_minimap(layers: Layers, turns: Turning, over: Rect) -> Self {
        // Never the hand-drawn way: see `Layer::Route`.
        let mut rows: Vec<_> = Layer::on_map(false).map(|l| Row::of_layer(ViewKind::Minimap, l, layers)).collect();
        let own = rows.len();
        rows.extend(turnings(turns));
        let [title, position] = Default::default();
        Self { map: None, over, thing: Thing::Map, title, position, own, rows, details: false }
    }

    /// The same, but with what is known of a marker.
    pub fn details(self) -> Option<Self> {
        matches!(self.thing, Thing::Marker(_)).then_some(Self { details: true, ..self })
    }

    /// Draws it inside `within`, with the entry under the mouse brighter, and says what can be clicked.
    pub fn draw(
        &self,
        p: &mut Pictures,
        theme: &Theme,
        scale: f32,
        within: Rect,
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let ink = theme.colour(Tint::Text).premultiplied();
        let (gold, second, text) =
            (theme.colour(Tint::Gold).premultiplied(), theme.text.size.second, theme.text.size.menu);
        let (rule_strength, theme) = (theme.window.rule, &theme.menu);
        let px = |size: f32| (size * scale).round();
        let edge = px(INSET);
        let (w, h) = (within.w - 2.0 * edge, within.h - 2.0 * edge);
        let within = Rect { x: within.x + edge, y: within.y + edge, w, h };
        let (pad, beside, high) = (px(theme.pad), px(theme.beside), px(theme.row));
        let icon = p.size(Icon::Check);
        let line = 2.0 * px(theme.gap) + px(1.0).max(1.0);
        let rows = if self.details { &[] } else { &self.rows[..] };
        let titled = !self.title.is_empty();
        // There is a line where something ends and something else begins.
        let lines = [titled && !rows.is_empty(), self.own > 0 && self.own < rows.len()];

        let text_start = pad + icon + beside;
        let title = [p.written(&self.title), if self.details { self.more(p, beside) } else { 0.0 }];
        let mut width = title[0].max(title[1]) + 2.0 * beside;
        for row in rows {
            let last = if row.word == Word::Copy { p.written(&self.position) } else { icon };
            width = width.max(text_start + p.entry_width(row.word) + 2.0 * beside + last + pad);
        }
        let count = usize::from(titled) + usize::from(self.details) + rows.len();
        let lines_high = lines.into_iter().filter(|l| *l).count() as f32 * line;
        let height = count as f32 * high + lines_high + 2.0 * pad;
        let all = place(self.over, [width.round().min(within.w), height.min(within.h)], within, px(theme.away));

        p.window(Icon::Menu, all, WHITE);
        // A text that is wider than the window ends at the border.
        p.clip = p.clip.and(all);
        let (base, middle) = (text * scale * 0.35, (high / 2.0).round());
        let mut y = all.y + pad;
        let rule = |p: &mut Pictures, y: &mut f32| {
            let w = all.w - 2.0 * beside;
            p.fill(
                Rect { x: all.x + beside, y: *y + px(theme.gap), w, h: line - 2.0 * px(theme.gap) },
                faint(gold, rule_strength),
            );
            *y += line;
        };
        if titled {
            p.write(&self.title, [all.x + beside, y + middle + base], ink);
            y += high;
        }
        if self.details {
            let start = [all.x + beside, y + middle + base];
            if let Thing::Marker(layer) = self.thing {
                let end = p.entry(Word::of_layer(layer), start, faint(WHITE, second));
                p.write(&self.position, [end + beside, start[1]], faint(ink, second));
            }
        }
        if lines[0] {
            rule(p, &mut y);
        }
        for (n, row) in rows.iter().enumerate() {
            if n == self.own && lines[1] {
                rule(p, &mut y);
            }
            let at = Rect { x: all.x + px(3.0), y, w: all.w - 2.0 * px(3.0), h: high };
            let area = Area { middle: at.middle(), half: [at.w / 2.0, at.h / 2.0], round: false };
            let over = row.does.is_some() && mouse.is_some_and(|m| area.has(m));
            let look = p.entry_ground(at, true, over);
            hits.choices.extend(row.does.map(|does| Button { does, area }));
            let look = faint(look, if row.does.is_some() { 1.0 } else { theme.quiet });
            p.icon(row.icon, [(all.x + pad + icon / 2.0).round(), y + middle], 0.0, look);
            p.entry(row.word, [all.x + text_start, y + middle + base], look);
            let right = all.x + all.w - pad;
            if row.word == Word::Copy {
                let start = right - p.written(&self.position);
                p.write(&self.position, [start, y + middle + base], faint(ink, second));
            } else if row.on {
                p.icon(Icon::Check, [(right - icon / 2.0).round(), y + middle], 0.0, look);
            }
            y += high;
        }
        hits.menu = Some(Area { middle: all.middle(), half: [all.w / 2.0, all.h / 2.0], round: false });
    }

    /// How wide the second line of the details is.
    fn more(&self, p: &Pictures, beside: f32) -> f32 {
        let Thing::Marker(layer) = self.thing else { return 0.0 };
        p.entry_width(Word::of_layer(layer)) + p.written(&self.position) + beside
    }
}

/// Beside a thing, so that it can still be seen: to the right, to the left, below or above, wherever there is room first.
pub fn place(over: Rect, [w, h]: [f32; 2], within: Rect, away: f32) -> Rect {
    let fit = |v: f32, size: f32, from: f32, room: f32| v.min(from + room - size).max(from).round();
    let (x, y) = (fit(over.x, w, within.x, within.w), fit(over.y, h, within.y, within.h));
    let (right, bottom) = (over.x + over.w + away, over.y + over.h + away);
    let beside = [[right, y], [over.x - away - w, y], [x, bottom], [x, over.y - away - h]];
    let has = |[x, y]: &[f32; 2]| {
        *x >= within.x && *y >= within.y && x + w <= within.x + within.w && y + h <= within.y + within.h
    };
    let [x, y] = beside.map(|at| at.map(f32::round)).into_iter().find(has).unwrap_or([x, y]);
    Rect { x, y, w, h }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn it_is_inside_and_beside_what_it_is_for() {
        let within = Rect { x: 40.0, y: 30.0, w: 800.0, h: 600.0 };
        let size = [200.0, 300.0];
        for x in 0..=80 {
            for y in 0..=60 {
                for over in [[0.0, 0.0], [24.0, 24.0], [150.0, 40.0]] {
                    let over = Rect { x: 40.0 + x as f32 * 10.0, y: 30.0 + y as f32 * 10.0, w: over[0], h: over[1] };
                    let over = over.and(within);
                    let menu = place(over, size, within, 4.0);
                    assert_eq!(menu.and(within), menu, "{over:?}");
                    let both = menu.and(over);
                    assert!(both.w <= 0.0 || both.h <= 0.0, "{menu:?} covers {over:?}");
                }
            }
        }
        // No room beside it: inside all the same.
        let wide = Rect { x: 60.0, y: 40.0, w: 760.0, h: 580.0 };
        let menu = place(wide, size, within, 4.0);
        assert_eq!(menu.and(within), menu);
    }
}
