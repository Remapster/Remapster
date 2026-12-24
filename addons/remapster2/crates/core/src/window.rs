//! The window of the full map: where its parts are on a screen of one size, how they look, and what can be clicked.
use crate::{
    draw::{Argb, DrawList, Rect, WHITE},
    full::Full,
    input::{Area, Button, Hits},
    pack::Zone,
    sheet::{BAR, DIGITS_SIZE, DISC, Icon, KNOB, Pictures, Sheet, TOOL, WORDS_SIZE, Word, faint},
    skin::Skin,
    state::{Action, Hold, Layer, Layers, ViewKind},
    tiles::Reach,
    view::View,
    work::MapId,
    zones::GRID,
};

// Sizes on a screen 1080 high.
/// From the screen's edges.
const MARGIN: f32 = 43.0;
const HEADER: f32 = 50.0;
const STRIP: f32 = 62.0;
/// The dark band between the border's line and the map.
const BAND: f32 = 6.0;
/// From the map's edges to what lies on it.
const INSET: f32 = 20.0;
const TRACK: f32 = 122.0;
/// Between the track and the middles of minus and plus.
const BESIDE: f32 = 24.0;
/// The map's part needs this width for the controls on it, on a screen 1080 high. Every screen that the game knows gives it more.
const LEAST: f32 = 420.0;
/// And this height, in pixels of any screen.
const LEAST_HIGH: f32 = 100.0;
/// Between two switches of layers.
const SWITCH_GAP: f32 = 7.0;
/// The first line of the grid and the width of its lines, in map units.
const GRID_START: f32 = 16.0;
const GRID_CELL: f32 = 32.0;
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
    /// What lies on the map: under the button back to the player, and under the zoom.
    disc: Rect,
    bar: Rect,
    gold: Argb,
    paper: Argb,
    grid: Argb,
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
}

impl Window {
    /// `None` when the screen has no room for it.
    pub fn new(skin: &Skin, screen: [u32; 2]) -> Option<Self> {
        if !screen.iter().all(|s| (1..=16384).contains(s)) {
            return None;
        }
        let [w, h] = screen.map(|s| s as f32);
        let scale = h / 1080.0;
        let px = |size: f32| (size * scale).round();
        let all = inside(Rect { x: 0.0, y: 0.0, w, h }, [px(MARGIN); 4]);
        let map = inside(all, [px(STRIP), px(HEADER + BAND), px(BAND), px(BAND)]);
        if map.w < LEAST * scale || map.h < LEAST_HIGH {
            return None;
        }
        let (right, bottom) = (map.x + map.w - px(INSET), map.y + map.h - px(INSET));
        let (disc, bar) = (px(DISC), [px(TRACK + 2.0 * (BESIDE + BAR / 2.0)), px(BAR)]);
        let middle = bottom - (disc / 2.0).round();
        let bar = Rect { x: right - bar[0], y: middle - (bar[1] / 2.0).round(), w: bar[0], h: bar[1] };
        let gap = px(14.0);
        Some(Self {
            scale,
            all,
            map,
            track: Rect {
                x: bar.x + px(BAR / 2.0 + BESIDE),
                y: middle,
                w: bar.w - 2.0 * px(BAR / 2.0 + BESIDE),
                h: 0.0,
            },
            disc: Rect { x: bar.x - gap - disc, y: bottom - disc, w: disc, h: disc },
            bar,
            gold: skin.colours.gold.premultiplied(),
            paper: skin.colours.paper.premultiplied(),
            grid: skin.colours.grid(),
        })
    }

    pub fn reach(&self) -> Reach {
        Reach::Box([self.map.w / 2.0, self.map.h / 2.0])
    }

    /// The middle of the zoom's knob, `share` of the way.
    pub fn knob(&self, share: f32) -> [f32; 2] {
        [self.track.x + self.track.w * share, self.track.y]
    }

