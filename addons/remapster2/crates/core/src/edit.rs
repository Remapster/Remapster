//! The edit mode: the minimap is moved by dragging it, resized at its corners, and what sits on it goes where it is dragged to.
//! It only works out new settings; the core applies them, so all that a file can say and all that the mouse can do is the same.
use crate::{
    draw::{Rect, WHITE},
    input::{Button, Hits},
    layout::{Layout, even},
    panel::around,
    places::{EDGES, Edge, Place, SIZES},
    settings::{Choice, Settings, Stand},
    sheet::{Icon, Pictures},
    state::{Action, Hold},
    theme::Theme,
    widget::Widget,
    window::{area, rect},
    words::Word,
};

/// On a screen 1080 high: how near something has to come to a line to jump to it.
const SNAP: f32 = 10.0;
/// What is on the rim goes around it in steps of this many degrees.
const STEP: usize = 5;
/// Between the map with what sits on it and the outline of the edit mode.
const OUTSIDE: f32 = 4.0;
/// The outline does not go farther out than this for something that sits far away.
const FARTHEST: f32 = 60.0;

pub struct Edit {
    /// As they were when it began.
    before: Settings,
    held: Option<Held>,
    /// The game had no menu open since it began. The command for it is typed in one.
    pub free: bool,
}

struct Held {
    hold: Hold,
    from: [f32; 2],
    /// The snapshot from before the press: where it says the mouse is does not count.
    number: u32,
    /// The map as it was.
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
    pub fn new(before: Settings) -> Self {
        Self { before, held: None, free: false }
    }

    pub fn holding(&self) -> bool {
        self.held.is_some()
    }

    pub fn hold(&mut self, hold: Hold, at: [f32; 2], layout: &Layout, number: u32) {
        let middle = match hold {
            Hold::Move | Hold::Corner(..) => Some(layout.view.middle()),
            Hold::Part(part) => layout.items.iter().find(|i| i.part == part).map(|i| i.middle),
            Hold::Map | Hold::Zoom | Hold::Pin => None,
        };
        let held = middle.map(|middle| Held { hold, from: at, number, view: layout.view, middle });
        self.held = held.filter(|_| at.iter().all(|v| v.is_finite()));
    }

    pub fn drop(&mut self) {
        self.held = None;
    }

    /// Gives back what this mode can change.
    pub fn undo(&self, own: &mut Settings) {
        (own.stands, own.buttons) = (self.before.stands, self.before.buttons.clone());
    }

    /// The mouse is here: changes the settings for the minimap and its theme `of`, and says whether it did. `number`: of the snapshot
    /// that says so, if one does.
    pub fn drag(&self, at: [f32; 2], number: Option<u32>, layout: &Layout, of: Choice, own: &mut Settings) -> bool {
        let Some(held) = self.held.as_ref().filter(|h| number != Some(h.number)) else { return false };
        if !at.iter().all(|v| v.is_finite()) {
            return false;
        }
        let (by, old) = ([at[0] - held.from[0], at[1] - held.from[1]], own.clone());
        match held.hold {
            Hold::Move => own.stands[Widget::Minimap].place = Some(placed(moved(held.view, by, layout), layout)),
            Hold::Corner(right, below) => {
                let view = resized(held.view, by, right, below, layout);
                let size = (view.w / layout.scale).round().clamp(*SIZES.start(), *SIZES.end());
                own.stands[Widget::Minimap] = Stand { place: Some(placed(view, layout)), size: Some(size) };
            }
            Hold::Part(part) => {
                let Some(item) = layout.items.iter().find(|i| i.part == part) else { return false };
                let at = [held.middle[0] + by[0], held.middle[1] + by[1]];
                let place = nearest(layout, item.half.map(|h| 2.0 * h), at);
                own.buttons.entry(of).or_default().at[part as usize] = Some(place);
            }
            Hold::Map | Hold::Zoom | Hold::Pin => {}
        }
        *own != old
    }

    /// Shows that the mode is on, and what can be done.
    pub fn draw(&self, p: &mut Pictures, theme: &Theme, layout: &Layout, mouse: Option<[f32; 2]>, hits: &mut Hits) {
        let s = layout.scale;
        let half = p.size(Icon::Handle) / 2.0;
        let around_view = outline(layout, half);
        p.stretch(Icon::Outline, around_view, true, WHITE);
        hits.holds.push((Hold::Move, area(layout.view)));
        hits.ours = Some(area(around_view));
        for (right, below) in CORNERS {
            let at = corner(around_view, right, below);
            p.icon(Icon::Handle, at, 0.0, WHITE);
            // Easier to hit than it looks.
            hits.holds.push((Hold::Corner(right, below), around(at, half + 3.0 * s)));
        }
        for item in &layout.items {
            hits.holds.push((Hold::Part(item.part), item.area()));
        }
        hits.closes = true;
        self.banner(p, theme, layout, grown(around_view, half), mouse, hits);
    }

