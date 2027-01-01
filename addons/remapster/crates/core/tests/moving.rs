//! A bridge on the map 9-0, as the minimap and the full map show it. Every pixel of the map says which place of it that is, so
//! the ground from one cell further west is 32 units less.
mod helpers;
use helpers::*;
use rm_core::{
    draw::{Batch, Rect, Tex, Vertex},
    state::{Action, Door, Lift, Moving, Ship, Snapshot, World},
    widget::Widget,
    work::{Art, MapId},
};

struct Bridge {
    g: Game,
    now: Snapshot,
    /// The map units at the top left corner of the screen, and the pixels for one.
    corner: [f32; 2],
    scale: f32,
}

impl Bridge {
    /// The player stands on the middle of it.
    fn new(full: bool, stands: Moving) -> Self {
        let mut g = Game::new(PAPER);
        let now = snapshot(1, 0.0, 112.0, 0.0);
        g.settle(&now);
        if full {
            g.core.act(Action::ToggleFull);
            g.settle(&now);
        }
        let (_, corner, scale) = g.renderer.view(&g.list).unwrap();
        g.moving = stands;
        g.frame(&now);
        Self { g, now, corner, scale }
    }

    fn after(&mut self, seconds: f64) -> &mut Self {
        (0..(seconds * 60.0) as u32).for_each(|_| _ = self.g.frame(&self.now));
        self
    }

    /// What shows at a place of the map.
    fn at(&self, u: f32, v: f32) -> [f32; 2] {
        let on_screen = [(u - self.corner[0]) * self.scale, (v - self.corner[1]) * self.scale];
        self.g.renderer.shown(&self.g.list, on_screen).unwrap().2.map(|v| (v * 10.0).round() / 10.0)
    }

    /// How wide the gap is, in map units.
    fn gap(&self) -> f32 {
        let open = |v: f32| self.at(250.0, v)[0] < 230.0;
        (1700..2300).filter(|v| open(*v as f32 / 10.0)).count() as f32 / 10.0
    }
}

#[test]
fn it_opens_from_the_middle_and_closes_again() {
    for full in [false, true] {
        let mut b = Bridge::new(full, bridge(true));
        assert_eq!((b.gap(), b.at(250.0, 200.5)), (0.0, [250.0, 200.5]));
        b.g.moving = bridge(false);
        assert_eq!(b.after(0.4).gap(), 0.0, "it waits a little");
        // 40 units long and turned by 22.5 degrees, each half is 3 units shorter from above. At the end that is 11.7.
        let half = b.after(2.55).gap();
        assert!((half - 6.1).abs() < 0.3, "{half}");
        let all = b.after(3.0).gap();
        assert!((all - 23.4).abs() < 0.2, "{all}");
        assert_eq!(b.at(250.0, 200.5), [218.0, 200.5], "the ground from one cell to the west");
        assert_eq!(
            (b.at(250.0, 169.0), b.at(250.0, 231.0)),
            ([250.0, 169.0], [250.0, 231.0]),
            "beside it nothing moves"
        );
        // The halves are drawn back towards their ends: 30 units onto 18.3.
        assert_eq!((b.at(250.0, 180.0), b.at(250.0, 220.0)), ([250.0, 186.4], [250.0, 213.6]));
        b.g.moving = bridge(true);
        let half = b.after(2.95).gap();
        assert!((half - 6.1).abs() < 0.3, "{half}");
        assert_eq!(b.after(2.6).gap(), 0.0);
    }
}

/// The quads of ships around a place of the map that are this wide, each with its corners and mask.
fn ships(b: &Bridge, [u, v]: [f32; 2], wide: f32) -> Vec<([[f32; 2]; 4], bool)> {
    let at = [(u - b.corner[0]) * b.scale, (v - b.corner[1]) * b.scale];
    let list = &b.g.list;
    let sheets = list.batches.iter().filter(|b| b.tex == Tex::Moving);
    let quads = sheets.flat_map(|b| {
        let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
        corners.chunks(6).map(|q| ([0, 1, 2, 5].map(|n| [q[n].x, q[n].y]), b.mask.is_some()))
    });
    let fits = |q: &[[f32; 2]; 4]| {
        let middle = [0, 1].map(|n| (q[0][n] + q[2][n]) / 2.0);
        let side = (q[1][0] - q[0][0]).hypot(q[1][1] - q[0][1]);
        (middle[0] - at[0]).hypot(middle[1] - at[1]) < 0.5 && (side - wide * b.scale).abs() < 0.5
    };
    quads.filter(|(q, _)| fits(q)).collect()
}

