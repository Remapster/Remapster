//! The edit mode: the minimap and the compass are moved by dragging them, resized at their corners, and what sits on the minimap goes
//! where it is dragged to.
//! It only works out new settings; the core applies them, so all that a file can say and all that the mouse can do is the same.
use crate::{
    compass::Strip,
    draw::{Rect, WHITE, length},
    input::{Area, Button, Hits},
    minimap::{Layout, even},
    panel::around,
    parts::{EDGES, Edge, HEIGHTS, Place, SIZES, WIDTHS},
    settings::{Choice, Settings, Stand},
    sheet::{Icon, Pictures},
    state::{Action, Hold},
    theme::Theme,
    widget::Widget,
    words::Word,
};
use std::ops::RangeInclusive;

/// On a screen 1080 high: how near something has to come to a line to jump to it.
const SNAP: f32 = 10.0;
/// What is on the rim goes around it in steps of this many degrees.
const STEP: usize = 5;
/// Between the map with what sits on it and the outline of the edit mode.
const OUTSIDE: f32 = 4.0;
/// The same for the compass, which is so low that the corners would lie on each other.
const BESIDE: f32 = 10.0;
/// The outline does not go farther out than this for something that sits far away.
const FARTHEST: f32 = 60.0;

pub struct Edit {
    /// As they were when it began.
    before: Settings,
    /// Shows also while it is switched off: the edit mode began in its tab of the settings.
    pub of: Option<Widget>,
    held: Option<Held>,
}

/// What shows, and so can be changed.
#[derive(Clone, Copy)]
pub struct Desk<'a> {
    pub minimap: Option<&'a Layout>,
    pub compass: Option<&'a Strip>,
}

/// One of the two, or the window of the full map, as far as moving it goes.
#[derive(Clone, Copy)]
pub struct Body {
    pub view: Rect,
    pub screen: Rect,
    pub scale: f32,
    pub screen_scale: f32,
    /// How far its border goes beyond it.
    pub around: f32,
}

impl Desk<'_> {
    fn body(&self, widget: Widget) -> Option<Body> {
        match widget {
            Widget::Minimap => self.minimap.map(Body::of),
            Widget::Compass => self.compass.map(|s| {
                let Strip { all, screen, scale, screen_scale, .. } = *s;
                Body { view: all, screen, scale, screen_scale, around: 0.0 }
            }),
            Widget::Fullmap => None,
        }
    }
}

impl Body {
    fn of(l: &Layout) -> Self {
        Self { view: l.view, screen: l.screen, scale: l.scale, screen_scale: l.screen_scale, around: l.around() }
    }
}

struct Held {
    hold: Hold,
    from: [f32; 2],
    /// The snapshot from before the press: where it says the mouse is does not count.
    number: u32,
    /// The widget as it was.
    view: Rect,
    /// The middle of the part.
    middle: [f32; 2],
}

/// Where the corner is that is to the right or not, and below or not.
fn corner(r: Rect, right: bool, below: bool) -> [f32; 2] {
    [r.x + if right { r.w } else { 0.0 }, r.y + if below { r.h } else { 0.0 }]
}

const CORNERS: [(bool, bool); 4] = [(false, false), (true, false), (true, true), (false, true)];

impl Edit {
    pub fn new(before: Settings, of: Option<Widget>) -> Self {
        Self { before, of, held: None }
    }

    pub fn holding(&self) -> bool {
        self.held.is_some()
    }

    pub fn hold(&mut self, hold: Hold, at: [f32; 2], desk: Desk, number: u32) {
        let what = match hold {
            Hold::Move(widget) | Hold::Corner(widget, ..) => desk.body(widget).map(|b| (b.view, b.view.middle())),
            Hold::Part(part) => {
                desk.minimap.and_then(|l| Some((l.view, l.items.iter().find(|i| i.part == part)?.middle)))
            }
            Hold::Map | Hold::Zoom | Hold::Pin | Hold::List | Hold::Frame(_) => None,
        };
        let held = what.map(|(view, middle)| Held { hold, from: at, number, view, middle });
        self.held = held.filter(|_| at.iter().all(|v| v.is_finite()));
    }

