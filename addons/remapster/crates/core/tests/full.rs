//! The full map as the game sees it: what is drawn, what can be clicked and what is asked for.
mod helpers;
use helpers::*;
use rm_core::{
    draw::*,
    input::{Area, Full, Hits, Mouse, MouseEvent, MouseKind},
    parts::Edge,
    state::*,
    widget::Widget,
    work::*,
};

const HERE: MapId = MapId { zone: 9, map: 0 };
const UPSTAIRS: MapId = MapId { zone: 9, map: 1 };
const JEUNO: MapId = MapId { zone: 10, map: 0 };
const SCREENS: [[u32; 2]; 8] =
    [[1280, 720], [1366, 768], [1920, 1080], [2560, 1440], [3840, 2160], [3440, 1440], [1024, 768], [1280, 1024]];

/// A game whose newest hits are remembered and whose snapshots have numbers of their own.
struct Player {
    g: Game,
    now: Snapshot,
    hits: Hits,
}

impl Player {
    /// The full map is open, and all of it is there.
    fn new(screen: [u32; 2], east: f32, north: f32) -> Self {
        let mut p = Self::closed(screen, east, north);
        p.act(Action::ToggleFull);
        p.settle();
        p
    }

    fn closed(screen: [u32; 2], east: f32, north: f32) -> Self {
        Self::of(Game::new(PAPER), screen, east, north)
    }

    fn of(g: Game, screen: [u32; 2], east: f32, north: f32) -> Self {
        let mut p = Self { g, now: snapshot(1, east, north, 0.0), hits: Hits::default() };
        p.g.screen = screen;
        p.settle();
        p
    }

    fn act(&mut self, action: Action) {
        self.g.core.act(action);
    }

    fn frame(&mut self) -> bool {
        self.now.number += 1;
        let more = self.g.frame(&self.now);
        self.g.core.hits(&mut self.hits);
        more
    }

    /// Until everything is there and nothing moves.
    fn settle(&mut self) {
        let mut still = 0;
        for _ in 0..2000 {
            let before = self.g.list.vertices.clone();
            still = if self.frame() || self.g.list.vertices != before { 0 } else { still + 1 };
            if still == 3 {
                return;
            }
        }
        panic!("never still");
    }

    fn wait(&mut self, seconds: f32) {
        for _ in 0..(seconds * 60.0) as u32 {
            self.frame();
        }
    }

    fn after(&mut self, action: Action) -> &mut Self {
        self.act(action);
        self.settle();
        self
    }

    /// The window. `touched` in `window.rs` says why its area is not quite the same.
    fn all(&self) -> Rect {
        rect(self.hits.ours.unwrap()).moved([1.0 / 16.0; 2])
    }

    /// The map's part of the window.
    fn window(&self) -> Rect {
        rect(self.hits.holds[0].1)
    }

    fn middle(&self) -> [f32; 2] {
        self.hits.holds[0].1.middle
    }

    /// The map that shows, the units in the middle of the window, and the pixels for one.
    fn view(&self) -> (MapId, [f32; 2], f32) {
        let (map, corner, scale) = self.g.renderer.view(&self.g.list).expect("no map shows");
        let m = self.middle();
        (map, [corner[0] + m[0] / scale, corner[1] + m[1] / scale], scale)
    }

    fn units(&self, at: [f32; 2]) -> [f32; 2] {
        let (_, corner, scale) = self.g.renderer.view(&self.g.list).expect("no map shows");
        [corner[0] + at[0] / scale, corner[1] + at[1] / scale]
    }

    fn is_open(&self) -> bool {
        self.hits.full != Full::Hidden
    }

    /// What can be chosen in the list that is open, without the parts of the title.
    fn choices(&self) -> Vec<Action> {
        let menu = self.hits.menu.expect("nothing is open");
        self.hits.choices.iter().filter(|c| menu.has(c.area.middle)).map(|c| c.does).collect()
    }

    fn does(&self, action: Action) -> bool {
        self.hits.buttons.iter().any(|b| b.does == action)
    }

    /// Presses the left button at `from`, moves in steps and lets go.
    fn drag(&mut self, hold: Hold, from: [f32; 2], by: [f32; 2]) {
        self.now.mouse = Some(from);
        self.act(Action::Hold(hold, from));
        for i in 1..=8 {
            self.now.mouse = Some([0, 1].map(|n| from[n] + by[n] * i as f32 / 8.0));
            self.frame();
        }
        self.act(Action::Drop(self.now.mouse.unwrap()));
        self.settle();
    }

    /// Everything that is drawn is inside the window and on its texture, and once the coarsest tile of the map is there, a tile
    /// shows wherever the map has something.
    fn check(&self) {
        if !self.is_open() {
            return;
        }
        let (all, map) = (self.all(), self.window());
        for b in &self.g.list.batches {
            assert_eq!(b.mask, None);
            let clip = if matches!(b.tex, Tex::Tile(_)) { map } else { all };
            for v in &self.g.list.vertices[b.first as usize..(b.first + b.count) as usize] {
                assert!((clip.x..=clip.x + clip.w).contains(&v.x), "{v:?} of {b:?} leaves {clip:?}");
                assert!((clip.y..=clip.y + clip.h).contains(&v.y), "{v:?} of {b:?} leaves {clip:?}");
                assert!((0.0..=1.0).contains(&v.u) && (0.0..=1.0).contains(&v.v), "{v:?}");
            }
        }
        let Some((id, corner, scale)) = self.g.renderer.view(&self.g.list) else { return };
        let whole = self.g.renderer.has_all_of(id);
        for i in 0..15 * 9 {
            let at = [map.x + map.w * ((i % 15) as f32 + 0.5) / 15.0, map.y + map.h * ((i / 15) as f32 + 0.5) / 9.0];
            let want = [corner[0] + at[0] / scale, corner[1] + at[1] / scale];
            match self.g.renderer.shown(&self.g.list, at) {
                None => assert!(!whole || want.iter().any(|v| !(0.5..511.5).contains(v)), "a hole at {want:?}"),
                Some((map, _, got)) => {
                    assert_eq!(map, id);
                    assert!((0..2).all(|i| (got[i] - want[i]).abs() < 0.5), "shows {got:?}, not {want:?}");
                }
            }
        }
    }
}

fn rect(a: Area) -> Rect {
    Rect { x: a.middle[0] - a.half[0], y: a.middle[1] - a.half[1], w: 2.0 * a.half[0], h: 2.0 * a.half[1] }
}

fn near(a: [f32; 2], b: [f32; 2], by: f32) {
    assert!((0..2).all(|i| (a[i] - b[i]).abs() < by), "{a:?} is not {b:?}");
}

/// The labels' sheet and the snapshot's number do not matter.
fn picture(p: &Player) -> (Vec<Vertex>, Hits) {
    (p.g.list.vertices.clone(), p.hits.clone())
}

#[test]
fn it_opens_with_all_of_the_map_at_every_size_of_screen() {
    for screen in SCREENS {
        // The player is in a corner of the map, and still all of it shows.
        let p = Player::new(screen, 480.0, -480.0);
        let (map, middle, scale) = p.view();
        let window = p.window();
        assert_eq!(map, HERE);
        near(middle, [256.0; 2], 0.1);
        assert!((scale * 512.0 / window.w.min(window.h) - 1.0).abs() < 1e-3, "{screen:?}: {scale}");
        // The window is 4% of the height away from the edges.
        let all = p.all();
        for gap in [all.x, all.y, screen[0] as f32 - all.x - all.w, screen[1] as f32 - all.y - all.h] {
            assert!((gap / screen[1] as f32 - 0.04).abs() < 0.002, "{screen:?}: {gap}");
        }
        p.check();
        // Only one view at a time: nothing of the minimap can be clicked or seen.
        assert!(!p.does(Action::ToggleFull) && !p.does(Action::ToggleLock));
        assert!(p.g.list.batches.iter().all(|b| !matches!(b.tex, Tex::Mask | Tex::Frame)));
    }
}

/// Opened by a player who stands on a map of zone 12, at these map units.
fn part(screen: [u32; 2], map: u8, [u, v]: [f32; 2]) -> Player {
    let mut p = Player::closed(screen, 0.0, 0.0);
    (p.now.zone, p.now.map) = (12, Some(map));
    stand(&mut p, [u, v]);
    p.after(Action::ToggleFull);
    p
}

fn stand(p: &mut Player, [u, v]: [f32; 2]) {
    p.now.at = World { east: (u - 256.0) * 2.0, north: (256.0 - v) * 2.0, height: 0.0 };
}

/// How many pixels are free on the left, on the right, above and below what is drawn on a map of zone 12.
fn free(p: &Player) -> [f32; 4] {
    let ((map, middle, scale), w) = (p.view(), p.window());
    assert_eq!(map.zone, 12);
    let [left, top, right, bottom] = DRAWN[usize::from(map.map)];
    let (x, y) = (w.w / 2.0, w.h / 2.0);
    [
        x + (left - middle[0]) * scale,
        x - (right - middle[0]) * scale,
        y + (top - middle[1]) * scale,
        y - (bottom - middle[1]) * scale,
    ]
}

#[test]
fn a_map_opens_with_what_is_drawn_on_it_filling_the_window() {
    for screen in SCREENS {
        let least = |p: &Player| [0.15, 0.15, 0.06, 0.06].map(|share| share * p.window().h.min(p.window().w) - 0.2);
        // The one in the corner has its room on both sides, and no more than that on one pair of them.
        let p = part(screen, 0, [20.0, 310.0]);
        let (free_now, least_now) = (free(&p), least(&p));
        assert!((0..4).all(|i| free_now[i] >= least_now[i]), "{screen:?}: {free_now:?}");
        let tight = |i: usize| free_now[i] + free_now[i + 1] < 2.0 * least_now[i] + 2.0;
        assert!(tight(0) || tight(2), "{screen:?}: {free_now:?}");
        p.check();
        // A tiny one comes only so close, and is in the middle.
        let p = part(screen, 1, [240.0, 230.0]);
        let [left, right, top, bottom] = free(&p);
        assert!(left > 300.0 && (left - right).abs() < 0.5 && (top - bottom).abs() < 0.5, "{screen:?}: {:?}", free(&p));
        assert!(p.view().2 > 1.5 * p.window().h / 512.0);
        // One that is all of the sheet shows as one without a box does.
        let p = part(screen, 2, [500.0, 10.0]);
        near(p.view().1, [256.0; 2], 0.1);
        assert!((p.view().2 * 512.0 / p.window().h.min(p.window().w) - 1.0).abs() < 1e-3);
    }
    // All the way out it is always the whole sheet.
    let mut p = part(SCREEN, 1, [240.0, 230.0]);
    (0..9).for_each(|_| p.act(Action::ZoomOut));
    p.settle();
    assert!((p.view().2 * 512.0 / p.window().h - 1.0).abs() < 1e-3);
}

