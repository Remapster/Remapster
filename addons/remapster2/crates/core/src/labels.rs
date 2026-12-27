//! The names on the full map, their leader lines and the exits that can be clicked.
//!
//! A name keeps its size on the screen, so names that are apart on a large map run into each other on a small one. Which of
//! them show depends on the zoom alone and is worked out once: each has the zoom from which on it shows and stays.
//!
//! A name beside the place that it belongs to is away from it as on the map until the map has opened. Past that zoom it comes in
//! along its leader and then stays at a fixed distance, so that somebody who sees the place can read its name.
use crate::{
    draw::{Argb, DrawList, Rect, Tex, WHITE},
    full::CLOSEST,
    input::{Area, Button},
    pack::{self, Index, MapData},
    paint::{Paint, escaped, quad},
    read::Colour,
    sheet,
    state::{Action, Layer, Layers},
    theme::{NameSizes, Theme, Tint},
    view::View,
    words::{Word, Words},
    work::{Art, ArtRequest, MapId, Place},
};
use std::{
    cmp::Reverse,
    fmt::Write,
    sync::atomic::{AtomicU32, Ordering::Relaxed},
};

/// Pixels per map unit of a name's font size. A map that fits on the screen takes about as much, so there a name looks as on the
/// composed map.
const TEXT: f32 = 1.8;
/// How much of what is below it the glow of a name hides that has to lie on a wall.
const GLOW_ON_WALL: f32 = 1.0;
/// The composed map writes small names half see-through, which is too faint for a small text on a screen.
const FAINTEST: f32 = 0.75;
/// The rest are pixels on a screen 1080 high. Left free between two names, and between a name and the leader of another. More than the 1 that rounding can take away.
const GAP: f32 = 3.0;
/// Two pictures of markers may lie over each other by this share of the smaller side.
pub const PICTURES_MEET: f32 = 0.25;
const DOT: f32 = 1.8;
/// The distance between a place and its name on a map that is drawn much larger, at the least. Only where that would hide the
/// name behind others it is another one, by the next of these factors. Of the first few, which are all near, the name takes the one
/// where it lies on a wall the least.
const NEAR: f32 = 90.0;
/// How much brighter something is with the mouse on it. The picture of a marker has more colours than the theme's ink and paper, and
/// they would run into white.
const LIGHT: f32 = 0.6;
const LIGHT_ON_PICTURE: f32 = 0.25;
/// The least between the tip of an exit's arrow and its name.
const CLEAR: f32 = 5.0;
/// Half the angle of an arrow's head, in radians.
const HEAD: f32 = 0.36;
const FARTHER: [f32; 7] = [1.0, 1.25, 1.5, 0.75, 2.2, 3.3, f32::INFINITY];
const NEARBY: usize = 4;
/// So many zooms from the map's opening on are looked at for walls. Nobody sees what happens between two of them.
const ZOOMS: u8 = 24;
/// About the room for what is drawn in the window of the full map.
const OPENING: [f32; 2] = [1490.0, 820.0];
const CLOSEST_OPENING: f32 = 4.0;

/// The first pictures of the request, in this order.
const ICONS: [&str; 4] = ["label-line", "label-plate", "exit", "portal"];
const LINE_ART: usize = 0;
const PLATE_ART: usize = 1;
const EXIT_ART: usize = 2;
const PORTAL_ART: usize = 3;

/// For `Labels::version`.
static NEXT: AtomicU32 = AtomicU32::new(1);

/// What is written on one map.
#[derive(Default)]
pub struct Labels {
    /// How many of the items have their place.
    placed: usize,
    scale: f32,
    look: Look,
    /// SVG attributes for the text of a tooltip.
    tips: String,
    /// Of all names, instead of the fonts of the map.
    font: Option<String>,
    /// The zoom at which this map opens, about, in pixels per map unit.
    opening: f32,
    art: Vec<Art>,
    /// The most important first.
    items: Vec<Item>,
    layers: Layers,
    /// Another number whenever the names may have other places.
    version: u32,
    /// The map's own, see `MapData`.
    walls: Vec<Vec<[f32; 2]>>,
    /// Where the picture that lines and dots are made of is on the sheet.
    line: Rect,
}

/// What the theme says, on a screen 1080 high.
#[derive(Clone, Copy, Default)]
struct Look {
    sizes: NameSizes,
    /// What a plate adds beside its text and above it.
    pad: [f32; 2],
    /// The text of a tooltip.
    tip: f32,
}

/// A name, or the icon of a marker or of an exit that has no name.
struct Item {
    /// The place on the map that it belongs to: what its leader points at, the exit, else where its text is.
    of: [f32; 2],
    /// The exit itself, which may be a little beside that.
    place: [f32; 2],
    /// For the name of an exit with an arrow on the map: the arrow's start and tip. `of` is then the tip.
    arrow: Option<[[f32; 2]; 2]>,
    /// How many pixels from the tip it is clear of the arrow, at any zoom.
    clear: f32,
    /// From there to where it hangs on the composed map, in map units: the end of its leader, else the middle of the text's
    /// height at the side where it is anchored. Everything else is in pixels from here.
    away: [f32; 2],
    /// How much of `away` there is on the screen.
    reach: Reach,
    /// Empty for an icon.
    lines: Vec<Line>,
    /// It is a name of the player's, whose lines are elsewhere.
    own: bool,
    /// Which part of the text is on `at`: 0 its left end, 1 its right end.
    anchor: f32,
    /// On the composed map the text is turned about `at` by this, in radians. Here it is upright, about the same middle.
    turned: f32,
    leader: Option<Leader>,
    exit: Option<Exit>,
    icon: usize,
    /// For the picture of a kind: the point of it that is on the place, see `pack::Kind`.
    stands: Option<[f32; 2]>,
    /// For an icon: what it is, or where it leads.
    tip: Option<Tip>,
    /// Shows only while this one does. A name always does.
    layer: Option<Layer>,

    // Known when the pictures are there.
    drawn: bool,
    /// The smallest zoom that shows it, in pixels per map unit.
    from: f32,
    /// What it covers, without its leader and its glow.
    covers: Rect,
    sprites: Vec<Sprite>,
    /// So many sprites at the start are the glow of its text.
    glows: usize,
    /// At how many of the `ZOOMS` it lies on a wall, for each of the `NEARBY` distances.
    on_walls: [Option<u8>; NEARBY],
}

/// How many pixels a map unit between a place and its name takes, by the zoom. As many as everywhere up to `to[0]`, and `near`
/// from `to[1]` on; between them it goes in a straight line, so that it can be worked out when two names touch.
#[derive(Clone, Copy)]
struct Reach {
    to: [f32; 2],
    near: f32,
}

struct Line {
    /// In the request.
    text: usize,
    glow: Option<usize>,
    size: f32,
    /// Where the base line begins or ends, or its middle.
    at: [f32; 2],
}

struct Leader {
    /// From the place that is named to the label, in map units away from that place.
    points: Vec<[f32; 2]>,
    half: f32,
    color: Argb,
    start: Option<(Start, Argb)>,
}

enum Start {
    /// Its radius.
    Dot(f32),
    /// Corners around the first point.
    Shape(Vec<[f32; 2]>),
}

struct Exit {
    does: Action,
    /// Its map is in the pack.
    known: bool,
}

/// An exit or a marker that was clicked.
pub struct Found {
    /// Its place, in map units.
    pub at: [f32; 2],
    /// What can be seen of it on the screen.
    pub covers: Rect,
    pub title: String,
    /// What a click on an exit does.
    pub does: Option<Action>,
    /// Shows it and hides it. A name on the map has none.
    pub layer: Option<Layer>,
}

/// What a name of the player's has to leave free besides the names of the map.
#[derive(Default)]
pub struct Free {
    items: Vec<Item>,
}

impl Free {
    /// This much around a place of the map, at every zoom.
    pub fn keep(&mut self, of: [f32; 2], covers: Rect) {
        self.items.push(Item { covers, from: 0.0, ..Item::new(of) });
    }
}

struct Tip {
    text: usize,
    covers: Rect,
    sprites: Vec<Sprite>,
}

/// A piece of the sheet, at whole pixels from its item's place.
#[derive(Clone, Copy)]
struct Sprite {
    at: Rect,
    part: Rect,
    color: Argb,
}

