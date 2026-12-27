//! The window of the full map: where its parts are on a screen of one size, how they look, and what can be clicked.
use crate::{
    draw::{Argb, DrawList, Rect, WHITE},
    full::Full,
    input::{Area, Button, Hits},
    pack::{UNITS, Zone},
    paper::darkens,
    ruler,
    scan::{REST, Ready},
    sheet::{Icon, Pictures, Sheet, faint},
    state::{Action, Cell, Hold, Layer, Layers, ViewKind},
    theme::{self, Theme, Tint},
    tiles::Reach,
    tip::{note, note_half},
    view::View,
    words::Word,
    work::MapId,
};
use std::f32::consts::TAU;

/// The map's part needs this width, on a screen 1080 high, besides what the controls on it take. Every screen that the game knows
/// gives it more.
const LEAST: f32 = 420.0;
/// And this height, in pixels of any screen.
const LEAST_HIGH: f32 = 100.0;
/// The width of the grid's lines, in map units.
const GRID_LINE: f32 = 0.5;

pub struct Window {
    /// Pixels per pixel of a screen 1080 high.
    pub scale: f32,
    /// With its border.
    pub all: Rect,
    /// Where the map shows.
    pub map: Rect,
    /// The zoom's line: the knob's middle goes from one end to the other.
    track: Rect,
    /// What lies on the map: under the button for a widescan if there is room for it, under the one back to the player, and under the zoom.
    scan: Rect,
    disc: Rect,
    bar: Rect,
    gold: Argb,
    paper: Argb,
    text: Argb,
    on_ink: Argb,
    grid: Argb,
    sizes: theme::Window,
    /// The strips with the letters and numbers of the cells.
    ruler: ruler::Style,
    /// Of the notes, of the floors' numbers, and how strong the quieter of two texts is.
    note: f32,
    numbers: f32,
    /// Of the names of decks.
    names: f32,
    second: f32,
    /// The header is below the map, and the strip at its right.
    below: bool,
    right: bool,
}

/// What the window shows besides the map.
pub struct Content<'a> {
    pub full: &'a Full,
    /// The map that shows, if any.
    pub map: Option<MapId>,
    /// The player's.
    pub home: Option<MapId>,
    /// The zone whose floors can be chosen, and which of its maps can be drawn.
    pub zone: Option<(u16, &'a Zone)>,
    pub mouse: Option<[f32; 2]>,
    /// The layers that it shows.
    pub layers: Layers,
    pub scan: Ready,
}

/// What is left of a rectangle around another one in it.
fn around(all: Rect, inner: Rect) -> [Rect; 4] {
    let (right, bottom) = (inner.x + inner.w, inner.y + inner.h);
    [
        Rect { h: inner.y - all.y, ..all },
        Rect { y: bottom, h: all.y + all.h - bottom, ..all },
        Rect { x: all.x, y: inner.y, w: inner.x - all.x, h: inner.h },
        Rect { x: right, y: inner.y, w: all.x + all.w - right, h: inner.h },
    ]
}