#[test]
fn the_view_stands_still_while_all_that_is_drawn_is_in_it() {
    for (map, zooms) in [(0, 0), (1, 0), (1, 1), (1, 2)] {
        let [left, top, right, bottom] = DRAWN[usize::from(map)];
        let mut p = part(SCREEN, map, [left, top]);
        (0..zooms).for_each(|_| p.act(Action::ZoomIn));
        p.settle();
        let before = p.view();
        assert!(free(&p).iter().all(|v| *v >= 0.0));
        for at in [[right, top], [right, bottom], [left, bottom], [(left + right) / 2.0, top + 5.0]] {
            stand(&mut p, at);
            p.frame();
            near(p.view().1, before.1, 0.02);
        }
    }
    // Closer than that it goes along, and the player never leaves the window.
    let mut p = part(SCREEN, 0, [170.0, 360.0]);
    (0..3).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    near(p.view().1, [170.0, 360.0], 0.1);
    let mut last = p.view().1;
    for i in 0..160 {
        // To the right end of what is drawn and beyond it, up to the end of the sheet.
        stand(&mut p, [172.0 + 2.0 * i as f32, 360.0]);
        p.frame();
        let (_, middle, scale) = p.view();
        assert!((0.0..=2.1).contains(&(middle[0] - last[0])), "from {last:?} to {middle:?}");
        let x = (172.0 + 2.0 * i as f32 - middle[0]) * scale;
        assert!(x.abs() <= p.window().w / 2.0, "{i}: the player is {x} from the middle");
        last = middle;
    }
}

#[test]
fn every_way_to_a_map_opens_it_the_same_and_back_finds_the_old_view() {
    let corner = MapId { zone: 12, map: 0 };
    let tiny = MapId { zone: 12, map: 1 };
    let opened = |map: u8| part(SCREEN, map, [240.0, 240.0]).view();
    let same = |a: (MapId, [f32; 2], f32), b: (MapId, [f32; 2], f32)| {
        assert_eq!(a.0, b.0);
        near(a.1, b.1, 0.05);
        assert!((a.2 / b.2 - 1.0).abs() < 1e-3, "{a:?} {b:?}");
    };
    let mut p = part(SCREEN, 0, [230.0, 310.0]);
    p.after(Action::ZoomIn);
    let before = picture(&p);
    // As a floor, from another zone, and from there to the player's own.
    p.after(Action::Go(tiny));
    same(p.view(), opened(1));
    let there = picture(&p);
    p.after(Action::Go(JEUNO)).after(Action::Go(tiny));
    same(p.view(), opened(1));
    p.after(Action::Go(corner));
    same(p.view(), opened(0));
    p.after(Action::Back).after(Action::Back).after(Action::Back);
    assert!(picture(&p) == there);
    p.after(Action::Back);
    assert!(picture(&p) == before);
    // Two clicks before the next frame.
    p.act(Action::Go(tiny));
    p.act(Action::Go(JEUNO));
    p.settle();
    same(p.view(), (JEUNO, [256.0; 2], p.window().h / 512.0));
    p.after(Action::Back);
    same(p.view(), opened(1));
    // To the player from elsewhere: they are in the middle, as near as it was.
    p.after(Action::ZoomIn);
    let zoom = p.view().2;
    p.after(Action::Centre);
    same(p.view(), (corner, [230.0, 310.0], zoom));
}

#[test]
fn on_the_stairs_a_chosen_zoom_stays_and_no_other() {
    let mut p = part(SCREEN, 0, [230.0, 310.0]);
    let first = p.view().2;
    p.now.map = Some(1);
    p.settle();
    let second = p.view().2;
    assert!(second > first, "opened anew");
    p.after(Action::ZoomIn);
    let chosen = p.view().2;
    p.now.map = Some(0);
    p.settle();
    let stayed = |p: &Player| (p.view().2 / chosen - 1.0).abs() < 1e-3;
    assert!(p.view().0.map == 0 && stayed(&p));
    // Neither a menu nor the way back to the player on the same map opens it anew.
    p.now.menu_open = true;
    p.settle();
    p.now.menu_open = false;
    p.after(Action::Centre);
    assert!(stayed(&p));
}

#[test]
fn a_map_that_has_just_opened_is_dragged_without_a_jump() {
    for screen in SCREENS {
        for map in 0..3 {
            let mut p = part(screen, map, [230.0, 310.0]);
            let (m, before) = (p.middle(), p.view());
            p.now.mouse = Some(m);
            p.act(Action::Hold(Hold::Map, m));
            p.frame();
            near(p.view().1, before.1, 0.05);
            // Towards the middle of the sheet there is room at any zoom.
            let by = [0, 1].map(|i| if before.1[i] > 256.0 { 30.0 } else { -30.0 });
            p.now.mouse = Some([m[0] + by[0], m[1] + by[1]]);
            p.frame();
            near(p.units([m[0] + by[0], m[1] + by[1]]), before.1, 0.05);
        }
    }
}

#[test]
fn there_is_never_a_hole_at_any_zoom_anywhere_on_any_screen() {
    for screen in SCREENS {
        let mut p = Player::new(screen, 0.0, 0.0);
        for step in 0..12 {
            let w = p.window();
            let at = [w.x + w.w * (0.1 + 0.07 * step as f32), w.y + w.h * (0.9 - 0.07 * step as f32)];
            p.act(Action::ZoomAt { closer: step < 10, at });
            for _ in 0..20 {
                p.frame();
                p.check();
            }
            p.settle();
            p.check();
            // All of it is there and no coarser than it has to be.
            assert!(p.g.wanted.tiles.is_empty());
        }
    }
}

#[test]
fn a_walk_through_exits_and_floors_and_back_ends_exactly_where_it_began() {
    let mut p = Player::new(SCREEN, 100.0, 50.0);
    let m = p.middle();
    p.after(Action::ZoomAt { closer: true, at: [m[0] + 200.0, m[1] - 90.0] });
    p.after(Action::ZoomAt { closer: true, at: [m[0] - 300.0, m[1]] });
    p.drag(Hold::Map, m, [-123.0, 45.0]);
    let mut pictures = vec![picture(&p)];
    assert!(!p.does(Action::Back));
    for (there, shows) in [
        (Action::Go(UPSTAIRS), UPSTAIRS),
        (Action::GoZone(10), JEUNO),
        (Action::Go(HERE), HERE),
        (Action::Go(UPSTAIRS), UPSTAIRS),
    ] {
        p.after(there);
        assert_eq!(p.view().0, shows);
        near(p.view().1, [256.0; 2], 0.1);
        assert!(p.does(Action::Back));
        // Somewhere else on that map too, so that going back has something to find.
        p.after(Action::ZoomAt { closer: true, at: [m[0] + 77.0, m[1] + 33.0] });
        pictures.push(picture(&p));
    }
    for before in pictures.iter().rev().skip(1) {
        p.after(Action::Back);
        assert!(picture(&p) == *before, "not where it was");
    }
    // There is nothing before the beginning.
    p.after(Action::Back);
    assert!(picture(&p) == pictures[0]);
}

#[test]
fn back_finds_the_player_again_when_it_followed_them() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    p.after(Action::Go(JEUNO));
    p.now.at.east = 200.0;
    p.after(Action::Back);
    for _ in 0..4 {
        p.after(Action::ZoomIn);
    }
    near(p.view().1, [256.0 + 100.0, 256.0], 0.1);
}

#[test]
fn the_way_back_has_an_end() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    for i in 0..200 {
        p.act(Action::Go([UPSTAIRS, JEUNO][i % 2]));
        p.frame();
    }
    let mut steps = 0;
    while p.does(Action::Back) {
        p.act(Action::Back);
        p.frame();
        steps += 1;
    }
    assert_eq!(steps, 32);
}

#[test]
fn the_map_cannot_be_lost() {
    for screen in [SCREEN, [1024, 768], [3440, 1440]] {
        for zooms in [0, 1, 3, 11] {
            let mut p = Player::new(screen, 0.0, 0.0);
            (0..zooms).for_each(|_| p.act(Action::ZoomIn));
            p.settle();
            for by in [[9000.0, 0.0], [0.0, 9000.0], [-9000.0, 300.0], [40.0, -9000.0], [-9000.0, -9000.0]] {
                for _ in 0..3 {
                    p.drag(Hold::Map, p.middle(), by);
                }
                p.check();
                // At least two thirds of what could be seen of the map at this zoom are still there, each way.
                let (_, middle, scale) = p.view();
                let w = p.window();
                for (at, side) in [(middle[0], w.w), (middle[1], w.h)] {
                    let half = side / scale / 2.0;
                    let seen = (at + half).min(512.0) - (at - half).max(0.0);
                    assert!(seen > 0.66 * (2.0 * half).min(512.0), "{screen:?} {zooms} {by:?}: only {seen}");
                }
            }
        }
    }
}

#[test]
fn the_wheel_keeps_what_is_under_the_mouse() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    (0..3).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    let m = p.middle();
    for (closer, by) in
        [(true, [310.0, -120.0]), (true, [-400.0, 222.0]), (false, [5.0, 300.0]), (false, [200.0, 10.0])]
    {
        let at = [m[0] + by[0], m[1] + by[1]];
        let (want, scale) = (p.units(at), p.view().2);
        p.act(Action::ZoomAt { closer, at });
        // In every frame on the way, not only in the end.
        for _ in 0..40 {
            p.frame();
            near(p.units(at), want, 0.15);
            p.check();
        }
        assert_eq!(p.view().2 > scale, closer);
    }
    // Two turns of the wheel at two places, one before the other is done.
    let (a, b) = (m, [m[0] + 250.0, m[1] + 99.0]);
    p.act(Action::ZoomAt { closer: true, at: a });
    p.frame();
    let want = p.units(b);
    p.act(Action::ZoomAt { closer: true, at: b });
    p.settle();
    near(p.units(b), want, 0.15);
}

#[test]
fn a_dragged_map_stays_under_the_mouse_in_every_frame() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    (0..4).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    let from = [700.0, 400.0];
    // The snapshot is older than the press: what it says about the mouse does not count.
    p.now.mouse = Some([1500.0, 900.0]);
    p.frame();
    let (want, before) = (p.units(from), p.view());
    p.act(Action::Hold(Hold::Map, from));
    let (number, old) = (p.now.number, p.now);
    p.g.frame(&old);
    assert_eq!((p.view(), p.now.number), (before, number));
    // The wheel turns meanwhile.
    for i in 0..60 {
        let at = [from[0] + i as f32 * 7.0, from[1] + (i as f32 * 0.3).sin() * 80.0];
        p.now.mouse = Some(at);
        if i == 20 {
            p.act(Action::ZoomAt { closer: false, at });
        }
        p.frame();
        near(p.units(at), want, 0.15);
    }
    let end = [1200.0, 500.0];
    p.act(Action::Drop(end));
    p.now.mouse = Some([10.0, 10.0]);
    p.settle();
    near(p.units(end), want, 0.15);
}

#[test]
fn it_follows_until_it_is_dragged_and_the_button_takes_it_back() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    (0..4).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    assert!(p.does(Action::Centre), "it can follow without having the player in the middle");
    p.after(Action::Centre);
    assert!(!p.does(Action::Centre), "it is there already");
    p.now.at = World { east: 100.0, north: 60.0, height: 0.0 };
    p.frame();
    near(p.view().1, [306.0, 226.0], 0.1);
    // A click that moves nothing is no drag.
    p.drag(Hold::Map, p.middle(), [1.0, -1.0]);
    p.now.at.east = 120.0;
    p.settle();
    near(p.view().1, [316.0, 226.0], 0.1);
    p.drag(Hold::Map, p.middle(), [100.0, 0.0]);
    let there = p.view();
    p.now.at.east = -120.0;
    p.settle();
    near(p.view().1, there.1, 0.01);
    // Back it glides, without a jump, and keeps its zoom.
    p.act(Action::Centre);
    let mut last = there.1;
    for _ in 0..60 {
        p.frame();
        let at = p.view().1;
        assert!((at[0] - last[0]).abs() < 45.0, "a jump from {last:?} to {at:?}");
        last = at;
    }
    near(p.view().1, [196.0, 226.0], 0.1);
    assert!((p.view().2 / there.2 - 1.0).abs() < 1e-4);
    // From another map it goes to the player's, and Back leads from there to that one.
    p.after(Action::Go(JEUNO)).after(Action::Go(UPSTAIRS)).after(Action::Centre);
    assert_eq!(p.view().0, HERE);
    assert!(p.does(Action::Back) && !p.does(Action::Centre));
    p.after(Action::Back);
    assert_eq!(p.view().0, UPSTAIRS);
    p.after(Action::Centre);
    // The player takes the stairs, and the map with them.
    p.now.map = Some(1);
    p.settle();
    assert_eq!(p.view().0, UPSTAIRS);
}