impl Labels {
    /// `scale`: screen pixels per pixel of a screen 1080 high.
    pub fn new(map: MapId, data: &MapData, index: &Index, scale: f32, theme: &Theme, words: &Words) -> Self {
        let sizes = theme.names.size;
        let [plate, icon] = [sizes.plate, sizes.icons].map(|size| (size * scale).round().max(1.0));
        let sides = [4.0 * scale.round().max(1.0), plate, icon, icon];
        let art = ICONS.iter().zip(sides).map(|(name, size)| Art::Icon { name: (*name).into(), size: size as u32 });
        let [left, top, right, bottom] =
            index.zones.get(&map.zone).and_then(|z| z.maps.get(&map.map)?.drawn).unwrap_or(pack::SHEET);
        let fits = (OPENING[0] / (right - left)).min(OPENING[1] / (bottom - top));
        let opening = fits.clamp(1.0, CLOSEST_OPENING) * scale;
        let (items, line) = (Vec::new(), Rect::default());
        let (layers, walls) = (Layer::ALL.into_iter().collect(), data.walls.clone());
        let mut new = Self {
            placed: 0,
            scale,
            look: Look { sizes, pad: theme.names.pad, tip: theme.text.size.icons },
            tips: theme.style(theme.text.size.weight, Tint::OnInk),
            font: Some(&theme.names.font).filter(|f| !f.is_empty()).map(|f| escaped(f)),
            opening,
            art: art.collect(),
            items,
            layers,
            version: 0,
            walls,
            line,
        };

        // In the order in which they are dealt with: a tie stays with the one that comes first in the file. An exit without a
        // name comes after those that have one and after the home points, then a marker of a way to travel; the shops come last.
        let exit_of = |id: &str| data.exits.iter().find(|e| e.label.as_deref() == Some(id));
        let mut labels: Vec<_> = data.labels.iter().filter(|l| !l.lines.is_empty()).collect();
        labels.sort_by_key(|l| (Reverse(exit_of(&l.id).is_some()), Reverse(l.priority)));
        let named = labels.iter().take_while(|l| exit_of(&l.id).is_some()).count();
        for label in &labels[..named] {
            let leader = data.leaders.iter().find(|l| l.label == label.id);
            let e = exit_of(&label.id).expect("it is one of these");
            new.label(label, leader, Some((exit(index, e), e)));
        }
        let bare = data.exits.iter().filter(|e| !labels.iter().any(|l| e.label.as_ref() == Some(&l.id)));
        // Their texts come after all names, as those matter more when the sheet is full.
        let mut tips = Vec::new();
        // Players look for the home points more than for anything beside them.
        let is_home = |m: &pack::Marker| m.kind.starts_with("homepoint");
        let markers = |new: &mut Self, tips: &mut Vec<_>, layer, home| {
            let all = data.markers.iter().filter_map(|m| Some((m, index.kinds.get(&m.kind)?)));
            for (m, kind) in all.filter(|(m, kind)| Layer::from(kind.layer) == layer && is_home(m) == home) {
                tips.push((new.items.len(), kind.name.clone()));
                let (icon, stands) = (new.marker(&kind.icon), Some(kind.anchor));
                new.items.push(Item { icon, stands, layer: Some(layer), ..Item::new([m.x, m.y]) });
            }
        };
        markers(&mut new, &mut tips, Layer::Travel, true);
        for e in bare {
            let own = e.kind.as_ref().and_then(|k| index.kinds.get(k));
            let icon = own.map_or(if e.walks() { EXIT_ART } else { PORTAL_ART }, |kind| new.marker(&kind.icon));
            let stands = own.map(|kind| kind.anchor);
            tips.push((new.items.len(), leads_to(map, index, e, words)));
            let exit = Some(exit(index, e));
            new.items.push(Item { exit, icon, stands, layer: Some(Layer::Travel), ..Item::new([e.x, e.y]) });
        }
        markers(&mut new, &mut tips, Layer::Travel, false);
        for label in &labels[named..] {
            new.label(label, data.leaders.iter().find(|l| l.label == label.id), None);
        }
        markers(&mut new, &mut tips, Layer::Shops, false);
        for (item, text) in tips {
            let text = new.picture(Art::Text { text, size: new.look.tip * scale, style: new.tips.clone() });
            new.items[item].tip = Some(Tip { text, covers: Rect::default(), sprites: Vec::new() });
        }
        new
    }

    /// The number of a picture, which many can share.
    fn picture(&mut self, art: Art) -> usize {
        self.art.iter().position(|a| *a == art).unwrap_or_else(|| {
            self.art.push(art);
            self.art.len() - 1
        })
    }

    fn marker(&mut self, name: &str) -> usize {
        self.picture(sheet::marker(name, self.look.sizes.icons, self.scale))
    }

    /// `exit`: with what the pack has of it.
    fn label(&mut self, label: &pack::Label, leader: Option<&pack::Leader>, exit: Option<(Exit, &pack::Exit)>) {
        // Pixels per map unit for everything that belongs to the text.
        let k = TEXT * self.scale;
        let size = |text: Option<&String>| text?.trim().trim_end_matches("px").parse::<f32>().ok();
        let own = size(label.style.get("font-size")).unwrap_or(9.0);
        let (first, last) = (&label.lines[0], &label.lines[label.lines.len() - 1]);
        // Small letters are about 0.45 of the size high.
        let middle = [first.x, (first.y + last.y) / 2.0 - own * 0.225];
        let leader = leader.filter(|l| l.points.len() > 1);
        let hangs = leader.map_or(middle, |l| l.points[l.points.len() - 1]);
        // The map has the arrow, which grows with it. So the name comes in to the tip, and not to the exit behind it.
        let arrow = exit.as_ref().filter(|_| leader.is_none()).and_then(|(_, e)| e.arrow);
        let place = exit.as_ref().map(|(_, e)| arrow.map_or([e.x, e.y], |[_, tip]| tip));
        let mut item = Item::new(leader.map(|l| l.points[0]).or(place).unwrap_or(middle));
        if let Some((_, e)) = exit.as_ref().filter(|_| arrow.is_some()) {
            (item.place, item.arrow) = ([e.x, e.y], arrow);
        }
        item.away = [hangs[0] - item.of[0], hangs[1] - item.of[1]];
        item.anchor = match label.anchor.as_str() {
            "start" => 0.0,
            "end" => 1.0,
            _ => 0.5,
        };
        item.turned = label.rotate.to_radians();
        let mut font = attributes(label, &["font-weight", "font-style", "letter-spacing"]);
        match &self.font {
            Some(own) => font += &format!(" font-family=\"{own}\""),
            None => font += &attributes(label, &["font-family"]),
        }
        // Between them in either order, as each has its own line in the file.
        let (smallest, largest) = (self.look.sizes.smallest, self.look.sizes.largest.max(self.look.sizes.smallest));
        for line in &label.lines {
            let size = size(line.font_size.as_ref()).unwrap_or(own) * TEXT;
            let size = if size.is_finite() { size.clamp(smallest, largest) } else { smallest } * self.scale;
            let mut text = |style| {
                self.art.push(Art::Text { text: line.text.clone(), size, style });
                self.art.len() - 1
            };
            let (text, glow) = if exit.is_some() {
                (text(format!("class=\"fill-on-ink\"{font}")), None)
            } else {
                let opacity = label.style.get("fill-opacity").and_then(|v| v.parse().ok()).unwrap_or(1.0_f32);
                let opacity = (opacity * label.opacity).clamp(FAINTEST, 1.0);
                let look = format!("{} fill-opacity=\"{opacity}\"", attributes(label, &["fill"]));
                let width = 2.0 * self.look.sizes.glow * self.scale;
                let glow = format!(
                    "class=\"fill-paper stroke-paper\" stroke-width=\"{width}\" stroke-linejoin=\"round\"{font}"
                );
                (text(format!("class=\"{}\"{font}{look}", escaped(&label.class))), Some(text(glow)))
            };
            let at = [line.x - hangs[0], line.y - hangs[1]].map(|v| v * k);
            item.lines.push(Line { text, glow, size, at });
        }
        item.leader = leader.map(|l| Leader::new(l, self.scale, self.look.sizes.line));
        item.exit = exit.map(|e| e.0);
        self.items.push(item);
    }

    /// The pictures of all texts, and of what lies under and beside them. `version` 0 is given for no labels. The names come in
    /// the order of their importance, so when there are more than the sheet can hold, the least important ones are missing.
    pub fn request(&self, version: u32, css: &str) -> ArtRequest {
        ArtRequest { version, css: css.into(), items: self.art.clone(), ..Default::default() }
    }

    /// The pictures are there: `size` is the sheet's. A name with a line that could not be drawn is never shown.
    pub fn drawn(&mut self, size: [f32; 2], places: Vec<Place>) {
        self.begin(size, places, self.layers);
        self.place_some(usize::MAX);
    }

    /// The same, but the names get their places only with `place_some`, and are for these layers.
    pub fn begin(&mut self, size: [f32; 2], places: Vec<Place>, layers: Layers) {
        self.layers = layers;
        let sheet = Sheet { size, places };
        self.line = sheet.part(LINE_ART);
        for item in &mut self.items {
            item.sprites.clear();
            item.drawn = item.lay_out(&sheet, self.scale, &self.look).is_some();
            if let Some(arrow) = item.arrow {
                item.clear = item.clear_of(arrow, self.opening, CLEAR * self.scale);
            }
            // The plate of an exit hides what is under it.
            let looks = item.leader.is_some() && item.exit.is_none();
            item.on_walls = [if looks { None } else { Some(0) }; NEARBY];
        }
        self.start_over();
    }