/// What is drawn of the lift: how strong its platform is, in percent, how wide and high that is in map units, and the arrow on it.
fn lift(b: &Bridge) -> (u32, [f32; 2], usize) {
    let all = moving_shapes(&b.g.list, &b.g.wanted);
    let of = |name: &str| all.iter().filter(|s| s.0.starts_with(name)).collect::<Vec<_>>();
    let platform = of("platform");
    let ends = |least: fn(&Rect) -> f32, most: fn(&Rect) -> f32| {
        let from = platform.iter().map(|p| least(&p.1)).fold(f32::INFINITY, f32::min);
        let to = platform.iter().map(|p| most(&p.1)).fold(f32::NEG_INFINITY, f32::max);
        ((to - from) / b.scale).round()
    };
    let strong = platform.first().map_or(0, |p| (p.2 >> 24) * 100 / 255);
    (strong, [ends(|r| r.x, |r| r.x + r.w), ends(|r| r.y, |r| r.y + r.h)], of("lift-arrow").len())
}

fn runs(height: f32, rises: Option<bool>) -> Moving {
    Moving { zone: 9, lifts: vec![Lift { door: Door(*b"@9ab"), height, rises }], ..Default::default() }
}

/// The corners that are drawn around the lift, seen from its middle, in map units.
fn corners(b: &Bridge) -> Vec<[f32; 2]> {
    let sheets = b.g.list.batches.iter().filter(|b| b.tex == Tex::Moving);
    let all = sheets.flat_map(|of| &b.g.list.vertices[of.first as usize..(of.first + of.count) as usize]);
    let from = |v: &Vertex| [v.x / b.scale + b.corner[0] - 276.0, v.y / b.scale + b.corner[1] - 206.0];
    all.map(from).filter(|[x, y]| x.hypot(*y) < 8.0).collect()
}

/// It is 12 by 8 units large and turned a little. The player stands at the height 0.
#[test]
fn a_lift_is_solid_where_the_player_is() {
    for full in [false, true] {
        let mut b = Bridge::new(full, bridge(true));
        assert_eq!(lift(&b).0, 0, "nobody knows where it is");
        for (height, strong) in [(0.0, 100), (-2.0, 100), (3.5, 67), (5.0, 34), (10.0, 34), (-99.0, 34)] {
            b.g.moving = runs(height, None);
            b.g.settle(&b.now);
            assert_eq!(lift(&b), (strong, [14.0, 13.0], 0), "{height}");
        }
        let top = corners(&b).into_iter().min_by(|a, b| a[1].total_cmp(&b[1])).unwrap();
        assert!((top[0] + 3.35).abs() < 0.2 && (top[1] + 6.4).abs() < 0.2, "clockwise: {top:?}");
        for (up, tip) in [(true, -1.0), (false, 1.0)] {
            b.g.moving = runs(10.0, Some(up));
            b.g.frame(&b.now);
            assert_eq!(lift(&b).2, 1, "it moves");
            // The arrow comes last, and begins with a corner at its tip.
            let all = corners(&b);
            assert_eq!(all[all.len() - 6][1].signum(), tip, "up: {up}");
        }
        b.now.at.height = 9.0;
        b.g.frame(&b.now);
        assert_eq!(lift(&b).0, 100, "the player is up there too");
        b.g.moving.lifts.clear();
        assert_eq!(lift(b.after(0.9)).0, 100, "for a moment it stays");
        assert_eq!(lift(b.after(0.2)).0, 0);
    }
}