    pub fn knob_size(&self) -> f32 {
        KNOB * self.scale
    }

    /// How far along the track a place is. Beyond its ends below 0 or above 1.
    pub fn share(&self, x: f32) -> f32 {
        (x - self.track.x) / self.track.w
    }

    /// Where the names start, on their base line, and where they have to end.
    pub fn title(&self) -> ([f32; 2], Rect) {
        let start = [self.map.x + 26.0 * self.scale, self.header_middle() + 11.0 * self.scale];
        let end = self.right_tools()[0] - TOOL * self.scale;
        (start, Rect { x: start[0], y: self.all.y, w: (end - start[0]).max(0.0), h: self.map.y - self.all.y })
    }

    fn header_middle(&self) -> f32 {
        (self.all.y + (HEADER + 1.0) * self.scale / 2.0).round()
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

    /// The map's grid goes on to the window's edges, so that nobody sees where the map ends.
    pub fn grid(&self, p: &mut Pictures, view: &View) {
        let (m, last) = (self.map, GRID_START + GRID_CELL * GRID as f32);
        let ([left, top], [right, bottom]) = (view.place([GRID_START; 2]), view.place([last; 2]));
        let (width, cell) = (GRID_LINE * view.pixels_per_unit, GRID_CELL * view.pixels_per_unit);
        for (upright, from, to, first, start, end) in [
            (true, m.x, m.x + m.w, left, [m.y, top], [bottom, m.y + m.h]),
            (false, m.y, m.y + m.h, top, [m.x, left], [right, m.x + m.w]),
        ] {
            let lines = |at: f32| ((at - first) / cell).ceil() as i32;
            for n in lines(from)..=lines(to) {
                let at = first + n as f32 * cell;
                if (0..=GRID as i32).contains(&n) {
                    // The map has the middle of this one.
                    p.line(at, width, start, upright, self.grid);
                    p.line(at, width, end, upright, self.grid);
                } else {
                    p.line(at, width, [start[0], end[1]], upright, self.grid);
                }
            }
        }
    }

    pub fn shade(&self, p: &mut Pictures) {
        p.stretch(Icon::Shade, self.map, true, WHITE);
    }

    /// Leaves of each exit only what can be seen: not what is behind the header, the strip or the controls on the map.
    pub fn cut(&self, exits: &mut Vec<Button>) {
        exits.retain_mut(|exit| {
            let whole = rect(exit.area);
            let mut seen = whole.and(self.map);
            for over in [self.disc, self.bar] {
                seen = without(seen, over);
            }
            if seen != whole {
                exit.area = area(seen);
            }
            seen.w > 0.0 && seen.h > 0.0
        });
    }

    /// Whether something small there could show on the map, at least a part of it.
    pub fn near_map(&self, at: [f32; 2]) -> bool {
        let [x, y] = [at[0] - self.map.middle()[0], at[1] - self.map.middle()[1]].map(f32::abs);
        x < self.map.w / 2.0 + TOOL * self.scale && y < self.map.h / 2.0 + TOOL * self.scale
    }

    /// Whether nothing of the window lies over the map here.
    pub fn open_map(&self, at: [f32; 2]) -> bool {
        area(self.map).has(at) && !area(self.disc).has(at) && !area(self.bar).has(at)
    }

    /// The window around the map with all its controls.
    pub fn draw(&self, list: &mut DrawList, sheet: &Sheet, content: &Content, hits: &mut Hits) {
        let (s, all, map, full) = (self.scale, self.all, self.map, content.full);
        hits.holds.push((Hold::Map, area(map)));
        hits.ours = Some(area(all));
        hits.full = full.keys();

        // The border in four pieces around the map, as nobody would see what is under that.
        let (right, bottom) = (map.x + map.w, map.y + map.h);
        for clip in [
            Rect { h: map.y - all.y, ..all },
            Rect { y: bottom, h: all.y + all.h - bottom, ..all },
            Rect { x: all.x, y: map.y, w: map.x - all.x, h: map.h },
            Rect { x: right, y: map.y, w: all.x + all.w - right, h: map.h },
        ] {
            Pictures { list, clip, sheet }.stretch(Icon::Panel, all, false, WHITE);
        }
        let p = Pictures { list, clip: all, sheet };
        let mouse = content.mouse.filter(|_| !full.holding());
        let mut c = Controls { p, tool: TOOL * s, mouse, hits, tip: None };

        let line = (1.5 * s).max(1.0).round();
        let y = map.y - (BAND * s).round();
        c.p.fill(Rect { x: all.x + line, y, w: all.w - 2.0 * line, h: line }, self.gold);
        let thin = line.min((s).round().max(1.0));
        c.p.fill(Rect { x: map.x - thin, y: map.y, w: thin, h: map.h }, faint(self.gold, 0.5));

        let middle = self.header_middle();
        let [pin, close] = self.right_tools();
        let back = (all.x + map.x) / 2.0;
        for x in [map.x, (pin + close) / 2.0] {
            let half = (13.0 * s).round();
            c.p.fill(Rect { x: x.round(), y: middle - half, w: thin, h: 2.0 * half }, faint(self.gold, 0.5));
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

        let note = |p: &mut Pictures, y: f32, share: f32| {
            let half = [p.width(Word::NoMap) / 2.0 + 18.0 * s, 20.0 * s].map(f32::round);
            let at = [map.middle()[0].round(), y.round()];
            p.stretch(Icon::Tip, rect(Area { middle: at, half, round: false }), false, faint(WHITE, share));
            p.word(Word::NoMap, at, WORDS_SIZE * s, faint(WHITE, share));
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
        let (x, step) = (((self.all.x + self.map.x) / 2.0).round(), px(TOOL + SWITCH_GAP));
        let y = self.map.y + px(8.0 + TOOL / 2.0) + n as f32 * step;
        ([x, y], y + (step / 2.0).round())
    }

    /// A switch for each layer, one below the other from the top of the strip, with a thin line between two.
    fn layers(&self, c: &mut Controls, layers: Layers, thin: f32) {
        for (n, layer) in Layer::ALL.into_iter().enumerate() {
            let ((icon, word), (middle, below)) = (Icon::of_layer(layer), self.switch(n));
            let on = layers.has(layer);
            c.tool(icon, middle, Some(Action::ToggleLayer(ViewKind::Full, layer)), on, word);
            let half = (13.0 * self.scale).round();
            let line = Rect { x: middle[0] - half, y: below, w: 2.0 * half, h: thin };
            c.p.fill(line, faint(self.gold, 0.5));
        }
    }

    /// The game's own numbers of the zone's maps, one below the other at the end of the strip.
    fn floors(&self, c: &mut Controls, zone: u16, floors: &Zone, content: &Content) {
        let (count, s) = (floors.maps.len() as f32, self.scale);
        if count < 2.0 {
            return;
        }
        let end = self.map.y + self.map.h - (10.0 * s).round();
        let start = self.switch(Layer::ALL.len() - 1).1 + (5.0 * s).round();
        let step = (c.tool + 5.0 * s).min((end - start) / count);
        let x = ((self.all.x + self.map.x) / 2.0).round();
        for (n, map) in floors.maps.keys().enumerate() {
            let id = MapId { zone, map: *map };
            let middle = [x, (end - (count - n as f32 - 0.5) * step).round()];
            let area = Area { middle, half: [c.tool / 2.0, step / 2.0], round: false };
            let chosen = content.map == Some(id);
            c.p.icon(if chosen { Icon::Chosen } else { Icon::Floor }, middle, 0.0, WHITE);
            if !chosen {
                if c.over(area) {
                    c.p.icon(Icon::Chosen, middle, 0.0, faint(WHITE, 0.6));
                }
                c.hits.buttons.push(Button { does: Action::Go(id), area });
            }
            c.p.number(*map, middle, DIGITS_SIZE * s);
            if content.home == Some(id) {
                let corner = [middle[0] + 18.0 * s, middle[1] - 16.0 * s];
                c.p.icon(Icon::Here, corner, 0.0, WHITE);
            }
        }
    }

    /// Back to the player, and the zoom.
    fn controls(&self, c: &mut Controls, full: &Full) {
        let (s, bar, y) = (self.scale, self.bar, self.track.y);
        c.p.stretch(Icon::Disc, self.disc, false, WHITE);
        let centre = full.can_centre().then_some(Action::Centre);
        c.tool(Icon::Centre, self.disc.middle().map(f32::round), centre, false, Word::Centre);

        c.p.stretch(Icon::Bar, bar, false, WHITE);
        c.hits.holds.push((Hold::Zoom, area(bar)));
        let end = ((BAR / 2.0 + 1.0) * s).round();
        for (icon, x, does) in
            [(Icon::Minus, bar.x + end, Action::ZoomOut), (Icon::Plus, bar.x + bar.w - end, Action::ZoomIn)]
        {
            let area = Area { middle: [x, y], half: [end, bar.h / 2.0], round: false };
            c.p.icon(icon, [x, y], 0.0, faint(WHITE, if c.over(area) { 1.0 } else { 0.8 }));
            c.hits.buttons.push(Button { does, area });
        }
        let line = (1.5 * s).max(1.0).round();
        let at = Rect { x: self.track.x, y: y - (line / 2.0).round(), w: self.track.w, h: line };
        let knob = self.knob(full.zoom_share());
        c.p.fill(at, faint(self.gold, 0.55));
        c.p.fill(Rect { w: knob[0] - at.x, ..at }, self.gold);
        c.p.icon(Icon::Knob, knob, 0.0, WHITE);
    }

    /// Beside the button under the mouse, last of all, so that it lies on everything.
    fn tip(&self, c: &mut Controls) {
        let Some((word, button)) = c.tip else { return };
        let (s, all) = (self.scale, self.all);
        let half = [c.p.width(word) / 2.0 + 11.0 * s, 15.0 * s].map(f32::round);
        let away = c.tool / 2.0 + half[1] + 5.0 * s;
        let y = if button[1] < self.map.y { button[1] + away } else { button[1] - away };
        let edge = half[0] + 8.0 * s;
        let mut middle = [button[0].clamp(all.x + edge, all.x + all.w - edge), y].map(f32::round);
        if button[0] < self.map.x && button[1] > self.map.y {
            // Beside the strip, as there is another button above.
            middle = [button[0] + c.tool / 2.0 + 14.0 * s + half[0], button[1]].map(f32::round);
        }
        c.p.stretch(Icon::Tip, rect(Area { middle, half, round: false }), false, WHITE);
        c.p.word(word, middle, WORDS_SIZE * s, WHITE);
    }
}

/// Draws buttons and notes where they are.
struct Controls<'a> {
    p: Pictures<'a>,
    tool: f32,
    mouse: Option<[f32; 2]>,
    hits: &'a mut Hits,
    /// What the button under the mouse is called, and its middle.
    tip: Option<(Word, [f32; 2])>,
}

impl Controls<'_> {
    fn over(&self, area: Area) -> bool {
        self.mouse.is_some_and(|m| area.has(m))
    }

    /// A button of the header, the one back to the player or a switch; paler and dead when it does nothing now. A switch that is
    /// off is paler too.
    fn tool(&mut self, icon: Icon, middle: [f32; 2], does: Option<Action>, on: bool, name: Word) {
        let area = Area { middle, half: [self.tool / 2.0; 2], round: false };
        let over = does.is_some() && self.over(area);
        if on || over {
            let around = if icon == Icon::Centre { Icon::Ring } else { Icon::Chosen };
            self.p.icon(around, middle, 0.0, faint(WHITE, if on { 1.0 } else { 0.6 }));
        }
        let off = matches!(does, Some(Action::ToggleLayer(..))) && !on;
        self.p.icon(icon, middle, 0.0, faint(WHITE, if does.is_some() && !off { 1.0 } else { 0.45 }));
        if over {
            self.tip = Some((name, middle));
        }
        self.hits.buttons.extend(does.map(|does| Button { does, area }));
    }
}

fn area(r: Rect) -> Area {
    Area { middle: r.middle(), half: [r.w / 2.0, r.h / 2.0], round: false }
}

fn rect(a: Area) -> Rect {
    let [x, y] = [0, 1].map(|i| a.middle[i] - a.half[i]);
    Rect { x, y, w: 2.0 * a.half[0], h: 2.0 * a.half[1] }
}

/// What is left inside these distances from the left, top, right and bottom.
fn inside(r: Rect, [left, top, right, bottom]: [f32; 4]) -> Rect {
    Rect { x: r.x + left, y: r.y + top, w: (r.w - left - right).max(0.0), h: (r.h - top - bottom).max(0.0) }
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

    const SKIN: &str = include_str!("../../../data/skin.toml");

    fn window(screen: [u32; 2]) -> Option<Window> {
        Window::new(&Skin::parse(SKIN).unwrap(), screen)
    }

    #[test]
    fn every_part_is_inside_the_one_around_it_at_any_size() {
        for screen in [[1920, 1080], [640, 480], [1024, 768], [3440, 1440], [5120, 1440], [3840, 2160], [1080, 1920]] {
            let w = window(screen).unwrap();
            let screen = Rect { x: 0.0, y: 0.0, w: screen[0] as f32, h: screen[1] as f32 };
            for (part, around) in [(w.all, screen), (w.map, w.all), (w.disc, w.map), (w.bar, w.map), (w.track, w.bar)] {
                assert!(part.w > 0.0 && part.and(around) == part, "{part:?} in {around:?}");
            }
            assert!(w.disc.x + w.disc.w < w.bar.x && w.title().1.w > 100.0 * w.scale);
        }
        for none in [[0, 0], [1080, 0], [16384, 1], [100, 100], [500, 1080], [u32::MAX, 1080]] {
            assert!(window(none).is_none(), "{none:?}");
        }
    }

    #[test]
    fn an_exit_can_be_clicked_only_where_it_shows() {
        let w = window([1920, 1080]).unwrap();
        let cut = |x: f32, y: f32| {
            let exit = Area { middle: [x, y], half: [60.0, 14.0], round: false };
            let mut exits = vec![Button { does: Action::GoZone(1), area: exit }];
            w.cut(&mut exits);
            for exit in &exits {
                let r = rect(exit.area);
                assert!(r.and(w.map) == r, "{r:?} is behind the window");
                assert!([w.disc, w.bar].iter().all(|over| r.and(*over).w * r.and(*over).h == 0.0), "{r:?}");
            }
            exits.first().map(|e| [e.area.half[0], e.area.half[1]])
        };
        let (m, bar) = (w.map, w.bar);
        assert_eq!(cut(900.0, 500.0), Some([60.0, 14.0]), "all of it shows");
        assert_eq!(cut(m.x, 500.0), Some([30.0, 14.0]), "half behind the strip");
        assert_eq!(cut(900.0, m.y - 7.0), Some([60.0, 3.5]), "most of it behind the header");
        assert_eq!(cut(900.0, m.y - 14.0), None);
        assert_eq!(cut(m.x - 61.0, 500.0), None);
        assert_eq!(cut(bar.x + 100.0, bar.y + 17.0), None, "under the zoom");
        assert_eq!(cut(bar.x + 100.0, bar.y - 4.0), Some([60.0, 9.0]), "the part above the zoom");
    }
}