    /// Shows these layers and no others.
    pub fn show(&mut self, layers: Layers) {
        if self.layers != layers {
            self.layers = layers;
            self.start_over();
            self.place_some(usize::MAX);
        }
    }

    fn start_over(&mut self) {
        self.placed = 0;
        self.version = NEXT.fetch_add(1, Relaxed);
        for item in &mut self.items {
            let shows = item.drawn && item.layer.is_none_or(|l| self.layers.has(l));
            item.from = if shows { 0.0 } else { f32::INFINITY };
        }
    }

    /// Another number whenever a name may have another place, also those of another map.
    pub fn version(&self) -> u32 {
        self.version
    }

    /// Room for a name of the player's at `of`: which of these places around that is the best, and the zoom from which on it shows
    /// there. Those of the map itself come before it, and then what `free` has.
    pub fn room(&self, free: &mut Free, of: [f32; 2], around: [Rect; 4]) -> (usize, f32) {
        let (gap, mut best) = (GAP * self.scale, (0, f32::INFINITY));
        for (way, covers) in around.into_iter().enumerate() {
            let item = Item { covers, own: true, ..Item::new(of) };
            let from = item.shows_from(&self.items, gap).max(item.shows_from(&free.items, gap));
            if from < best.1 {
                best = (way, from);
            }
            // When the map opens it is there.
            if from <= self.opening {
                break;
            }
        }
        if best.1 < f32::INFINITY {
            free.items.push(Item { covers: around[best.0], from: best.1, own: true, ..Item::new(of) });
        }
        best
    }

    /// Finds the zoom from which on each shows, for so many of the next ones. Says whether that was all.
    pub fn place_some(&mut self, many: usize) -> bool {
        // Of two that would overlap when both are shown, the later one waits until the zoom is past that. One that is shown
        // stays while the map gets larger, so a later one never makes room for an earlier one: it waits from the start.
        let gap = GAP * self.scale;
        let end = self.placed.saturating_add(many).min(self.items.len());
        for i in std::mem::replace(&mut self.placed, end)..end {
            let (before, rest) = self.items.split_at_mut(i);
            let item = &mut rest[0];
            if item.from == f32::INFINITY {
                continue;
            }
            // The best place where it shows when the map opens, or as soon after that as it can. It stays the same at every zoom, so
            // that the name never jumps. This takes long, so it ends with the first that none can beat.
            let reaches = FARTHER.map(|farther| item.reach_of(farther, self.opening, self.scale));
            let zooms = [self.opening, CLOSEST * self.scale];
            let (mut from, mut best) = ([f32::INFINITY; FARTHER.len()], None);
            for (way, reach) in reaches.into_iter().enumerate() {
                if way >= NEARBY && best.is_some() {
                    break;
                }
                item.reach = reach;
                from[way] = item.shows_from(before, gap);
                if from[way] <= self.opening {
                    let on = item.on_walls(way, &self.walls, reach, zooms);
                    if best.is_none_or(|(least, _)| on < least) {
                        best = Some((on, way));
                    }
                    if on == 0 {
                        break;
                    }
                }
            }
            let way = best.map_or_else(
                || {
                    let soonest = from.into_iter().fold(f32::INFINITY, f32::min);
                    let right = |way: &usize| from[*way] == soonest;
                    let near = (0..NEARBY).filter(right);
                    let near = near.min_by_key(|way| item.on_walls(*way, &self.walls, reaches[*way], zooms));
                    near.or_else(|| (NEARBY..FARTHER.len()).find(right)).unwrap_or(FARTHER.len() - 1)
                },
                |(_, way)| way,
            );
            (item.reach, item.from) = (reaches[way], from[way]);
            // Farther away nobody looked, and the glow does no harm where there is no wall.
            let on_wall = way >= NEARBY || item.on_walls[way] != Some(0);
            let glow = faded(WHITE, if on_wall { GLOW_ON_WALL } else { self.look.sizes.strength });
            item.sprites[..item.glows].iter_mut().for_each(|s| s.color = glow);
        }
        end == self.items.len()
    }

    /// Puts what fits at this zoom on the list, cut at `clip`, and the exits that can be clicked in `buttons`. The one under the
    /// mouse is drawn brighter. The map is not turned.
    pub fn draw(
        &self,
        list: &mut DrawList,
        view: &View,
        clip: Rect,
        mouse: Option<[f32; 2]>,
        buttons: &mut Vec<Button>,
    ) {
        let shown = || self.items.iter().filter(|i| i.from <= view.pixels_per_unit);
        // First, so that no line lies over a name.
        shown().for_each(|i| i.draw_leader(list, view, clip, self.line));
        for item in shown() {
            let at = item.origin(view);
            let area = moved(item.covers, at).and(clip);
            // The glow and what is only just outside need no care: `quad` cuts them.
            for s in &item.sprites {
                s.draw(list, at, clip, s.color);
            }
            if mouse.is_some_and(|m| item.lit(view, clip, m)) {
                // No alpha: its light is added to what is there.
                let light = if item.stands.is_some() { LIGHT_ON_PICTURE } else { LIGHT };
                item.sprites.iter().for_each(|s| s.draw(list, at, clip, faded(WHITE, light) & 0x00FF_FFFF));
            }
            if let Some(exit) = &item.exit
                && area.w > 0.0
                && area.h > 0.0
            {
                buttons.push(Button { does: exit.does, area: to_area(area) });
            }
        }
    }

    /// Says what the icon under the mouse is, or where it leads. Apart from `draw`, as it lies over what the
    /// window puts on the map.
    pub fn draw_tip(&self, list: &mut DrawList, view: &View, clip: Rect, mouse: [f32; 2]) {
        let under = self.items.iter().rfind(|i| i.from <= view.pixels_per_unit && i.lit(view, clip, mouse));
        if let Some((item, tip)) = under.and_then(|i| Some((i, i.tip.as_ref()?))) {
            let at = item.origin(view);
            let r = moved(tip.covers, at);
            // Into the window, where there is room for it.
            let into = |v: f32, size: f32, from: f32, room: f32| v.min(from + room - size).max(from).round() - v;
            let shift = [into(r.x, r.w, clip.x, clip.w), into(r.y, r.h, clip.y, clip.h)];
            tip.sprites.iter().for_each(|s| s.draw(list, [at[0] + shift[0], at[1] + shift[1]], clip, s.color));
        }
    }

    /// The exit or the marker under the mouse, the one on top.
    pub fn at(&self, view: &View, clip: Rect, mouse: [f32; 2]) -> Option<Found> {
        let item = self.items.iter().rfind(|i| i.from <= view.pixels_per_unit && i.lit(view, clip, mouse))?;
        let of = |n: usize| match &self.art[n] {
            Art::Text { text, .. } => text.as_str(),
            _ => "",
        };
        let title = match &item.tip {
            Some(tip) => of(tip.text).to_string(),
            None => item.lines.iter().map(|l| of(l.text)).collect::<Vec<_>>().join(" "),
        };
        let (does, layer) = (item.exit.as_ref().map(|e| e.does), item.layer);
        Some(Found { at: item.place, covers: moved(item.covers, item.origin(view)).and(clip), title, does, layer })
    }

    /// How many names and icons there are.
    pub fn count(&self) -> usize {
        self.items.len()
    }

    /// How many names of exits lie on their own arrow at this zoom.
    pub fn on_arrows(&self, view: &View) -> usize {
        let on = |i: &&Item| {
            let Some(arrow) = i.arrow.filter(|_| i.from <= view.pixels_per_unit) else { return false };
            crosses(arrow.map(|p| view.place(p)), moved(i.covers, i.origin(view)))
        };
        self.items.iter().filter(on).count()
    }

    /// Whether this is an icon, and not a name.
    pub fn is_icon(&self, n: usize) -> bool {
        self.items[n].lines.is_empty()
    }

    /// Those that show at this zoom, by their number, and what they cover: on the screen, or beside it.
    pub fn shown(&self, view: &View) -> impl Iterator<Item = (usize, Rect)> {
        let all = self.items.iter().enumerate().filter(|(_, i)| i.from <= view.pixels_per_unit);
        all.map(|(n, i)| (n, moved(i.covers, i.origin(view))))
    }
}

impl Item {
    fn new(of: [f32; 2]) -> Self {
        Self {
            of,
            place: of,
            arrow: None,
            clear: 0.0,
            away: [0.0; 2],
            reach: Reach::ALL,
            icon: EXIT_ART,
            stands: None,
            lines: Vec::new(),
            own: false,
            anchor: 0.5,
            turned: 0.0,
            leader: None,
            exit: None,
            tip: None,
            layer: None,
            drawn: false,
            from: f32::INFINITY,
            covers: Rect::default(),
            sprites: Vec::new(),
            glows: 0,
            on_walls: [None; NEARBY],
        }
    }

