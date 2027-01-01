//! A list that opens under a part of the title: all regions, the zones of one, or the maps of a zone.
//!
//! It is made when it opens and keeps what it has until it closes, which every action does but those for its own scrolling. Nothing
//! here runs while it is closed.
use crate::{
    draw::{Rect, WHITE},
    input::{Area, Button, Hits},
    names::Subject,
    pack::Index,
    sheet::{Icon, Pictures, faint},
    state::{Action, Choose, Hold},
    theme::{Theme, Tint},
    words::{Word, Words},
    work::MapId,
};

/// So many rows go by with one step of the wheel.
const WHEEL: f32 = 3.0;
/// The bar beside the rows, on a screen 1080 high: what shows of it, and the part where the mouse takes it.
const BAR: [f32; 2] = [5.0, 16.0];

pub struct List {
    pub of: Choose,
    /// What the full map showed when it opened.
    pub subject: Subject,
    rows: Vec<Row>,
    /// How many rows are above what shows. `None` before the first frame, which puts the chosen one in the middle.
    above: Option<f32>,
    held: Option<Held>,
    /// The bar as the last frame drew it. `None`: all rows show.
    bar: Option<Bar>,
}

struct Row {
    name: String,
    kind: Kind,
}

enum Kind {
    /// Of the rows below it.
    Heading,
    Entry {
        /// `None`: there is no map of it yet.
        does: Option<Action>,
        /// It is what shows now.
        chosen: bool,
        /// The player is there.
        here: bool,
    },
}

#[derive(Clone, Copy)]
struct Held {
    /// The snapshot from before the press: where it says the mouse is does not count.
    before: u32,
    /// How far below the upper end of the bar's knob it was taken.
    off: f32,
}

#[derive(Clone, Copy)]
struct Bar {
    knob: Rect,
    /// How far the knob can go from where it is with the first row, and how many rows are above then.
    top: f32,
    way: f32,
    most: f32,
}

/// Where a list opens and how it looks.
pub struct Place<'a> {
    pub theme: &'a Theme,
    pub scale: f32,
    /// The part of the title that it is for.
    pub over: Rect,
    /// It never leaves this.
    pub within: Rect,
    /// The title is below the map, so the list goes up from there.
    pub up: bool,
}

impl List {
    /// `can_draw`: whether there is a map. `home`: the player's. `None`: there is nothing to choose from.
    pub fn new(
        of: Choose,
        subject: Subject,
        home: Option<MapId>,
        index: &Index,
        words: &Words,
        can_draw: impl Fn(MapId) -> bool,
    ) -> Option<Self> {
        let rows = match of {
            Choose::Region => regions(subject.0, home, index),
            Choose::Zone(region) => zones(region, subject.0, home, index, words, can_draw)?,
            Choose::Map => maps(subject, home, index, words, can_draw),
        };
        (!rows.is_empty()).then_some(Self { of, subject, rows, above: None, held: None, bar: None })
    }

    pub fn holding(&self) -> bool {
        self.held.is_some()
    }

    /// One step of the wheel.
    pub fn scroll(&mut self, down: bool) {
        self.above = self.above.map(|above| above + if down { WHEEL } else { -WHEEL });
    }

    /// The mouse takes the bar here. Anywhere beside its knob that comes to the mouse.
    pub fn hold(&mut self, at: [f32; 2], number: u32) {
        let Some(Bar { knob, .. }) = self.bar else { return };
        let off = at[1] - knob.y;
        let off = if (0.0..=knob.h).contains(&off) { off } else { knob.h / 2.0 };
        self.held = Some(Held { before: number, off });
        self.drag(at, None);
    }

    /// The mouse is here while the bar is held. `number`: of the snapshot that says so.
    pub fn drag(&mut self, at: [f32; 2], number: Option<u32>) {
        if let (Some(held), Some(bar)) = (self.held, self.bar)
            && number != Some(held.before)
            && at[1].is_finite()
        {
            self.above = Some((at[1] - held.off - bar.top) / bar.way.max(1.0) * bar.most);
        }
    }

    pub fn drop(&mut self, at: [f32; 2]) {
        self.drag(at, None);
        self.held = None;
    }