    pub fn drop(&mut self) {
        self.held = None;
    }

    /// Gives back what this mode can change.
    pub fn undo(&self, own: &mut Settings) {
        (own.stands, own.buttons) = (self.before.stands, self.before.buttons.clone());
    }

    /// The mouse is here: changes the settings for what shows and the minimap's theme `of`, and says whether it did. `number`: of the
    /// snapshot that says so, if one does.
    pub fn drag(&self, at: [f32; 2], number: Option<u32>, desk: Desk, of: Choice, own: &mut Settings) -> bool {
        let Some(held) = self.held.as_ref().filter(|h| number != Some(h.number)) else { return false };
        if !at.iter().all(|v| v.is_finite()) {
            return false;
        }
        let (by, old) = ([at[0] - held.from[0], at[1] - held.from[1]], own.clone());
        match held.hold {
            Hold::Move(widget) => {
                let Some(body) = desk.body(widget) else { return false };
                own.stands[widget].place = Some(placed(moved(held.view, by, &body), &body));
            }
            Hold::Corner(widget, right, below) => {
                let Some(body) = desk.body(widget) else { return false };
                let units = |pixels: f32, sizes: &RangeInclusive<f32>| {
                    Some((pixels / body.scale).round().clamp(*sizes.start(), *sizes.end()))
                };
                own.stands[widget] = if widget == Widget::Compass {
                    let view = pulled(held.view, by, right, below, &body);
                    let (size, high) = (units(view.w, &WIDTHS), units(view.h, &HEIGHTS));
                    Stand { place: Some(placed(view, &body)), size, high }
                } else {
                    let view = resized(held.view, by, right, below, &body);
                    Stand { place: Some(placed(view, &body)), size: units(view.w, &SIZES), high: None }
                };
            }
            Hold::Part(part) => {
                let Some(layout) = desk.minimap else { return false };
                let Some(item) = layout.items.iter().find(|i| i.part == part) else { return false };
                let at = [held.middle[0] + by[0], held.middle[1] + by[1]];
                let place = nearest(layout, item.half.map(|h| 2.0 * h), at);
                own.buttons.entry(of).or_default().at[part as usize] = Some(place);
            }
            Hold::Map | Hold::Zoom | Hold::Pin | Hold::List | Hold::Frame(_) => {}
        }
        *own != old
    }

    /// Shows that the mode is on, and what can be done. `scale` and `screen`: as in the layouts.
    pub fn draw(
        &self,
        p: &mut Pictures,
        theme: &Theme,
        desk: Desk,
        (scale, screen): (f32, Rect),
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let half = p.size(Icon::Handle) / 2.0;
        let mut around_all = [Rect::default(); 2];
        for (widget, all) in [Widget::Minimap, Widget::Compass].into_iter().zip(&mut around_all) {
            let Some(body) = desk.body(widget) else { continue };
            let around_view = match desk.minimap {
                Some(layout) if widget == Widget::Minimap => outline(layout),
                _ => body.view.grown((BESIDE * scale).round()),
            };
            *all = around_view.grown(half);
            p.stretch(Icon::Outline, around_view, true, WHITE);
            hits.holds.push((Hold::Move(widget), Area::of(body.view)));
            if widget == Widget::Minimap {
                hits.ours = Some(Area::of(around_view));
            }
            for (right, below) in CORNERS {
                let at = corner(around_view, right, below);
                p.icon(Icon::Handle, at, 0.0, WHITE);
                // Easier to hit than it looks.
                hits.holds.push((Hold::Corner(widget, right, below), around(at, half + 3.0 * scale)));
            }
        }
        for item in desk.minimap.iter().flat_map(|layout| &layout.items) {
            hits.holds.push((Hold::Part(item.part), item.area()));
        }
        hits.closes = true;
        self.banner(p, theme, (scale, screen), around_all, mouse, hits);
    }