    /// It is a name, and not an icon.
    fn is_text(&self) -> bool {
        self.own || !self.lines.is_empty()
    }

    /// Its place on the screen: a whole pixel, so that its text is as sharp as it was drawn.
    fn origin(&self, view: &View) -> [f32; 2] {
        self.place(view, self.away).map(f32::round)
    }

    /// Where something is that is `away` from its place on the composed map.
    fn place(&self, view: &View, away: [f32; 2]) -> [f32; 2] {
        let (of, reach) = (view.place(self.of), self.reach.at(view.pixels_per_unit));
        [of[0] + away[0] * reach, of[1] + away[1] * reach]
    }

    /// The smallest zoom from which on it does not touch any of those that come before it.
    fn shows_from(&self, before: &[Self], gap: f32) -> f32 {
        let shown = before.iter().filter(|o| o.from < f32::INFINITY);
        shown.map(|o| (o, self.apart_from(o, gap))).filter(|(o, until)| o.from < *until).fold(0.0, |f, (_, u)| f.max(u))
    }

    /// `farther`: one of `FARTHER`.
    fn reach_of(&self, farther: f32, opening: f32, scale: f32) -> Reach {
        if self.arrow.is_none() {
            return Reach::new(self.away, opening, NEAR * scale * farther);
        }
        // Always as far from the tip, and never nearer than where it is clear of it.
        let far = self.clear * farther.clamp(1.0, 6.0);
        Reach { to: [0.0; 2], near: far / self.away[0].hypot(self.away[1]).max(f32::MIN_POSITIVE) }
    }

    /// How far it has to be from the tip of its arrow, the way it is on the composed map, so that what it covers does not touch the
    /// arrow: at least as far as when the map opens.
    fn clear_of(&self, [start, tip]: [[f32; 2]; 2], opening: f32, gap: f32) -> f32 {
        let far = self.away[0].hypot(self.away[1]);
        let c = self.covers;
        // The arrow gets larger with the map, so all behind the tip counts, as wide as its head.
        let back = (start[1] - tip[1]).atan2(start[0] - tip[0]);
        let touches = |d: &f32| {
            let [x, y] = self.away.map(|v| v / far * d);
            let over = Rect { x: x + c.x - gap, y: y + c.y - gap, w: c.w + 2.0 * gap, h: c.h + 2.0 * gap };
            [-HEAD, 0.0, HEAD].iter().any(|turn| {
                let (sin, cos) = (back + turn).sin_cos();
                crosses([[0.0; 2], [cos * 4000.0, sin * 4000.0]], over)
            })
        };
        // Where it cannot get clear, as when it is behind the tip, it stays where the map has it.
        let first = far * opening;
        (0..400).map(|n| first + n as f32).find(|d| !touches(d)).unwrap_or(first)
    }

    /// The same for one of `FARTHER`, looked at once. Those that are not near are not looked at.
    fn on_walls(&mut self, way: usize, walls: &[Vec<[f32; 2]>], reach: Reach, zooms: [f32; 2]) -> u8 {
        let known = self.on_walls.get(way).copied().unwrap_or(Some(0));
        known.unwrap_or_else(|| {
            // It takes up the most of the map at the first of the zooms.
            let on = self.lies_on(&nearest(walls, self.of, self.farthest(self.over(reach, zooms[0]))), reach, zooms);
            self.on_walls[way] = Some(on);
            on
        })
    }

    /// At how many of the `ZOOMS` between these two it lies on one of these lines, which come as `nearest` gives them.
    fn lies_on(&self, walls: &[(f32, [[f32; 2]; 2])], reach: Reach, [from, to]: [f32; 2]) -> u8 {
        let on = |n: &u8| {
            let zoom = from * (to / from).powf(f32::from(*n) / f32::from(ZOOMS - 1));
            let over = self.over(reach, zoom);
            let far = self.farthest(over);
            walls.iter().take_while(|w| w.0 <= far).any(|w| crosses(w.1, over))
        };
        (0..ZOOMS).filter(on).count() as u8
    }

    /// What it covers at this zoom, in map units.
    fn over(&self, reach: Reach, zoom: f32) -> Rect {
        let at = [0, 1].map(|i| self.of[i] + self.away[i] * reach.at(zoom) / zoom);
        let c = self.covers;
        Rect { x: at[0] + c.x / zoom, y: at[1] + c.y / zoom, w: c.w / zoom, h: c.h / zoom }
    }

    /// From its place to the corner of this box that is the farthest away.
    fn farthest(&self, over: Rect) -> f32 {
        over.corners().map(|[x, y]| (x - self.of[0]).hypot(y - self.of[1])).into_iter().fold(0.0, f32::max)
    }

    /// Whether it is an exit or an icon, and the mouse is on what can be seen of it.
    fn lit(&self, view: &View, clip: Rect, mouse: [f32; 2]) -> bool {
        let area = moved(self.covers, self.origin(view)).and(clip);
        (self.exit.is_some() || self.tip.is_some()) && area.w > 0.0 && to_area(area).has(mouse)
    }

    /// Puts its pictures around its place. `None` when one that it cannot do without is missing.
    fn lay_out(&mut self, sheet: &Sheet, scale: f32, look: &Look) -> Option<()> {
        if self.lines.is_empty() {
            let icon = [self.icon, EXIT_ART].into_iter().find(|n| sheet.drawn(*n).is_some())?;
            let place = sheet.drawn(icon)?;
            self.covers = match self.stands.filter(|_| icon == self.icon) {
                Some(anchor) => {
                    let [x, y] = sheet::corner(place, anchor);
                    Rect { x, y, w: place.w as f32, h: place.h as f32 }
                }
                None => place.around([0.0; 2]),
            };
            self.sprites.push(sheet.sprite(icon, self.covers));
        }
        let [x, y] = look.pad.map(|v| (v * scale).round());
        // What a plate adds on each side. It is the plate that is anchored, not the text on it.
        let beside = if self.exit.is_some() { x } else { 0.0 };
        let (mut glows, mut texts) = (Vec::new(), Vec::new()); // `arrange` colours the first
        // The letters, and for a plate the lines whether or not their letters go up and down.
        let (mut ink, mut block) = (None, None);
        for line in &self.lines {
            let text = sheet.places.get(line.text).filter(|p| p.advance > 0.0)?;
            let left = line.at[0] - self.anchor * (text.advance + 2.0 * beside) + beside;
            let put = |to: &mut Vec<Sprite>, n: usize| {
                let p = sheet.drawn(n)?;
                let at = [(left + p.dx).round(), (line.at[1] + p.dy).round()];
                to.push(sheet.sprite(n, Rect { x: at[0], y: at[1], w: p.w as f32, h: p.h as f32 }));
                to.last().map(|s| s.at)
            };
            ink = both(ink, put(&mut texts, line.text));
            line.glow.and_then(|n| put(&mut glows, n));
            let capitals = line.size * 0.66;
            block = both(block, Some(Rect { x: left, y: line.at[1] - capitals, w: text.advance, h: capitals }));
        }
        if let Some(ink) = ink {
            self.covers = ink;
        }
        if let Some(block) = block.filter(|_| self.exit.is_some()) {
            let (left, top) = (block.x.round() - x, block.y.round() - y);
            let (right, bottom) = ((block.x + block.w).round() + x, (block.y + block.h).round() + y);
            self.covers = Rect { x: left, y: top, w: right - left, h: bottom - top };
            sheet.plate(self.covers, &mut self.sprites);
        }
        // An icon is too small to be pale.
        if !self.lines.is_empty() && self.exit.as_ref().is_some_and(|e| !e.known) {
            for (sprites, share) in
                [&mut self.sprites, &mut texts].into_iter().zip([look.sizes.quiet, look.sizes.quiet_text])
            {
                sprites.iter_mut().for_each(|s| s.color = faded(s.color, share));
            }
        }
        if let Some(tip) = &mut self.tip {
            tip.lay_out(sheet, self.covers, scale, look);
        }
        self.glows = glows.len(); // a name without a plate has nothing before them
        self.sprites.extend(glows.into_iter().chain(texts));
        if self.turned != 0.0
            && let Some(first) = self.lines.first()
        {
            let middle = self.covers.middle();
            let turned = View::new(first.at, first.at, 1.0, self.turned).place(middle);
            let by = [turned[0] - middle[0], turned[1] - middle[1]].map(f32::round);
            self.covers = moved(self.covers, by);
            self.sprites.iter_mut().for_each(|s| s.at = moved(s.at, by));
        }
        Some(())
    }

    /// The zoom from which on the two do not touch any more, 0 when they never do, infinity when they always will.
    fn apart_from(&self, other: &Self, gap: f32) -> f32 {
        // Between two of these zooms both move in a straight line.
        let ([a, b], [c, d]) = (self.reach.to, other.reach.to);
        let mut turns = [0.0, a, b, c, d, f32::INFINITY];
        turns.sort_by(f32::total_cmp);
        turns.windows(2).rev().map(|t| self.touches_within(other, gap, [t[0], t[1]])).find(|z| *z > 0.0).unwrap_or(0.0)
    }