impl Window {
    /// `None` when the screen has no room for it.
    pub fn new(theme: &Theme, screen: [u32; 2]) -> Option<Self> {
        if !screen.iter().all(|s| (1..=16384).contains(s)) {
            return None;
        }
        let [w, h] = screen.map(|s| s as f32);
        let (scale, sizes, full) = (h / 1080.0, theme.window, &theme.place);
        let px = |size: f32| (size * scale).round();
        let all = Rect { x: 0.0, y: 0.0, w, h }.inside([px(full.margin); 4]);
        let (band, header, strip) = (px(sizes.band), px(sizes.header + sizes.band), px(sizes.strip));
        let [left, right] = if full.strip_right { [band, strip] } else { [strip, band] };
        let [top, bottom] = if full.header_below { [band, header] } else { [header, band] };
        let map = all.inside([left, top, right, bottom]);

        let (disc, gap, inset) = (px(sizes.disc), px(14.0), px(sizes.inset));
        // From an end of the bar to the start of the line.
        let end = sizes.bar / 2.0 + sizes.beside;
        let bar = [px(sizes.track + 2.0 * end), px(sizes.bar)];
        let mut ruler = ruler::Style::new(theme, scale);
        let controls = |discs: f32| bar[0] + discs * (gap + disc);
        // Beside the strips, where those are at the window's edge.
        let mut free = map.inside(ruler.widths.map(|w| w + inset));
        if free.w < controls(2.0) || free.h < disc.max(bar[1]) {
            // The zoom matters more.
            ruler.widths = [0.0; 4];
            free = map.inside([inset; 4]);
        }
        if free.w < controls(1.0) || map.w < LEAST * scale || map.h < LEAST_HIGH || free.h < disc.max(bar[1]) {
            return None;
        }
        // The bar is nearest to the side, and the discs beside it.
        let (bar_x, disc_x, scan_x) = if full.controls.x > 0 {
            let x = free.x + free.w - bar[0];
            (x, x - gap - disc, x - 2.0 * (gap + disc))
        } else {
            (free.x, free.x + bar[0] + gap, free.x + controls(1.0) + gap)
        };
        let half = (disc / 2.0).round();
        let middle = if full.controls.y > 0 { free.y + free.h - half } else { free.y + disc - half };
        let round = Rect { x: 0.0, y: middle + half - disc, w: disc, h: disc };
        let bar = Rect { x: bar_x, y: middle - (bar[1] / 2.0).round(), w: bar[0], h: bar[1] };
        Some(Self {
            scale,
            all,
            map,
            track: Rect { x: bar.x + px(end), y: middle, w: bar.w - 2.0 * px(end), h: 0.0 },
            scan: if free.w < controls(2.0) { Rect::default() } else { Rect { x: scan_x, ..round } },
            disc: Rect { x: disc_x, ..round },
            bar,
            gold: theme.colour(Tint::Gold).premultiplied(),
            paper: theme.colour(Tint::Paper).premultiplied(),
            text: theme.colour(Tint::Text).premultiplied(),
            on_ink: theme.colour(Tint::OnInk).premultiplied(),
            grid: theme.colour(Tint::Grid).premultiplied(),
            sizes,
            ruler,
            note: theme.text.size.tips * scale,
            numbers: theme.text.size.numbers * scale,
            names: theme.text.size.menu * scale,
            second: theme.text.size.second,
            below: full.header_below,
            right: full.strip_right,
        })
    }

    /// Behind the title, in windows like those of the game.
    fn title_bar(&self) -> Rect {
        let px = |size: f32| (size * self.scale).round();
        let (all, band, line) = (self.all, px(self.sizes.band), px(5.0));
        let top = if self.below { self.map.y + self.map.h + band } else { all.y } + line;
        Rect { x: all.x + 2.0, y: top, w: all.w - 4.0, h: px(self.sizes.header + self.sizes.band) - band - line }
    }

    pub fn reach(&self) -> Reach {
        Reach::Box([self.map.w / 2.0, self.map.h / 2.0])
    }

    /// The middle of the zoom's knob, `share` of the way.
    pub fn knob(&self, share: f32) -> [f32; 2] {
        [self.track.x + self.track.w * share, self.track.y]
    }

    pub fn knob_size(&self) -> f32 {
        self.sizes.knob * self.scale
    }

    /// How far along the track a place is. Beyond its ends below 0 or above 1.
    pub fn share(&self, x: f32) -> f32 {
        (x - self.track.x) / self.track.w
    }

    /// Where the names start, on their base line, and where they have to end.
    pub fn title(&self) -> ([f32; 2], Rect) {
        let start = [self.left() + 26.0 * self.scale, self.header_middle() + 11.0 * self.scale];
        let end = self.right_tools()[0] - self.sizes.tool * self.scale;
        let y = if self.below { self.map.y + self.map.h } else { self.all.y };
        let h = if self.below { self.all.y + self.all.h - y } else { self.map.y - y };
        (start, Rect { x: start[0], y, w: (end - start[0]).max(0.0), h })
    }

    /// How strong the map's name is beside the zone's.
    pub fn second(&self) -> f32 {
        self.second
    }

    /// Where the header's part with the way back ends.
    fn left(&self) -> f32 {
        self.all.x + (self.sizes.strip * self.scale).round()
    }