    fn banner(
        &self,
        p: &mut Pictures,
        theme: &Theme,
        (s, screen): (f32, Rect),
        widgets: [Rect; 2],
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let px = |size: f32| (size * s).round();
        let (row, pad, beside) = (px(theme.menu.row), px(theme.menu.pad + 5.0), px(theme.menu.beside));
        let buttons = [(Word::Done, Action::Edit), (Word::Undo, Action::Undo)];
        let widths = buttons.map(|(word, _)| (p.entry_width(word) + 4.0 * beside).round());
        let w = (p.entry_width(Word::EditHelp).max(widths[0] + widths[1] + beside) + 2.0 * pad).round();
        let h = 2.0 * row + beside + 2.0 * pad;
        // In the middle of the screen, or above or below that when something is there.
        let x = (screen.middle()[0] - w / 2.0).round();
        let at = |share: f32| Rect { x, y: (screen.h * share - h / 2.0).round(), w, h };
        let free = |r: &Rect| widgets.iter().all(|w| r.and(*w).w * r.and(*w).h == 0.0);
        let all = [at(0.5), at(0.2), at(0.85)].into_iter().find(free).unwrap_or(at(0.5));
        p.window(Icon::Menu, all, WHITE);
        hits.buttons.push(Button { does: Action::Nothing, area: Area::of(all) });
        hits.panel = Some(Area::of(all));
        let base = (row / 2.0 + theme.text.size.menu * s * 0.35).round();
        let middle = all.middle()[0];
        p.entry(Word::EditHelp, [middle - p.entry_width(Word::EditHelp) / 2.0, all.y + pad + base], WHITE);
        let y = all.y + pad + row + beside;
        let mut x = (middle - (widths[0] + beside + widths[1]) / 2.0).round();
        for ((word, does), w) in buttons.into_iter().zip(widths) {
            let at = Rect { x, y, w, h: row };
            let over = mouse.is_some_and(|m| Area::of(at).has(m)) && !self.holding();
            p.stretch(if over { Icon::MenuRow } else { Icon::Tip }, at, false, WHITE);
            p.entry(word, [x + 2.0 * beside, y + base], WHITE);
            hits.buttons.push(Button { does, area: Area::of(at) });
            x += w + beside;
        }
    }
}

/// Around the map and what sits on it. At an edge of the screen it goes off it, as nothing may press it in.
fn outline(layout: &Layout) -> Rect {
    let (view, s) = (layout.view, layout.scale);
    let out = layout.items.iter().flat_map(|i| [0, 1].map(|n| (i.middle[n] - view.middle()[n]).abs() + i.half[n]));
    let out = out.fold(0.0, f32::max) - view.w / 2.0;
    let around = out.min(FARTHEST * s).max(layout.around()) + OUTSIDE * s;
    view.grown(around.round())
}

/// Where it can be: with its border on the screen.
fn within(size: f32, screen: f32, around: f32) -> [f32; 2] {
    [around, (screen - size - around).max(around)]
}

pub fn moved(view: Rect, by: [f32; 2], body: &Body) -> Rect {
    let along = |from: f32, by: f32, size: f32, screen: f32| {
        let [least, most] = within(size, screen, body.around);
        let (to, middle) = (from + by, ((screen - size) / 2.0).round());
        let near = [least, middle, most].into_iter().find(|line| (to - line).abs() < SNAP * body.scale);
        near.unwrap_or(to).clamp(least, most).round()
    };
    let screen = body.screen;
    Rect { x: along(view.x, by[0], view.w, screen.w), y: along(view.y, by[1], view.h, screen.h), ..view }
}

/// The corner on the other side stays where it is.
fn resized(view: Rect, by: [f32; 2], right: bool, below: bool, body: &Body) -> Rect {
    let (screen, around, scale) = (body.screen, body.around, body.scale);
    let grows = [if right { by[0] } else { -by[0] }, if below { by[1] } else { -by[1] }];
    let [x, y] = corner(view, !right, !below);
    let room = [if right { screen.w - x } else { x }, if below { screen.h - y } else { y }].map(|r| r - around);
    let most = (SIZES.end() * scale).min(room[0]).min(room[1]);
    let least = SIZES.start() * scale;
    // In whole pixels of a screen 1080 high, as the settings have it.
    let units = ((view.w + grows[0].max(grows[1])).min(most).max(least) / scale).round();
    let size = even(units * scale);
    Rect { x: if right { x } else { x - size }, y: if below { y } else { y - size }, w: size, h: size }
}