    /// The least that has to be free between the two. The pictures of markers are large, and one can be told when a part of it is
    /// hidden, so two of them may lie over each other a little. A text has to be whole.
    fn gap_to(&self, other: &Self, gap: f32) -> f32 {
        if self.stands.or(other.stands).is_none() || self.is_text() || other.is_text() {
            return gap;
        }
        let ([a, b], share) = ([self, other].map(|i| i.covers.w.min(i.covers.h)), PICTURES_MEET);
        -(a.min(b) * share).round()
    }

    /// The last zoom of these at which the two touch, 0 when there is none.
    fn touches_within(&self, other: &Self, gap: f32, within: [f32; 2]) -> f32 {
        if within[0] >= within[1] {
            return 0.0;
        }
        let mut until = boxes_touch(self, other, self.gap_to(other, gap), within);
        for (line, name) in [(self, other), (other, self)] {
            // A line may end under an icon, or pass there: it names the very lift that the icon stands for.
            if let Some(leader) = line.leader.as_ref().filter(|_| name.is_text()) {
                for s in leader.points.windows(2) {
                    until = until.max(line_touches(line, [s[0], s[1]], name, gap / 2.0, within));
                }
            }
        }
        until
    }

    /// Where something is that is `away` from its place, at the zooms from this one to the next turn: z times the first, plus
    /// the second.
    fn moves(&self, away: [f32; 2], from: f32) -> [[f32; 2]; 2] {
        let [slope, start] = self.reach.line(from);
        [[0, 1].map(|i| self.of[i] + away[i] * slope), away.map(|v| v * start)]
    }

    fn draw_leader(&self, list: &mut DrawList, view: &View, clip: Rect, line: Rect) {
        if let Some(leader) = &self.leader {
            leader.draw(list, |p| self.place(view, p), clip, line);
        }
    }
}

impl Reach {
    /// At every zoom as many as everywhere.
    const ALL: Self = Self { to: [f32::INFINITY; 2], near: 0.0 };

    /// For a name that is `away` from its place, on a map that opens at this zoom. In the end there are `pixels` between them.
    fn new(away: [f32; 2], opening: f32, pixels: f32) -> Self {
        let near = pixels / away[0].hypot(away[1]);
        if !near.is_finite() {
            Self::ALL
        } else if near >= opening {
            Self { to: [near; 2], near }
        } else {
            Self { to: [opening, 2.0 * opening], near }
        }
    }

    fn at(&self, zoom: f32) -> f32 {
        let [slope, start] = self.line(zoom);
        slope * zoom + start
    }

    /// `[a, b]`: at this zoom z, and from there to the next turn, it is a * z + b.
    fn line(&self, zoom: f32) -> [f32; 2] {
        let [from, to] = self.to;
        if zoom < from {
            [1.0, 0.0]
        } else if zoom < to {
            let slope = (self.near - from) / (to - from);
            [slope, from - slope * from]
        } else {
            [0.0, self.near]
        }
    }
}

impl Leader {
    fn new(leader: &pack::Leader, scale: f32, thinnest: f32) -> Self {
        let color = |text: &str, opacity| {
            let color = Colour::new(text).map_or(0xFF00_0000, Colour::premultiplied);
            faded(color, opacity)
        };
        let from_place = |p: &[f32; 2]| [0, 1].map(|i| p[i] - leader.points[0][i]);
        let start = leader.start.as_ref().map(|s| {
            let shape = s
                .points
                .as_ref()
                .map(|points| Start::Shape(points.iter().map(|p| from_place(p).map(|v| v * TEXT * scale)).collect()));
            (shape.unwrap_or(Start::Dot(DOT.max(s.r.unwrap_or(0.0) * TEXT) * scale)), color(&s.colour, s.opacity))
        });
        let half = (leader.width * TEXT).max(thinnest) / 2.0 * scale;
        let points = leader.points.iter().map(from_place).collect();
        Self { points, half, color: color(&leader.colour, leader.opacity), start }
    }

    /// `place` puts its points on the screen. `line`: a white disc in the middle of a picture twice as wide as itself. Its middle
    /// column, stretched, is a line with soft edges.
    fn draw(&self, list: &mut DrawList, place: impl Fn([f32; 2]) -> [f32; 2], clip: Rect, line: Rect) {
        let paint = |part, color| Paint { tex: Tex::Labels, part, color, mask: None };
        let [u, v] = line.middle();
        let across = Rect { x: u, y: line.y, w: 0.0, h: line.h };
        for s in self.points.windows(2) {
            let [a, b] = [place(s[0]), place(s[1])];
            let along = [b[0] - a[0], b[1] - a[1]];
            let length = along[0].hypot(along[1]);
            if length > 0.0 {
                let [x, y] = [-along[1], along[0]].map(|v| v / length * 2.0 * self.half);
                let corners = [[a[0] - x, a[1] - y], [b[0] - x, b[1] - y], [b[0] + x, b[1] + y], [a[0] + x, a[1] + y]];
                quad(list, clip, corners, paint(across, self.color));
            }
        }
        let at = place(self.points[0]);
        match &self.start {
            Some((Start::Dot(r), color)) => {
                let around = Rect { x: at[0] - 2.0 * r, y: at[1] - 2.0 * r, w: 4.0 * r, h: 4.0 * r };
                quad(list, clip, around.corners(), paint(line, *color));
            }
            // A fan from the first corner, which for the head of an arrow is its tip.
            Some((Start::Shape(corners), color)) if corners.len() > 2 => {
                for i in 1..corners.len() - 1 {
                    let [a, b, c] = [0, i, i + 1].map(|n| [at[0] + corners[n][0], at[1] + corners[n][1]]);
                    quad(list, clip, [a, b, c, c], paint(Rect { x: u, y: v, w: 0.0, h: 0.0 }, *color));
                }
            }
            _ => {}
        }
    }
}

impl Tip {
    /// Above the middle of its icon, which covers `icon`.
    fn lay_out(&mut self, sheet: &Sheet, icon: Rect, scale: f32, look: &Look) {
        self.sprites.clear();
        let Some(text) = sheet.drawn(self.text) else { return };
        let [x, y] = look.pad.map(|v| (v * scale).round());
        let (w, capitals) = (text.advance.round() + 2.0 * x, (look.tip * 0.66 * scale).round());
        let bottom = icon.y - (4.0 * scale).round();
        self.covers =
            Rect { x: (icon.middle()[0] - w / 2.0).round(), y: bottom - capitals - 2.0 * y, w, h: capitals + 2.0 * y };
        sheet.plate(self.covers, &mut self.sprites);
        let at = [self.covers.x + x + text.dx.round(), bottom - y + text.dy.round()];
        self.sprites.push(sheet.sprite(self.text, Rect { x: at[0], y: at[1], w: text.w as f32, h: text.h as f32 }));
    }
}

impl Sprite {
    fn draw(&self, list: &mut DrawList, at: [f32; 2], clip: Rect, color: Argb) {
        quad(list, clip, moved(self.at, at).corners(), Paint { tex: Tex::Labels, part: self.part, color, mask: None });
    }
}

struct Sheet {
    size: [f32; 2],
    places: Vec<Place>,
}

impl Sheet {
    /// `None`: there is nothing to see of it.
    fn drawn(&self, n: usize) -> Option<&Place> {
        self.places.get(n).filter(|p| p.w > 0)
    }

    /// Of the whole sheet, 0 to 1.
    fn part(&self, n: usize) -> Rect {
        self.drawn(n).map_or(Rect::default(), |p| self.share([p.x, p.y, p.w, p.h].map(|v| v as f32)))
    }

    fn share(&self, [x, y, w, h]: [f32; 4]) -> Rect {
        Rect { x: x / self.size[0], y: y / self.size[1], w: w / self.size[0], h: h / self.size[1] }
    }

    fn sprite(&self, n: usize, at: Rect) -> Sprite {
        Sprite { at, part: self.part(n), color: WHITE }
    }

    /// The plate's picture in nine pieces: its corners keep their size, the rest is stretched.
    fn plate(&self, over: Rect, to: &mut Vec<Sprite>) {
        let Some(p) = self.drawn(PLATE_ART) else { return };
        let side = p.w as f32;
        let corner = (side * 0.4).round().min(over.w / 2.0).min(over.h / 2.0).floor();
        let cuts = |size: f32| [(0.0, corner), (corner, size - 2.0 * corner), (size - corner, corner)];
        for ((y, h), (v, down)) in cuts(over.h).into_iter().zip(cuts(side)) {
            for ((x, w), (u, right)) in cuts(over.w).into_iter().zip(cuts(side)) {
                if w > 0.0 && h > 0.0 {
                    let part = self.share([p.x as f32 + u, p.y as f32 + v, right, down]);
                    to.push(Sprite { at: Rect { x: over.x + x, y: over.y + y, w, h }, part, color: WHITE });
                }
            }
        }
    }
}