#[test]
fn the_button_puts_the_player_in_the_middle_at_every_zoom_and_nothing_jumps_after_it() {
    for zooms in [0, 2, 5] {
        // In a corner of the map, where it could not be dragged so far.
        let mut p = Player::new(SCREEN, 480.0, -480.0);
        (0..zooms).for_each(|_| p.act(Action::ZoomIn));
        p.after(Action::Centre);
        let (_, at, scale) = p.view();
        near(at, [496.0, 496.0], 0.1);
        let m = p.middle();
        p.now.mouse = Some(m);
        p.act(Action::Hold(Hold::Map, m));
        for step in 1..=10 {
            p.now.mouse = Some([m[0] + 4.0 * step as f32, m[1]]);
            p.frame();
            near(p.view().1, [496.0 - 4.0 * step as f32 / scale, 496.0], 0.1);
        }
        // The other way it does not go beyond where it was let in.
        p.now.mouse = Some([m[0] - 3000.0, m[1] - 3000.0]);
        p.frame();
        assert!(p.view().1.iter().all(|v| *v < 512.0 + 260.0 / scale), "{:?}", p.view());
        p.act(Action::Drop(m));
        p.settle();
        p.check();
    }
}

#[test]
fn a_command_in_chat_remembers_the_map_that_its_line_hides() {
    for menu in [false, true] {
        let mut p = Player::new(SCREEN, 0.0, 0.0);
        p.after(Action::Go(JEUNO));
        p.now.menu_open = menu;
        p.frame();
        p.act(Action::Centre);
        p.now.menu_open = false;
        p.settle();
        assert_eq!(p.view().0, HERE);
        p.after(Action::Back);
        assert_eq!(p.view().0, JEUNO, "{menu}");
    }
}

#[test]
fn a_hold_without_its_end_does_no_harm() {
    // Zoning, a menu, a key that closes it, the map switched off.
    let ends: [fn(&mut Player, bool); 4] = [
        |p, on| p.now.visible = !on,
        |p, on| p.now.menu_open = on,
        |p, _| p.act(Action::ToggleFull),
        |p, on| p.act(Action::Show(!on)),
    ];
    for hide in ends {
        for hold in [Hold::Map, Hold::Zoom] {
            let mut p = Player::new(SCREEN, 0.0, 0.0);
            p.after(Action::ZoomIn);
            let from = if hold == Hold::Map { p.middle() } else { p.hits.holds[1].1.middle };
            p.now.mouse = Some(from);
            p.act(Action::Hold(hold, from));
            p.frame();
            hide(&mut p, true);
            p.frame();
            assert!(!p.is_open());
            hide(&mut p, false);
            p.settle();
            assert!(p.is_open());
            // The mouse alone changes how things look, but not where they are.
            let lies = |p: &Player| (p.view(), p.hits.clone());
            let before = lies(&p);
            p.now.mouse = Some([from[0] - 60.0, from[1] - 200.0]);
            p.settle();
            assert!(lies(&p) == before, "still held");
            p.act(Action::Drop([0.0, 0.0]));
            p.settle();
            assert!(lies(&p) == before, "a release that came late moved it");
        }
    }
}

#[test]
fn the_knob_goes_with_the_mouse_from_end_to_end() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    let bar = p.hits.holds[1].1;
    let fit = p.view().2;
    // All the way out the knob is at the lower end of its line; it is taken off its middle, and nothing jumps.
    let knob = [bar.middle[0], bar.middle[1] + 61.0 - 5.0];
    p.now.mouse = Some(knob);
    p.act(Action::Hold(Hold::Zoom, knob));
    p.frame();
    assert_eq!(p.view().2, fit);
    let mut last = fit;
    for up in 1..=122 {
        p.now.mouse = Some([knob[0] + 300.0, knob[1] - up as f32]);
        p.frame();
        let scale = p.view().2;
        assert!(scale > last && scale / last < 1.03, "{last} to {scale}");
        last = scale;
    }
    assert!((last - 32.0).abs() < 0.02, "{last}");
    p.act(Action::Drop([0.0, 9999.0]));
    p.settle();
    assert_eq!(p.view().2, fit);
    // A click on the line brings the knob there: half way of 32 / fit.
    p.now.mouse = None;
    p.act(Action::Hold(Hold::Zoom, bar.middle));
    p.act(Action::Drop(bar.middle));
    p.settle();
    assert!((p.view().2 / (32.0 * fit).sqrt() - 1.0).abs() < 0.01, "{}", p.view().2);
}

#[test]
fn the_pin_and_the_games_menus_decide_what_shows_and_where() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    assert!(!p.g.core.on_top(&p.now) && !p.is_open());
    // Asked after the click and before the first frame.
    p.act(Action::ToggleFull);
    assert!(p.g.core.on_top(&p.now), "over everything from its first frame on");
    p.settle();
    assert_eq!(p.hits.full, Full::Open);
    assert!(p.hits.toggles);
    p.now.menu_open = true;
    assert!(!p.g.core.on_top(&p.now), "already before the first frame with the menu");
    p.settle();
    assert!(p.hits.full == Full::Hidden && p.does(Action::ToggleFull), "the minimap shows instead");
    assert!(!p.hits.toggles, "the key would change nothing that can be seen");
    assert!(!p.g.core.on_top(&p.now));
    p.now.menu_open = false;
    p.settle();
    assert!(p.hits.full == Full::Open && p.g.core.on_top(&p.now));

    p.after(Action::TogglePin);
    assert!(p.hits.full == Full::Pinned && p.g.core.on_top(&p.now));
    p.now.menu_open = true;
    p.settle();
    assert!(p.hits.full == Full::Pinned && !p.g.core.on_top(&p.now), "under the menu");
    assert!(p.hits.toggles);
    p.now.menu_open = false;
    p.settle();
    // Closed and opened again it is not pinned any more: Escape closes it.
    p.after(Action::CloseFull);
    assert_eq!(p.hits.full, Full::Hidden);
    p.after(Action::ToggleFull);
    assert_eq!(p.hits.full, Full::Open);
    p.after(Action::ToggleFull);
    assert_eq!(p.hits.full, Full::Hidden);

    // The minimap keeps its own place.
    p.after(Action::OnTop(true));
    assert!(p.g.core.on_top(&p.now));
    p.after(Action::ToggleFull).after(Action::TogglePin);
    p.now.menu_open = true;
    p.settle();
    assert!(!p.g.core.on_top(&p.now));
    p.now.visible = false;
    p.frame();
    let nothing = Hits { opens: p.hits.opens, ..Default::default() };
    assert!(p.hits == nothing && p.g.list.vertices.is_empty(), "everything hides while zoning");
}

/// The game's menu stays: whoever asks for the map meanwhile gets it over that, pinned, and not later when the menu closes.
#[test]
fn under_a_menu_that_stays_the_map_opens_pinned() {
    for open_before in [false, true] {
        let mut p = Player::closed(SCREEN, 0.0, 0.0);
        if open_before {
            p.after(Action::ToggleFull);
        }
        p.now.menu_open = true;
        p.settle();
        assert_eq!(p.hits.full, Full::Hidden);
        p.after(Action::ToggleFull);
        (0..30).for_each(|_| _ = p.frame());
        assert_eq!(p.hits.full, Full::Pinned);
        // And the same button closes it.
        p.after(Action::ToggleFull);
        (0..30).for_each(|_| _ = p.frame());
        assert_eq!(p.hits.full, Full::Hidden);
        p.now.menu_open = false;
        p.settle();
        assert_eq!(p.hits.full, Full::Hidden, "it does not come later");
    }
    // A command is typed in a menu too, which is gone right after that.
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    p.now.menu_open = true;
    p.settle();
    p.act(Action::ToggleFull);
    (0..3).for_each(|_| _ = p.frame());
    p.now.menu_open = false;
    p.settle();
    assert_eq!(p.hits.full, Full::Open, "as always, and Escape closes it");
}

/// The line that a command is typed in counts as a menu of the game, so it hides the map that the command is to close.
#[test]
fn a_command_in_chat_closes_the_map_that_its_line_hides() {
    for pinned in [false, true] {
        let mut p = Player::closed(SCREEN, 0.0, 0.0);
        for shows in [Full::Open, Full::Hidden, Full::Open] {
            if pinned && shows == Full::Hidden {
                p.after(Action::TogglePin);
            }
            p.now.menu_open = true;
            (0..60).for_each(|_| _ = p.frame());
            p.act(Action::ToggleFull);
            (0..3).for_each(|_| _ = p.frame());
            p.now.menu_open = false;
            p.settle();
            assert_eq!(p.hits.full, shows, "pinned: {pinned}");
        }
        // Twice in the same line: the second one takes back the first.
        p.now.menu_open = true;
        p.settle();
        p.act(Action::ToggleFull);
        p.act(Action::ToggleFull);
        p.now.menu_open = false;
        p.settle();
        assert_eq!(p.hits.full, Full::Hidden);
    }
}

/// The game's main menu, at the upper right, over the map, its title and its buttons.
const MENU: Rect = Rect { x: 1500.0, y: 0.0, w: 300.0, h: 600.0 };

/// A pinned map with that menu over it.
fn under_a_menu() -> Player {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    p.act(Action::TogglePin);
    p.g.core.games_windows(Some(&[MENU]));
    p.now.menu_open = true;
    p.settle();
    assert!(p.is_open());
    p
}

#[test]
fn a_menu_of_the_game_covers_the_pinned_map_only_where_it_is() {
    let mut p = under_a_menu();
    assert_eq!(p.hits.games, [MENU]);
    p.now.menu_open = false;
    p.settle();
    assert_eq!(p.hits.games, [], "the map lies over everything again");
    // The next menu is another one.
    let next = Rect { x: 0.0, ..MENU };
    p.g.core.games_windows(Some(&[next]));
    p.now.menu_open = true;
    p.settle();
    assert_eq!(p.hits.games, [next]);
}

#[test]
fn as_long_as_nobody_knows_where_the_menu_is_all_clicks_are_the_games() {
    let mut p = under_a_menu();
    p.g.core.games_windows(None);
    p.settle();
    let Rect { x, y, w, h } = p.window();
    assert!([[x, y], [x + w, y + h], p.middle()].iter().all(|at| p.hits.covered(*at)));
    p.now.menu_open = false;
    p.settle();
    assert!(!p.hits.covered(p.middle()));
    // Nor before anybody has said anything.
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    p.act(Action::TogglePin);
    p.now.menu_open = true;
    p.settle();
    assert!(p.hits.covered(p.middle()));
}

#[test]
fn nothing_lights_up_under_a_menu_of_the_game() {
    let mut p = under_a_menu();
    let dark = p.g.list.vertices.clone();
    let mut with = |at| {
        p.now.mouse = Some(at);
        p.settle();
        p.g.list.vertices.clone()
    };
    assert_eq!(with([1600.0, 500.0]), dark);
    assert_ne!(with([1400.0, 500.0]), dark, "its cell is marked beside the map");
}