    fn header_middle(&self) -> f32 {
        let middle = (self.sizes.header + 1.0) * self.scale / 2.0;
        (if self.below { self.all.y + self.all.h - middle } else { self.all.y + middle }).round()
    }

    /// The middle of the strip.
    fn strip(&self) -> f32 {
        let (all, map) = (self.all, self.map);
        (if self.right { map.x + map.w + all.x + all.w } else { all.x + map.x } / 2.0).round()
    }

    /// The middles of the pin and of the cross that closes, from left to right.
    fn right_tools(&self) -> [f32; 2] {
        let close = self.all.x + self.all.w - (30.0 * self.scale).round();
        [close - (62.0 * self.scale).round(), close]
    }

    /// The paper that the map lies on.
    pub fn ground(&self, p: &mut Pictures) {
        p.fill(self.map, self.paper);
    }

    /// A view with one sheet of paper over all of it.
    pub fn sheet(&self) -> View {
        View::new([UNITS / 2.0; 2], self.map.middle(), self.map.w.max(self.map.h) / UNITS, 0.0)
    }

    /// The map's grid goes on to the window's edges, so that nobody sees where the map ends. `papered`: with the paper's stains.
    pub fn grid(&self, p: &mut Pictures, view: &View, papered: bool) {
        let grid = if papered { darkens(self.paper, self.grid) } else { self.grid };
        let (m, last) = (self.map, Cell::START + Cell::SIDE * Cell::GRID as f32);
        let ([left, top], [right, bottom]) = (view.place([Cell::START; 2]), view.place([last; 2]));
        let (width, cell) = (GRID_LINE * view.pixels_per_unit, Cell::SIDE * view.pixels_per_unit);
        for (upright, from, to, first, start, end) in [
            (true, m.x, m.x + m.w, left, [m.y, top], [bottom, m.y + m.h]),
            (false, m.y, m.y + m.h, top, [m.x, left], [right, m.x + m.w]),
        ] {
            let lines = |at: f32| ((at - first) / cell).ceil() as i32;
            for n in lines(from)..=lines(to) {
                let at = first + n as f32 * cell;
                if (0..=Cell::GRID as i32).contains(&n) {
                    // The map has the middle of this one.
                    p.line(at, width, start, upright, grid);
                    p.line(at, width, end, upright, grid);
                } else {
                    p.line(at, width, [start[0], end[1]], upright, grid);
                }
            }
        }
    }

    /// In a window like those of the game, the map is a sheet that lies in it, and the window goes on beside that.
    pub fn beside(&self, p: &mut Pictures, view: &View) {
        if p.sheet.game.is_some() {
            for clip in around(self.map, self.ruler.over(self.map, view).outer) {
                Pictures { list: p.list, clip: clip.and(self.map), sheet: p.sheet }.window(
                    Icon::Panel,
                    self.all,
                    WHITE,
                );
            }
        }
    }

    pub fn shade(&self, p: &mut Pictures) {
        p.stretch(Icon::Shade, self.map, true, WHITE);
    }

    /// Beside the map's cells, over all that is on the map. `marks`: the cells of the mouse and of the player.
    pub fn ruler(&self, p: &mut Pictures, view: &View, marks: [Option<Cell>; 2]) {
        self.ruler.over(self.map, view).draw(p, &self.ruler, marks);
    }

    /// Leaves of each exit only what can be seen: not what is behind the header, the strip, the ruler or the controls on the map.
    pub fn cut(&self, exits: &mut Vec<Button>, view: &View) {
        // First those that have the corners, or what is left could be one of the others.
        let [left, top, right, bottom] = self.ruler.over(self.map, view).strips();
        exits.retain_mut(|exit| {
            let whole = exit.area.rect();
            let mut seen = whole.and(self.map);
            for over in [top, bottom, left, right, self.scan, self.disc, self.bar] {
                seen = without(seen, over);
            }
            if seen != whole {
                exit.area = Area::of(seen);
            }
            seen.w > 0.0 && seen.h > 0.0
        });
    }