impl Place {
    fn around(&self, [x, y]: [f32; 2]) -> Rect {
        let (w, h) = (self.w as f32, self.h as f32);
        Rect { x: (x - w / 2.0).round(), y: (y - h / 2.0).round(), w, h }
    }
}

fn moved(r: Rect, by: [f32; 2]) -> Rect {
    Rect { x: r.x + by[0], y: r.y + by[1], ..r }
}

/// The smallest that holds both.
fn both(a: Option<Rect>, b: Option<Rect>) -> Option<Rect> {
    let (Some(a), Some(b)) = (a, b) else { return a.or(b) };
    let (x, y) = (a.x.min(b.x), a.y.min(b.y));
    let (right, bottom) = ((a.x + a.w).max(b.x + b.w), (a.y + a.h).max(b.y + b.h));
    Some(Rect { x, y, w: right - x, h: bottom - y })
}

/// The straight pieces of these lines that are at most this far from a place, the nearest first.
fn nearest(lines: &[Vec<[f32; 2]>], of: [f32; 2], most: f32) -> Vec<(f32, [[f32; 2]; 2])> {
    let far = |[a, b]: [[f32; 2]; 2]| {
        let (along, to) = ([b[0] - a[0], b[1] - a[1]], [of[0] - a[0], of[1] - a[1]]);
        let length = along[0].powi(2) + along[1].powi(2);
        let t = ((along[0] * to[0] + along[1] * to[1]) / length.max(f32::MIN_POSITIVE)).clamp(0.0, 1.0);
        (to[0] - along[0] * t).hypot(to[1] - along[1] * t)
    };
    let pieces = lines.iter().flat_map(|line| line.windows(2)).map(|s| [s[0], s[1]]);
    // Most of a map is farther away, so the exact distance is only for what a box around the place touches.
    let near = |[a, b]: &[[f32; 2]; 2]| {
        [0, 1].iter().all(|&i| a[i].min(b[i]) - most <= of[i] && of[i] <= a[i].max(b[i]) + most)
    };
    let mut all: Vec<_> = pieces.filter(near).map(|s| (far(s), s)).filter(|s| s.0 <= most).collect();
    all.sort_unstable_by(|a, b| a.0.total_cmp(&b.0));
    all
}

/// Whether a straight line goes through a box, or is in it.
fn crosses([a, b]: [[f32; 2]; 2], r: Rect) -> bool {
    let (mut from, mut to) = (0.0_f32, 1.0_f32);
    for (a, by, low, high) in [(a[0], b[0] - a[0], r.x, r.x + r.w), (a[1], b[1] - a[1], r.y, r.y + r.h)] {
        if by == 0.0 {
            if a < low || a > high {
                return false;
            }
        } else {
            let (one, other) = ((low - a) / by, (high - a) / by);
            (from, to) = (from.max(one.min(other)), to.min(one.max(other)));
        }
    }
    from <= to
}

fn to_area(r: Rect) -> Area {
    Area { middle: r.middle(), half: [r.w / 2.0, r.h / 2.0], round: false }
}

fn faded(color: Argb, share: f32) -> Argb {
    Argb::from_be_bytes(color.to_be_bytes().map(|c| (f32::from(c) * share).round() as u8))
}

/// The largest zoom z between these two at which m * z + c > 0 for each [m, c]; 0 when there is none, infinity when it has no
/// end. Places on the map move with the zoom and sizes do not, so whether two things touch is made of such conditions.
fn last([mut from, mut to]: [f32; 2], conditions: impl IntoIterator<Item = [f32; 2]>) -> f32 {
    for [m, c] in conditions {
        if m > 0.0 {
            from = from.max(-c / m);
        } else if m < 0.0 {
            to = to.min(-c / m);
        } else if c <= 0.0 {
            return 0.0;
        }
    }
    if from < to { to } else { 0.0 }
}

fn boxes_touch(a: &Item, b: &Item, gap: f32, within: [f32; 2]) -> f32 {
    let sides = |r: Rect| [[r.x, r.x + r.w], [r.y, r.y + r.h]];
    let (sa, sb) = (sides(a.covers), sides(b.covers));
    let ([ma, ca], [mb, cb]) = (a.moves(a.away, within[0]), b.moves(b.away, within[0]));
    last(
        within,
        [0, 1].into_iter().flat_map(|i| {
            let (m, c) = (mb[i] - ma[i], cb[i] - ca[i]);
            [[m, c + sb[i][1] - sa[i][0] + gap], [-m, -c + sa[i][1] - sb[i][0] + gap]]
        }),
    )
}

/// A line and a box touch when they do seen along x, along y and along the line, whose direction is the same at any zoom. `line` is
/// a piece of the leader of `of`.
fn line_touches(of: &Item, line: [[f32; 2]; 2], name: &Item, gap: f32, within: [f32; 2]) -> f32 {
    let [a, b] = line;
    let (x, y) = (a[1] - b[1], b[0] - a[0]);
    let length = x.hypot(y).max(f32::MIN_POSITIVE);
    let at = name.moves(name.away, within[0]);
    last(
        within,
        [[1.0, 0.0], [0.0, 1.0], [x / length, y / length]].into_iter().flat_map(|n| {
            let seen = |p: [f32; 2]| p[0] * n[0] + p[1] * n[1];
            // Which end comes first does not change either.
            let ends = if seen(a) <= seen(b) { [a, b] } else { [b, a] };
            let [least, most] = ends.map(|end| of.moves(end, within[0]));
            let corners = name.covers.corners().map(seen);
            let low = corners.into_iter().fold(f32::INFINITY, f32::min);
            let high = corners.into_iter().fold(f32::NEG_INFINITY, f32::max);
            let past = |a: [[f32; 2]; 2], b: [[f32; 2]; 2]| [0, 1].map(|i| seen(a[i]) - seen(b[i]));
            let ([m, c], [n, d]) = (past(most, at), past(at, least));
            [[m, c + gap - low], [n, d + high + gap]]
        }),
    )
}

/// The label's own look for its text, as SVG attributes, so that a style rule of the theme for its class wins over it.
fn attributes(label: &pack::Label, names: &[&str]) -> String {
    let mut out = String::new();
    for name in names {
        if let Some(value) = label.style.get(*name) {
            let _ = write!(out, " {name}=\"{}\"", escaped(value));
        }
    }
    out
}

fn exit(index: &Index, e: &pack::Exit) -> Exit {
    let maps = index.zones.get(&e.zone).map(|z| &z.maps);
    let known = maps.is_some_and(|maps| e.map.is_none_or(|m| maps.contains_key(&m)));
    let does = e.map.map_or(Action::GoZone(e.zone), |map| Action::Go(MapId { zone: e.zone, map }));
    Exit { does, known }
}

