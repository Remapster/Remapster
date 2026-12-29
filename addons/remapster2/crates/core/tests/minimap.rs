mod helpers;
use helpers::*;
use rm_core::{Core, draw::*, input::Hits, state::*, widget::Widget, work::*};

const MAP: MapId = MapId { zone: 9, map: 0 };
/// The middle of the minimap of the theme we ship, and its radius. A map unit takes 2 pixels.
const MIDDLE: [f32; 2] = [1920.0 - 28.0 - 130.0, 88.0 + 130.0];
const RADIUS: f32 = 130.0;
const ZOOM: f32 = 2.0;

fn square() -> String {
    PAPER.replace("shape = \"circle\"", "shape = \"square\"")
}
fn north_up() -> String {
    PAPER.replace("turns = true", "turns = false")
}

/// Checks a grid of pixels of the view: each shows the right place of the map, or the map has nothing there. Returns the
/// levels seen.
fn check(g: &Game, now: &Snapshot, turn: f32, square: bool, zoom: f32) -> Vec<u8> {
    let (sin, cos) = turn.sin_cos();
    let units = [256.0 + 0.5 * now.at.east, 256.0 - 0.5 * now.at.north];
    let mut levels = vec![];
    for i in 0..23 * 23 {
        let [x, y] = [i % 23 - 11, i / 23 - 11].map(|v| v as f32 * 11.7);
        if !square && x.hypot(y) >= RADIUS {
            continue;
        }
        let want = [units[0] + (x * cos + y * sin) / zoom, units[1] + (y * cos - x * sin) / zoom];
        let on_map = want.iter().all(|v| (0.01..511.99).contains(v));
        match g.renderer.shown(&g.list, [MIDDLE[0] + x, MIDDLE[1] + y]) {
            None => assert!(!on_map, "a hole at {want:?}"),
            Some((map, level, got)) => {
                assert_eq!(map, MapId { zone: now.zone, map: now.map.unwrap() });
                assert!((0..2).all(|i| (got[i] - want[i]).abs() < 0.05), "shows {got:?}, not {want:?}");
                levels.push(level);
            }
        }
    }
    levels.sort();
    levels.dedup();
    levels
}

#[test]
fn every_pixel_shows_its_place_of_the_map_from_the_first_tile_on() {
    for (look, is_square) in [(PAPER.to_string(), false), (square(), true)] {
        for (east, north, heading) in [(0.0, 0.0, 0.0), (300.0, -120.5, 1.0), (-500.0, 480.0, 4.0), (511.0, 0.0, 700.0)]
        {
            let (mut g, now) = (Game::new(&look), snapshot(1, east, north, heading));
            let mut seen = vec![];
            while g.frame(&now) {
                let tiles = g.list.batches.iter().any(|b| matches!(b.tex, Tex::Tile(_)));
                if tiles {
                    seen.extend(check(&g, &now, -heading, is_square, ZOOM));
                }
            }
            assert_eq!(seen[0], 0);
            // 2 pixels a unit is a map 1024 wide: 1020 is sharp enough.
            assert_eq!(check(&g, &now, -heading, is_square, ZOOM), [1]);
        }
    }
}