    /// Whether something small there could show on the map, at least a part of it.
    pub fn near_map(&self, at: [f32; 2]) -> bool {
        let [x, y] = [at[0] - self.map.middle()[0], at[1] - self.map.middle()[1]].map(f32::abs);
        let more = self.sizes.tool * self.scale;
        x < self.map.w / 2.0 + more && y < self.map.h / 2.0 + more
    }

    /// Whether nothing of the window lies over the map here.
    pub fn open_map(&self, at: [f32; 2], view: &View) -> bool {
        let over = self.ruler.over(self.map, view).strips().into_iter().chain([self.scan, self.disc, self.bar]);
        Area::of(self.map).has(at) && !over.into_iter().any(|r| r.w > 0.0 && r.h > 0.0 && Area::of(r).has(at))
    }

    /// The window around the map with all its controls.
    pub fn draw(&self, list: &mut DrawList, sheet: &Sheet, content: &Content, hits: &mut Hits) {
        let (s, all, map, full) = (self.scale, self.all, self.map, content.full);
        hits.holds.push((Hold::Map, Area::of(map)));
        hits.ours = Some(Area::of(all));
        hits.full = full.keys();

        // The border in four pieces around the map, as nobody would see what is under that.
        let (right, bottom) = (map.x + map.w, map.y + map.h);
        for clip in around(all, map) {
            Pictures { list, clip, sheet }.window(Icon::Panel, all, WHITE);
        }
        let p = Pictures { list, clip: all, sheet };
        let mouse = content.mouse.filter(|_| !full.holding());
        let mut c = Controls { p, sizes: &self.sizes, tool: self.sizes.tool * s, mouse, hits, tip: None };

        let line = self.line();
        let band = (self.sizes.band * s).round();
        let y = if self.below { bottom + band - line } else { map.y - band };
        c.p.title_ground(self.title_bar());
        c.p.fill(Rect { x: all.x + line, y, w: all.w - 2.0 * line, h: line }, self.gold);
        let thin = line.min((s).round().max(1.0));
        let quiet = faint(self.gold, self.sizes.rule);
        c.p.fill(Rect { x: if self.right { right } else { map.x - thin }, y: map.y, w: thin, h: map.h }, quiet);

        let middle = self.header_middle();
        let [pin, close] = self.right_tools();
        let left = self.left();
        let back = (all.x + left) / 2.0;
        for x in [left, (pin + close) / 2.0] {
            let half = (13.0 * s).round();
            c.p.fill(Rect { x: x.round(), y: middle - half, w: thin, h: 2.0 * half }, quiet);
        }
        c.tool(Icon::Back, [back.round(), middle], full.can_go_back().then_some(Action::Back), false, Word::Back);
        let word = if full.pinned() { Word::Unpin } else { Word::Pin };
        c.tool(Icon::Pin, [pin, middle], Some(Action::TogglePin), full.pinned(), word);
        c.tool(Icon::Close, [close, middle], Some(Action::CloseFull), false, Word::Close);

        self.layers(&mut c, content.layers, thin);
        if let Some((zone, floors)) = content.zone {
            self.floors(&mut c, zone, floors, content);
        }
        self.controls(&mut c, full);
        self.scan(&mut c, content);

        let note = |p: &mut Pictures, y: f32, share: f32| {
            let half = [p.width(Word::NoMap) / 2.0 + 18.0 * s, 20.0 * s].map(f32::round);
            let at = [map.middle()[0].round(), y.round()];
            let area = Area { middle: at, half, round: false };
            p.window(Icon::Tip, area.rect(), faint(WHITE, share));
            p.word(Word::NoMap, at, self.note, faint(WHITE, share));
        };
        if content.map.is_none() {
            note(&mut c.p, map.middle()[1], 1.0);
        } else if full.message() > 0.0 {
            note(&mut c.p, self.track.y, full.message());
        }
        self.tip(&mut c);
    }

    /// Where the middle of a layer's switch is, by its number, and that of the line below it.
    fn switch(&self, n: usize) -> ([f32; 2], f32) {
        let px = |size: f32| (size * self.scale).round();
        let step = px(self.sizes.tool + self.sizes.gap);
        let y = self.map.y + px(8.0 + self.sizes.tool / 2.0) + n as f32 * step;
        ([self.strip(), y], y + (step / 2.0).round())
    }

