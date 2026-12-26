//! The view cone: where it lies on both maps, how strong it is, and when it is not there.
mod stand_in;
use rm_core::{
    behaviour::{ConeFrom, Turning},
    draw::{Rect, Tex, Vertex},
    state::*,
    theme::{Theme, Tint},
    widget::Widget,
    work::MapId,
};
use stand_in::*;
use std::f32::consts::{FRAC_PI_2, PI};

const MIDDLE: [f32; 2] = [1762.0, 218.0];
/// Pixels for a yalm on the minimap: the test map has half a unit for one, and a unit has 2 pixels at the start.
const YALM: f32 = 1.0;
/// The camera is so far behind the player.
const BEHIND: f32 = 6.0;

/// The camera looks this way and sees so far to each side.
fn seen(to: f32, half: f32) -> Snapshot {
    let now = snapshot(1, 40.0, 30.0, 0.5);
    let at = World { east: now.at.east - BEHIND * to.sin(), north: now.at.north - BEHIND * to.cos(), height: 4.0 };
    Snapshot { camera: Some(to), eye: Some(Eye { at, half }), ..now }
}

fn new() -> Game {
    let mut g = Game::new(&PAPER.replace("turns = true", "turns = false"));
    g.settle(&seen(0.0, 0.7));
    g
}

/// The corners of the cone: all of the plain colour that changes within a triangle, or has the colours of the theme.
fn cone(g: &Game) -> Vec<(Vertex, Option<Rect>)> {
    let theme = Theme::ours(Widget::Minimap);
    let fill = theme.colour(Tint::Cone).premultiplied().to_be_bytes();
    let line = theme.colour(Tint::ConeEdge).premultiplied().to_be_bytes();
    // The same colour with less of it.
    let of = |c: [u8; 4], all: [u8; 4]| {
        (0..4).all(|i| (f32::from(c[i]) - f32::from(all[i]) * f32::from(c[0]) / 255.0).abs() < 1.6)
    };
    let mut found = vec![];
    for b in g.list.batches.iter().filter(|b| matches!(b.tex, Tex::Sheet(_))) {
        for t in g.list.vertices[b.first as usize..(b.first + b.count) as usize].chunks(3) {
            let colours = [0, 1, 2].map(|n| t[n].color);
            let plain = t.iter().all(|v| (v.u, v.v) == (t[0].u, t[0].v));
            let shades = colours.iter().any(|c| *c != colours[0]);
            if plain
                && shades
                && (colours.iter().all(|c| of(c.to_be_bytes(), fill))
                    || colours.iter().all(|c| of(c.to_be_bytes(), line)))
            {
                let most = if colours.iter().all(|c| of(c.to_be_bytes(), fill)) { 0.33 } else { 0.71 };
                assert!(t.iter().all(|v| strong(v) <= most), "never so strong that it hides the map");
                found.extend(t.iter().map(|v| (*v, b.mask)));
            }
        }
    }
    found
}

fn strong(v: &Vertex) -> f32 {
    (v.color >> 24) as f32 / 255.0
}

/// Checks that it starts here and goes this way, with `half` to each side and 100 yalms long. `yalm`: in pixels.
#[track_caller]
fn check(g: &Game, start: [f32; 2], to: f32, half: f32, yalm: f32) {
    let all = cone(g);
    assert!(!all.is_empty(), "there is none");
    // How many pixels it goes over each side.
    let (mut over, mut longest) = ([-9.0f32; 2], 0.0f32);
    for (v, _) in &all {
        let [x, y] = [v.x - start[0], v.y - start[1]];
        let far = x.hypot(y);
        if far < 8.0 {
            continue; // a pixel is a large angle there
        }
        let angle = (x.atan2(-y) - to + PI).rem_euclid(2.0 * PI) - PI;
        over = [over[0].max(far * (-angle - half)), over[1].max(far * (angle - half))];
        longest = longest.max(far);
        if far > 99.9 * yalm {
            assert!(v.color >> 24 == 0, "it ends at nothing");
        }
    }
    assert!(over.iter().all(|px| (0.0..2.0).contains(px)), "{over:?} beside {half}");
    assert!((longest - 100.0 * yalm).abs() < 1.0, "{longest}");
}

#[test]
fn it_is_what_the_camera_sees_from_where_it_is() {
    let mut g = new();
    for to in [0.0, 1.0, -2.0, 3.1] {
        for half in [0.3, 0.75, 1.2] {
            g.settle(&seen(to, half));
            let start = [MIDDLE[0] - BEHIND * YALM * to.sin(), MIDDLE[1] + BEHIND * YALM * to.cos()];
            check(&g, start, to, half, YALM);
        }
    }
    // Or from the player.
    g.core.act(Action::ConeFrom(ConeFrom::You));
    g.settle(&seen(1.0, 0.75));
    check(&g, MIDDLE, 1.0, 0.75, YALM);
}