    /// Draws the rows that show, with the one under the mouse brighter, and says what can be clicked.
    pub fn draw(&mut self, p: &mut Pictures, place: &Place, mouse: Option<[f32; 2]>, hits: &mut Hits) {
        let (theme, scale, within) = (place.theme, place.scale, place.within);
        let px = |size: f32| (size * scale).round();
        let ink = theme.colour(Tint::Text).premultiplied();
        let gold = theme.colour(Tint::Gold).premultiplied();
        let (pad, beside, high) = (px(theme.menu.pad), px(theme.menu.beside), px(theme.menu.row).max(1.0));
        let count = self.rows.len() as f32;

        let h = (count * high + 2.0 * pad).min(within.h).floor();
        let shown = ((h - 2.0 * pad) / high).max(0.0);
        let most = (count - shown).max(0.0);
        let bar = if most > 0.0 { px(BAR[1]) } else { 0.0 };
        // What is below a heading starts farther to the right.
        let indent = if self.rows.iter().any(|row| matches!(row.kind, Kind::Heading)) { beside } else { 0.0 };
        let wide = |row: &Row| {
            indent + p.written(&row.name) + row.says().map_or(0.0, |word| 3.0 * beside + p.entry_width(word))
        };
        let text = self.rows.iter().map(wide).fold(0.0, f32::max);
        let w = (text + 2.0 * (pad + beside) + bar).max(place.over.w).min(within.w).round();
        let x = place.over.x.min(within.x + within.w - w).max(within.x).round();
        let y = if place.up { within.y + within.h - h } else { within.y }.round();
        let all = Rect { x, y, w, h };
        p.window(Icon::Menu, all, WHITE);
        hits.menu = Some(Area::of(all));
        hits.scrolls = true;

        let chosen = || self.rows.iter().position(|row| matches!(row.kind, Kind::Entry { chosen: true, .. }));
        let above = self.above.unwrap_or_else(|| chosen().map_or(0.0, |n| (n as f32 - (shown - 1.0) / 2.0).round()));
        let above = above.clamp(0.0, most);
        self.above = Some(above);

        let inner = all.inside([0.0, pad, 0.0, pad]);
        p.clip = p.clip.and(inner);
        let base = (high / 2.0).round() + theme.text.size.menu * scale * 0.35;
        for (n, row) in self.rows.iter().enumerate().skip(above as usize).take(shown as usize + 2) {
            let y = inner.y + ((n as f32 - above) * high).round();
            let at = Rect { x: all.x + pad, y, w: all.w - 2.0 * pad - bar, h: high };
            let start = [at.x + beside + indent, y + base];
            let Kind::Entry { does, chosen, here: _ } = row.kind else {
                p.write(&row.name, [at.x + beside, y + base], gold);
                continue;
            };
            let area = Area::of(at.and(p.clip));
            let over = does.is_some() && mouse.is_some_and(|m| area.has(m));
            if chosen {
                p.stretch(Icon::MenuRow, at, false, WHITE);
            }
            let look = p.entry_ground(at, !chosen, over);
            let strong = if does.is_some() { 1.0 } else { theme.menu.quiet };
            p.write(&row.name, start, faint(if over && look != WHITE { look } else { ink }, strong));
            if let Some(word) = row.says() {
                let end = at.x + at.w - beside - p.entry_width(word);
                p.entry(word, [end, y + base], faint(WHITE, strong.min(theme.text.size.second)));
            }
            hits.choices.extend(does.map(|does| Button { does, area }));
        }

        self.bar = (most > 0.0).then(|| {
            let long = (inner.h * shown / count).max(px(20.0)).min(inner.h).round();
            let way = inner.h - long;
            let line = Rect { x: all.x + all.w - pad - px(BAR[0]), y: inner.y, w: px(BAR[0]).max(1.0), h: inner.h };
            let knob = Rect { y: (inner.y + way * above / most).round(), h: long, ..line };
            let area = Area::of(Rect { x: all.x + all.w - bar - pad, w: bar + pad, ..inner });
            let bright = self.held.is_some() || mouse.is_some_and(|m| area.has(m));
            p.fill(line, faint(gold, 0.2));
            p.fill(knob, faint(gold, if bright { 1.0 } else { 0.7 }));
            hits.holds.push((Hold::List, area));
            Bar { knob, top: inner.y, way, most }
        });
    }
}

