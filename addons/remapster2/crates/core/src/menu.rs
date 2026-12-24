//! The menu of a right click on the open full map: what it has, where it is, and how it is drawn. `data/skin.toml` says which
//! entries there are for each thing, in which order, and how they look.
//!
//! It is made when it opens and does not change until it closes, which every action does. Nothing here runs while it is closed.
use crate::{
    draw::{Rect, WHITE},
    input::{Area, Button, Hits},
    sheet::{Icon, Pictures, faint},
    skin::{Choice, Entry, Skin},
    state::{Action, Cell, Layer, Layers, Name, ViewKind},
    work::MapId,
};

/// Sizes on a screen 1080 high: around everything, between an icon and its text, and between a thing and its menu.
const PAD: f32 = 7.0;
const BESIDE: f32 = 9.0;
const AWAY: f32 = 5.0;
/// From the window's edges.
const INSET: f32 = 8.0;
/// Above and below a line.
const LINE: f32 = 5.0;
/// How strong an entry is that would do nothing now.
const DEAD: f32 = 0.4;

/// What was clicked.
#[derive(Clone, Debug, PartialEq)]
pub enum Thing {
    Map,
    /// With what a click on it does. `None`: there is no map of where it leads, or that is the one that shows.
    Exit(Option<Action>),
    Marker(Layer),
    /// And whether its name is watched.
    Dot(Name, bool),
}

pub struct Menu {
    pub map: MapId,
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
    choice: Choice,
    /// `None`: nothing now.
    does: Option<Action>,
    /// A switch that is on.
    on: bool,
}

/// What the entries depend on.
pub struct Now {
    pub layers: Layers,
    pub turns: bool,
    pub locked: bool,
}

impl Menu {
    /// `at`: the thing's place on the map, in map units.
    pub fn new(skin: &Skin, now: &Now, map: MapId, thing: Thing, title: String, over: Rect, at: [f32; 2]) -> Self {
        let (skin, cell) = (&skin.menu, Cell::of(at));
        let row = |entry: &Entry| {
            let always = |choice, does| Some(Row { choice, does: Some(does), on: false });
            match (*entry, &thing) {
                (Entry::Centre, _) => always(Choice::Centre, Action::CentreOn(at)),
                (Entry::Copy, _) => Some(Row { choice: Choice::Copy, does: cell.map(Action::Copy), on: false }),
                (Entry::Open, Thing::Exit(does)) => Some(Row { choice: Choice::Open, does: *does, on: false }),
                (Entry::Details, Thing::Marker(_)) => always(Choice::Details, Action::Details),
                (Entry::Hide, Thing::Marker(layer)) => {
                    let choice = if *layer == Layer::Shops { Choice::HideShops } else { Choice::HideTravel };
                    always(choice, Action::ToggleLayer(ViewKind::Full, *layer))
                }
                (Entry::Watch, Thing::Dot(name, watched)) => {
                    let choice = if *watched { Choice::Unwatch } else { Choice::Watch };
                    always(choice, Action::Watch(*name, !watched))
                }
                (Entry::Layer(layer), _) => {
                    let does = Some(Action::ToggleLayer(ViewKind::Full, layer));
                    Some(Row { choice: Choice::of_layer(layer), does, on: now.layers.has(layer) })
                }
                (Entry::Rotate, _) => {
                    Some(Row { choice: Choice::Rotate, does: Some(Action::ToggleRotate), on: now.turns })
                }
                (Entry::Lock, _) => Some(Row { choice: Choice::Lock, does: Some(Action::ToggleLock), on: now.locked }),
                // The skin has none of these for another thing.
                _ => None,
            }
        };
        let own = match &thing {
            Thing::Map => &skin.map,
            Thing::Exit(_) => &skin.exit,
            Thing::Marker(_) => &skin.marker,
            Thing::Dot(..) => &skin.dot,
        };
        let mut rows: Vec<_> = own.iter().filter_map(row).collect();
        let own = rows.len();
        rows.extend(skin.always.iter().filter_map(row));
        let position = cell.map_or(String::new(), |c| c.to_string());
        Self { map, over, thing, title, position, rows, own, details: false }
    }

    /// The same, but with what is known of a marker.
    pub fn details(self) -> Option<Self> {
        matches!(self.thing, Thing::Marker(_)).then_some(Self { details: true, ..self })
    }