#[test]
fn a_drag_goes_on_over_a_menu_of_the_game() {
    let mut p = under_a_menu();
    let (from, to) = ([1450.0, 500.0], [1600.0, 400.0]);
    let before = p.units(from);
    p.now.mouse = Some(from);
    p.frame();
    p.act(Action::Hold(Hold::Map, from));
    p.now.mouse = Some(to);
    p.frame();
    let after = p.units(to);
    assert!((0..2).all(|i| (before[i] - after[i]).abs() < 0.5), "{before:?} {after:?}");
}

/// The game has its menu open for as long as somebody lies there, up to an hour.
#[test]
fn a_fallen_player_can_open_the_map_with_the_key() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    p.now.menu_open = true;
    p.settle();
    assert!(!p.hits.toggles, "it may mean something else in a menu");
    p.now.fallen = true;
    p.settle();
    assert!(p.hits.toggles);
    p.after(Action::ToggleFull);
    (0..30).for_each(|_| _ = p.frame());
    assert!(p.hits.full == Full::Pinned && p.hits.toggles);
    p.after(Action::ToggleFull);
    assert_eq!(p.hits.full, Full::Hidden);
}

#[test]
fn nothing_opens_while_everything_hides() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    assert!(p.hits.toggles);
    for by_command in [false, true] {
        p.now.visible = by_command;
        p.act(Action::Show(!by_command));
        p.settle();
        assert!(!p.hits.toggles);
        p.after(Action::ToggleFull);
        p.now.visible = true;
        p.after(Action::Show(true));
        assert!(!p.is_open() && p.hits.toggles, "it does not come later");
    }
    p.now.zone = 11; // without a map
    p.settle();
    assert!(p.hits.toggles);
    assert!(p.after(Action::ToggleFull).is_open());
    // Open, it comes back after a cutscene, and stays when the key is pressed in it.
    p.now.visible = false;
    p.settle();
    p.after(Action::ToggleFull);
    p.now.visible = true;
    p.settle();
    assert!(p.is_open());
}

#[test]
fn what_can_be_clicked_in_each_state() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    let switches: Vec<_> = Layer::on_map(false).map(|l| Action::ToggleLayer(ViewKind::Full, l)).collect();
    let always =
        [Action::TogglePin, Action::ToggleMaximized, Action::CloseFull, Action::Settings, Action::List(Choose::Region)];
    // The last is the button for a widescan, which this game does not allow.
    let always = [&always[..], &switches, &[Action::Nothing]].concat();
    let does = |p: &Player| p.hits.buttons.iter().map(|b| b.does).collect::<Vec<_>>();
    let check = |p: &Player, more: &[Action]| {
        let all = does(p);
        assert_eq!(all.len(), always.len() + more.len(), "{all:?}");
        assert!(always.iter().chain(more).all(|a| all.contains(a)), "{all:?}");
        let ours = p.all();
        for (i, b) in p.hits.buttons.iter().enumerate() {
            let r = rect(b.area);
            let inside = r.x >= ours.x && r.y >= ours.y && r.x + r.w <= ours.x + ours.w && r.y + r.h <= ours.y + ours.h;
            // The exits on the map are smaller than the window's own.
            let exit = matches!(b.does, Action::Go(_) | Action::GoZone(_)) && r.x > p.window().x;
            let least = if exit { 15.0 } else { 25.0 };
            assert!(inside && r.w >= least && r.h >= least, "{b:?}");
            // Nothing lies on another button.
            for other in &p.hits.buttons[i + 1..] {
                assert!(!b.area.has(other.area.middle), "{b:?} {other:?}");
            }
        }
        assert_eq!(p.hits.holds.iter().map(|h| h.0).collect::<Vec<_>>(), [Hold::Map, Hold::Zoom]);
    };
    // Only a zone with several maps has a list of them. The last two are the map's exits.
    let title = [Action::List(Choose::Zone(0)), Action::List(Choose::Map)];
    let here = [&title[..], &[Action::Go(JEUNO), Action::GoZone(11)]].concat();
    check(&p, &[&here[..], &[Action::Centre]].concat());
    p.after(Action::Go(UPSTAIRS));
    check(&p, &[&title[..], &[Action::Back, Action::Centre]].concat());
    p.after(Action::Go(JEUNO));
    check(&p, &[Action::List(Choose::Zone(1)), Action::Back, Action::Centre, Action::Go(HERE)]);
    p.after(Action::Centre);
    check(&p, &[&here[..], &[Action::Back]].concat());
    p.drag(Hold::Map, p.middle(), [50.0, 0.0]);
    check(&p, &[&here[..], &[Action::Back, Action::Centre]].concat());
}

/// Only where the pack has one is there a switch for the hand-drawn way, and only on the full map.
#[test]
fn a_hand_drawn_way_has_a_switch_only_on_its_map() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    let Done::Index(mut index) = index() else { panic!() };
    let zone = std::sync::Arc::make_mut(&mut index).zones.get_mut(&9).unwrap();
    zone.maps.get_mut(&0).unwrap().route = true;
    p.g.core.done(Done::Index(index));
    p.settle();
    let switch = Action::ToggleLayer(ViewKind::Full, Layer::Route);
    let has = |p: &Player| p.hits.buttons.iter().any(|b| b.does == switch);
    let in_menu = |p: &mut Player| {
        let [x, y] = p.middle();
        p.after(Action::OpenMenu([x + 40.0, y + 90.0]));
        let has = p.hits.choices.iter().any(|b| b.does == switch);
        p.after(Action::CloseMenu);
        has
    };
    assert!(has(&p) && in_menu(&mut p));
    let asks = |p: &mut Player| {
        p.g.core.device_lost();
        p.g.frame(&p.now);
        p.g.frame(&p.now);
        let routes: Vec<_> = p.g.wanted.tiles.iter().map(|t| t.route).collect();
        p.settle();
        assert!(!routes.is_empty() && routes.iter().all(|r| *r == routes[0]), "{routes:?}");
        routes[0]
    };
    assert!(!asks(&mut p), "off at the start");
    p.after(switch);
    assert!(asks(&mut p));
    p.after(Action::Go(UPSTAIRS));
    assert!(!has(&p) && !in_menu(&mut p) && !asks(&mut p), "it is on, but this map has none");
    p.after(Action::Back);
    assert!(has(&p) && asks(&mut p));
    p.after(Action::CloseFull);
    assert!(!asks(&mut p), "the minimap never shows it");
    p.g.core.chat();
    p.after(Action::ToggleLayer(ViewKind::Minimap, Layer::Route));
    let says = p.g.core.chat();
    assert!(says.is_some_and(|s| s.contains("full map")) && !asks(&mut p));
}

#[test]
fn in_a_strip_without_room_no_button_lies_on_another_one() {
    let look = PAPER.replacen("margin = 43", "margin = 300", 1);
    assert_ne!(look, PAPER);
    let mut p = Player::of(Game::new(&look), SCREEN, 0.0, 0.0);
    p.after(Action::ToggleFull);
    let strip: Vec<_> =
        p.hits.buttons.iter().map(|b| rect(b.area)).filter(|r| r.x + r.w <= p.window().x + 1.0).collect();
    assert!(strip.len() > 9, "{strip:?}");
    for (n, a) in strip.iter().enumerate() {
        for b in &strip[..n] {
            assert!(a.x != b.x || a.y + a.h <= b.y + 1.0 || b.y + b.h <= a.y + 1.0, "{a:?} {b:?}");
        }
    }
}

#[test]
fn an_exit_is_only_where_it_can_be_seen() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    (0..4).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    let exit = |p: &Player| p.hits.buttons.iter().find(|b| b.does == Action::Go(JEUNO)).map(|b| rect(b.area));
    let whole = exit(&p).unwrap();
    let (mut cut, mut gone) = (0, 0);
    let m = p.middle();
    p.act(Action::Hold(Hold::Map, m));
    // Over the whole window and past its edges: behind the strip and the header.
    for i in 0..60 * 35 {
        p.now.mouse = Some([m[0] - 1300.0 + 40.0 * (i % 60) as f32, m[1] - 400.0 + 40.0 * (i / 60) as f32]);
        p.frame();
        let Some(e) = exit(&p) else {
            gone += 1;
            continue;
        };
        let w = p.window();
        assert!(e.x >= w.x && e.y >= w.y && e.x + e.w <= w.x + w.w && e.y + e.h <= w.y + w.h, "{e:?}");
        cut += usize::from(e.w < whole.w - 0.5 || e.h < whole.h - 0.5);
        for b in p.hits.buttons.iter().filter(|b| matches!(b.does, Action::Centre | Action::Settings)) {
            for (x, y) in [(0.01, 0.01), (0.99, 0.01), (0.01, 0.99), (0.99, 0.99), (0.5, 0.5)] {
                assert!(!b.area.has([e.x + x * e.w, e.y + y * e.h]), "{e:?} lies on {b:?}");
            }
        }
    }
    assert!(cut > 20 && gone > 20, "{cut} {gone}");
}

#[test]
fn an_icon_says_where_it_leads_over_everything_on_the_map() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    (0..3).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    let icon = p.hits.buttons.iter().find(|b| b.does == Action::GoZone(11)).unwrap().area.middle;
    // What comes last, below the header with its names: a tooltip, or the window's own controls.
    let said = |p: &Player| {
        let last = p.g.list.batches.last().unwrap();
        let v = &p.g.list.vertices[last.first as usize..];
        last.tex == Tex::Labels && v.iter().any(|v| v.y > p.window().y)
    };
    assert!(!said(&p));
    p.now.mouse = Some(icon);
    p.settle();
    assert!(said(&p));
    // Not while the map is dragged, and not behind the strip with the letters.
    p.act(Action::Hold(Hold::Map, icon));
    p.frame();
    assert!(!said(&p));
    let strip = [icon[0], p.window().y + 10.0];
    p.now.mouse = Some(strip);
    p.frame();
    p.act(Action::Drop(strip));
    p.settle();
    assert!(!said(&p) && !p.does(Action::GoZone(11)));
}

#[test]
fn the_exits_come_for_the_last_map_however_fast_it_changes() {
    // The tile thread is busy while the map changes, so what it brings is often for a map that is gone, or here again.
    for slow in 1..8 {
        let mut p = Player::new(SCREEN, 0.0, 0.0);
        p.g.slow = slow;
        for every in 1..12 {
            for maps in [&[JEUNO, HERE][..], &[JEUNO, HERE, JEUNO], &[UPSTAIRS, HERE], &[JEUNO, UPSTAIRS, JEUNO, HERE]]
            {
                for map in maps {
                    p.act(Action::Go(*map));
                    (0..every).for_each(|_| _ = p.frame());
                }
                p.settle();
                let exit = if maps.last() == Some(&HERE) { Action::Go(JEUNO) } else { Action::Go(HERE) };
                assert!(p.does(exit), "no exits after {maps:?}, {slow} {every}");
            }
        }
    }
}

/// The names that were asked for last: of the region, the zone and the map.
fn names(p: &Player) -> [String; 3] {
    [0, 1, 2].map(|i| match &p.g.wanted.labels.items[i] {
        Art::Text { text, .. } => text.clone(),
        _ => panic!("no text"),
    })
}