#[test]
fn north_stays_up_when_the_map_does_not_turn_and_the_arrow_turns_instead() {
    let now = snapshot(1, 40.0, 30.0, std::f32::consts::FRAC_PI_2);
    let tip = |g: &Game| {
        // The arrow is the last picture below the frame; the top edge of the picture is where it points.
        let frame = g.list.batches.iter().find(|b| b.tex == Tex::Frame).unwrap();
        let [a, b] = [6, 5].map(|i| g.list.vertices[frame.first as usize - i]);
        [(a.x + b.x) / 2.0 - MIDDLE[0], (a.y + b.y) / 2.0 - MIDDLE[1]].map(f32::round)
    };
    let mut g = Game::new(&north_up());
    g.settle(&now);
    check(&g, &now, 0.0, false, ZOOM);
    assert_eq!(tip(&g), [15.0, 0.0], "looks east");
    g.core.act(Action::Turn(None));
    g.settle(&now);
    check(&g, &now, -now.heading, false, ZOOM);
    assert_eq!(tip(&g), [0.0, -15.0], "looks up");
    // With the camera, which looks south: the player goes to the left of the screen.
    g.core.act(Action::Turn(None));
    assert!(g.core.needs_camera());
    let south = Snapshot { camera: Some(std::f32::consts::PI), ..now };
    g.settle(&south);
    check(&g, &south, std::f32::consts::PI, false, ZOOM);
    assert_eq!(tip(&g), [-15.0, 0.0], "against the camera");
    // However it is written, and without one as with the player.
    for (camera, turn) in [(Some(-3.0), 3.0), (Some(40.0), -40.0), (Some(f32::NAN), -now.heading), (None, -now.heading)]
    {
        let now = Snapshot { camera, ..now };
        g.settle(&now);
        check(&g, &now, turn, false, ZOOM);
    }
    g.core.act(Action::Turn(None));
    g.settle(&south);
    check(&g, &south, 0.0, false, ZOOM);
}

#[test]
fn draws_in_order_and_nothing_leaves_the_view_or_the_screen() {
    // The view hangs over the right edge and the top.
    for (look, over) in [(PAPER.to_string(), 0.0), (square().replace("[28, 88]", "[-90, -60]"), 1.0)] {
        let mut g = Game::new(&look);
        for i in 0..80 {
            g.settle(&snapshot(1, 100.0, i as f32 * 3.0, i as f32 * 0.1));
            let order: Vec<_> = g
                .list
                .batches
                .iter()
                .map(|b| match b.tex {
                    Tex::Tile(_) => "tile".into(),
                    Tex::Paper(_) => "paper".into(),
                    tex => format!("{tex:?}"),
                })
                .collect();
            let mut order = order;
            order.dedup();
            assert_eq!(order, ["paper", "tile", "Sheet(Minimap)", "Frame", "Sheet(Minimap)"]);
            let (left, top) = (1920.0 - 260.0 - 28.0 + over * 118.0, 88.0 - over * 148.0);
            for b in &g.list.batches {
                let map = matches!(b.tex, Tex::Tile(_) | Tex::Paper(_));
                assert_eq!(b.mask.is_some(), map);
                for v in &g.list.vertices[b.first as usize..(b.first + b.count) as usize] {
                    assert!((0.0..=1920.0).contains(&v.x) && (0.0..=1080.0).contains(&v.y), "{v:?}");
                    assert!(
                        !map || (left..=left + 260.0).contains(&v.x) && (top..=top + 260.0).contains(&v.y),
                        "{v:?}"
                    );
                    assert!((0.0..=1.0).contains(&v.u) && (0.0..=1.0).contains(&v.v), "{v:?}");
                }
            }
        }
    }
}

#[test]
fn a_player_standing_still_sees_the_same_picture_and_nothing_is_asked_for() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 12.0, 34.0, 0.5));
    g.settle(&now);
    assert!(g.hits().is_some());
    let vertices = g.list.vertices.clone();
    for _ in 0..100 {
        assert!(!g.frame(&now));
        assert_eq!(g.list.vertices, vertices);
        assert_eq!(g.hits(), None);
    }
}

#[test]
fn the_position_shows_the_cell() {
    let (mut g, mut texts) = (Game::new(PAPER), vec![]);
    // The middle of H-8, a cell to the east, a cell to the south of that.
    for (east, north) in [(0.0, 0.0), (64.0, 0.0), (64.0, -64.0)] {
        g.settle(&snapshot(1, east, north, 0.0));
        // Two texts at the end, six corners each; the sheet has everything in one row, in the order of the request.
        let n = g.list.vertices.len();
        let request = &g.wanted.art[Widget::Minimap].items;
        let starts = [n - 12, n - 6].map(|i| g.list.vertices[i].u);
        let mut x = 0.0;
        let mut text = String::new();
        let width = |a: &Art| match a {
            Art::None => 0,
            Art::Icon { size, .. } | Art::Moving { size, .. } | Art::Marker { size, .. } | Art::Pin { size, .. } => {
                *size
            }
            Art::Text { text, size, .. } => (text.len() as f32 * size * 0.6) as u32 + 1,
        };
        let sheet = request.iter().map(width).sum::<u32>().next_power_of_two() as f32;
        for a in request {
            if let Art::Text { text: t, .. } = a
                && starts.iter().any(|s| (s * sheet - x).abs() < 0.1)
            {
                text.push_str(t);
            }
            x += width(a) as f32;
        }
        texts.push(text);
    }
    assert_eq!(texts, ["(H-8)", "(I-8)", "(I-9)"]);
    // Off the grid there is no position, but still a map.
    let before = g.list.vertices.len();
    g.settle(&snapshot(1, -500.0, 0.0, 0.0));
    assert!(g.list.vertices.len() < before && !g.list.vertices.is_empty());
}