    /// The thickness of the gold lines. 0 is none.
    fn line(&self) -> f32 {
        if self.sizes.line > 0.0 { (self.sizes.line * self.scale).max(1.0).round() } else { 0.0 }
    }

    /// A switch for each layer, one below the other from the top of the strip, with a thin line between two.
    fn layers(&self, c: &mut Controls, layers: Layers, thin: f32) {
        for (n, layer) in Layer::ALL.into_iter().enumerate() {
            let ([icon, _], word, (middle, below)) = (Icon::of_layer(layer), Word::of_layer(layer), self.switch(n));
            let on = layers.has(layer);
            c.tool(icon, middle, Some(Action::ToggleLayer(ViewKind::Full, layer)), on, word);
            let half = (13.0 * self.scale).round();
            let line = Rect { x: middle[0] - half, y: below, w: 2.0 * half, h: thin };
            c.p.fill(line, faint(self.gold, self.sizes.rule));
        }
    }

    /// The game's own numbers of the zone's maps, one below the other at the end of the strip. The numbers of decks are ours and
    /// tell nobody anything, so those have their names, a word on each line, where there is room.
    fn floors(&self, c: &mut Controls, zone: u16, floors: &Zone, content: &Content) {
        let (count, s) = (floors.maps.len() as f32, self.scale);
        if count < 2.0 {
            return;
        }
        let end = self.map.y + self.map.h - (10.0 * s).round();
        let start = self.switch(Layer::ALL.len() - 1).1 + (5.0 * s).round();
        let step = (c.tool + 5.0 * s).min((end - start) / count);
        let x = self.strip();
        // The frame around a name is wider than the one around a number, with a little of the strip on both sides.
        let wide = self.all.w - self.map.w - ((self.sizes.band + 8.0) * s).round();
        for (n, (map, about)) in floors.maps.iter().enumerate() {
            let id = MapId { zone, map: *map };
            let middle = [x, (end - (count - n as f32 - 0.5) * step).round()];
            let name = about.name.as_deref().filter(|_| !floors.decks.is_empty()).unwrap_or_default();
            let words = || name.split_whitespace();
            let lines = words().count() as f32;
            let named = lines > 0.0 && lines * self.names <= step && words().all(|w| c.p.written(w) <= wide);
            let half = [if named { wide } else { c.tool } / 2.0, step / 2.0];
            let area = Area { middle, half, round: false };
            let frame = |p: &mut Pictures, icon: Icon, color: Argb| {
                if named {
                    let to = Rect { x: x - half[0], y: middle[1] - c.tool / 2.0, w: wide, h: c.tool };
                    p.stretch(icon, to, false, color);
                } else {
                    p.icon(icon, middle, 0.0, color);
                }
            };
            let chosen = content.map == Some(id);
            frame(&mut c.p, if chosen { Icon::Chosen } else { Icon::Floor }, WHITE);
            if !chosen {
                if c.over(area) {
                    frame(&mut c.p, Icon::Chosen, faint(WHITE, self.sizes.hover));
                }
                c.hits.buttons.push(Button { does: Action::Go(id), area });
            }
            if named {
                for (n, word) in (0..).zip(words()) {
                    let line = n as f32 - (lines - 1.0) / 2.0 + 0.35;
                    c.p.write(word, [x - c.p.written(word) / 2.0, middle[1] + line * self.names], self.text);
                }
            } else {
                c.p.number(*map, middle, self.numbers, self.text);
            }
            if content.home == Some(id) {
                let [right, up] = if named { [half[0] - 3.0 * s, 21.0 * s] } else { [18.0 * s, 16.0 * s] };
                c.p.icon(Icon::Here, [middle[0] + right, middle[1] - up], 0.0, WHITE);
            }
        }
    }