/// The ground beside it is 10 yalms up on the map 1, and the player stands at the height 0.
#[test]
fn on_another_map_a_lift_is_solid_at_the_ground_of_that_map() {
    let mut b = Bridge::new(true, runs(10.0, None));
    let strong = |b: &mut Bridge| {
        (0..60).for_each(|_| {
            b.now.number += 1;
            b.g.frame(&b.now);
        });
        lift(b).0
    };
    assert_eq!(strong(&mut b), 34);
    b.g.core.act(Action::Go(MapId { zone: 9, map: 1 }));
    assert_eq!(strong(&mut b), 100);
    assert_eq!(moving_shapes(&b.g.list, &b.g.wanted)[0].0, "platform-round");
    b.g.moving = runs(0.0, None);
    assert_eq!(strong(&mut b), 34);
    // The player goes there while the full map is open, and the minimap has not seen it.
    b.now.map = Some(1);
    assert_eq!(strong(&mut b), 100, "the player's map now");
    b.g.core.act(Action::Go(MapId { zone: 9, map: 0 }));
    assert_eq!(strong(&mut b), 34, "from the map 1");
}

#[test]
fn without_the_minimap_a_lift_is_as_solid() {
    let mut b = Bridge::new(true, runs(10.0, None));
    b.g.core.act(Action::ToggleWidget(Widget::Minimap));
    b.after(1.0);
    assert_eq!(lift(&b).0, 34);
}

/// On the map 9-1, where the player is.
fn at_the_gate(full: bool, doors: &[bool]) -> Bridge {
    let mut b = Bridge::new(full, Moving { zone: 9, ..Default::default() });
    b.now.map = Some(1);
    (0..60).for_each(|_| {
        b.now.number += 1;
        b.g.frame(&b.now);
    });
    the_gate(&mut b, doors);
    b.g.frame(&b.now);
    (_, b.corner, b.scale) = b.g.renderer.view(&b.g.list).unwrap();
    b
}

fn the_gate(b: &mut Bridge, doors: &[bool]) {
    b.g.moving.doors = doors.iter().map(|free| (Door(*b"_9gt"), *free)).collect();
}

/// How strong the gate and the mark for an unknown one are, in percent, and from where to where that is, in map units.
fn gate(b: &Bridge) -> [Option<(u32, [f32; 4])>; 2] {
    let all = moving_shapes(&b.g.list, &b.g.wanted);
    ["gate", "gate-unknown"].map(|name| {
        let parts: Vec<_> = all.iter().filter(|s| s.0.trim_end_matches("-far") == name).collect();
        let ends = |f: fn(&Rect) -> f32, more: fn(f32, f32) -> f32| parts.iter().map(|p| f(&p.1)).reduce(more);
        let [x, y] = [ends(|r| r.x, f32::min)?, ends(|r| r.y, f32::min)?];
        let [right, down] = [ends(|r| r.x + r.w, f32::max)?, ends(|r| r.y + r.h, f32::max)?];
        let place = |v: f32, n: usize| ((v / b.scale + b.corner[n]) * 10.0).round() / 10.0;
        Some(((parts[0].2 >> 24) * 100 / 255, [place(x, 0), place(y, 1), place(right, 0), place(down, 1)]))
    })
}

const CLOSED: [f32; 4] = [251.2, 198.0, 252.9, 214.0];
const OPEN: [f32; 4] = [251.2, 198.0, 252.9, 201.2];