/// Another map of the same zone by the map's name, all else by the zone's.
fn leads_to(from: MapId, index: &Index, e: &pack::Exit, words: &Words) -> String {
    if let Some(map) = e.map.filter(|_| e.zone == from.zone) {
        if map == from.map {
            return words.get(Word::HereToo).into();
        }
        let name = index.zones.get(&e.zone).and_then(|z| z.maps.get(&map)?.name.clone());
        return name.unwrap_or_else(|| format!("{} {map}", words.get(Word::Map)));
    }
    index.names.get(&e.zone).cloned().unwrap_or_else(|| format!("{} {}", words.get(Word::Zone), e.zone))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::pack::{Leader as Line, LeaderStart, MapData};
    use crate::widget::Widget;

    const HERE: MapId = MapId { zone: 1, map: 0 };
    const CLIP: Rect = Rect { x: 100.0, y: 50.0, w: 800.0, h: 600.0 };

    fn name(id: &str, priority: u8, at: [f32; 2]) -> pack::Label {
        pack::Label {
            id: id.into(),
            class: "rm-mt-area".into(),
            anchor: "middle".into(),
            rotate: 0.0,
            opacity: 1.0,
            on_tint: false,
            style: [("font-size".to_string(), "10px".to_string())].into(),
            lines: vec![pack::Line { text: "0123456789".into(), x: at[0], y: at[1], font_size: None }],
            priority,
        }
    }

    fn way(label: Option<&str>, at: [f32; 2], zone: u16, map: Option<u8>) -> pack::Exit {
        pack::Exit { label: label.map(Into::into), kind: None, x: at[0], y: at[1], zone, map, arrow: None }
    }

    fn line(label: &str, points: &[[f32; 2]]) -> Line {
        let start = LeaderStart { r: Some(0.6), points: None, colour: "#6e4523".into(), opacity: 1.0, width: None };
        let (points, colour) = (points.to_vec(), "#6e4523".to_string());
        Line { label: label.into(), points, colour, opacity: 1.0, width: 0.5, start: Some(start) }
    }

    /// Zone 1 has the maps 0 and 3, zone 2 has a name and no map.
    fn index() -> Index {
        let map = r#"{"file":"","name":null,"scale":1,"off_x":0,"off_y":0}"#;
        let zones = format!(r#"{{"1":{{"type":"city","maps":{{"0":{map},"3":{map}}}}}}}"#);
        serde_json::from_str(&format!(r#"{{"format":2,"names":{{"1":"Here","2":"There"}},"zones":{zones}}}"#)).unwrap()
    }

    /// Every letter is half as wide as high. All pictures are at the sheet's corner.
    fn places(request: &ArtRequest) -> Vec<Place> {
        let place = |art: &Art| match art {
            Art::None => Place::default(),
            Art::Icon { size, .. } | Art::Marker { size, .. } | Art::Pin { size, .. } => {
                Place { w: *size, h: *size, ..Default::default() }
            }
            Art::Text { text, size, .. } => {
                let w = text.len() as f32 * size / 2.0;
                Place { w: w as u32, h: *size as u32, dy: -0.7 * size, advance: w, ..Default::default() }
            }
        };
        request.items.iter().map(place).collect()
    }

    #[test]
    fn a_marker_stands_on_its_anchor_with_its_tooltip_above_its_middle() {
        let mut index = index();
        let home = r#"{"icon":"pin","layer":"travel","name":"Home","anchor":[0.3636,0.7907]}"#;
        index.kinds.insert("home".into(), serde_json::from_str(home).unwrap());
        let data: MapData = serde_json::from_str(
            r#"{"format":2,"labels":[],"leaders":[],"exits":[],"markers":[{"kind":"home","x":100,"y":100}],"walls":[]}"#,
        )
        .unwrap();
        let mut labels = Labels::new(HERE, &data, &index, 1.0, &Theme::ours(Widget::Fullmap), &Words::ours());
        let mut places = places(&labels.request(1, ""));
        let pin = labels.items[0].icon;
        assert_eq!(labels.art[pin], sheet::marker("pin", 22.0, 1.0));
        (places[pin].w, places[pin].h) = (33, 43);
        labels.drawn([1024.0; 2], places.clone());
        let item = &labels.items[0];
        assert_eq!(item.covers, Rect { x: -12.0, y: -34.0, w: 33.0, h: 43.0 });
        let tip = item.tip.as_ref().unwrap().covers;
        assert!((tip.middle()[0] - 4.5).abs() <= 1.0 && tip.y + tip.h == -38.0, "{tip:?}");
        // Without its picture it is an exit's, with its middle on the place.
        places[pin] = Place::default();
        labels.drawn([1024.0; 2], places);
        assert_eq!(labels.items[0].covers.middle(), [0.0; 2]);
    }

    fn labels(data: &MapData) -> Labels {
        let mut labels = Labels::new(HERE, data, &index(), 1.0, &Theme::ours(Widget::Fullmap), &Words::ours());
        labels.drawn([1024.0; 2], places(&labels.request(1, "")));
        labels
    }

    fn labels_of(names: Vec<pack::Label>) -> Labels {
        labels(&MapData { labels: names, ..Default::default() })
    }

    fn view(zoom: f32) -> View {
        View::new([256.0; 2], CLIP.middle(), zoom, 0.0)
    }

    fn shown(labels: &Labels, zoom: f32) -> Vec<usize> {
        labels.shown(&view(zoom)).map(|(n, _)| n).collect()
    }

    fn draw(labels: &Labels, zoom: f32, mouse: Option<[f32; 2]>) -> (DrawList, Vec<Button>) {
        let (mut list, mut buttons) = (DrawList::default(), Vec::new());
        labels.draw(&mut list, &view(zoom), CLIP, mouse, &mut buttons);
        mouse.into_iter().for_each(|m| labels.draw_tip(&mut list, &view(zoom), CLIP, m));
        (list, buttons)
    }

    #[test]
    fn of_two_that_overlap_the_more_important_one_stays_and_then_the_first() {
        // 10 letters are 90 pixels wide, so names 30 units apart have room from 3.1 pixels per unit on, with the gap.
        let two = |a, b| labels_of(vec![name("a", a, [240.0, 256.0]), name("b", b, [270.0, 256.0])]);
        for (labels, first) in [(two(3, 3), 240.0), (two(2, 3), 270.0), (two(3, 2), 240.0)] {
            assert_eq!(labels.items[0].of[0], first);
            assert_eq!([2.0, 3.0, 3.2].map(|z| shown(&labels, z)), [vec![0], vec![0], vec![0, 1]]);
            // On whole pixels, or the letters would be blurred.
            assert!(labels.shown(&view(3.23)).all(|(_, r)| r.x.fract() == 0.0 && r.y.fract() == 0.0));
        }
    }

    /// c is in the way of b, which is in the way of a. While b is hidden behind c there would be room for a, but a would have
    /// to go again once b shows.
    #[test]
    fn what_shows_stays_when_the_map_gets_larger() {
        let labels = |b| {
            let labels = vec![name("a", 1, [280.0, 256.0]), name("b", 2, [b, 256.0]), name("c", 3, [220.0, 256.0])];
            labels_of(labels)
        };
        let at = |b, zooms: [f32; 3]| zooms.map(|z| shown(&labels(b), z));
        assert_eq!(at(260.0, [2.0, 4.0, 4.7]), [vec![0], vec![0, 1], vec![0, 1, 2]]);
        // Here a has room long before b shows.
        assert_eq!(at(240.0, [1.4, 2.0, 4.7]), [vec![0], vec![0, 2], vec![0, 1, 2]]);
    }

    #[test]
    fn a_name_waits_until_the_leader_of_another_is_past_it() {
        // The leader goes down 8 units beside the middle of b, and half of b is 45 pixels.
        let mut data = MapData {
            labels: vec![name("a", 2, [208.0, 100.0]), name("b", 1, [216.0, 256.0])],
            leaders: vec![line("a", &[[208.0, 380.0], [208.0, 104.0]])],
            ..Default::default()
        };
        assert_eq!([2.0, 3.0].map(|z| shown(&labels(&data), z)), [vec![0], vec![0, 1]]);
        // The same when the line is that of the less important one.
        (data.labels[0].priority, data.labels[1].priority) = (1, 2);
        assert_eq!([2.0, 3.0].map(|z| shown(&labels(&data), z)), [vec![0], vec![0, 1]]);
        // Under an icon it may go.
        let exits = vec![way(None, [208.0, 256.0], 2, None)];
        let icon = MapData {
            labels: vec![name("a", 1, [208.0, 100.0])],
            leaders: data.leaders.clone(),
            exits,
            ..data.clone()
        };
        assert_eq!(shown(&labels(&icon), 1.0), [0, 1]);
        // The hidden name's line is hidden too.
        let count = |zoom| draw(&labels(&data), zoom, None).0.vertices.len();
        assert_eq!(count(2.0), 12, "b and its glow");
        assert_eq!(count(3.0), 30, "a and its line have come in");
    }

    /// How far a name is from its place on the screen, by the zoom.
    #[test]
    fn a_name_comes_in_along_its_leader_when_the_map_is_drawn_much_larger() {
        // The map opens at 1.6: the sheet is 512 units high, and there is room for 820 pixels.
        let far = |zoom: f32| {
            let leader = line("a", &[[256.0, 256.0], [256.0, 156.0], [356.0, 156.0]]);
            let labels = labels(&MapData {
                labels: vec![name("a", 1, [356.0, 156.0])],
                leaders: vec![leader],
                ..Default::default()
            });
            let ends = labels.items[0].place(&view(zoom), [100.0, -100.0]);
            [ends[0] - CLIP.middle()[0], CLIP.middle()[1] - ends[1]]
        };
        assert_eq!([1.0, 1.6].map(far), [[100.0; 2], [160.0; 2]]);
        let near = NEAR / 2.0_f32.sqrt();
        for v in [3.3, 8.0, 16.0].map(far) {
            assert!((v[0] - near).abs() < 0.01 && (v[1] - near).abs() < 0.01, "{v:?}");
        }
        // On the way there it never jumps.
        let zooms = (0..2000).map(|n| far(1.0 + n as f32 / 100.0)[0]).collect::<Vec<_>>();
        assert!(zooms.windows(2).all(|w| (w[0] - w[1]).abs() < 1.1), "{zooms:?}");
    }

    #[test]
    fn a_name_that_comes_in_keeps_clear_of_walls_or_glows() {
        let wall = |x: f32| vec![[x, 0.0], [x, 512.0]];
        let one = |walls| {
            let leader = line("a", &[[256.0, 256.0], [356.0, 256.0]]);
            let mut name = name("a", 1, [356.0, 258.25]);
            name.anchor = "start".into();
            labels(&MapData { labels: vec![name], leaders: vec![leader], walls, ..Default::default() })
        };
        let look = |l: &Labels| (l.items[0].reach.near * 100.0, l.items[0].sprites[0].color);
        let (thin, whole) = (faded(WHITE, 0.5), WHITE);
        assert_eq!(look(&one(vec![])), (NEAR, thin));
        assert_eq!(look(&one(vec![wall(200.0)])), (NEAR, thin), "a wall on the other side");
        // 90 pixels away it would lie on this one at the largest zooms.
        assert_eq!(look(&one(vec![wall(262.0)])), (NEAR * 1.25, thin));
        // And on this one at some zoom wherever it is.
        let labels_270 = one(vec![wall(270.0)]);
        assert!(labels_270.items[0].on_walls.iter().all(|n| n.is_some_and(|n| n > 0)));
        assert_eq!(look(&labels_270).1, whole);
        // What an exit is written on hides the wall.
        let mut data =
            MapData { labels: vec![name("a", 1, [356.0, 256.0])], walls: vec![wall(270.0)], ..Default::default() };
        data.leaders = vec![line("a", &[[256.0, 256.0], [356.0, 256.0]])];
        data.exits = vec![way(Some("a"), [256.0, 256.0], 1, Some(3))];
        assert_eq!(labels(&data).items[0].on_walls, [Some(0); NEARBY]);
    }

    #[test]
    fn a_line_and_a_box() {
        let r = Rect { x: 10.0, y: 10.0, w: 10.0, h: 5.0 };
        for (line, yes) in [
            ([[0.0, 12.0], [30.0, 12.0]], true),
            ([[12.0, 12.0], [13.0, 13.0]], true),
            ([[15.0, 0.0], [15.0, 11.0]], true),
            ([[15.0, 0.0], [15.0, 9.0]], false),
            ([[0.0, 9.0], [30.0, 9.0]], false),
            ([[0.0, 14.0], [12.0, 26.0]], false),
            ([[12.0, 12.0], [12.0, 12.0]], true),
        ] {
            assert_eq!(crosses(line, r), yes, "{line:?}");
        }
    }

    #[test]
    fn two_names_with_leaders_never_touch_while_they_come_in() {
        // Their places are close, and each name is on its own side at first.
        let at = |labels: &Labels, zoom: f32| labels.shown(&view(zoom)).map(|(_, r)| r).collect::<Vec<_>>();
        for (dx, dy) in [(5.0, 0.0), (0.0, 5.0), (3.0, -4.0), (20.0, 1.0)] {
            let labels = labels(&MapData {
                labels: vec![name("a", 1, [190.0, 200.0]), name("b", 1, [330.0, 215.0])],
                leaders: vec![
                    line("a", &[[256.0, 256.0], [190.0, 200.0]]),
                    line("b", &[[256.0 + dx, 256.0 + dy], [330.0, 215.0]]),
                ],
                ..Default::default()
            });
            assert_eq!(at(&labels, 1.7).len(), 2, "as on the composed map");
            for zoom in (100..4000).map(|n| n as f32 / 100.0) {
                if let [a, b] = at(&labels, zoom)[..] {
                    let both = a.and(b);
                    assert!(both.w <= 0.0 || both.h <= 0.0, "{dx} {dy} at {zoom}: {a:?} {b:?}");
                }
            }
        }
    }

    /// At the scale of the composed map a name that is turned there has its middle where it has it there.
    #[test]
    fn a_turned_name_is_upright_around_the_same_middle() {
        let mut turned = name("a", 1, [256.0, 256.0]);
        (turned.anchor, turned.rotate) = ("start".into(), -90.0);
        let labels = labels_of(vec![turned]);
        let (_, r) = labels.shown(&view(TEXT)).next().unwrap();
        let [x, y] = r.middle();
        // The text went up from its place, and is 90 long.
        assert!((x - 500.0).abs() < 6.0 && (y - (350.0 - 45.0)).abs() < 2.0 && r.w == 90.0, "{r:?}");
    }

    #[test]
    fn a_name_that_could_not_be_drawn_leaves_its_place_to_others() {
        let mut long = name("a", 2, [256.0, 256.0]);
        long.lines.push(pack::Line { text: "missing".into(), x: 256.0, y: 266.0, font_size: None });
        let data = MapData { labels: vec![long, name("b", 1, [256.0, 261.0])], ..Default::default() };
        let mut labels = Labels::new(HERE, &data, &index(), 1.0, &Theme::ours(Widget::Fullmap), &Words::ours());
        let request = labels.request(1, "");
        let mut places = places(&request);
        assert!(draw(&labels, 2.0, None).0.vertices.is_empty(), "no pictures yet");
        labels.drawn([1024.0; 2], places.clone());
        assert_eq!(shown(&labels, 100.0), [0], "b is in the very same place");
        let missing = |a: &Art| matches!(a, Art::Text { text, .. } if text == "missing");
        places[request.items.iter().position(missing).unwrap()] = Place::default();
        labels.drawn([1024.0; 2], places);
        assert_eq!(shown(&labels, 1.0), [1]);
        labels.drawn([1.0; 2], Vec::new());
        assert!(shown(&labels, 1.0).is_empty());
    }

    #[test]
    fn exits_can_be_clicked_where_they_can_be_seen() {
        let labels = labels(&MapData {
            labels: vec![name("plain", 6, [256.0, 100.0]), name("way", 1, [256.0, 256.0])],
            exits: vec![
                way(Some("way"), [256.0, 200.0], 1, Some(3)),
                way(None, [60.0, 256.0], 2, None),
                // Its name is not on the map.
                way(Some("gone"), [356.0, 256.0], 1, Some(3)),
            ],
            ..Default::default()
        });
        // The exits come first, those with names before the others.
        let does: Vec<_> = labels.items.iter().map(|i| i.exit.as_ref().map(|e| (e.does, e.known))).collect();
        let to_3 = Action::Go(MapId { zone: 1, map: 3 });
        assert_eq!(does, [Some((to_3, true)), Some((Action::GoZone(2), false)), Some((to_3, true)), None]);

        // At zoom 2 the window goes from 56 to 456 units, so the second one is cut at its left edge.
        let (_, buttons) = draw(&labels, 2.0, None);
        assert_eq!(buttons.iter().map(|b| b.does).collect::<Vec<_>>(), [to_3, Action::GoZone(2), to_3]);
        let cut = buttons[1].area;
        assert_eq!((cut.middle[0] - cut.half[0], cut.half[1]), (100.0, 11.0));
        assert!(cut.half[0] < 11.0);
        let (_, buttons) = draw(&labels, 3.0, None);
        assert_eq!(buttons.len(), 2, "the second one is outside");
    }

    #[test]
    fn the_exit_under_the_mouse_is_brighter_and_an_icon_says_where_it_leads() {
        let exits = vec![way(Some("way"), [0.0; 2], 1, Some(3)), way(None, [256.0, 60.0], 2, None)];
        let labels = labels(&MapData { labels: vec![name("way", 6, [256.0; 2])], exits, ..Default::default() });
        let size = |mouse| draw(&labels, 1.0, mouse).0.vertices.len();
        let tips = [(1, Some(3)), (1, Some(0)), (1, None), (2, Some(3)), (9, None)];
        let tips = tips.map(|(zone, map)| leads_to(HERE, &index(), &way(None, [0.0; 2], zone, map), &Words::ours()));
        assert_eq!(tips, ["Map 3", "On this map", "Here", "There", "Zone 9"]);
        let still = size(Some([110.0, 60.0]));
        assert!(size(Some(CLIP.middle())) > still);
        let (list, buttons) = draw(&labels, 1.55, None);
        let icon = buttons[1].area.middle;
        let (lit, _) = draw(&labels, 1.55, Some(icon));
        // The tooltip has no room above the icon, which is at the window's upper edge.
        assert!(lit.vertices.len() > list.vertices.len() + 6 * 9);
        assert!(lit.vertices.iter().all(|v| v.y >= CLIP.y));
        let tips = |a: &Art| matches!(a, Art::Text { text, .. } if text == "There");
        assert!(labels.request(1, "").items.iter().any(tips));
    }

    #[test]
    fn what_a_file_says_cannot_leave_its_attribute() {
        let mut bad = name("a", 1, [0.0; 2]);
        bad.class = "x\"><use href='#a'/><g a=\"".into();
        bad.style.insert("fill".into(), "\"&<".into());
        let labels = Labels::new(
            HERE,
            &MapData { labels: vec![bad], ..Default::default() },
            &index(),
            1.0,
            &Theme::ours(Widget::Fullmap),
            &Words::ours(),
        );
        let request = labels.request(1, "");
        let Some(Art::Text { style, .. }) = request.items.get(ICONS.len()) else { panic!("{request:?}") };
        assert!(style.starts_with("class=\"x&quot;>&lt;use") && style.contains("fill=\"&quot;&amp;&lt;\""), "{style}");
        assert!(!style.contains('<'));
    }
}