/// The same for one whose width and height change on their own. In the middle of the screen it stays there and grows to both sides.
fn pulled(view: Rect, by: [f32; 2], right: bool, below: bool, body: &Body) -> Rect {
    let (screen, scale, centred) = (body.screen, body.scale, is_centred(view.x, view.w, body.screen.w));
    let [x, y] = corner(view, !right, !below);
    let size = |old: f32, grows: f32, room: f32, sizes: &RangeInclusive<f32>| {
        let units = (old + grows).min(room).max(sizes.start() * scale).min(sizes.end() * scale) / scale;
        even(units.round() * scale)
    };
    let grows = if right { by[0] } else { -by[0] };
    let (grows, room) = match right {
        _ if centred => (2.0 * grows, screen.w),
        true => (grows, screen.w - x),
        false => (grows, x),
    };
    let w = size(view.w, grows, room, &WIDTHS);
    let room = if below { screen.h - y } else { y };
    let h = size(view.h, if below { by[1] } else { -by[1] }, room, &HEIGHTS);
    let x = match right {
        _ if centred => ((screen.w - w) / 2.0).round(),
        true => x,
        false => x - w,
    };
    Rect { x, y: if below { y } else { y - h }, w, h }
}

fn is_centred(from: f32, size: f32, screen: f32) -> bool {
    (from - (screen - size) / 2.0).abs() <= 0.5
}

/// The nearest corner of the screen and how far from it, so that it stays there on another screen; or the middle, when it is exactly
/// there.
pub fn placed(view: Rect, body: &Body) -> (Edge, [f32; 2]) {
    let along = |from: f32, size: f32, screen: f32, middle: bool| {
        let far = |pixels: f32| (pixels / body.screen_scale * 10.0).round() / 10.0;
        if middle && is_centred(from, size, screen) {
            (0, 0.0)
        } else if from + size / 2.0 < screen / 2.0 {
            (-1, far(from))
        } else {
            (1, far(screen - size - from))
        }
    };
    let (x, dx) = along(view.x, view.w, body.screen.w, true);
    let (y, dy) = along(view.y, view.h, body.screen.h, false);
    (Edge { x, y }, [dx, dy])
}