#[test]
fn a_gate_closes_the_way_or_draws_back_to_one_end() {
    for full in [false, true] {
        let mut b = at_the_gate(full, &[]);
        assert_eq!(gate(&b), [None, Some((100, CLOSED))], "nobody knows");
        the_gate(&mut b, &[false]);
        let [Some((known, at)), Some((mark, _))] = gate(b.after(0.15)) else { panic!("it changes over") };
        assert!(
            (40..=60).contains(&known) && (98..=100).contains(&(known + mark)) && at == CLOSED,
            "{known} {mark} {at:?}"
        );
        assert_eq!(gate(b.after(0.2)), [Some((100, CLOSED)), None]);
        the_gate(&mut b, &[true]);
        let [Some((100, [_, top, _, down])), None] = gate(b.after(0.5)) else { panic!("on its way") };
        assert!(top == 198.0 && (down - 207.6).abs() < 0.4, "{down}");
        assert_eq!(gate(b.after(0.6)), [Some((100, OPEN)), None]);
        the_gate(&mut b, &[]);
        assert_eq!(gate(b.after(0.95)), [Some((100, OPEN)), None], "for a moment it stays");
        assert!(gate(b.after(0.2)).iter().all(Option::is_some));
        assert_eq!(gate(b.after(0.2)), [None, Some((100, CLOSED))]);
        the_gate(&mut b, &[true]);
        assert_eq!(gate(b.after(0.05))[0].unwrap().1, OPEN, "what is so from the start does not move");
        b.g.moving.zone = 10;
        assert_eq!(gate(b.after(0.05)), [None, None], "of another zone");
    }
}

#[test]
fn a_gate_is_seen_from_far_away_and_as_sharp_as_the_map() {
    for full in [false, true] {
        let mut b = at_the_gate(full, &[false]);
        b.now.at.east = -7.9; // in it, or it would end at the minimap's rim
        let mut seen = [false; 2];
        for closer in [vec![false; 9], vec![true; 14]].concat() {
            b.g.core.act(if closer { Action::ZoomIn } else { Action::ZoomOut });
            b.g.settle(&b.now);
            (_, b.corner, b.scale) = b.g.renderer.view(&b.g.list).unwrap();
            let shapes = moving_shapes(&b.g.list, &b.g.wanted);
            let (name, Rect { w: thick, .. }, _) = shapes.iter().find(|s| s.0.starts_with("gate")).unwrap();
            assert!((thick - (1.7 * b.scale).max(3.0)).abs() < 0.01, "{thick} pixels at {}", b.scale);
            let far = *thick < 6.0;
            seen[far as usize] = true;
            assert_eq!(name, if far { "gate-far" } else { "gate" }, "{thick} pixels");
            for picture in if far { ["gate-far", "gate-unknown-far"] } else { ["gate", "gate-unknown"] } {
                let is_it = |art: &&Art| matches!(art, Art::Moving { name, .. } if name == picture);
                let Some(Art::Moving { size, .. }) = b.g.wanted.moving_art.items.iter().find(is_it) else { panic!() };
                assert!((0.6..1.8).contains(&(*size as f32 / thick)), "{size} pixels for {thick}, full map: {full}");
            }
        }
        assert_eq!(seen, [true; 2]);
    }
}

/// How strong the gas and the mark for an unknown one are, in percent, and how wide, in map units.
fn gas(b: &Bridge) -> [Option<(u32, f32)>; 2] {
    let all = moving_shapes(&b.g.list, &b.g.wanted);
    ["gas", "gas-unknown"].map(|name| {
        let (_, at, color) = all.iter().find(|s| s.0.trim_end_matches("-far") == name)?;
        // The picture has an empty pixel around it.
        Some(((color >> 24) * 100 / 255, (at.w / b.scale).round()))
    })
}

#[test]
fn gas_is_there_while_its_door_is_closed() {
    for full in [false, true] {
        let mut b = at_the_gate(full, &[]);
        let wide = gas(&b)[1].unwrap().1;
        assert!(wide >= 8.0);
        let stands = |b: &mut Bridge, doors: &[bool], seconds: f64| {
            b.g.moving.doors = doors.iter().map(|free| (Door(*b"_9gs"), *free)).collect();
            gas(b.after(seconds))
        };
        assert_eq!(stands(&mut b, &[], 0.1), [None, Some((100, wide))], "nobody knows");
        assert_eq!(stands(&mut b, &[false], 0.5), [Some((100, wide)), None]);
        let [Some((half, _)), None] = stands(&mut b, &[true], 0.5) else { panic!("it goes") };
        assert!((40..=60).contains(&half), "{half}");
        assert_eq!(stands(&mut b, &[true], 0.6), [None, None], "the way is free");
        let [Some((half, _)), None] = stands(&mut b, &[false], 0.5) else { panic!("it comes back") };
        assert!((40..=60).contains(&half), "{half}");
        assert_eq!(stands(&mut b, &[false], 0.6), [Some((100, wide)), None]);
        assert_eq!(stands(&mut b, &[], 0.95), [Some((100, wide)), None], "for a moment it stays");
        assert_eq!(stands(&mut b, &[], 0.5), [None, Some((100, wide))]);
        b.g.moving.zone = 10;
        assert_eq!(gas(b.after(0.05)), [None, None], "of another zone");
    }
}