#[test]
fn another_map_draws_new_names_and_nothing_else_again() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    // Before it opens, so that they are there when it does; the labels only when it has.
    assert_eq!((names(&p), p.g.wanted.data), (["Fauregandi", "Pso'Xja", "Map 0"].map(String::from), None));
    let art = p.g.wanted.art.clone();
    let labels = |p: &Player| p.g.list.batches.iter().any(|b| b.tex == Tex::Labels);
    p.act(Action::ToggleFull);
    p.frame();
    assert!(labels(&p), "the first frame has no name");
    for (map, want) in [
        (UPSTAIRS, ["Fauregandi", "Pso'Xja", "Map 1"]),
        (JEUNO, ["Jeuno", "Jeuno", ""]),
        (HERE, ["Fauregandi", "Pso'Xja", "Map 0"]),
    ] {
        p.act(Action::Go(map));
        p.frame();
        // Jeuno's name takes a moment; until then none shows, and never the wrong one.
        assert_eq!(labels(&p), map == UPSTAIRS, "{map:?}");
        let frames = (1..).find(|_| (p.frame(), labels(&p)).1).unwrap();
        assert!(frames < 10, "{frames}");
        p.settle();
        assert_eq!(names(&p), want);
    }
    assert_eq!(
        p.g.wanted.art[Widget::Minimap].version,
        art[Widget::Minimap].version,
        "the minimap's pictures were drawn again"
    );
}

#[test]
fn without_a_map_it_says_so() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    p.now.zone = 11;
    p.settle();
    assert!(p.g.list.vertices.is_empty(), "the minimap hides");
    p.after(Action::ToggleFull);
    assert_eq!(names(&p), ["Jeuno", "Nowhere", ""]);
    assert!(p.is_open() && p.g.renderer.view(&p.g.list).is_none());
    assert!(p.g.wanted.map.is_none() && p.g.wanted.tiles.is_empty() && p.g.wanted.data.is_none());
    p.now.zone = 1234;
    p.settle();
    assert_eq!(names(&p), ["", "Zone 1234", ""]);
    // From there to a map and back.
    p.after(Action::GoZone(10));
    assert_eq!(p.view().0, JEUNO);
    p.after(Action::Back);
    assert!(p.g.renderer.view(&p.g.list).is_none());
    // A floor without a map in a zone that has others: those can be chosen.
    (p.now.zone, p.now.map) = (9, Some(7));
    p.settle();
    assert_eq!(names(&p), ["Fauregandi", "Pso'Xja", "No map yet"]);
    p.after(Action::List(Choose::Map));
    assert_eq!(p.choices(), [Action::Go(HERE), Action::Go(UPSTAIRS)]);
    p.after(Action::Go(HERE)).check();
    assert_eq!(p.view().0, HERE);
}

#[test]
fn an_exit_to_nowhere_leaves_everything_as_it_is() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    p.after(Action::Go(JEUNO));
    let before = picture(&p);
    for there in [Action::GoZone(11), Action::GoZone(999), Action::Go(MapId { zone: 9, map: 77 })] {
        p.act(there);
        p.frame();
        assert!(p.g.list.vertices.len() > before.0.len(), "it says nothing");
        assert_eq!((p.view().0, &p.hits), (JEUNO, &before.1));
        // A short message: gone after three seconds.
        p.wait(3.0);
        assert!(picture(&p) == before);
    }
}

#[test]
fn a_damaged_map_sends_you_back() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    p.after(Action::Go(UPSTAIRS));
    let before = picture(&p);
    p.act(Action::Go(JEUNO));
    p.frame();
    p.g.core.done(Done::NoMap(JEUNO));
    p.frame();
    assert_eq!(p.view().0, UPSTAIRS);
    p.wait(3.0);
    p.settle();
    assert!(picture(&p) == before);
    // Now it is known.
    p.after(Action::GoZone(10));
    assert_eq!(p.view().0, UPSTAIRS);
}

#[test]
fn closing_it_shows_the_minimap_at_once_and_as_sharp_as_before() {
    for screen in [SCREEN, [1280, 720], [3840, 2160]] {
        let mut p = Player::closed(screen, 30.0, -200.0);
        let before = picture(&p);
        p.after(Action::ToggleFull);
        for i in 0..12 {
            p.after(Action::ZoomAt { closer: true, at: p.middle() });
            p.drag(Hold::Map, p.middle(), [900.0 - 150.0 * i as f32, 300.0]);
        }
        for map in [JEUNO, UPSTAIRS] {
            p.after(Action::Go(map)).after(Action::ZoomIn).after(Action::ZoomIn);
        }
        p.act(Action::CloseFull);
        p.frame();
        // The same places in the same textures: not one tile was thrown out.
        assert!(picture(&p) == before, "{screen:?}");
    }
}

#[test]
fn it_opens_without_a_hole_and_comes_back_after_lost_textures() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    p.act(Action::ToggleFull);
    p.frame();
    assert_eq!(p.view().0, HERE, "the coarsest tile was there all along");
    p.check();
    p.settle();
    let before = picture(&p);
    p.g.renderer.lose_everything();
    p.g.core.device_lost();
    p.settle();
    assert!(picture(&p) == before);
}

#[test]
fn the_arrow_shows_on_the_players_map_only() {
    // Turning changes the arrow, and nothing else in the full map.
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    let turned = |p: &mut Player| {
        let before = p.g.list.vertices.clone();
        p.now.heading += 1.0;
        p.frame();
        before.iter().zip(&p.g.list.vertices).filter(|(a, b)| a != b).count()
    };
    assert_eq!(turned(&mut p), 6);
    p.after(Action::Go(UPSTAIRS));
    assert_eq!(turned(&mut p), 0);
}

/// Everything at random, also a tile thread that lags behind: whatever is drawn is the right piece of the right map, inside the
/// window and without a hole, and in the end the way back to the player still works.
#[test]
fn a_rough_day_with_the_full_map() {
    let mut seed = 0x9E37_79B9_7F4A_7C15_u64;
    let mut random = |n: u64| {
        seed ^= seed << 13;
        seed ^= seed >> 7;
        seed ^= seed << 17;
        seed % n
    };
    let mut open = 0;
    for round in 0..48 {
        let mut p = Player::of(Game::themed(PAPER), SCREENS[round % SCREENS.len()], 0.0, 0.0);
        let mut on_the_way = std::collections::VecDeque::new();
        for _ in 0..500 {
            let screen = p.g.screen;
            let mut place = || [0, 1].map(|i| random(screen[i] as u64 + 200) as f32 - 100.0);
            let (a, b) = (place(), place());
            let hold = [Hold::Map, Hold::Map, Hold::Zoom, Hold::List][random(4) as usize];
            match random(70) {
                0..4 => p.act(Action::ToggleFull),
                4 => p.act(Action::CloseFull),
                5 | 6 => p.act(Action::TogglePin),
                7..10 => p.act(Action::Back),
                10 => p.act(Action::Centre),
                11..14 => p.act(Action::Go([HERE, UPSTAIRS, JEUNO, MapId { zone: 9, map: 5 }][random(4) as usize])),
                14 => p.act(Action::GoZone(9 + random(4) as u16)),
                15..20 => p.act(Action::ZoomAt { closer: random(3) > 0, at: a }),
                20..23 => p.act([Action::ZoomIn, Action::ZoomOut][random(2) as usize]),
                23..30 => p.act(Action::Hold(hold, a)),
                30..34 => p.act(Action::Drop(a)),
                34 => p.act(Action::Hold(hold, [f32::NAN, f32::INFINITY])),
                35 => p.act(Action::Drop([f32::NEG_INFINITY, 1e38])),
                36 => p.act(Action::ZoomAt { closer: true, at: [f32::NAN, 1e38] }),
                37 => p.now.menu_open = random(3) == 0,
                38 => p.now.visible = random(4) != 0,
                39 => p.now.map = Some(random(3) as u8),
                40 => (p.now.zone, p.now.map) = (9 + random(4) as u16, Some(0)),
                41 => {
                    p.g.renderer.lose_everything();
                    p.g.core.device_lost();
                }
                42 => p.g.screen = SCREENS[random(SCREENS.len() as u64) as usize],
                43 => p.now.at.east = [f32::NAN, 1e30, 500.0, -80.0][random(4) as usize],
                44..47 => {
                    p.act(Action::List(
                        [Choose::Region, Choose::Zone(random(4) as u16), Choose::Map][random(3) as usize],
                    ));
                }
                47 => p.act(Action::Scroll { down: random(2) == 0 }),
                48 => p.act(Action::Escape),
                _ => p.now.mouse = [Some(b), Some(b), Some([f32::NAN, 0.0]), None][random(4) as usize],
            }
            p.now.number += random(2) as u32;
            p.now.at.north = (p.now.at.north + random(60) as f32 - 29.5).clamp(-600.0, 600.0);
            p.g.clock += 1.0 / 60.0;
            p.g.core.frame(p.g.clock, p.g.screen, &p.now, &mut p.g.list);
            p.g.core.hits(&mut p.hits);
            let whole = random(6) != 0;
            p.g.renderer.draw(&mut p.g.list, if whole { usize::MAX } else { 0 });
            if p.g.list.uploads.is_empty() {
                p.check();
                open += usize::from(p.is_open());
            }
            if let Some(w) = p.g.core.wanted() {
                p.g.wanted = w;
            }
            if random(3) != 0 {
                on_the_way.extend(p.g.worker.step(&p.g.wanted));
            }
            if random(2) == 0
                && let Some(d) = on_the_way.pop_front()
            {
                p.g.core.done(d);
            }
        }
        on_the_way.into_iter().for_each(|d| p.g.core.done(d));
        p.now = snapshot(p.now.number, 0.0, 0.0, 0.0);
        p.settle();
        p.act(Action::CloseFull);
        p.after(Action::ToggleFull).after(Action::Centre).check();
        assert_eq!(p.view().0, HERE);
        near(p.view().1, [256.0; 2], 0.1);
    }
    assert!(open > 4000, "{open}: hardly ever open");
}

#[test]
fn screens_that_make_no_sense_neither_panic_nor_draw_outside() {
    for screen in
        [[0, 0], [1, 1], [3, 2], [16384, 1], [1, 16384], [16384, 16384], [u32::MAX, 9], [300, 900], [16384, 200]]
    {
        let mut p = Player { g: Game::new(PAPER), now: snapshot(1, 0.0, 0.0, 0.0), hits: Hits::default() };
        p.g.screen = screen;
        p.act(Action::ToggleFull);
        for _ in 0..60 {
            p.frame();
            p.check();
            for v in &p.g.list.vertices {
                assert!(v.x >= 0.0 && v.x <= screen[0] as f32 && v.y >= 0.0 && v.y <= screen[1] as f32, "{v:?}");
            }
        }
    }
}

/// Its own window, not maximized, as the mouse of a player has it: every event goes the way that it goes in the game.
struct Windowed {
    p: Player,
    mouse: Mouse,
}

const EVERY_SIDE: [Edge; 8] = [
    Edge { x: -1, y: -1 },
    Edge { x: 0, y: -1 },
    Edge { x: 1, y: -1 },
    Edge { x: 1, y: 0 },
    Edge { x: 1, y: 1 },
    Edge { x: 0, y: 1 },
    Edge { x: -1, y: 1 },
    Edge { x: -1, y: 0 },
];
/// But for the rounding of what is between two pixels.
fn within(r: Rect, all: Rect) -> bool {
    let all = all.grown(0.1);
    r.x >= all.x && r.y >= all.y && r.x + r.w <= all.x + all.w && r.y + r.h <= all.y + all.h
}

