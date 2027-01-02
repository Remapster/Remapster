//! The window of the full map: where its parts are on a screen of one size, how they look, and what can be clicked.
use crate::{
    draw::{Argb, DrawList, Rect, WHITE},
    frame::Frame,
    full::Full,
    input::{Area, Button, Hits},
    pack::UNITS,
    paper::darkens,
    parts::Edge,
    ruler,
    scale::Scale,
    scan::{REST, Ready},
    settings::Stand,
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

/// The map's part needs this width, on a screen 1080 high. Every screen that the game knows gives it more.
const LEAST: f32 = 420.0;
/// And this height, in pixels of any screen.
const LEAST_HIGH: f32 = 100.0;
/// From the ends of the strip to its first and its last button, on a screen 1080 high, and beside the zoom's line.
const END: f32 = 8.0;
/// From the window's edge to the middle of the button that closes, and from there to the pin.
const CLOSE: f32 = 30.0;
const PIN: f32 = 62.0;
/// The zoom's line does not get shorter than this for the buttons.
const LEAST_TRACK: f32 = 40.0;
/// How far from the edge of a window that is not maximized the mouse takes hold of that edge, at least, on a screen 1080 high. Its border
/// is as wide.
const RIM: f32 = 12.0;
/// And how far a corner goes along the two edges.
const CORNER: f32 = 30.0;
/// The part of the header that nothing else has, so that such a window can always be taken there. Three lines mark it.
const GRIP: f32 = 64.0;
/// The shortest title that still says something needs this width.
const LEAST_TITLE: f32 = 260.0;
/// The width of the grid's lines, in map units.
pub const GRID_LINE: f32 = 0.5;

pub struct Window {
    /// Pixels per pixel of a screen 1080 high, in the size that the player has chosen.
    pub scale: f32,
    /// The same without that size: for the zoom of the map.
    pub screen_scale: f32,
    /// With its border.
    pub all: Rect,
    /// Where it can be. `None`: it is maximized, and stays where it is.
    pub frame: Option<Frame>,
    /// The menus and the window of a pin stay in here.
    pub around: Rect,
    rim: f32,
    /// Where the map shows.
    pub map: Rect,
    /// The zoom's line: the knob's middle goes from its lower end to the upper one.
    track: Rect,
    /// The middles of the buttons above that and below it.
    scan: [f32; 2],
    centre: [f32; 2],
    settings: [f32; 2],
    /// From one switch to the next.
    step: f32,
    gold: Argb,
    paper: Argb,
    text: Argb,
    grid: Argb,
    sizes: theme::Window,
    /// The strips with the letters and numbers of the cells.
    ruler: ruler::Style,
    /// Of the notes, and of the seconds until the next widescan.
    note: f32,
    numbers: f32,
    /// The header is below the map, and the strip at its right.
    below: bool,
    right: bool,
}

/// What the window shows besides the map.
pub struct Content<'a> {
    pub full: &'a Full,
    /// The map that shows, if any.
    pub map: Option<MapId>,
    pub mouse: Option<[f32; 2]>,
    /// The layers that it shows.
    pub layers: Layers,
    /// Whether its map has a hand-drawn way, so that there is a switch for it.
    pub route: bool,
    pub scan: Ready,
    /// The sides of the window that the mouse holds.
    pub held: Option<Edge>,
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

/// How far the button that closes is from the edge. Where that edge can be pulled it is not on it.
fn close_from(sizes: theme::Window, pulled: bool) -> f32 {
    if pulled { CLOSE.max(RIM + sizes.tool / 2.0) } else { CLOSE }
}

impl Window {
    /// `None` when the screen has no room for it. `size`: that of the interface, in percent. `own`: the player's window; without one it is maximized, and so it is where the screen
    /// has too little room for another one.
    pub fn new(theme: &Theme, screen: [u32; 2], size: f32, own: Option<&Stand>) -> Option<Self> {
        own.and_then(|own| Self::at(theme, screen, size, Some(own))).or_else(|| Self::at(theme, screen, size, None))
    }

    fn at(theme: &Theme, screen: [u32; 2], size: f32, own: Option<&Stand>) -> Option<Self> {
        if !screen.iter().all(|s| (1..=16384).contains(s)) {
            return None;
        }
        let [w, h] = screen.map(|s| s as f32);
        let (of, sizes, full) = (Scale::new(h, size), theme.window, &theme.place);
        let scale = of.ui();
        let px = |size: f32| (size * scale).round();
        let screen = Rect { x: 0.0, y: 0.0, w, h };
        let most = screen.inside([px(full.margin); 4]);
        let rim = px(if own.is_some() { sizes.band.max(RIM) } else { sizes.band });
        let (header, strip) = (px(sizes.header + sizes.band), px(sizes.strip));
        let count = Layer::ALL.len() as f32 + 3.0;
        let frame = own.map(|_| {
            let tools = close_from(sizes, true) + PIN + sizes.tool + sizes.gap + sizes.tool;
            let title = sizes.strip + END + LEAST_TITLE + GRIP + tools;
            let wide = (title * scale).max(strip + rim + (LEAST * scale).ceil());
            // The buttons of the strip come as close as their pictures allow.
            let step = sizes.icons.max(sizes.centre) + 2.0;
            let high = header + rim + ((count * step + LEAST_TRACK + sizes.knob + 4.0 * END) * scale).ceil();
            let least = [wide.round().min(most.w), high.min(most.h)];
            Frame { screen, scale: of.screen, least, most: [most.w, most.h] }
        });
        let all = frame.zip(own).map_or(most, |(frame, own)| frame.rect(own));
        let [left, right] = if full.strip_right { [rim, strip] } else { [strip, rim] };
        let [top, bottom] = if full.header_below { [rim, header] } else { [header, rim] };
        let map = all.inside([left, top, right, bottom]);

        if map.w < LEAST * scale || map.h < LEAST_HIGH {
            return None;
        }
        // The switches from the top of the strip, the rest from its bottom. Where that is too much for it, the zoom's line gets shorter
        // first, and then the buttons move together.
        let (tool, knob, end) = (px(sizes.tool), px(sizes.knob), px(END));
        let room = map.h - 4.0 * end - knob;
        let most = px(sizes.track);
        let track = (room - count * px(sizes.tool + sizes.gap)).clamp(px(LEAST_TRACK).min(most), most).round();
        let step = ((room - track) / count).floor().min(px(sizes.tool + sizes.gap)).max(1.0);
        let x = (if full.strip_right { map.x + map.w + all.x + all.w } else { all.x + map.x } / 2.0).round();
        let half = (step.min(tool) / 2.0).round();
        let settings = map.y + map.h - end - half;
        let from_line = end + (knob / 2.0).round() + half;
        let track = Rect { x, y: settings - from_line - track, w: 0.0, h: track };
        let centre = track.y - from_line;
        Some(Self {
            scale,
            screen_scale: of.screen,
            all,
            around: if own.is_some() { screen } else { all },
            frame,
            rim,
            map,
            track,
            scan: [x, (centre - step).round()],
            centre: [x, centre],
            settings: [x, settings],
            step,
            gold: theme.colour(Tint::Gold).premultiplied(),
            paper: theme.colour(Tint::Paper).premultiplied(),
            text: theme.colour(Tint::Text).premultiplied(),
            grid: theme.colour(Tint::Grid).premultiplied(),
            sizes,
            ruler: ruler::Style::new(theme, scale),
            note: theme.text.size.tips * scale,
            numbers: theme.text.size.numbers * scale,
            below: full.header_below,
            right: full.strip_right,
        })
    }

    /// Behind the title, in windows like those of the game.
    fn title_bar(&self) -> Rect {
        let px = |size: f32| (size * self.scale).round();
        let (all, band, line, side) = (self.all, px(self.sizes.band), px(5.0), px(2.0));
        let top = if self.below { self.map.y + self.map.h + band } else { all.y } + line;
        Rect {
            x: all.x + side,
            y: top,
            w: all.w - 2.0 * side,
            h: px(self.sizes.header + self.sizes.band) - band - line,
        }
    }

    pub fn reach(&self) -> Reach {
        Reach::Box([self.map.w / 2.0, self.map.h / 2.0])
    }

    /// The middle of the zoom's knob, `share` of the way.
    pub fn knob(&self, share: f32) -> [f32; 2] {
        [self.track.x, self.track.y + self.track.h * (1.0 - share)]
    }

    pub fn knob_size(&self) -> f32 {
        self.sizes.knob * self.scale
    }

    /// How far up the track a place is. Beyond its ends below 0 or above 1.
    pub fn share(&self, y: f32) -> f32 {
        1.0 - (y - self.track.y) / self.track.h
    }

    /// Where the title starts, in the middle of its height, and where it has to end.
    pub fn title(&self) -> ([f32; 2], Rect) {
        let start = [(self.left() + END * self.scale).round(), self.header_middle()];
        let grip = if self.frame.is_some() { GRIP } else { 0.0 };
        let end = self.right_tools()[0] - (self.sizes.tool + grip) * self.scale;
        let y = if self.below { self.map.y + self.map.h } else { self.all.y };
        let h = if self.below { self.all.y + self.all.h - y } else { self.map.y - y };
        (start, Rect { x: start[0], y, w: (end - start[0]).max(0.0), h })
    }

    /// The room for the lists that open from the title, and whether they go up.
    pub fn lists(&self) -> (Rect, bool) {
        let away = (4.0 * self.scale).round();
        let x = self.left();
        let [y, h] = [self.map.y, self.map.h - away];
        (Rect { x, y: if self.below { y + away } else { y }, w: self.all.x + self.all.w - away - x, h }, self.below)
    }

    /// Where the header's part with the way back ends.
    fn left(&self) -> f32 {
        self.all.x + (self.sizes.strip * self.scale).round()
    }

    fn header_middle(&self) -> f32 {
        let middle = (self.sizes.header + 1.0) * self.scale / 2.0;
        (if self.below { self.all.y + self.all.h - middle } else { self.all.y + middle }).round()
    }

    /// The middles of the button that maximizes, of the pin and of the cross that closes, from left to right.
    fn right_tools(&self) -> [f32; 3] {
        let px = |size: f32| (size * self.scale).round();
        let close = self.all.x + self.all.w - px(close_from(self.sizes, self.frame.is_some()));
        let pin = close - px(PIN);
        [pin - px(self.sizes.tool + self.sizes.gap), pin, close]
    }

    /// Where the mouse takes hold of the window, and of which sides. The last one is on top: first all of the header, then the edges, each
    /// with a corner at both of its ends.
    fn grabs(&self) -> impl Iterator<Item = (Edge, Rect)> {
        let (a, rim, end) = (self.all, self.rim, (CORNER * self.scale).round());
        let header = Rect { x: a.x, w: a.w, ..self.title().1 };
        let edges = [(0, -1), (0, 1), (-1, 0), (1, 0)].into_iter().flat_map(move |(x, y): (i8, i8)| {
            let flat = x == 0;
            let line = Rect {
                x: if x == 1 { a.x + a.w - rim } else { a.x },
                y: if y == 1 { a.y + a.h - rim } else { a.y },
                w: if flat { a.w } else { rim },
                h: if flat { rim } else { a.h },
            };
            [-1, 0, 1].map(move |at: i8| {
                let along = |from: f32, size: f32| match at {
                    -1 => (from, end),
                    0 => (from + end, size - 2.0 * end),
                    _ => (from + size - end, end),
                };
                if flat {
                    let (x, w) = along(line.x, line.w);
                    (Edge { x: at, y }, Rect { x, w, ..line })
                } else {
                    let (y, h) = along(line.y, line.h);
                    (Edge { x, y: at }, Rect { y, h, ..line })
                }
            })
        });
        std::iter::once((Edge::default(), header)).chain(edges).filter(|_| self.frame.is_some())
    }

    /// The edges light up where the mouse holds them or could. The mark in the header says that all of it can be moved.
    /// After the title, as its names are no place to take hold of.
    pub fn draw_grabs(&self, p: &mut Pictures, mouse: Option<[f32; 2]>, held: Option<Edge>, hits: &Hits) {
        let over = || {
            let at = mouse.filter(|m| !hits.buttons.iter().any(|b| b.area.has(*m)))?;
            self.grabs().filter(|(_, r)| touched(*r).has(at)).last().map(|(side, _)| side)
        };
        let lit = held.or_else(over);
        if self.frame.is_none() {
            return;
        }
        let px = |size: f32| (size * self.scale).round();
        let bright = if held.is_some() { 1.0 } else { self.sizes.hover };
        self.grabs()
            .skip(1)
            .filter(|(side, _)| lit == Some(*side))
            .for_each(|(_, r)| p.fill(r, faint(self.gold, bright)));
        // An angle in each corner that is not lit.
        let (thin, long) = (px(2.0).max(1.0), px(CORNER) - (self.rim / 2.0).round());
        let r = self.all.grown(-(self.rim / 2.0).round());
        for (x, y) in
            [(-1, -1), (1, -1), (-1, 1), (1, 1)].into_iter().filter(|(x, y)| lit != Some(Edge { x: *x, y: *y }))
        {
            let from = |side: i8, start: f32, size: f32, part: f32| if side < 0 { start } else { start + size - part };
            let gold = faint(self.gold, 0.8);
            let line = Rect { x: from(x, r.x, r.w, long), y: from(y, r.y, r.h, thin), w: long, h: thin };
            p.fill(line, gold);
            // Without the corner itself, as that would get twice the colour.
            let (start, h) = (if y < 0 { r.y + thin } else { r.y + r.h - long }, long - thin);
            p.fill(Rect { x: from(x, r.x, r.w, thin), y: start, w: thin, h }, gold);
        }
        let (_, title) = self.title();
        let x = (title.x + title.w + (px(GRIP) - px(28.0)) / 2.0).round();
        let strong = if lit == Some(Edge::default()) { 1.0 } else { self.sizes.quiet };
        for n in [-1.0, 0.0, 1.0] {
            let y = self.header_middle() + n * px(6.0);
            p.fill(Rect { x, y, w: px(28.0), h: px(2.0).max(1.0) }, faint(self.gold, strong));
        }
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

    /// Leaves of each exit only what can be seen: not what is behind the header, the strip or the ruler.
    pub fn cut(&self, exits: &mut Vec<Button>, view: &View) {
        // First those that have the corners, or what is left could be one of the others.
        let [left, top, right, bottom] = self.ruler.over(self.map, view).strips();
        exits.retain_mut(|exit| {
            let whole = exit.area.rect();
            let mut seen = whole.and(self.map);
            for over in [top, bottom, left, right] {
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
        let over = self.ruler.over(self.map, view).strips();
        Area::of(self.map).has(at) && !over.into_iter().any(|r| r.w > 0.0 && r.h > 0.0 && Area::of(r).has(at))
    }

    /// The window around the map with all its controls.
    pub fn draw(&self, list: &mut DrawList, sheet: &Sheet, content: &Content, hits: &mut Hits) {
        let (s, all, map, full) = (self.scale, self.all, self.map, content.full);
        hits.holds.push((Hold::Map, Area::of(map)));
        hits.holds.extend(self.grabs().map(|(side, r)| (Hold::Frame(side), touched(r))));
        hits.ours = Some(touched(all));
        hits.full = full.keys();

        // The border in four pieces around the map, as nobody would see what is under that.
        let (right, bottom) = (map.x + map.w, map.y + map.h);
        for clip in around(all, map) {
            Pictures { list, clip, sheet }.window(Icon::Panel, all, WHITE);
        }
        let p = Pictures { list, clip: all, sheet };
        let mouse = content.mouse.filter(|_| !full.holding() && content.held.is_none());
        let tool = self.sizes.tool * s;
        let mut c = Controls { p, sizes: &self.sizes, tool, high: tool, mouse, hits, tip: None };

        let line = self.line();
        let band = (self.sizes.band * s).round();
        let y = if self.below { bottom + band - line } else { map.y - band };
        c.p.title_ground(self.title_bar());
        c.p.fill(Rect { x: all.x + line, y, w: all.w - 2.0 * line, h: line }, self.gold);
        let thin = line.min((s).round().max(1.0));
        let quiet = faint(self.gold, self.sizes.rule);
        c.p.fill(Rect { x: if self.right { right } else { map.x - thin }, y: map.y, w: thin, h: map.h }, quiet);

        let middle = self.header_middle();
        let [size, pin, close] = self.right_tools();
        let left = self.left();
        let back = (all.x + left) / 2.0;
        for x in [left, (pin + close) / 2.0] {
            let half = (13.0 * s).round();
            c.p.fill(Rect { x: x.round(), y: middle - half, w: thin, h: 2.0 * half }, quiet);
        }
        c.tool(Icon::Back, [back.round(), middle], full.can_go_back().then_some(Action::Back), false, Word::Back);
        let word = if full.pinned() { Word::Unpin } else { Word::Pin };
        c.tool(Icon::Pin, [pin, middle], Some(Action::TogglePin), full.pinned(), word);
        let (icon, word) =
            if self.frame.is_some() { (Icon::Maximize, Word::Maximize) } else { (Icon::Restore, Word::Restore) };
        c.tool(icon, [size, middle], Some(Action::ToggleMaximized), false, word);
        c.tool(Icon::Close, [close, middle], Some(Action::CloseFull), false, Word::Close);

        // In a strip without room they are close to each other.
        c.high = tool.min(self.step);
        self.layers(&mut c, content, thin);
        self.controls(&mut c, full);
        self.scan(&mut c, content.scan);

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
            note(&mut c.p, bottom - 60.0 * s, full.message());
        }
        self.tip(&mut c);
    }

    /// Where the middle of a layer's switch is, by its number, and that of the line below it.
    fn switch(&self, n: usize) -> ([f32; 2], f32) {
        let px = |size: f32| (size * self.scale).round();
        let half = (self.step.min(px(self.sizes.tool)) / 2.0).round();
        let y = (self.map.y + px(END) + half + n as f32 * self.step).round();
        ([self.track.x, y], y + (self.step / 2.0).round())
    }

    /// The thickness of the gold lines. 0 is none.
    fn line(&self) -> f32 {
        if self.sizes.line > 0.0 { (self.sizes.line * self.scale).max(1.0).round() } else { 0.0 }
    }

    /// A switch for each layer, one below the other from the top of the strip, with a thin line between two.
    fn layers(&self, c: &mut Controls, content: &Content, thin: f32) {
        for (n, layer) in Layer::on_map(content.route).enumerate() {
            let ([icon, _], word, (middle, below)) = (Icon::of_layer(layer), Word::of_layer(layer), self.switch(n));
            let on = content.layers.has(layer);
            c.tool(icon, middle, Some(Action::ToggleLayer(ViewKind::Full, layer)), on, word);
            let half = (13.0 * self.scale).round();
            let line = Rect { x: middle[0] - half, y: below, w: 2.0 * half, h: thin };
            c.p.fill(line, faint(self.gold, self.sizes.rule));
        }
    }

    /// Back to the player, the zoom and the settings.
    fn controls(&self, c: &mut Controls, full: &Full) {
        let (s, track) = (self.scale, self.track);
        c.tool(Icon::Centre, self.centre, full.can_centre().then_some(Action::Centre), false, Word::Centre);
        c.tool(Icon::Gear, self.settings, Some(Action::Settings), false, Word::Settings);

        let half = (self.knob_size() / 2.0).round();
        let [w, h] = [c.tool, track.h + 2.0 * half];
        let area = Area::of(Rect { x: track.x - w / 2.0, y: track.y - half, w, h });
        c.hits.holds.push((Hold::Zoom, area));
        // That of the game is a broad one.
        let wide = if c.p.sheet.game.is_some() { 2.0 * (5.0 * s).round() } else { self.line() };
        let at = Rect { x: track.x - (wide / 2.0).round(), w: wide, ..track };
        let knob = self.knob(full.zoom_share());
        c.p.fill(at, faint(self.gold, 0.55));
        c.p.fill(Rect { y: knob[1], h: track.y + track.h - knob[1], ..at }, self.gold);
        c.p.icon(Icon::Knob, knob, TAU / 4.0, WHITE);
    }

    /// The button for a widescan. While it rests, a line that gets shorter goes around it, with the seconds inside.
    fn scan(&self, c: &mut Controls, scan: Ready) {
        let (s, middle) = (self.scale, self.scan);
        let Ready::Rests(left) = scan else {
            let word = if scan == Ready::Yes { Word::Scan } else { Word::NoScan };
            let does = (scan == Ready::Yes).then_some(Action::Scan);
            if does.is_none() {
                c.name(middle, word);
            }
            return c.tool(Icon::Scan, middle, does, false, word);
        };
        let share = left / REST as f32;
        c.p.arc(middle, c.tool / 2.0 - 3.0 * s, 2.5 * s, [TAU * (1.0 - share), TAU], self.gold, None);
        c.p.number(left.ceil() as u8, middle, self.numbers, self.text);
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

/// The mouse is in whole pixels. This takes the first of them at each side and not the one after the last, so that a window at the
/// edge of the screen can be clicked there.
fn touched(r: Rect) -> Area {
    Area::of(r.moved([-1.0 / 16.0; 2]))
}

/// Draws buttons and notes where they are.
struct Controls<'a> {
    p: Pictures<'a>,
    sizes: &'a theme::Window,
    /// The size of a button, and how much of its height can be clicked.
    tool: f32,
    high: f32,
    mouse: Option<[f32; 2]>,
    hits: &'a mut Hits,
    /// What the button under the mouse is called, and its middle.
    tip: Option<(Word, [f32; 2])>,
}

impl Controls<'_> {
    /// Says what this one is called while the mouse is on it, though it does nothing now.
    fn name(&mut self, middle: [f32; 2], name: Word) {
        let area = self.area(middle);
        if self.over(area) {
            self.tip = Some((name, middle));
        }
        self.hits.buttons.push(Button { does: Action::Nothing, area });
    }

    fn area(&self, middle: [f32; 2]) -> Area {
        Area { middle, half: [self.tool / 2.0, self.high / 2.0], round: false }
    }

    fn over(&self, area: Area) -> bool {
        self.mouse.is_some_and(|m| area.has(m))
    }

    /// A button of the header or the strip; paler and dead when it does nothing now. A switch that is
    /// off is paler too.
    fn tool(&mut self, icon: Icon, middle: [f32; 2], does: Option<Action>, on: bool, name: Word) {
        let area = self.area(middle);
        let over = does.is_some() && self.over(area);
        if on || over {
            self.p.icon(Icon::Chosen, middle, 0.0, faint(WHITE, if on { 1.0 } else { self.sizes.hover }));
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
        Window::new(&Theme::ours(Widget::Fullmap), screen, 100.0, None)
    }

    /// In the strip no button and no part of the zoom lies on another one or outside.
    fn fits(w: &Window) {
        let (tool, knob) = ((w.sizes.tool * w.scale).min(w.step), w.knob_size());
        let mut parts: Vec<_> = (0..Layer::ALL.len()).map(|n| (w.switch(n).0[1], tool)).collect();
        parts.extend([(w.scan[1], tool), (w.centre[1], tool)]);
        parts.push((w.track.y + w.track.h / 2.0, w.track.h + knob));
        parts.push((w.settings[1], tool));
        let mut last = w.map.y;
        for (middle, high) in parts {
            assert!(middle - high / 2.0 >= last - 1.5, "{middle} {high} is above {last}");
            last = middle + high / 2.0;
        }
        assert!(last <= w.map.y + w.map.h);
        for x in [w.scan[0], w.centre[0], w.settings[0], w.track.x, w.switch(0).0[0]] {
            assert!(x > w.all.x && x < w.all.x + w.all.w && !(w.map.x..w.map.x + w.map.w).contains(&x));
        }
    }

    #[test]
    fn a_strip_without_room_shortens_the_zoom_and_then_moves_the_buttons() {
        let mut theme = Theme::ours(Widget::Fullmap);
        theme.window.track = 400.0;
        let w = Window::new(&theme, [1280, 720], 100.0, None).unwrap();
        fits(&w);
        assert!(w.track.h < 390.0 * w.scale && w.step == (49.0 * w.scale).round(), "{} {}", w.track.h, w.step);
        (theme.window.tool, theme.window.gap) = (100.0, 40.0);
        for screen in [[1280, 720], [1920, 1080], [400, 200]] {
            let w = Window::new(&theme, screen, 100.0, None).unwrap();
            fits(&w);
            assert!((w.track.h - LEAST_TRACK * w.scale).abs() <= 1.0 && w.step < 100.0 * w.scale);
        }
    }

    #[test]
    fn the_knob_goes_up_to_come_closer() {
        let w = window([1920, 1080]).unwrap();
        for share in [0.0, 0.25, 1.0] {
            assert!((w.share(w.knob(share)[1]) - share).abs() < 1e-5);
        }
        assert!(w.knob(1.0)[1] < w.knob(0.0)[1] && w.share(-9e9) > 1.0 && w.share(9e9) < 0.0);
    }

    #[test]
    fn every_part_is_inside_the_one_around_it_at_any_size() {
        for screen in [[1920, 1080], [640, 480], [1024, 768], [3440, 1440], [5120, 1440], [3840, 2160], [1080, 1920]] {
            let w = window(screen).unwrap();
            let screen = Rect { x: 0.0, y: 0.0, w: screen[0] as f32, h: screen[1] as f32 };
            for (part, around) in [(w.all, screen), (w.map, w.all), (w.lists().0, w.all)] {
                assert!(part.w > 0.0 && part.and(around) == part, "{part:?} in {around:?}");
            }
            assert!(w.title().1.w > 100.0 * w.scale);
            // Nothing of the strip gives way.
            assert!((w.track.h - 122.0 * w.scale).abs() <= 1.0 && (w.step - 49.0 * w.scale).abs() <= 1.0);
            fits(&w);
        }
        for none in [[0, 0], [1080, 0], [16384, 1], [100, 100], [500, 1080], [u32::MAX, 1080]] {
            assert!(window(none).is_none(), "{none:?}");
        }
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
        for (below, right) in [(true, false), (false, true), (true, true)] {
            let mut theme = Theme::ours(Widget::Fullmap);
            theme.place.header_below = below;
            theme.place.strip_right = right;
            let w = Window::new(&theme, [1920, 1080], 100.0, None).unwrap();
            assert_eq!([w.map.w, w.map.h], [usual.map.w, usual.map.h]);
            fits(&w);
            let (lists, up) = w.lists();
            assert!(up == below && lists.and(w.map).h == lists.h && lists.and(w.all) == lists);
            let ([x, y], clip) = w.title();
            assert!(clip.and(w.map).h == 0.0 && y > clip.y && y < clip.y + clip.h && x < 300.0);
            let (map, bar) = (w.map, w.title_bar());
            assert!(bar.and(w.all) == bar && bar.and(map).h == 0.0 && bar.h == usual.title_bar().h && bar.h > 40.0);
            assert!((bar.y..bar.y + bar.h).contains(&w.header_middle()));
            assert_eq!([w.header_middle() > map.y, w.track.x > map.x], [below, right]);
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
            }
            exits.first().map(|e| [e.area.half[0], e.area.half[1]])
        };
        let m = w.map.inside(w.ruler.widths);
        assert_eq!(cut(900.0, 500.0), Some([60.0, 14.0]), "all of it shows");
        assert_eq!(cut(m.x, 500.0), Some([30.0, 14.0]), "half behind the ruler");
        assert_eq!(cut(900.0, m.y - 7.0), Some([60.0, 3.5]), "most of it behind the ruler");
        assert_eq!(cut(900.0, m.y - 14.0), None);
        assert_eq!(cut(m.x - 40.0, m.y - 6.0), Some([10.0, 4.0]), "a corner of it");
        assert_eq!(cut(900.0, w.map.y - 7.0), None, "behind the header and the ruler");
        assert_eq!(cut(m.x - 61.0, 500.0), None);
    }
}