#[test]
fn gas_is_as_wide_as_it_is_or_just_large_enough_to_see() {
    let mut b = at_the_gate(true, &[]);
    let mut seen = [false; 3];
    for closer in [vec![false; 9], vec![true; 14]].concat() {
        b.g.core.act(if closer { Action::ZoomIn } else { Action::ZoomOut });
        b.g.settle(&b.now);
        (_, b.corner, b.scale) = b.g.renderer.view(&b.g.list).unwrap();
        let shapes = moving_shapes(&b.g.list, &b.g.wanted);
        let Some((name, Rect { w, .. }, _)) = shapes.iter().find(|s| s.0.starts_with("gas")) else { continue };
        let wide = (8.0 * b.scale).max(18.0);
        assert!((w / wide - 1.0).abs() < 0.15, "{w} pixels for {wide}");
        assert_eq!(name, if wide < 40.0 { "gas-unknown-far" } else { "gas-unknown" }, "{wide} pixels");
        seen[if wide == 18.0 {
            0
        } else if wide < 40.0 {
            1
        } else {
            2
        }] = true;
    }
    assert!(seen[1] && seen[2], "{seen:?}");
}

/// The picture of a ferry is 62 yalms long, which are 31 units there, and in these tests half as wide.
#[test]
fn a_ship_is_where_it_is_and_as_long_as_it_is() {
    for full in [false, true] {
        let mut b = Bridge::new(full, bridge(true));
        assert_eq!(ships(&b, [266.0, 206.0], 15.5), []);
        let ship = Ship { at: World { east: 20.0, north: 100.0, height: 3.0 }, heading: std::f32::consts::FRAC_PI_2 };
        b.g.moving.ships = vec![ship];
        b.g.settle(&b.now);
        let [(corners, cut)] = ships(&b, [266.0, 206.0], 15.5)[..] else { panic!("no ship") };
        assert_eq!(cut, !full, "the round minimap cuts it");
        // The top of the picture, where the bow is, looks to the east.
        let ([left, _], [right, _]) = (corners[0], corners[2]);
        assert!(left > right && (corners[0][0] - corners[1][0]).abs() < 0.1, "{corners:?}");
        if full {
            // The sheet ends at 512, so of the ship's 31 units there it shows the 15.5 on this side.
            b.g.moving.ships[0].at.east = 512.0;
            b.g.frame(&b.now);
            let [(corners, _)] = ships(&b, [504.25, 206.0], 15.5)[..] else { panic!("it ends with the sheet") };
            assert!((corners[0][0].max(corners[2][0]) - (512.0 - b.corner[0]) * b.scale).abs() < 0.5, "{corners:?}");
        }
        b.g.moving.ships[0].at.east = f32::MAX;
        b.g.frame(&b.now);
        b.g.moving = Moving { zone: 10, ships: vec![ship], ..Default::default() };
        b.g.frame(&b.now);
        assert_eq!(ships(&b, [266.0, 206.0], 15.5), [], "one of another zone");
    }
}