const ALL_OF_IT: Edge = Edge { x: 0, y: 0 };

impl Windowed {
    fn new(look: &str, screen: [u32; 2]) -> Self {
        let mut p = Player::of(Game::new(look), screen, 0.0, 0.0);
        p.after(Action::ToggleFull).after(Action::ToggleMaximized);
        Self { p, mouse: Mouse::default() }
    }

    fn all(&self) -> Rect {
        self.p.all()
    }

    /// Whether the event was kept from the game.
    fn event(&mut self, kind: MouseKind, at: [f32; 2]) -> bool {
        let answer = self.mouse.event(&self.p.hits, MouseEvent { kind, at });
        self.p.now.mouse = Some(at);
        answer.action.into_iter().for_each(|action| self.p.act(action));
        self.p.frame();
        answer.used
    }

    fn drag(&mut self, from: [f32; 2], by: [f32; 2]) {
        self.event(MouseKind::Move { down: false }, from);
        assert!(self.event(MouseKind::LeftDown, from), "the press at {from:?} is the game's");
        let mut to = from;
        for i in 1..=8 {
            to = [0, 1].map(|n| from[n] + by[n] * i as f32 / 8.0);
            self.event(MouseKind::Move { down: true }, to);
        }
        assert!(self.event(MouseKind::LeftUp, to), "the release is the game's");
        self.p.settle();
    }

    /// A place where a press takes hold of this side, by the same rules as in the game.
    fn grab(&self, side: Edge) -> [f32; 2] {
        let holds = self.p.hits.holds.iter().filter(|(hold, _)| *hold == Hold::Frame(side));
        let spots = holds.flat_map(|(_, area)| {
            let r = rect(*area);
            (1..40).flat_map(move |i| [0.5, 0.9].map(|n| [r.x + r.w * i as f32 / 40.0, r.y + r.h * n]))
        });
        let mut free = spots.filter(|at| {
            let answer = Mouse::default().event(&self.p.hits, MouseEvent { kind: MouseKind::LeftDown, at: *at });
            answer.action == Some(Action::Hold(Hold::Frame(side), *at))
        });
        free.next().unwrap_or_else(|| panic!("nothing takes hold of {side:?} on {:?}", self.p.g.screen))
    }

    fn pull(&mut self, side: Edge, by: [f32; 2]) {
        self.drag(self.grab(side), by);
    }

    /// All of it can be reached, nothing lies on anything else, and the map shows without a hole.
    fn check(&self) {
        let ([w, h], all) = (self.p.g.screen.map(|v| v as f32), self.all());
        assert!(all.and(Rect { x: 0.0, y: 0.0, w, h }) == all, "{all:?} leaves {w} {h}");
        self.p.check();
        let window = self.p.window();
        let of_window = |b: &&rm_core::input::Button| !matches!(b.does, Action::Go(_) | Action::GoZone(_));
        let buttons: Vec<_> = self.p.hits.buttons.iter().filter(of_window).map(|b| (b.does, rect(b.area))).collect();
        for (n, (does, a)) in buttons.iter().enumerate() {
            let inside = a.w > 0.0 && a.h > 0.0 && within(*a, all);
            assert!(inside, "{does:?} {a:?} leaves {all:?}");
            let on_map = a.and(window);
            assert!(on_map.w * on_map.h < 1.0, "{does:?} lies on the map");
            for (other, b) in &buttons[..n] {
                let both = a.and(*b);
                assert!(both.w <= 1.0 || both.h <= 1.0, "{does:?} {a:?} lies on {other:?} {b:?} in {all:?}");
            }
        }
        for action in [Action::ToggleMaximized, Action::TogglePin, Action::CloseFull, Action::Settings] {
            assert!(self.p.does(action), "{action:?}");
        }
        EVERY_SIDE.into_iter().chain([ALL_OF_IT]).for_each(|side| _ = self.grab(side));
    }
}

#[test]
fn it_is_maximized_until_the_player_changes_that() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    let whole = p.hits.ours;
    assert!(!p.hits.holds.iter().any(|(hold, _)| matches!(hold, Hold::Frame(_))), "nothing moves it");
    p.after(Action::ToggleMaximized);
    let own = p.all();
    assert!(own.w < rect(whole.unwrap()).w && p.g.wanted.keep.own.maximized == Some(false));
    p.after(Action::ToggleMaximized);
    assert_eq!((p.hits.ours, p.g.wanted.keep.own.maximized), (whole, None));
    p.after(Action::ToggleMaximized).after(Action::ToggleFull).after(Action::ToggleFull);
    assert_eq!(p.all(), own, "it opens as it was closed");
}

#[test]
fn the_header_moves_the_window_and_nothing_else_does() {
    for look in [PAPER, CHALK] {
        let mut w = Windowed::new(look, SCREEN);
        let (before, units) = (w.all(), w.p.view().1);
        w.pull(ALL_OF_IT, [-150.0, 40.0]);
        assert_eq!(w.all(), before.moved([-150.0, 40.0]));
        assert!((0..2).all(|i| (w.p.view().1[i] - units[i]).abs() < 0.5), "the map goes with it");
        w.check();
        // The map moves alone, and what can be clicked in the title stays that.
        let (before, units) = (w.all(), w.p.view().1);
        w.p.after(Action::ZoomIn).after(Action::ZoomIn);
        w.drag(w.p.middle(), [60.0, 50.0]);
        assert!(w.all() == before && w.p.view().1 != units);
        for does in [Action::List(Choose::Region), Action::TogglePin, Action::ToggleMaximized] {
            let at = w.p.hits.buttons.iter().find(|b| b.does == does).unwrap().area.middle;
            w.drag(at, [0.0, 200.0]);
            assert_eq!(w.all(), before, "{does:?}");
            assert!(w.p.hits.menu.is_none() && w.p.hits.full == Full::Open);
        }
        let zones = Action::List(Choose::Zone(0));
        let at = w.p.hits.buttons.iter().find(|b| b.does == zones).unwrap().area.middle;
        w.drag(at, [0.0; 2]);
        assert!(w.p.hits.menu.is_some() && w.all() == before);
    }
}

/// The size of the interface is for the controls. The window stays where the player has put it, unless they no longer fit.
#[test]
fn another_size_of_the_interface_leaves_the_window_where_it_is() {
    for look in [PAPER, CHALK] {
        let mut w = Windowed::new(look, SCREEN);
        w.p.after(Action::ZoomIn).after(Action::ZoomIn);
        w.pull(ALL_OF_IT, [-150.0, 40.0]);
        let (before, zoom) = (w.all(), w.p.view().2);
        for size in [70, 120, 100] {
            w.p.after(Action::InterfaceTo(Some(size)));
            w.p.settle();
            assert_eq!(w.all(), before, "{size}");
            assert!((w.p.view().2 / zoom - 1.0).abs() < 1e-3, "{size}");
            w.check();
        }
        for size in [70, 150] {
            w.p.after(Action::InterfaceTo(Some(size)));
            w.p.settle();
            for by in [-9000.0, 9000.0] {
                w.pull(
                    Edge { x: 1, y: if look == PAPER { 1 } else { -1 } },
                    [by, if look == PAPER { by } else { -by }],
                );
                w.check();
            }
        }
    }
}

/// The mouse stops at the first pixel of the screen, and the game must not get that one.
#[test]
fn it_can_be_grabbed_at_the_edge_of_the_screen() {
    let mut w = Windowed::new(PAPER, SCREEN);
    w.pull(ALL_OF_IT, [-9000.0, -9000.0]);
    let (a, y) = (w.all(), w.all().middle()[1]);
    assert_eq!([a.x, a.y], [0.0; 2]);
    w.drag([0.0, y], [40.0, 0.0]);
    assert_eq!(w.all().x, 40.0);
    assert!(!w.event(MouseKind::LeftDown, [w.all().x + w.all().w, y]), "the first pixel beside it");
}

/// The next press ends a hold whose release never came.
#[test]
fn nothing_stays_at_the_mouse_after_a_lost_release() {
    let mut w = Windowed::new(PAPER, SCREEN);
    let (title, map) = (w.grab(ALL_OF_IT), w.p.middle());
    w.event(MouseKind::LeftDown, title);
    w.event(MouseKind::Move { down: true }, [title[0] + 30.0, title[1]]);
    let all = w.all();
    w.event(MouseKind::LeftDown, map);
    w.event(MouseKind::Move { down: true }, [map[0] + 50.0, map[1] + 20.0]);
    w.event(MouseKind::LeftUp, [map[0] + 50.0, map[1] + 20.0]);
    w.p.settle();
    assert_eq!(w.all(), all);
    let units = w.p.view().1;
    w.event(MouseKind::Move { down: false }, [map[0] - 90.0, map[1] - 90.0]);
    w.p.settle();
    assert_eq!(w.p.view().1, units);
}

/// Also when all characters share one that was moved, and while the mouse holds it.
#[test]
fn the_window_goes_back_to_its_first_place() {
    let mut w = Windowed::new(PAPER, SCREEN);
    let first = w.all();
    w.pull(ALL_OF_IT, [-200.0, 90.0]);
    w.p.act(Action::Share);
    w.p.settle();
    let title = w.grab(ALL_OF_IT);
    w.event(MouseKind::LeftDown, title);
    w.event(MouseKind::Move { down: true }, [title[0] + 50.0, title[1]]);
    w.p.after(Action::ResetWindow);
    w.event(MouseKind::LeftUp, title);
    assert_eq!(w.all(), first);
}

#[test]
fn each_edge_and_corner_resizes_and_the_zoom_stays() {
    for screen in [SCREEN, [1280, 720], [3840, 2160]] {
        let mut w = Windowed::new(PAPER, screen);
        w.p.after(Action::ZoomIn).after(Action::ZoomIn);
        let zoom = w.p.view().2;
        for side in EVERY_SIDE {
            let a = w.all();
            w.pull(side, [f32::from(side.x) * 24.0, f32::from(side.y) * 18.0]);
            let b = w.all();
            let more = [f32::from(side.x.abs()) * 24.0, f32::from(side.y.abs()) * 18.0];
            assert!((b.w - a.w - more[0]).abs() <= 1.0 && (b.h - a.h - more[1]).abs() <= 1.0, "{side:?} {a:?} {b:?}");
            w.check();
            assert!((w.p.view().2 / zoom - 1.0).abs() < 1e-3, "the map keeps its size");
        }
    }
}

#[test]
fn every_part_works_at_the_least_and_the_most() {
    at_the_least_and_the_most(PAPER, 100);
}

/// With the header below the map and the strip at its right.
#[test]
fn and_so_it_does_in_the_other_look() {
    at_the_least_and_the_most(CHALK, 100);
}

#[test]
fn and_in_a_small_interface() {
    for percent in [50, 75] {
        at_the_least_and_the_most(PAPER, percent);
    }
}

#[test]
fn and_in_a_large_one() {
    at_the_least_and_the_most(PAPER, 150);
}