#[test]
fn without_a_map_there_is_nothing_to_see_or_click() {
    let now = snapshot(1, 0.0, 0.0, 0.0);
    let hidden = |g: &mut Game, now: &Snapshot| {
        g.frame(now);
        g.list.vertices.is_empty() && g.list.batches.is_empty() && {
            let hits = g.hits().unwrap();
            hits == Hits { toggles: hits.toggles, opens: hits.opens, ..Default::default() } // the full map can open without a map too
        }
    };
    let ready = || {
        let mut g = Game::new(PAPER);
        g.settle(&now);
        assert!(g.hits().unwrap().buttons.len() == 4);
        g
    };
    assert!(hidden(&mut ready(), &Snapshot { visible: false, ..now }), "zoning");
    assert!(hidden(&mut ready(), &Snapshot { zone: 77, ..now }), "a zone without maps");
    assert!(hidden(&mut ready(), &Snapshot { zone: 10, map: None, ..now }), "the game has no map there");
    assert!(hidden(&mut ready(), &Snapshot { zone: 10, map: Some(5), ..now }), "no such map");
    let mut g = ready();
    g.core.done(Done::NoMap(MAP));
    assert!(hidden(&mut g, &now), "a damaged map");
    assert!(g.wanted.tiles.is_empty() && g.wanted.map.is_none());
    let mut g = ready();
    g.core.done(Done::Index(Default::default()));
    assert!(hidden(&mut g, &now), "a missing or damaged pack");
    let mut g = ready();
    g.core.act(Action::Show(false));
    assert!(hidden(&mut g, &now), "switched off");
    g.core.act(Action::Show(true));
    g.settle(&now);
    check(&g, &now, 0.0, false, ZOOM);
}

#[test]
fn the_lock_decides_about_the_map_and_never_about_the_buttons() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 0.0, 0.0, 0.0));
    g.settle(&now);
    let locked = g.hits().unwrap();
    assert!(locked.ours.is_none(), "it starts locked");
    let icons = g.list.vertices.clone();
    g.core.act(Action::ToggleLock);
    g.settle(&now);
    let open = g.hits().unwrap();
    assert_eq!(open.buttons, locked.buttons);
    let map = open.ours.unwrap();
    assert!((map.middle, map.half, map.round) == (MIDDLE, [RADIUS; 2], true));
    assert_ne!(g.list.vertices, icons, "the lock shows another picture");
}

#[test]
fn zooming_shows_more_or_less_of_the_map_and_never_a_hole() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 90.0, 90.0, 0.0));
    g.settle(&now);
    for _ in 0..4 {
        g.core.act(Action::ZoomIn);
    }
    for _ in 0..60 {
        g.frame(&now);
        assert!(g.renderer.shown(&g.list, [MIDDLE[0] + 50.0, MIDDLE[1]]).is_some());
    }
    g.settle(&now);
    assert_eq!(check(&g, &now, 0.0, false, ZOOM * 4.0), [3]);
}