    fn banner(
        &self,
        p: &mut Pictures,
        theme: &Theme,
        layout: &Layout,
        map: Rect,
        mouse: Option<[f32; 2]>,
        hits: &mut Hits,
    ) {
        let (s, screen) = (layout.scale, layout.screen);
        let px = |size: f32| (size * s).round();
        let (row, pad, beside) = (px(theme.menu.row), px(theme.menu.pad + 5.0), px(theme.menu.beside));
        let buttons = [(Word::Done, Action::Edit), (Word::Undo, Action::Undo)];
        let widths = buttons.map(|(word, _)| (p.entry_width(word) + 4.0 * beside).round());
        let w = (p.entry_width(Word::EditHelp).max(widths[0] + widths[1] + beside) + 2.0 * pad).round();
        let h = 2.0 * row + beside + 2.0 * pad;
        // In the middle of the screen, or above or below that when the map is there.
        let x = (screen.middle()[0] - w / 2.0).round();
        let at = |share: f32| Rect { x, y: (screen.h * share - h / 2.0).round(), w, h };
        let free = |r: &Rect| r.and(map).w * r.and(map).h == 0.0;
        let all = [at(0.5), at(0.2), at(0.85)].into_iter().find(free).unwrap_or(at(0.5));
        p.stretch(Icon::Menu, all, false, WHITE);
        hits.buttons.push(Button { does: Action::Nothing, area: area(all) });
        hits.panel = Some(area(all));
        let base = (row / 2.0 + theme.text.size.menu * s * 0.35).round();
        let middle = all.middle()[0];
        p.entry(Word::EditHelp, [middle - p.entry_width(Word::EditHelp) / 2.0, all.y + pad + base], WHITE);
        let y = all.y + pad + row + beside;
        let mut x = (middle - (widths[0] + beside + widths[1]) / 2.0).round();
        for ((word, does), w) in buttons.into_iter().zip(widths) {
            let at = Rect { x, y, w, h: row };
            let over = mouse.is_some_and(|m| area(at).has(m)) && !self.holding();
            p.stretch(if over { Icon::MenuRow } else { Icon::Tip }, at, false, WHITE);
            p.entry(word, [x + 2.0 * beside, y + base], WHITE);
            hits.buttons.push(Button { does, area: area(at) });
            x += w + beside;
        }
    }
}

/// Around the map and what sits on it, with its corners on the screen.
fn outline(layout: &Layout, half: f32) -> Rect {
    let (view, s) = (layout.view, layout.scale);
    let out = layout.items.iter().flat_map(|i| [0, 1].map(|n| (i.middle[n] - view.middle()[n]).abs() + i.half[n]));
    let out = out.fold(0.0, f32::max) - view.w / 2.0;
    let around = out.min(FARTHEST * s).max(layout.around()) + OUTSIDE * s;
    grown(view, around.round()).and(grown(layout.screen, -half.ceil()))
}

fn grown(r: Rect, by: f32) -> Rect {
    let mut a = area(r);
    a.half = a.half.map(|h| h + by);
    rect(a)
}

/// Where the map can be: with its border on the screen.
fn within(size: f32, screen: f32, around: f32) -> [f32; 2] {
    [around, (screen - size - around).max(around)]
}

fn moved(view: Rect, by: [f32; 2], layout: &Layout) -> Rect {
    let along = |from: f32, by: f32, size: f32, screen: f32| {
        let [least, most] = within(size, screen, layout.around());
        let (to, middle) = (from + by, ((screen - size) / 2.0).round());
        let near = [least, middle, most].into_iter().find(|line| (to - line).abs() < SNAP * layout.scale);
        near.unwrap_or(to).clamp(least, most).round()
    };
    let screen = layout.screen;
    Rect { x: along(view.x, by[0], view.w, screen.w), y: along(view.y, by[1], view.h, screen.h), ..view }
}

/// The corner on the other side stays where it is.
fn resized(view: Rect, by: [f32; 2], right: bool, below: bool, layout: &Layout) -> Rect {
    let (screen, around) = (layout.screen, layout.around());
    let grows = [if right { by[0] } else { -by[0] }, if below { by[1] } else { -by[1] }];
    let [x, y] = corner(view, !right, !below);
    let room = [if right { screen.w - x } else { x }, if below { screen.h - y } else { y }].map(|r| r - around);
    let most = (SIZES.end() * layout.scale).min(room[0]).min(room[1]);
    let least = SIZES.start() * layout.scale;
    // In whole pixels of a screen 1080 high, as the settings have it.
    let units = ((view.w + grows[0].max(grows[1])).min(most).max(least) / layout.scale).round();
    let size = even(units * layout.scale);
    Rect { x: if right { x } else { x - size }, y: if below { y } else { y - size }, w: size, h: size }
}