/// The smallest and the largest window on every screen, in two corners of it, with all that can open there.
fn at_the_least_and_the_most(look: &str, percent: u32) {
    // On an upright screen the other look has no room for a full map at all, and neither has a large interface.
    let upright = (look == PAPER && percent <= 100).then_some([1080, 1920]);
    let look = look.replace("interface-size = 100", &format!("interface-size = {percent}"));
    for screen in SCREENS.into_iter().chain(upright) {
        let mut w = Windowed::new(&look, screen);
        let [width, height] = screen.map(|v| v as f32);
        let mut pins = 0.0;
        for by in [[-9e3, -9e3], [9e3, 9e3]] {
            w.pull(Edge { x: 1, y: 1 }, by);
            w.pull(Edge { x: -1, y: -1 }, by.map(|v| -v));
            for corner in [[-9e3, -9e3], [9e3, 9e3]] {
                w.pull(ALL_OF_IT, corner);
                w.check();
                let r = w.p.window();
                let inside = |area: Option<Area>| {
                    let r = rect(area.expect("nothing opened"));
                    assert!(within(r, Rect { x: 0.0, y: 0.0, w: width, h: height }), "{r:?} leaves {screen:?}");
                };
                for share in [0.2, 0.8] {
                    let at = [r.x + r.w * share, r.y + r.h * share];
                    w.p.after(Action::OpenMenu(at));
                    inside(w.p.hits.menu);
                    w.p.hits.choices.iter().for_each(|choice| inside(Some(choice.area)));
                    w.p.after(Action::CloseMenu);
                }
                w.p.after(Action::List(Choose::Zone(0)));
                inside(w.p.hits.menu);
                w.p.after(Action::CloseMenu);
                pins += 1.0;
                w.p.after(Action::AddPin([200.0 + pins, 220.0]));
                inside(w.p.hits.panel);
                w.p.after(Action::PinDone);
            }
        }
    }
}

#[test]
fn clicks_beside_the_window_are_the_games() {
    let mut w = Windowed::new(PAPER, SCREEN);
    w.pull(ALL_OF_IT, [-60.0, 30.0]);
    let r = w.all();
    let (left, right, top, bottom) = (r.x, r.x + r.w, r.y, r.y + r.h);
    let [x, y] = r.middle();
    let beside = [[left - 2.0, y], [right + 2.0, y], [x, top - 2.0], [x, bottom + 2.0], [5.0, 5.0]];
    let inside = [[left + 2.0, y], [right - 2.0, y], [x, top + 2.0], [x, bottom - 2.0], [x, y]];
    for (places, ours) in [(beside, false), (inside, true)] {
        for at in places {
            for kind in [MouseKind::LeftDown, MouseKind::LeftUp, MouseKind::Wheel(120), MouseKind::RightDown] {
                assert_eq!(w.event(kind, at), ours, "{kind:?} at {at:?}");
            }
            w.event(MouseKind::RightUp, at);
            w.p.after(Action::CloseMenu);
        }
    }
    assert_eq!(w.all(), r);
}

#[test]
fn a_reload_and_another_screen_find_the_window_again() {
    let mut w = Windowed::new(PAPER, SCREEN);
    w.pull(Edge { x: 1, y: 1 }, [-120.0, -60.0]);
    w.pull(ALL_OF_IT, [9e3, 200.0]);
    let there = w.all();
    let text = w.p.g.wanted.keep.own.write().unwrap();
    assert!(text.contains("[fullmap]") && text.contains("maximized = false"), "{text}");

    let Done::Files(mut files) = files(PAPER) else { panic!() };
    let mut own = rm_core::settings::Settings::default();
    assert_eq!(own.read(&text), vec![]);
    files.own = Some((Name::default(), own));
    let mut again = Game::new(PAPER);
    again.core.done(Done::Files(files));
    let mut p = Player::of(again, SCREEN, 0.0, 0.0);
    p.after(Action::ToggleFull);
    let mut w = Windowed { p, mouse: Mouse::default() };
    assert_eq!(w.all(), there);
    for screen in SCREENS {
        w.p.g.screen = screen;
        w.p.settle();
        w.check();
    }
    w.p.g.screen = SCREEN;
    w.p.settle();
    assert_eq!(w.all(), there, "back on the first screen it is as before");
    w.p.after(Action::ResetWindow);
    let middle = w.all().middle();
    assert!((middle[0] - 960.0).abs() <= 1.0 && (middle[1] - 540.0).abs() <= 1.0 && w.all().w > there.w);
    assert_eq!(w.p.g.wanted.keep.own.maximized, Some(false), "it is still a window");
}

/// Not one picture is made while the window changes, and the settings are written once.
#[test]
fn resizing_makes_no_pictures() {
    let mut w = Windowed::new(PAPER, SCREEN);
    let versions = |w: &Windowed| {
        let wanted = &w.p.g.wanted;
        (wanted.art.iter().map(|(_, a)| a.version).collect::<Vec<_>>(), wanted.labels.version, wanted.pin_art.version)
    };
    let (before, kept) = (versions(&w), w.p.g.wanted.keep.version);
    let from = w.grab(Edge { x: 1, y: 1 });
    w.event(MouseKind::LeftDown, from);
    for i in 0..200 {
        w.event(MouseKind::Move { down: true }, [from[0] - i as f32 * 3.0, from[1] - i as f32]);
        assert!(w.p.g.renderer.came.iter().all(|tex| matches!(tex, Tex::Tile(_))), "{:?}", w.p.g.renderer.came);
        assert_eq!((versions(&w), w.p.g.wanted.keep.version), (before.clone(), kept));
        w.p.check();
    }
    w.event(MouseKind::LeftUp, [from[0] - 600.0, from[1] - 200.0]);
    w.p.settle();
    let after = versions(&w);
    assert!(after.0 == before.0 && after.1 <= before.1 + 1, "only the title may be written anew");
    assert_eq!(w.p.g.wanted.keep.version, kept + 1);
    w.check();
}

/// The map closes while the mouse holds the window, or the screen changes: nothing keeps the mouse.
#[test]
fn a_hold_of_the_window_ends_with_it() {
    let mut w = Windowed::new(PAPER, SCREEN);
    let (start, from) = (w.all(), w.grab(ALL_OF_IT));
    let begin = |w: &mut Windowed| {
        w.event(MouseKind::LeftDown, from);
        w.event(MouseKind::Move { down: true }, [from[0] + 50.0, from[1]]);
    };
    begin(&mut w);
    w.p.after(Action::ToggleFull).after(Action::ToggleFull);
    assert_eq!(w.all(), start.moved([50.0, 0.0]), "it stays where it was let go");
    w.event(MouseKind::Move { down: true }, [from[0] + 90.0, from[1]]);
    assert_eq!(w.all(), start.moved([50.0, 0.0]));
    w.event(MouseKind::LeftUp, from);
    begin(&mut w);
    w.p.g.screen = [1280, 720];
    w.p.settle();
    w.check();
}

/// How wide the strips with the letters are.
fn ruler(p: &Player) -> f32 {
    (28.0 * p.g.screen[1] as f32 / 1080.0).round()
}

/// At any size, zoom and place, each letter and number that shows is the one that the position has there, and stands in the
/// middle of its cell when all of that shows.
#[test]
fn the_letters_beside_the_map_agree_with_the_position() {
    let mut seen = [0; 2];
    for screen in SCREENS {
        let mut p = Player::new(screen, 0.0, 0.0);
        for step in 0..10 {
            let (m, side) = (p.middle(), p.window().h);
            match step {
                0 => (0..9).for_each(|_| p.act(Action::ZoomOut)),
                4 | 7 => p.drag(Hold::Map, m, [side * 0.4, side * 0.3]),
                5 | 8 => p.drag(Hold::Map, m, [-side * 0.9, -side * 0.7]),
                _ => p.act(Action::ZoomIn),
            }
            p.settle();
            let (w, wide, (_, _, scale)) = (p.window(), ruler(&p), p.view());
            let inner = [[w.x + wide, w.x + w.w - wide], [w.y + wide, w.y + w.h - wide]];
            let all = headings(&p.g.list, &p.g.wanted);
            for (text, at) in &all {
                let units = p.units(*at);
                let i = usize::from(!text.starts_with(char::is_alphabetic));
                // Where the letter is along its strip, and somewhere inside the map across it.
                let mut place = [256.0; 2];
                place[i] = units[i];
                let cell = Cell::of(place).unwrap_or_else(|| panic!("{text} is beside the map, at {units:?}"));
                let position = cell.to_string();
                let of_position = position.trim_matches(['(', ')']).split('-').nth(i).unwrap();
                assert_eq!(of_position, text, "{screen:?}, step {step}, {units:?}");
                let start = Cell::START + Cell::SIDE * [cell.column, cell.row][i] as f32;
                let ends = [start, start + Cell::SIDE].map(|v| at[i] + (v - units[i]) * scale);
                if inner[i][0] < ends[0] && ends[1] < inner[i][1] {
                    let off = at[i] - (ends[0] + ends[1]) / 2.0;
                    // The base line and the size of a letter are only about right in this test.
                    assert!(off.abs() < 0.15 * wide + 1.5, "{text} is {off} beside the middle");
                    seen[i] += 1;
                }
            }
            // Each cell of which enough shows has its letter, on both sides.
            for i in [0, 1] {
                for n in 0..Cell::GRID {
                    let start = Cell::START + Cell::SIDE * n as f32;
                    let ends = [start, start + Cell::SIDE].map(|v| {
                        let mut at = [w.x, w.y];
                        at[i] += (v - p.units(at)[i]) * scale;
                        at[i].clamp(inner[i][0], inner[i][1])
                    });
                    let cell = Cell { column: n as u8, row: n as u8 }.to_string();
                    let text = cell.trim_matches(['(', ')']).split('-').nth(i).unwrap();
                    let count = all.iter().filter(|(t, _)| t == text).count();
                    assert!(ends[1] - ends[0] < 1.5 * wide || count == 2, "{text} shows {count} times");
                }
            }
        }
    }
    assert!(seen.iter().all(|n| *n > 500), "{seen:?}");
}

/// The bar beside the letters goes with the grid: the first half of each cell is dark.
#[test]
fn the_bar_is_dark_in_the_first_half_of_each_cell() {
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    p.g = Game::new(&format!("{PAPER}{MAP_LOOK}[colours]\nbar-dark = \"#123456\""));
    p.settle();
    p.act(Action::ToggleFull);
    p.settle();
    (0..9).for_each(|_| p.act(Action::ZoomOut));
    p.settle();
    for closer in [0, 3] {
        (0..closer).for_each(|_| p.act(Action::ZoomIn));
        p.settle();
        let w = p.window();
        let inner = [w.x + ruler(&p), w.y + ruler(&p), w.x + w.w - ruler(&p), w.y + w.h - ruler(&p)];
        let dark = p.g.list.vertices.chunks(6).filter(|q| q.iter().all(|v| v.color == 0xFF12_3456));
        let mut count = [0; 2];
        for q in dark {
            let ends = |f: fn(&Vertex) -> f32| {
                let all = q.iter().map(f);
                [all.clone().fold(f32::INFINITY, f32::min), all.fold(f32::NEG_INFINITY, f32::max)]
            };
            let (x, y) = (ends(|v| v.x), ends(|v| v.y));
            // Along the longer side.
            let i = usize::from(y[1] - y[0] > x[1] - x[0]);
            let along = [x, y][i];
            let units = along.map(|v| p.units([v; 2])[i]);
            let cell = ((units[0] + 0.1 - Cell::START) / Cell::SIDE).floor();
            let whole = [0.0, 16.0].map(|v| Cell::START + Cell::SIDE * cell + v);
            for n in [0, 1] {
                let cut = (along[n] - inner[i + 2 * n]).abs() < 0.6;
                assert!(cut || (units[n] - whole[n]).abs() < 0.1, "{units:?} is not {whole:?}");
            }
            count[i] += 1;
        }
        assert!(if closer == 0 { count == [30; 2] } else { count.iter().all(|n| *n >= 4) }, "{count:?}");
    }
}