#[test]
fn it_turns_with_the_map() {
    let mut g = new();
    g.core.act(Action::ConeFrom(ConeFrom::You));
    let now = seen(2.0, 0.75);
    for (way, up) in [(Turning::You, now.heading), (Turning::Camera, 2.0), (Turning::North, 0.0)] {
        g.core.act(Action::Turn(Some(way)));
        g.settle(&now);
        check(&g, MIDDLE, 2.0 - up, 0.75, YALM);
    }
}

#[test]
fn it_is_as_long_in_yalms_at_each_zoom_and_never_leaves_the_minimap() {
    let mut g = new();
    g.core.act(Action::ConeFrom(ConeFrom::You));
    g.core.act(Action::ZoomOut);
    (0..60).for_each(|_| _ = g.frame(&seen(1.0, 0.75)));
    check(&g, MIDDLE, 1.0, 0.75, YALM / 2f32.sqrt());
    for _ in 0..8 {
        g.core.act(Action::ZoomIn);
        (0..60).for_each(|_| _ = g.frame(&seen(1.0, 0.75)));
        let all = cone(&g);
        assert!(!all.is_empty());
        for (v, mask) in all {
            assert!((v.x - MIDDLE[0]).abs() <= 130.0 && (v.y - MIDDLE[1]).abs() <= 130.0, "{v:?}");
            assert!(mask.is_some(), "the round view cuts it");
        }
    }
}

#[test]
fn it_lies_over_the_map_and_under_everything_else() {
    let mut g = new();
    let now = seen(1.0, 0.75);
    for full in [false, true] {
        if full {
            g.core.act(Action::ToggleFull);
            (0..90).for_each(|_| _ = g.frame(&now));
        }
        let first = cone(&g)[0].0;
        let at = g.list.vertices.iter().position(|v| *v == first).unwrap();
        let last_tile = g.list.batches.iter().rfind(|b| matches!(b.tex, Tex::Tile(_))).unwrap();
        assert!(at >= (last_tile.first + last_tile.count) as usize, "over the tiles");
        let mut before = g.list.clone();
        before.vertices.truncate(at);
        before.batches.retain(|b| (b.first as usize) < at);
        before.batches.last_mut().unwrap().count = at as u32 - before.batches.last().unwrap().first;
        let under = icons(&before, &g.wanted);
        for name in ["arrow", "homepoint-1", "dot-npc"] {
            assert!(!under.iter().any(|(n, _)| n == name), "{name} lies under it");
        }
        assert!(icons(&g.list, &g.wanted).iter().any(|(n, _)| n == "arrow"));
    }
}

#[test]
fn on_the_full_map_only_where_the_player_is() {
    let mut g = new();
    let now = seen(1.0, 0.75);
    g.core.act(Action::ToggleFull);
    (0..90).for_each(|_| _ = g.frame(&now));
    let (_, corner, scale) = g.renderer.view(&g.list).unwrap();
    let at = [256.0 + 0.5 * (40.0 - BEHIND * 1f32.sin()), 256.0 - 0.5 * (30.0 - BEHIND * 1f32.cos())];
    check(&g, [0, 1].map(|n| (at[n] - corner[n]) * scale), 1.0, 0.75, scale / 2.0);
    // Turning is only for the minimap.
    g.core.act(Action::Turn(Some(Turning::Camera)));
    (0..5).for_each(|_| _ = g.frame(&now));
    assert_eq!(g.renderer.view(&g.list).unwrap().1, corner);
    g.core.act(Action::Go(MapId { zone: 9, map: 1 }));
    (0..90).for_each(|_| _ = g.frame(&now));
    assert!(g.renderer.view(&g.list).unwrap().0 == MapId { zone: 9, map: 1 } && cone(&g).is_empty(), "another floor");
}

#[test]
fn it_is_away_when_switched_off_or_not_known() {
    let mut g = new();
    let now = seen(1.0, 0.75);
    let eye = |half| Some(Eye { half, ..now.eye.unwrap() });
    let far = Some(Eye { at: World { east: f32::NAN, ..now.at }, half: 0.7 });
    for (camera, eye) in [
        (None, now.eye),
        (now.camera, None),
        (Some(f32::NAN), now.eye),
        (now.camera, eye(f32::NAN)),
        (now.camera, eye(0.0)),
        (now.camera, eye(FRAC_PI_2 + 0.1)),
        (now.camera, far),
    ] {
        g.settle(&Snapshot { camera, eye, ..now });
        assert!(cone(&g).is_empty() && !g.list.vertices.is_empty(), "{camera:?} {eye:?}");
    }
    assert!(g.core.needs_camera());
    g.core.act(Action::ToggleCone);
    g.settle(&now);
    assert!(cone(&g).is_empty() && !g.core.needs_camera(), "and nobody reads the camera for it");
    g.core.act(Action::ToggleCone);
    // Without the minimap only the full map needs it.
    g.core.act(Action::ToggleWidget(Widget::Minimap));
    (0..5).for_each(|_| _ = g.frame(&now));
    assert!(!g.core.needs_camera());
    g.core.act(Action::ToggleFull);
    (0..5).for_each(|_| _ = g.frame(&now));
    assert!(g.core.needs_camera());
}