impl Row {
    /// What stands at its end.
    fn says(&self) -> Option<Word> {
        match self.kind {
            Kind::Entry { does: None, .. } => Some(Word::NoMap),
            Kind::Entry { here: true, .. } => Some(Word::Here),
            _ => None,
        }
    }
}

/// Below the parts of the world that they are in.
fn regions(zone: u16, home: Option<MapId>, index: &Index) -> Vec<Row> {
    let [shown, home] = [Some(zone), home.map(|home| home.zone)].map(|zone| Some(index.region_of(zone?)?.0));
    let mut rows = Vec::new();
    let mut last = None;
    for (n, (area, region)) in (0..).zip(index.areas()) {
        if !last.replace(area).is_some_and(|last| std::ptr::eq(last, area)) {
            rows.push(Row { name: area.name.clone(), kind: Kind::Heading });
        }
        let does = Some(Action::List(Choose::Zone(n)));
        let kind = Kind::Entry { does, chosen: shown == Some(n), here: home == Some(n) };
        rows.push(Row { name: region.name.clone(), kind });
    }
    rows
}

/// By their names. Some zones are there more than once, such as a ship for each way: those with the same maps are one row.
fn zones(
    region: u16,
    shown: u16,
    home: Option<MapId>,
    index: &Index,
    words: &Words,
    can_draw: impl Fn(MapId) -> bool,
) -> Option<Vec<Row>> {
    let about = index.regions().nth(region.into())?;
    let mut found: Vec<(String, Vec<&str>, Vec<u16>)> = Vec::new();
    for zone in &about.zones {
        let name = index.names.get(zone).cloned().unwrap_or_else(|| format!("{} {zone}", words.get(Word::Zone)));
        let files: Vec<_> = index.maps_of(*zone).iter().map(|(map, _)| map.file.as_str()).collect();
        match found.iter_mut().find(|(other, of, _)| *other == name && *of == files) {
            Some((.., zones)) => zones.push(*zone),
            None => found.push((name, files, vec![*zone])),
        }
    }
    found.sort_by_cached_key(|(name, ..)| name.to_lowercase());
    let mut rows = Vec::new();
    if index.region_of(shown).is_none_or(|(n, _)| n != region) {
        // The title has the name of another one.
        rows.push(Row { name: about.name.clone(), kind: Kind::Heading });
    }
    for (name, _, zones) in found {
        let here = home.map(|home| home.zone).filter(|home| zones.contains(home));
        let chosen = zones.contains(&shown);
        let zone = here.or(chosen.then_some(shown)).unwrap_or(zones[0]);
        let maps = index.maps_of(zone);
        let any = maps.iter().flat_map(|(_, ids)| ids).any(|map| can_draw(MapId { zone, map: *map }));
        let kind = Kind::Entry { does: any.then_some(Action::GoZone(zone)), chosen, here: here.is_some() };
        rows.push(Row { name, kind });
    }
    Some(rows)
}

/// By their names, and those without one by their numbers.
fn maps(
    (zone, shown): Subject,
    home: Option<MapId>,
    index: &Index,
    words: &Words,
    can_draw: impl Fn(MapId) -> bool,
) -> Vec<Row> {
    let home = home.filter(|home| home.zone == zone).map(|home| home.map);
    let mut maps = index.maps_of(zone);
    maps.sort_by_cached_key(|(map, _)| map.name.as_ref().map(|name| name.to_lowercase()));
    let row = |(_, ids): (_, Vec<u8>)| {
        let is = |one: Option<u8>| one.filter(|one| ids.contains(one));
        let id = MapId { zone, map: is(home).or(is(shown)).unwrap_or(ids[0]) };
        let does = can_draw(id).then_some(Action::Go(id));
        let kind = Kind::Entry { does, chosen: is(shown).is_some(), here: is(home).is_some() };
        Some(Row { name: index.map_name(id, words.get(Word::Map))?, kind })
    };
    maps.into_iter().filter_map(row).collect()
}