    /// Back to the player, and the zoom.
    fn controls(&self, c: &mut Controls, full: &Full) {
        let (s, bar, y) = (self.scale, self.bar, self.track.y);
        c.p.window(Icon::Disc, self.disc, WHITE);
        let centre = full.can_centre().then_some(Action::Centre);
        c.tool(Icon::Centre, self.disc.middle().map(f32::round), centre, false, Word::Centre);

        c.p.window(Icon::Bar, bar, WHITE);
        c.hits.holds.push((Hold::Zoom, Area::of(bar)));
        let end = ((self.sizes.bar / 2.0 + 1.0) * s).round();
        for (icon, x, does) in
            [(Icon::Minus, bar.x + end, Action::ZoomOut), (Icon::Plus, bar.x + bar.w - end, Action::ZoomIn)]
        {
            let area = Area { middle: [x, y], half: [end, bar.h / 2.0], round: false };
            c.p.icon(icon, [x, y], 0.0, faint(WHITE, if c.over(area) { 1.0 } else { 0.8 }));
            c.hits.buttons.push(Button { does, area });
        }
        let line = self.line();
        let at = Rect { x: self.track.x, y: y - (line / 2.0).round(), w: self.track.w, h: line };
        let knob = self.knob(full.zoom_share());
        // That of the game is a broad one.
        let half = (5.0 * s).round();
        let at = if c.p.sheet.game.is_some() { Rect { y: y - half, h: 2.0 * half, ..at } } else { at };
        c.p.fill(at, faint(self.gold, 0.55));
        c.p.fill(Rect { w: knob[0] - at.x, ..at }, self.gold);
        c.p.icon(Icon::Knob, knob, 0.0, WHITE);
    }

    /// The button for a widescan. While it rests, a line that gets shorter goes around it, with the seconds inside.
    fn scan(&self, c: &mut Controls, content: &Content) {
        if self.scan.w <= 0.0 {
            return;
        }
        let (s, middle) = (self.scale, self.scan.middle().map(f32::round));
        c.p.window(Icon::Disc, self.scan, WHITE);
        let Ready::Rests(left) = content.scan else {
            let word = if content.scan == Ready::Yes { Word::Scan } else { Word::NoScan };
            let does = (content.scan == Ready::Yes).then_some(Action::Scan);
            if does.is_none() {
                c.name(middle, word);
            }
            return c.tool(Icon::Scan, middle, does, false, word);
        };
        let share = left / REST as f32;
        c.p.arc(middle, self.scan.w / 2.0 - 5.0 * s, 2.5 * s, [TAU * (1.0 - share), TAU], self.gold, None);
        c.p.number(left.ceil() as u8, middle, self.numbers, self.on_ink);
        c.name(middle, Word::Scan);
    }

    /// Beside the button under the mouse, last of all, so that it lies on everything.
    fn tip(&self, c: &mut Controls) {
        let Some((word, button)) = c.tip else { return };
        let (s, all, map) = (self.scale, self.all, self.map);
        let half = note_half(&c.p, word, s);
        let beside_map = button[1] > map.y && button[1] < map.y + map.h;
        let middle = if beside_map && !(map.x..map.x + map.w).contains(&button[0]) {
            // Beside the strip, as there is another button above.
            let away = c.tool / 2.0 + 14.0 * s + half[0];
            [button[0] + if self.right { -away } else { away }, button[1]]
        } else {
            let away = c.tool / 2.0 + half[1] + 5.0 * s;
            let edge = half[0] + 8.0 * s;
            // To where there is more room.
            let up = button[1] > all.middle()[1];
            [button[0].min(all.x + all.w - edge).max(all.x + edge), button[1] + if up { -away } else { away }]
        };
        note(&mut c.p, word, middle.map(f32::round), half, self.note);
    }
}

/// Draws buttons and notes where they are.
struct Controls<'a> {
    p: Pictures<'a>,
    sizes: &'a theme::Window,
    tool: f32,
    mouse: Option<[f32; 2]>,
    hits: &'a mut Hits,
    /// What the button under the mouse is called, and its middle.
    tip: Option<(Word, [f32; 2])>,
}