/// Each letter stands in a box: the grid's lines go on through each strip from the map to its end, and never lie on the map or on
/// another line.
#[test]
fn the_lines_of_the_grid_go_on_beside_the_letters() {
    const BETWEEN: Argb = 0x8010_2030;
    const RULE: Argb = 0xFF20_4060;
    let from = "rule = 0.5              # how strong the lines";
    assert!(PAPER.contains(from));
    let look = PAPER.replace(from, "rule = 1 #") + MAP_LOOK + "[colours]\non-ruler = \"#204060\"";
    // Which sides have a strip: left, top, right, bottom.
    let some = [[true; 4], [false, true, false, false], [true, true, false, false], [false, false, true, true]];
    // On the larger screen the lines are two pixels thick.
    for (sides, screen) in some.into_iter().flat_map(|sides| [(sides, SCREEN), (sides, [3840, 2160])]) {
        let thick = screen[1] as f32 / 1080.0;
        let names = ["left", "top", "right", "bottom"];
        let on: Vec<_> = (0..4).filter(|n| sides[*n]).map(|n| format!("{:?}", names[n])).collect();
        let look = look.replace(r#"["left", "top", "right", "bottom"]"#, &format!("[{}]", on.join(", ")));
        let mut p = Player::closed(SCREEN, 0.0, 0.0);
        p.g = Game::new(&look);
        p.g.screen = screen;
        p.settle();
        p.act(Action::ToggleFull);
        (0..9).for_each(|_| p.act(Action::ZoomOut));
        for step in 0..5 {
            p.settle();
            let (w, zero, scale) = (p.window(), p.units([0.0; 2]), p.view().2);
            let wide = [0, 1, 2, 3].map(|n| if sides[n] { ruler(&p) } else { 0.0 });
            let quads = |color: Argb| -> Vec<[[f32; 2]; 2]> {
                let all = p.g.list.vertices.chunks(6).filter(|q| q.iter().all(|v| v.color == color));
                all.map(|q| {
                    [|v: &Vertex| v.x, |v: &Vertex| v.y].map(|f| {
                        let all = q.iter().map(f);
                        [all.clone().fold(f32::INFINITY, f32::min), all.fold(f32::NEG_INFINITY, f32::max)]
                    })
                })
                .collect()
            };
            // What shows of the map's cells.
            let map = [0, 1].map(|i| {
                let [from, to] = [0.0, 15.0].map(|n| (Cell::START + n * Cell::SIDE - zero[i]) * scale);
                let (start, size) = [(w.x, w.w), (w.y, w.h)][i];
                [from.max(start + wide[i]), to.min(start + size - wide[i + 2])]
            });
            // The letters have that colour too.
            let mut rules = quads(RULE);
            rules.retain(|q| q.iter().any(|[a, b]| b - a < thick + 0.1));
            assert!(rules.len() >= 2);
            // For each side and line, how much of the strip's width it covers.
            let mut seen = std::collections::BTreeMap::new();
            for q in quads(BETWEEN) {
                for r in &rules {
                    let both = [0, 1].map(|i| q[i][1].min(r[i][1]) - q[i][0].max(r[i][0]));
                    assert!(both.iter().any(|v| *v < 0.01), "{q:?} lies on {r:?}");
                }
                // The side of the map that it is beyond: the columns' lines are above or below.
                let beyond =
                    |n: usize| if n < 2 { q[n][1] <= map[n][0] + 0.6 } else { q[n - 2][0] >= map[n - 2][1] - 0.6 };
                let long = usize::from(q[1][1] - q[1][0] > q[0][1] - q[0][0]);
                let side =
                    [long, long + 2].into_iter().find(|n| beyond(*n)).unwrap_or_else(|| panic!("{q:?} is on the map"));
                assert!(sides[side]);
                let across = 1 - long;
                let line = ((q[across][0] + q[across][1]) / 2.0 / scale + zero[across] - Cell::START) / Cell::SIDE;
                assert!((line - line.round()).abs() * Cell::SIDE * scale < thick + 0.6, "no line of the grid: {line}");
                *seen.entry((side, line.round() as i32)).or_insert(0.0) += q[long][1] - q[long][0];
            }
            for side in (0..4).filter(|n| sides[*n]) {
                let lines: Vec<_> = seen.iter().filter(|(at, _)| at.0 == side).collect();
                if step == 0 {
                    assert_eq!(
                        lines.iter().map(|(at, _)| at.1).collect::<Vec<_>>(),
                        Vec::from_iter(0..=15),
                        "{sides:?}"
                    );
                }
                assert!(lines.len() >= 2, "{sides:?}: {seen:?}");
                // All but the three lines along the strip, and the bar of 7 where a dark half begins.
                for (at, long) in lines {
                    let bar = if [0, 15].contains(&at.1) { 0.0 } else { 7.0 * thick };
                    assert!((ruler(&p) - bar - 3.0 * thick - *long).abs() < 2.1 * thick, "{sides:?}: {seen:?}");
                }
            }
            p.act(Action::ZoomIn);
        }
    }
    let mut p = Player::closed(SCREEN, 0.0, 0.0);
    p.g = Game::new(&look.replace("cells = 0.5", "cells = 0"));
    p.settle();
    p.act(Action::ToggleFull);
    p.settle();
    assert!(p.g.list.vertices.iter().all(|v| v.color != BETWEEN));
}

/// The cells that are marked in the strips are those of the position: the mouse's, and the player's only on their own map.
#[test]
fn the_marks_are_the_cells_of_the_mouse_and_of_the_player() {
    let look = [("mouse = 0.16", "mouse = 1"), ("you = 0.38", "you = 1"), ("arrow = \"#f0a63c", "arrow = \"#654321")]
        .iter()
        .fold(PAPER.to_string(), |s, (from, to)| s.replace(from, to));
    let look = look + MAP_LOOK + "[colours]\non-ruler = \"#123456\"";
    let mut p = Player::closed(SCREEN, 100.0, 60.0);
    p.g = Game::new(&look);
    p.settle();
    p.act(Action::ToggleFull);
    p.settle();
    p.now.mouse = Some([p.middle()[0] + 230.0, p.middle()[1] + 130.0]);
    // The columns and the rows of the strips that have this colour.
    let marked = |p: &Player, color: Argb| {
        let (_, corner, scale) = p.g.renderer.view(&p.g.list).unwrap();
        let cell = Cell::SIDE * scale;
        let mut all = Vec::new();
        for q in p.g.list.vertices.chunks(6).filter(|q| q.iter().all(|v| v.color == color)) {
            for i in [0, 1] {
                let at = q.iter().map(|v| [v.x, v.y][i]);
                let (from, to) = (at.clone().fold(f32::INFINITY, f32::min), at.fold(f32::NEG_INFINITY, f32::max));
                if (to - from - cell).abs() < 0.1 {
                    all.push((i, ((corner[i] + from / scale - Cell::START) / Cell::SIDE).round() as u8));
                }
            }
        }
        all.sort();
        all
    };
    let twice = |c: Cell| vec![(0, c.column), (0, c.column), (1, c.row), (1, c.row)];
    p.settle();
    let mouse = Cell::of(p.units(p.now.mouse.unwrap())).unwrap();
    assert_eq!(marked(&p, 0xFF12_3456), twice(mouse));
    // 100 yalms east and 60 north of the middle, at half a unit each.
    let you = Cell::of([256.0 + 50.0, 256.0 - 30.0]).unwrap();
    assert!(mouse != you);
    assert_eq!(marked(&p, 0xFF65_4321), twice(you));
    p.after(Action::Go(UPSTAIRS));
    assert_eq!(marked(&p, 0xFF65_4321), vec![]);
    p.now.mouse = None;
    p.settle();
    assert_eq!(marked(&p, 0xFF12_3456), vec![]);
}

/// What lies under a strip cannot be clicked, a right click there opens nothing, and the map can be dragged from there.
#[test]
fn a_click_on_the_strip_is_for_the_map_alone() {
    let mut p = Player::new(SCREEN, 0.0, 0.0);
    (0..4).for_each(|_| p.act(Action::ZoomIn));
    p.settle();
    let to_jeuno = |p: &Player| p.hits.buttons.iter().find(|b| b.does == Action::Go(JEUNO)).map(|b| rect(b.area));
    let (w, wide) = (p.window(), ruler(&p));
    let r = to_jeuno(&p).expect("the exit shows");
    // Half under the strip, then all of it.
    p.drag(Hold::Map, p.middle(), [0.0, w.y + wide - r.y - r.h / 2.0]);
    let half = to_jeuno(&p).unwrap();
    assert!((half.y - w.y - wide).abs() < 0.1 && (half.h - r.h / 2.0).abs() < 1.5, "{half:?} of {r:?}");
    p.drag(Hold::Map, p.middle(), [0.0, -r.h]);
    assert_eq!(to_jeuno(&p), None);
    for (at, opens) in [([r.x + 2.0, w.y + wide / 2.0], false), ([r.x + 2.0, w.y + wide + 60.0], true)] {
        p.act(Action::OpenMenu(at));
        p.frame();
        assert_eq!(!p.hits.choices.is_empty(), opens, "{at:?}");
    }
    p.after(Action::CloseMenu);
    let before = p.view();
    p.drag(Hold::Map, [w.x + 700.0, w.y + wide / 2.0], [30.0, 50.0]);
    let after = p.view();
    near(after.1, [before.1[0] - 30.0 / before.2, before.1[1] - 50.0 / before.2], 0.5);
}

/// cargo test --release -p rm-core --test full -- --ignored --nocapture
#[test]
#[ignore = "measures, checks nothing"]
fn time_of_a_frame() {
    for (screen, zooms) in [(SCREEN, 0), (SCREEN, 3), ([3840, 2160], 0), ([3840, 2160], 3)] {
        let mut p = Player::new(screen, 0.0, 0.0);
        (0..zooms).for_each(|_| p.act(Action::ZoomIn));
        p.settle();
        let time = |p: &mut Player, what: &str, step: &mut dyn FnMut(&mut Player, usize)| {
            let mut times: Vec<_> = (0..5000)
                .map(|i| {
                    p.now.number += 1;
                    step(p, i);
                    let start = std::time::Instant::now();
                    p.g.core.frame(p.g.clock, p.g.screen, &p.now, &mut p.g.list);
                    let wanted = p.g.core.wanted();
                    p.g.core.hits(&mut p.hits);
                    let time = start.elapsed();
                    p.g.clock += 1.0 / 60.0;
                    p.g.renderer.draw(&mut p.g.list, usize::MAX);
                    p.g.wanted = wanted.unwrap_or(std::mem::take(&mut p.g.wanted));
                    if let Some(d) = p.g.worker.step(&p.g.wanted) {
                        p.g.core.done(d);
                    }
                    time.as_nanos() as f32 / 1000.0
                })
                .collect();
            times.sort_by(f32::total_cmp);
            let (median, late) = (times[2500], times[4950]);
            println!(
                "{screen:?}, {zooms} steps in, {what}: median {median:.1} us, 99% {late:.1} us, {} vertices",
                p.g.list.vertices.len()
            );
        };
        time(&mut p, "at rest", &mut |_, _| {});
        let m = p.middle();
        p.act(Action::Hold(Hold::Map, m));
        time(&mut p, "dragged", &mut |p, i| {
            let turn = i as f32 * 0.02;
            p.now.mouse = Some([m[0] + 400.0 * turn.sin(), m[1] + 300.0 * (turn * 0.7).cos()]);
        });
    }
}