#[test]
fn pictures_are_asked_for_again_only_when_the_size_changes() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 0.0, 0.0, 0.0));
    g.settle(&now);
    let first = g.wanted.art.clone();
    g.core.act(Action::ToggleLock);
    g.core.act(Action::ZoomIn);
    g.settle(&snapshot(2, 200.0, 0.0, 2.0));
    assert_eq!(g.wanted.art, first);
    // Pictures of the old size that come after the change are of no use.
    let late = Worker::default().step(&g.wanted).unwrap();
    g.screen = [1280, 720];
    g.core.frame(g.clock, g.screen, &now, &mut g.list);
    g.core.done(late);
    g.core.frame(g.clock, g.screen, &now, &mut g.list);
    assert!(g.list.vertices.is_empty());
    g.settle(&now);
    assert_ne!(g.wanted.art[Widget::Minimap].version, first[Widget::Minimap].version);
    assert!(matches!(&g.wanted.art[Widget::Minimap].items[0], Art::Icon { name, size: 20, .. } if name == "zoom-in"));
}

#[test]
fn everything_comes_again_after_the_textures_are_lost() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 0.0, 0.0, 0.0));
    // At any moment: before the pictures, between the first tiles, and when all is there.
    for frames in [1, 2, 3, 4, 6, 9, 60] {
        for _ in 0..frames {
            g.frame(&now);
        }
        g.renderer.lose_everything();
        g.core.device_lost();
        // `Renderer::draw` fails on a texture that is not there.
        g.settle(&now);
        assert_eq!(check(&g, &now, 0.0, false, ZOOM), [1]);
    }
}

/// Floors, zoom, turning, a slow tile thread that misses lists, frames cut short and lost textures, all at random: whatever is
/// drawn is the right piece of the right map, and in the end all of it is there and sharp.
#[test]
fn a_rough_day_never_shows_a_wrong_tile() {
    let mut seed = 0x2545_F491_4F6C_DD1D_u64;
    let mut random = |n: u64| {
        seed ^= seed << 13;
        seed ^= seed >> 7;
        seed ^= seed << 17;
        seed % n
    };
    for round in 0..40 {
        let mut g = Game::themed(&if round % 2 == 0 { PAPER.to_string() } else { square() });
        let mut now = snapshot(0, 0.0, 0.0, 0.0);
        let mut on_the_way = std::collections::VecDeque::new();
        let mut drawn = 0;
        for i in 0..400 {
            now.number = i / 2;
            now.at.east = (now.at.east + random(60) as f32 - 29.5).clamp(-600.0, 600.0);
            now.at.north = (now.at.north + random(60) as f32 - 29.5).clamp(-600.0, 600.0);
            now.heading += 0.05;
            match random(60) {
                0 => now.map = Some(random(2) as u8),
                1 => (now.zone, now.map) = (9 + random(2) as u16, Some(0)),
                2 | 3 => g.core.act(Action::ZoomIn),
                4 | 5 => g.core.act(Action::ZoomOut),
                6 => {
                    g.renderer.lose_everything();
                    g.core.device_lost();
                }
                _ => {}
            }
            if now.zone == 10 {
                now.map = Some(0);
            }
            g.clock += 1.0 / 60.0;
            g.core.frame(g.clock, g.screen, &now, &mut g.list);
            let whole = random(4) != 0;
            g.renderer.draw(&mut g.list, if whole { usize::MAX } else { random(3) as usize });
            if g.list.uploads.is_empty()
                && let Some((map, _, units)) = g.renderer.shown(&g.list, MIDDLE)
            {
                let want = [256.0 + 0.5 * now.at.east, 256.0 - 0.5 * now.at.north];
                assert!((0..2).all(|i| (units[i] - want[i]).abs() < 0.05), "{units:?} is not {want:?}");
                assert_eq!(map.zone, now.zone);
                drawn += 1;
            }
            // The thread sees a new list only now and then, and what it made arrives later.
            let new = g.core.wanted();
            if let Some(w) = new {
                g.wanted = w;
            }
            if random(3) == 0 {
                on_the_way.extend(g.worker.step(&g.wanted));
            }
            if random(3) == 0
                && let Some(d) = on_the_way.pop_front()
            {
                g.core.done(d);
            }
        }
        assert!(drawn > 30, "{drawn}");
        on_the_way.into_iter().for_each(|d| g.core.done(d));
        now.at = World::default();
        g.settle(&now);
        now.number += 1;
        g.settle(&now);
        let (_, level, _) = g.renderer.shown(&g.list, MIDDLE).unwrap();
        let sharpest = g.list.batches.iter().filter(|b| matches!(b.tex, Tex::Tile(_))).count();
        assert!(sharpest > 0 && g.wanted.tiles.is_empty(), "level {level}");
    }
}