#[test]
fn a_ship_is_as_sharp_as_the_map() {
    for (full, sharp) in [(false, 0.69..1.42), (true, 0.82..1.69)] {
        let mut b = Bridge::new(full, bridge(true));
        let mut ship = Ship { at: World { east: 2000.0, north: 112.0, height: 3.0 }, heading: 0.0 };
        b.g.moving.ships = vec![ship];
        b.g.frame(&b.now);
        assert_eq!(b.g.wanted.moving_art.version, 0, "nobody needs one so far away");
        ship.at.east = 0.0;
        b.g.moving.ships = vec![ship];
        b.g.settle(&b.now);
        for closer in [vec![false; 9], vec![true; 14]].concat() {
            b.g.core.act(if closer { Action::ZoomIn } else { Action::ZoomOut });
            while b.g.frame(&b.now) {
                assert!(b.g.list.batches.iter().any(|b| b.tex == Tex::Moving), "the last one stays until then");
            }
            let on_screen = 31.0 * b.g.renderer.view(&b.g.list).unwrap().2;
            let sizes = b.g.wanted.moving_art.items.iter().filter_map(|art| match art {
                Art::Moving { name, size } => Some((&name[..], *size)),
                _ => None,
            });
            let [("ship-ferry", size)] = sizes.collect::<Vec<_>>()[..] else { panic!("no ship") };
            assert!(sharp.contains(&(size as f32 / on_screen)), "{size} pixels for {on_screen}, full map: {full}");
        }
        b.g.core.device_lost();
        b.g.renderer.lose_everything();
        b.g.settle(&b.now);
        assert!(b.g.list.batches.iter().any(|b| b.tex == Tex::Moving), "and it comes again");
    }
}

#[test]
fn a_lift_is_as_sharp_as_the_map() {
    let mut b = Bridge::new(true, runs(0.0, None));
    for _ in 0..12 {
        b.g.core.act(Action::ZoomIn);
        b.g.moving = runs(0.0, None);
        b.g.settle(&b.now);
        let asked = b.g.wanted.moving_art.clone();
        b.g.moving = runs(5.0, Some(true));
        b.g.settle(&b.now);
        assert_eq!(b.g.wanted.moving_art.version, asked.version, "the arrow is there before it moves");
        let scale = b.g.renderer.view(&b.g.list).unwrap().2;
        for (picture, on_screen) in [("platform", 12.0 * scale), ("lift-arrow", (0.6 * 8.0 * scale).max(8.0))] {
            let is_it = |art: &&Art| matches!(art, Art::Moving { name, .. } if name == picture);
            let Some(Art::Moving { size, .. }) = asked.items.iter().find(is_it) else { panic!("no {picture}") };
            let sharp = *size as f32 / on_screen;
            assert!((0.8..1.7).contains(&sharp), "{picture}: {size} pixels for {on_screen}");
        }
    }
}

#[test]
fn it_ends_with_the_round_minimap() {
    let b = Bridge::new(false, bridge(false));
    assert!(b.gap() > 23.0);
    let cut = |b: &Batch| b.mask.is_some() || !matches!(b.tex, Tex::Tile(_));
    assert!(b.g.list.batches.iter().all(cut));
}

#[test]
fn what_nobody_knows_is_as_on_the_map() {
    // Up from the first moment on: there is nothing to see of how it got there.
    let mut b = Bridge::new(true, bridge(false));
    assert!(b.gap() > 23.0);
    b.g.moving.doors.clear();
    assert!(b.after(0.9).gap() > 23.0, "for a moment it stays");
    assert_eq!(b.after(0.2).gap(), 0.0);
    b.g.moving = bridge(false);
    assert!(b.after(0.05).gap() > 23.0);
    b.g.moving.zone = 10;
    assert_eq!(b.after(0.05).gap(), 0.0, "a door of another zone");
}

/// The frame after it is drawn before anybody looks at the doors again.
#[test]
fn a_bridge_stays_up_when_the_game_stands_still_for_a_while() {
    let mut b = Bridge::new(true, bridge(false));
    b.g.clock += 5.0;
    b.g.frame(&b.now);
    assert!(b.gap() > 23.0);
}

#[test]
fn the_minimap_has_it_at_once_after_a_look_at_another_map() {
    let mut b = Bridge::new(false, bridge(false));
    assert!(b.gap() > 23.0);
    b.g.core.act(Action::ToggleFull);
    b.after(1.0).g.core.act(Action::Go(MapId { zone: 9, map: 1 }));
    b.after(1.0).g.core.act(Action::ToggleFull);
    b.g.frame(&b.now);
    assert!(b.gap() > 23.0);
}