    /// Draws it inside `within`, with the entry under the mouse brighter, and says what can be clicked.
    pub fn draw(
        &self,
        p: &mut Pictures,
        skin: &Skin,
        scale: f32,
        within: Rect,
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let (gold, skin) = (skin.colours.gold.premultiplied(), &skin.menu);
        let px = |size: f32| (size * scale).round();
        let edge = px(INSET);
        let (w, h) = (within.w - 2.0 * edge, within.h - 2.0 * edge);
        let within = Rect { x: within.x + edge, y: within.y + edge, w, h };
        let (pad, beside, high) = (px(PAD), px(BESIDE), px(skin.row));
        let icon = p.size(Icon::Check);
        let line = 2.0 * px(LINE) + px(1.0).max(1.0);
        let rows = if self.details { &[] } else { &self.rows[..] };
        let titled = !self.title.is_empty();
        // There is a line where something ends and something else begins.
        let lines = [titled && !rows.is_empty(), self.own > 0 && self.own < rows.len()];

        let text_start = pad + icon + beside;
        let title = [p.written(&self.title), if self.details { self.more(p) } else { 0.0 }];
        let mut width = title[0].max(title[1]) + 2.0 * beside;
        for row in rows {
            let last = if row.choice == Choice::Copy { p.written(&self.position) } else { icon };
            width = width.max(text_start + p.choice_width(row.choice) + 2.0 * beside + last + pad);
        }
        let count = usize::from(titled) + usize::from(self.details) + rows.len();
        let lines_high = lines.into_iter().filter(|l| *l).count() as f32 * line;
        let height = count as f32 * high + lines_high + 2.0 * pad;
        let all = place(self.over, [width.round().min(within.w), height.min(within.h)], within, px(AWAY));

        p.stretch(Icon::Menu, all, false, WHITE);
        // A text that is wider than the window ends at the border.
        p.clip = p.clip.and(all);
        let (base, middle) = (skin.text * scale * 0.35, (high / 2.0).round());
        let mut y = all.y + pad;
        let rule = |p: &mut Pictures, y: &mut f32| {
            let w = all.w - 2.0 * beside;
            p.fill(Rect { x: all.x + beside, y: *y + px(LINE), w, h: line - 2.0 * px(LINE) }, faint(gold, 0.5));
            *y += line;
        };
        if titled {
            p.write(&self.title, [all.x + beside, y + middle + base], WHITE);
            y += high;
        }
        if self.details {
            let start = [all.x + beside, y + middle + base];
            if let Thing::Marker(layer) = self.thing {
                let end = p.choice_text(Choice::of_layer(layer), start, faint(WHITE, 0.75));
                p.write(&self.position, [end + beside, start[1]], faint(WHITE, 0.75));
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
            if let Some(does) = row.does {
                if mouse.is_some_and(|m| area.has(m)) {
                    p.stretch(Icon::MenuRow, at, false, WHITE);
                }
                hits.choices.push(Button { does, area });
            }
            let look = faint(WHITE, if row.does.is_some() { 1.0 } else { DEAD });
            p.choice_icon(row.choice, [(all.x + pad + icon / 2.0).round(), y + middle], look);
            p.choice_text(row.choice, [all.x + text_start, y + middle + base], look);
            let right = all.x + all.w - pad;
            if row.choice == Choice::Copy {
                let start = right - p.written(&self.position);
                p.write(&self.position, [start, y + middle + base], faint(look, 0.65));
            } else if row.on {
                p.icon(Icon::Check, [(right - icon / 2.0).round(), y + middle], 0.0, look);
            }
            y += high;
        }
        hits.menu = Some(Area { middle: all.middle(), half: [all.w / 2.0, all.h / 2.0], round: false });
    }

    /// How wide the second line of the details is.
    fn more(&self, p: &Pictures) -> f32 {
        let Thing::Marker(layer) = self.thing else { return 0.0 };
        p.choice_width(Choice::of_layer(layer)) + p.written(&self.position) + BESIDE
    }
}

/// Beside a thing, so that it can still be seen: to the right, to the left, below or above, wherever there is room first.
fn place(over: Rect, [w, h]: [f32; 2], within: Rect, away: f32) -> Rect {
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