/// Of all places where a file could put something of this size, in steps, the nearest one.
fn nearest(layout: &Layout, size: [f32; 2], to: [f32; 2]) -> Place {
    let edges = EDGES.iter().map(|(_, edge)| Place::Edge(*edge));
    let rim = (0..360).step_by(STEP).map(|angle| Place::Rim(angle as f32));
    let far = |place: &Place| {
        let [x, y] = layout.spot(*place, size);
        length(x - to[0], y - to[1])
    };
    edges.chain(rim).min_by(|a, b| far(a).total_cmp(&far(b))).unwrap_or(Place::Rim(0.0))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::parts::{Part, Shape};

    /// What the settings make of the layout on a screen.
    fn layout(own: &Settings, screen: [u32; 2]) -> Layout {
        let mut theme = Theme::ours(Widget::Minimap);
        own.arrange(Widget::Minimap, Choice::default(), &mut theme);
        Layout::new(&theme, screen, 100.0).unwrap()
    }

    fn on(layout: &Layout) -> Desk<'_> {
        Desk { minimap: Some(layout), compass: None }
    }

    fn drag(hold: Hold, by: [f32; 2], own: &mut Settings, screen: [u32; 2]) {
        let l = layout(own, screen);
        let mut edit = Edit::new(own.clone(), None);
        edit.hold(hold, [500.0, 500.0], on(&l), 1);
        assert!(
            !edit.drag([500.0 + by[0], 500.0 + by[1]], Some(1), on(&l), Choice::default(), own),
            "a snapshot from before the press"
        );
        edit.drag([500.0 + by[0], 500.0 + by[1]], Some(2), on(&l), Choice::default(), own);
    }

    #[test]
    fn it_goes_where_it_is_dragged_and_never_off_the_screen() {
        for screen in [[1920, 1080], [3840, 2160], [1280, 720], [1024, 768], [1080, 1920]] {
            let (w, h) = (screen[0] as f32, screen[1] as f32);
            for by in [[-300.0, 200.0], [40.0, -700.0], [-5000.0, 5000.0], [9000.0, 10.0], [-1.0, 0.0]] {
                let mut own = Settings::default();
                let before = layout(&own, screen);
                drag(Hold::Move(Widget::Minimap), by, &mut own, screen);
                let after = layout(&own, screen);
                let (v, a) = (after.view, after.around());
                assert_eq!(v.w, before.view.w);
                assert!(v.x >= a && v.y >= a && v.x + v.w <= w - a && v.y + v.h <= h - a, "{screen:?} {by:?} {v:?}");
                let to = [before.view.x + by[0], before.view.y + by[1]];
                if (50.0..w - v.w - 50.0).contains(&to[0]) && (to[0] + v.w / 2.0 - w / 2.0).abs() > 30.0 {
                    assert!((v.x - to[0]).abs() <= 1.0, "{screen:?} {by:?} {v:?}");
                }
            }
        }
    }

    #[test]
    fn a_corner_resizes_and_the_other_one_stays() {
        for screen in [[1920, 1080], [3840, 2160], [1280, 720]] {
            for (right, below) in CORNERS {
                for by in [-5000.0, -90.0, -11.0, 0.0, 17.0, 160.0, 5000.0] {
                    let mut own = Settings::default();
                    // Somewhere with room on all sides.
                    drag(Hold::Move(Widget::Minimap), [-400.0 * screen[0] as f32 / 1920.0, 120.0], &mut own, screen);
                    let before = layout(&own, screen).view;
                    let by = [if right { by } else { -by }, if below { by } else { -by }];
                    drag(Hold::Corner(Widget::Minimap, right, below), by, &mut own, screen);
                    let l = layout(&own, screen);
                    let (from, to) = (corner(before, !right, !below), corner(l.view, !right, !below));
                    assert!((0..2).all(|i| (from[i] - to[i]).abs() <= 1.0), "{screen:?} {by:?}: {from:?} {to:?}");
                    assert!(
                        l.view.x >= 0.0
                            && l.view.y >= 0.0
                            && SIZES.contains(&own.stands[Widget::Minimap].size.unwrap())
                    );
                    let screen = l.screen;
                    assert!(l.view.x + l.view.w <= screen.w && l.view.y + l.view.h <= screen.h);
                }
            }
        }
    }

    #[test]
    fn the_compass_grows_to_both_sides_while_it_is_in_the_middle() {
        let strip = |own: &Settings, screen| {
            let mut theme = Theme::ours(Widget::Compass);
            own.arrange(Widget::Compass, Choice::default(), &mut theme);
            Strip::new(&theme, screen, 100.0).unwrap()
        };
        for screen in [[1920, 1080], [3840, 2160], [1280, 720], [1024, 768]] {
            let pull = |own: &mut Settings, hold: Hold, by: [f32; 2]| {
                let before = strip(own, screen);
                let desk = Desk { minimap: None, compass: Some(&before) };
                let mut edit = Edit::new(own.clone(), None);
                edit.hold(hold, [500.0; 2], desk, 1);
                edit.drag([500.0 + by[0], 500.0 + by[1]], Some(2), desk, Choice::default(), own);
                let after = strip(own, screen);
                let (a, s) = (after.all, after.screen);
                assert!(a.x >= 0.0 && a.y >= 0.0 && a.x + a.w <= s.w && a.y + a.h <= s.h, "{screen:?} {by:?} {a:?}");
                (before.all, after.all)
            };
            let corner_of = |right, below| Hold::Corner(Widget::Compass, right, below);
            let mut own = Settings::default();
            let (a, b) = pull(&mut own, corner_of(false, true), [50.0, 12.0]);
            assert!((b.w - (a.w - 100.0)).abs() <= 2.0 && (b.h - a.h - 12.0).abs() <= 2.0, "{screen:?} {a:?} {b:?}");
            assert_eq!((b.middle()[0], b.y), (screen[0] as f32 / 2.0, a.y));
            assert_eq!(own.stands[Widget::Compass].place.unwrap().0, Edge { x: 0, y: -1 });
            // Elsewhere the corner on the other side stays.
            pull(&mut own, Hold::Move(Widget::Compass), [-60.0, 200.0]);
            let (a, b) = pull(&mut own, corner_of(true, false), [30.0, -9.0]);
            assert!((b.x - a.x).abs() <= 1.0 && (b.y + b.h - a.y - a.h).abs() <= 1.0, "{screen:?} {a:?} {b:?}");
            for by in [[9e3, 9e3], [-9e3, -9e3], [f32::NAN, 0.0]] {
                for (right, below) in CORNERS {
                    pull(&mut own, corner_of(right, below), by);
                    let Stand { size, high, .. } = own.stands[Widget::Compass];
                    assert!(WIDTHS.contains(&size.unwrap()) && HEIGHTS.contains(&high.unwrap()));
                }
            }
        }
    }

    #[test]
    fn a_part_goes_to_the_rim_a_corner_or_along_the_border() {
        let screen = [1920, 1080];
        for shape in [Shape::Circle, Shape::Square] {
            let mut start = Settings::default();
            start.buttons.entry(Choice::default()).or_default().shape = Some(shape);
            let l = layout(&start, screen);
            let zoom = l.items[0];
            let size = zoom.half.map(|h| 2.0 * h);
            for place in EDGES.iter().map(|(_, e)| Place::Edge(*e)).chain([Place::Rim(90.0), Place::Rim(200.0)]) {
                let to = l.spot(place, size);
                let mut own = start.clone();
                drag(
                    Hold::Part(Part::ZoomIn),
                    [to[0] - zoom.middle[0] + 2.0, to[1] - zoom.middle[1]],
                    &mut own,
                    screen,
                );
                let l = layout(&own, screen);
                assert_eq!(l.items[0].middle, to, "{shape:?} {place:?}");
            }
        }
    }

    /// The frame is as large at the edges of the screen as in the middle, and goes off it. A corner that can be pulled is left.
    #[test]
    fn the_frame_keeps_its_size_at_every_edge() {
        for (screen, size) in [([1920, 1080], 260.0), ([1280, 720], 600.0), ([3840, 2160], 60.0)] {
            let frame = |edge, offset| {
                let mut own = Settings::default();
                own.stands[Widget::Minimap] = Stand { place: Some((edge, offset)), size: Some(size), high: None };
                let l = layout(&own, screen);
                (outline(&l), l)
            };
            let (free, _) = frame(Edge { x: 0, y: 0 }, [0.0; 2]);
            for (x, y) in (-1..=1).flat_map(|x| (-1..=1).map(move |y| (x, y))) {
                let (r, l) = frame(Edge { x, y }, [f32::from(x.abs()), f32::from(y.abs())].map(|far| 8.0 * far));
                assert_eq!((r.middle(), r.w, r.h), (l.view.middle(), free.w, free.h), "{screen:?} {x} {y}");
                let seen = |(right, below)| l.screen.has(corner(r, right, below));
                assert!(CORNERS.into_iter().any(seen), "{screen:?} {x} {y}: {r:?}");
            }
        }
    }

    #[test]
    fn numbers_that_make_no_sense_change_nothing() {
        let l = layout(&Settings::default(), [1920, 1080]);
        for bad in [f32::NAN, f32::INFINITY, f32::NEG_INFINITY] {
            let mut own = Settings::default();
            let mut edit = Edit::new(own.clone(), None);
            edit.hold(Hold::Move(Widget::Minimap), [1700.0, 200.0], on(&l), 1);
            assert!(!edit.drag([bad, 100.0], Some(2), on(&l), Choice::default(), &mut own));
            edit.hold(Hold::Move(Widget::Minimap), [bad, 200.0], on(&l), 1);
            assert!(!edit.drag([100.0, 100.0], Some(2), on(&l), Choice::default(), &mut own) && !edit.holding());
            assert_eq!(own, Settings::default());
        }
    }
}