impl Controls<'_> {
    /// Says what this one is called while the mouse is on it, though it does nothing now.
    fn name(&mut self, middle: [f32; 2], name: Word) {
        let area = Area { middle, half: [self.tool / 2.0; 2], round: false };
        if self.over(area) {
            self.tip = Some((name, middle));
        }
        self.hits.buttons.push(Button { does: Action::Nothing, area });
    }

    fn over(&self, area: Area) -> bool {
        self.mouse.is_some_and(|m| area.has(m))
    }

    /// A button of the header, the one back to the player or a switch; paler and dead when it does nothing now. A switch that is
    /// off is paler too.
    fn tool(&mut self, icon: Icon, middle: [f32; 2], does: Option<Action>, on: bool, name: Word) {
        let area = Area { middle, half: [self.tool / 2.0; 2], round: false };
        let over = does.is_some() && self.over(area);
        if on || over {
            let around = if matches!(icon, Icon::Centre | Icon::Scan) { Icon::Ring } else { Icon::Chosen };
            self.p.icon(around, middle, 0.0, faint(WHITE, if on { 1.0 } else { self.sizes.hover }));
        }
        let off = matches!(does, Some(Action::ToggleLayer(..))) && !on;
        self.p.icon(icon, middle, 0.0, faint(WHITE, if does.is_some() && !off { 1.0 } else { self.sizes.quiet }));
        if over {
            self.tip = Some((name, middle));
        }
        self.hits.buttons.extend(does.map(|does| Button { does, area }));
    }
}