/// The nearest corner of the screen and how far from it, so that the map stays there on another screen; or the middle, when it is
/// exactly there.
fn placed(view: Rect, layout: &Layout) -> (Edge, [f32; 2]) {
    let along = |from: f32, size: f32, screen: f32, middle: bool| {
        let far = |pixels: f32| (pixels / layout.scale * 10.0).round() / 10.0;
        if middle && (from - (screen - size) / 2.0).abs() <= 0.5 {
            (0, 0.0)
        } else if from + size / 2.0 < screen / 2.0 {
            (-1, far(from))
        } else {
            (1, far(screen - size - from))
        }
    };
    let (x, dx) = along(view.x, view.w, layout.screen.w, true);
    let (y, dy) = along(view.y, view.h, layout.screen.h, false);
    (Edge { x, y }, [dx, dy])
}

/// Of all places where a file could put something of this size, in steps, the nearest one.
fn nearest(layout: &Layout, size: [f32; 2], to: [f32; 2]) -> Place {
    let edges = EDGES.iter().map(|(_, edge)| Place::Edge(*edge));
    let rim = (0..360).step_by(STEP).map(|angle| Place::Rim(angle as f32));
    let far = |place: &Place| {
        let [x, y] = layout.spot(*place, size);
        (x - to[0]).hypot(y - to[1])
    };
    edges.chain(rim).min_by(|a, b| far(a).total_cmp(&far(b))).unwrap_or(Place::Rim(0.0))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::places::{Part, Shape};

    /// What the settings make of the layout on a screen.
    fn layout(own: &Settings, screen: [u32; 2]) -> Layout {
        let mut theme = Theme::ours(Widget::Minimap);
        own.arrange(Widget::Minimap, Choice::default(), &mut theme);
        Layout::new(&theme, screen).unwrap()
    }

    fn drag(hold: Hold, by: [f32; 2], own: &mut Settings, screen: [u32; 2]) {
        let l = layout(own, screen);
        let mut edit = Edit::new(own.clone());
        edit.hold(hold, [500.0, 500.0], &l, 1);
        assert!(
            !edit.drag([500.0 + by[0], 500.0 + by[1]], Some(1), &l, Choice::default(), own),
            "a snapshot from before the press"
        );
        edit.drag([500.0 + by[0], 500.0 + by[1]], Some(2), &l, Choice::default(), own);
    }

    #[test]
    fn it_goes_where_it_is_dragged_and_never_off_the_screen() {
        for screen in [[1920, 1080], [3840, 2160], [1280, 720], [1024, 768], [1080, 1920]] {
            let (w, h) = (screen[0] as f32, screen[1] as f32);
            for by in [[-300.0, 200.0], [40.0, -700.0], [-5000.0, 5000.0], [9000.0, 10.0], [-1.0, 0.0]] {
                let mut own = Settings::default();
                let before = layout(&own, screen);
                drag(Hold::Move, by, &mut own, screen);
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
                    drag(Hold::Move, [-400.0 * screen[0] as f32 / 1920.0, 120.0], &mut own, screen);
                    let before = layout(&own, screen).view;
                    let by = [if right { by } else { -by }, if below { by } else { -by }];
                    drag(Hold::Corner(right, below), by, &mut own, screen);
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

    #[test]
    fn the_corners_can_always_be_pulled() {
        for (screen, size) in [([1920, 1080], 260.0), ([1280, 720], 600.0), ([3840, 2160], 60.0)] {
            for x in [-1, 0, 1] {
                let place = Some((Edge { x, y: x }, [8.0, 8.0]));
                let mut own = Settings::default();
                own.stands[Widget::Minimap] = Stand { place, size: Some(size) };
                let l = layout(&own, screen);
                let (r, half) = (outline(&l, 11.0), 11.0);
                assert!(r.x >= half && r.y >= half, "{r:?}");
                assert!(r.x + r.w <= l.screen.w - half && r.y + r.h <= l.screen.h - half, "{r:?}");
            }
        }
    }

    #[test]
    fn numbers_that_make_no_sense_change_nothing() {
        let l = layout(&Settings::default(), [1920, 1080]);
        for bad in [f32::NAN, f32::INFINITY, f32::NEG_INFINITY] {
            let mut own = Settings::default();
            let mut edit = Edit::new(own.clone());
            edit.hold(Hold::Move, [1700.0, 200.0], &l, 1);
            assert!(!edit.drag([bad, 100.0], Some(2), &l, Choice::default(), &mut own));
            edit.hold(Hold::Move, [bad, 200.0], &l, 1);
            assert!(!edit.drag([100.0, 100.0], Some(2), &l, Choice::default(), &mut own) && !edit.holding());
            assert_eq!(own, Settings::default());
        }
    }
}