#[test]
fn numbers_that_make_no_sense_neither_panic_nor_draw_nonsense() {
    let bad = [f32::NAN, f32::INFINITY, f32::NEG_INFINITY, f32::MAX, f32::MIN, 1e10, -1e10, f32::MIN_POSITIVE, 0.0];
    let screens =
        [[0, 0], [0, 1080], [1920, 0], [1, 1], [3, 2], [16384, 16384], [u32::MAX, u32::MAX], [100_000, 7], SCREEN];
    for look in [PAPER.to_string(), square(), north_up()] {
        for screen in screens {
            let mut core = Core::new();
            core.done(files(&look));
            core.done(index());
            let (mut worker, mut wanted, mut list) = (Worker::default(), Wanted::default(), DrawList::default());
            for (i, seconds) in
                [0.0, f64::NAN, f64::INFINITY, -5.0, 1e300, 7.0].into_iter().cycle().take(150).enumerate()
            {
                let pick = |n: usize| if i % 3 == n { bad[i / 3 % bad.len()] } else { 1.0 };
                core.frame(seconds, screen, &snapshot(i as u32, pick(0), pick(1), pick(2)), &mut list);
                for v in &list.vertices {
                    assert!(
                        (0.0..=screen[0] as f32).contains(&v.x) && (0.0..=screen[1] as f32).contains(&v.y),
                        "{v:?}"
                    );
                    assert!((0.0..=1.0).contains(&v.u) && (0.0..=1.0).contains(&v.v), "{v:?}");
                }
                list.uploads.clear();
                wanted = core.wanted().unwrap_or(wanted);
                worker.step(&wanted).into_iter().for_each(|d| core.done(d));
                core.act([Action::ZoomIn, Action::ZoomOut, Action::Turn(None)][i / 7 % 3]);
            }
            // The last frame has a good position; only its heading is bad.
            let usable = screen.iter().all(|s| (1..=16384).contains(s));
            assert_eq!(list.vertices.is_empty(), !usable, "{screen:?}");
        }
    }
}

#[test]
fn a_bad_number_does_no_lasting_harm() {
    let (mut g, now) = (Game::new(&north_up()), snapshot(1, 30.0, 40.0, 0.0));
    g.settle(&now);
    let good = g.list.vertices.clone();
    for bad in [f32::NAN, f32::INFINITY, f32::MAX] {
        for at in [World { east: bad, ..now.at }, World { north: bad, ..now.at }] {
            g.frame(&Snapshot { at, ..now });
            assert!(g.list.vertices.is_empty(), "there is no telling where the player is");
        }
    }
    for heading in [f32::NAN, f32::INFINITY] {
        g.frame(&Snapshot { heading, ..now });
        assert_eq!(g.list.vertices, good);
    }
    for clock in [f64::NAN, f64::INFINITY] {
        g.core.frame(clock, g.screen, &now, &mut g.list);
        assert_eq!(g.list.vertices, good);
    }
    g.core.act(Action::ZoomIn);
    g.core.act(Action::ZoomIn);
    for _ in 0..40 {
        g.frame(&now);
    }
    g.settle(&now);
    check(&g, &now, 0.0, false, ZOOM * 2.0);
}

#[test]
fn every_tile_that_arrives_is_counted_also_one_that_is_dropped() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 0.0, 0.0, 0.0));
    g.settle(&now);
    let before = g.wanted.received;
    assert!(before > 0 && g.core.wanted().is_none());
    let key = TileKey { map: MapId { zone: 77, map: 0 }, level: 0, x: 0, y: 0, look: 0, route: false };
    g.core.done(Done::Tile { key, pixels: Pixels::default() });
    assert_eq!(g.core.wanted().unwrap().received, before + 1);
    assert!(g.core.wanted().is_none());
}