/// The largest piece of `r` beside, above or below `over`.
fn without(r: Rect, over: Rect) -> Rect {
    let both = r.and(over);
    if both.w <= 0.0 || both.h <= 0.0 {
        return r;
    }
    let (right, bottom) = (both.x + both.w, both.y + both.h);
    [
        Rect { w: both.x - r.x, ..r },
        Rect { x: right, w: r.x + r.w - right, ..r },
        Rect { h: both.y - r.y, ..r },
        Rect { y: bottom, h: r.y + r.h - bottom, ..r },
    ]
    .into_iter()
    .max_by(|a, b| (a.w * a.h).total_cmp(&(b.w * b.h)))
    .unwrap_or_default()
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::widget::Widget;

    fn window(screen: [u32; 2]) -> Option<Window> {
        Window::new(&Theme::ours(Widget::Fullmap), screen)
    }

    #[test]
    fn every_part_is_inside_the_one_around_it_at_any_size() {
        for screen in [[1920, 1080], [640, 480], [1024, 768], [3440, 1440], [5120, 1440], [3840, 2160], [1080, 1920]] {
            let w = window(screen).unwrap();
            let screen = Rect { x: 0.0, y: 0.0, w: screen[0] as f32, h: screen[1] as f32 };
            for (part, around) in
                [(w.all, screen), (w.map, w.all), (w.scan, w.map), (w.disc, w.map), (w.bar, w.map), (w.track, w.bar)]
            {
                assert!(part.w > 0.0 && part.and(around) == part, "{part:?} in {around:?}");
            }
            assert!(w.scan.x + w.scan.w < w.disc.x && w.disc.x + w.disc.w < w.bar.x && w.title().1.w > 100.0 * w.scale);
        }
        for none in [[0, 0], [1080, 0], [16384, 1], [100, 100], [500, 1080], [u32::MAX, 1080]] {
            assert!(window(none).is_none(), "{none:?}");
        }
    }

    #[test]
    fn without_room_for_both_the_zoom_stays_and_the_strips_go() {
        let mut theme = Theme::ours(Widget::Fullmap);
        theme.window.track = 250.0;
        let w = |theme: &Theme, screen| Window::new(theme, screen).unwrap().ruler.widths;
        assert_eq!(w(&theme, [1080, 1920]), [0.0; 4]);
        assert!(w(&theme, [1920, 1080])[0] > 0.0 && w(&Theme::ours(Widget::Fullmap), [1080, 1920])[0] > 0.0);
    }

    /// Wherever the sheet is, the window goes on in what is left of the map's part, once and nowhere else.
    #[test]
    fn a_window_goes_on_beside_the_sheet() {
        let all = Rect { x: 10.0, y: 20.0, w: 100.0, h: 80.0 };
        let size = |r: Rect| r.w * r.h;
        for (x, y, w, h) in [
            (0, 0, 200, 200),
            (30, 40, 20, 30),
            (10, 20, 100, 80),
            (5, 50, 50, 90),
            (300, 50, 9, 9),
            (20, 300, 9, 9),
            (-90, -90, 9, 9),
        ] {
            let sheet = Rect { x: x as f32, y: y as f32, w: w as f32, h: h as f32 }.and(all);
            let beside = around(all, sheet).map(|r| r.and(all));
            assert_eq!(beside.into_iter().map(size).sum::<f32>(), size(all) - size(sheet), "{sheet:?}");
            for (n, one) in beside.into_iter().enumerate() {
                assert!(size(one.and(sheet)) == 0.0 && beside[..n].iter().all(|other| size(one.and(*other)) == 0.0));
            }
        }
    }

    #[test]
    fn a_theme_puts_its_parts_on_other_sides() {
        let usual = window([1920, 1080]).unwrap();
        for (below, right, controls) in [(true, false, [-1, -1]), (false, true, [1, -1]), (true, true, [-1, 1])] {
            let mut theme = Theme::ours(Widget::Fullmap);
            theme.place.header_below = below;
            theme.place.strip_right = right;
            theme.place.controls = crate::parts::Edge { x: controls[0], y: controls[1] };
            let w = Window::new(&theme, [1920, 1080]).unwrap();
            assert_eq!([w.map.w, w.map.h], [usual.map.w, usual.map.h]);
            for (part, around) in [(w.map, w.all), (w.scan, w.map), (w.disc, w.map), (w.bar, w.map), (w.track, w.bar)] {
                assert!(part.w > 0.0 && part.and(around) == part, "{part:?} in {around:?}");
            }
            for both in [w.disc.and(w.bar), w.scan.and(w.disc), w.scan.and(w.bar)] {
                assert!(both.w * both.h == 0.0);
            }
            let ([x, y], clip) = w.title();
            assert!(clip.and(w.map).h == 0.0 && y > clip.y && y < clip.y + clip.h && x < 300.0);
            let (map, bar) = (w.map, w.title_bar());
            assert!(bar.and(w.all) == bar && bar.and(map).h == 0.0 && bar.h == usual.title_bar().h && bar.h > 40.0);
            assert!((bar.y..bar.y + bar.h).contains(&w.header_middle()));
            assert_eq!([w.header_middle() > map.y, w.strip() > map.x], [below, right]);
            assert_eq!([w.bar.x > 900.0, w.bar.y > 500.0], controls.map(|c| c > 0));
        }
    }

    #[test]
    fn an_exit_can_be_clicked_only_where_it_shows() {
        let w = window([1920, 1080]).unwrap();
        // So near that the ruler is at the window's edges.
        let near = View::new([256.0; 2], w.map.middle(), 8.0, 0.0);
        let ruler = w.ruler.widths[0];
        assert!(ruler > 10.0);
        let cut = |x: f32, y: f32| {
            let exit = Area { middle: [x, y], half: [60.0, 14.0], round: false };
            let mut exits = vec![Button { does: Action::GoZone(1), area: exit }];
            w.cut(&mut exits, &near);
            for exit in &exits {
                let r = exit.area.rect();
                assert!(r.and(w.map) == r, "{r:?} is behind the window");
                assert!([w.disc, w.bar].iter().all(|over| r.and(*over).w * r.and(*over).h == 0.0), "{r:?}");
            }
            exits.first().map(|e| [e.area.half[0], e.area.half[1]])
        };
        let (m, bar) = (w.map.inside(w.ruler.widths), w.bar);
        assert_eq!(cut(900.0, 500.0), Some([60.0, 14.0]), "all of it shows");
        assert_eq!(cut(m.x, 500.0), Some([30.0, 14.0]), "half behind the ruler");
        assert_eq!(cut(900.0, m.y - 7.0), Some([60.0, 3.5]), "most of it behind the ruler");
        assert_eq!(cut(900.0, m.y - 14.0), None);
        assert_eq!(cut(m.x - 40.0, m.y - 6.0), Some([10.0, 4.0]), "a corner of it");
        assert_eq!(cut(900.0, w.map.y - 7.0), None, "behind the header and the ruler");
        assert_eq!(cut(m.x - 61.0, 500.0), None);
        assert_eq!(cut(bar.x + 100.0, bar.y + 17.0), None, "under the zoom");
        assert_eq!(cut(bar.x + 100.0, bar.y - 4.0), Some([60.0, 9.0]), "the part above the zoom");
    }
}