#[test]
fn a_picture_that_could_not_be_drawn_is_left_out() {
    let (mut g, now) = (Game::new(PAPER), snapshot(1, 0.0, 0.0, 0.0));
    g.settle(&now);
    let whole = g.list.vertices.len();
    g.renderer.lose_everything();
    g.core.device_lost();
    g.core.frame(g.clock, g.screen, &now, &mut g.list);
    let request = g.core.wanted().unwrap();
    let Some(Done::Art { widget, version, sheet, mut places, left_out, around }) = g.worker.step(&request) else {
        panic!()
    };
    places[0] = OnSheet::default(); // zoom in
    g.core.done(Done::Art { widget, version, sheet, places, left_out, around });
    g.wanted = request;
    g.settle(&now);
    assert_eq!(g.list.vertices.len(), whole - 6);
}

/// Everything that the tile thread makes is finished within the same frames: the map is there before the names and the paper.
#[test]
fn the_map_itself_comes_before_what_lies_on_it() {
    let (mut game, now) = (Game::themed(PAPER), snapshot(1, 0.0, 0.0, 0.0));
    let mut came = vec![];
    for _ in 0..60 {
        while let Some(done) = game.worker.step(&game.wanted) {
            game.core.done(done);
        }
        game.frame(&now);
        came.extend(game.renderer.came.iter().copied());
    }
    let first = |of: fn(&Tex) -> bool| came.iter().position(of).unwrap();
    let map = first(|t| matches!(t, Tex::Tile(_)));
    assert!(map < first(|t| *t == Tex::Labels) && map < first(|t| matches!(t, Tex::Paper(_))), "{came:?}");
}

/// What a new player hears. `zone`: where they stand. `None`: nothing in two seconds.
fn greeting(look: &str, zone: u16, first_start: bool, pack: Option<Done>) -> Option<String> {
    let mut game = Game::new(look);
    game.core = Core::new();
    game.core.command = "/rmap";
    let Done::Files(mut read) = files(look) else { unreachable!() };
    read.first_start = first_start;
    game.core.done(Done::Files(read));
    let now = Snapshot { zone, ..snapshot(1, 0.0, 0.0, 0.0) };
    game.frame(&Snapshot { visible: false, ..now });
    assert_eq!(game.core.chat(), None);
    (0..60).for_each(|_| _ = game.frame(&now));
    assert_eq!(game.core.chat(), None, "nobody knows yet whether there is a map");
    game.core.done(pack.unwrap_or_else(index));
    (0..60).for_each(|_| _ = game.frame(&now));
    let said = game.core.chat();
    (0..60).for_each(|_| _ = game.frame(&now));
    assert_eq!(game.core.chat(), None, "once");
    said
}

#[test]
fn a_new_player_hears_once_how_to_go_on() {
    let said = greeting(PAPER, 9, true, None).unwrap();
    assert!(said.starts_with("Alt+M opens the full map") && said.contains(" /rmap lists"), "{said}");
    let said = greeting(CHALK, 9, true, None).unwrap();
    assert!(said.starts_with("F9 opens"), "the player's own key: {said}");
    let said = greeting(PAPER, 11, true, None).unwrap();
    assert!(said.starts_with("This zone has no map yet. Alt+M"), "{said}");
    let broken = Done::Index(Default::default());
    assert!(greeting(PAPER, 9, true, Some(broken)).unwrap().starts_with("Alt+M"), "chat has another line for that");
    assert_eq!(greeting(PAPER, 11, false, None), None);
}

/// The names of the buttons are the only place on the screen that can tell it.
#[test]
fn the_button_for_the_full_map_names_the_key() {
    for (look, key) in [(PAPER, "Alt+M"), (CHALK, "F9")] {
        let mut game = Game::new(look);
        game.settle(&snapshot(1, 0.0, 0.0, 0.0));
        let texts: Vec<_> = game
            .wanted
            .art
            .iter()
            .flat_map(|(_, art)| &art.items)
            .filter_map(|art| match art {
                Art::Text { text, .. } => Some(text.clone()),
                _ => None,
            })
            .collect();
        assert!(texts.contains(&format!("Full map ({key})")), "{key}");
        assert!(texts.contains(&"Full map".to_string()), "in the settings it is only the name");
    }
}
