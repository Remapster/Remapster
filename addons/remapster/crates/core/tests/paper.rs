//! The old paper of the maps and the colours of the tones, in both views.
mod helpers;
use helpers::*;
use rm_core::{
    draw::*,
    map_look::{MapLook, MapTint, Sheet, Tone},
    pins::{Look, Pin},
    read::Colour,
    state::*,
    theme::rules,
    widget::Widget,
    work::*,
};

const MIDDLE: [f32; 2] = [1920.0 - 28.0 - 130.0, 88.0 + 130.0];
const BROWN: u32 = 0xFFB9_9E80;

fn in_zone(zone: u16, east: f32, north: f32) -> Snapshot {
    Snapshot { zone, ..snapshot(1, east, north, 0.7) }
}

fn has(g: &Game, tex: Tex) -> bool {
    g.list.batches.iter().any(|b| b.tex == tex)
}

fn has_paper(g: &Game) -> bool {
    g.list.batches.iter().any(|b| matches!(b.tex, Tex::Paper(_)))
}

/// The colour of the first corner that has this texture.
fn colour(g: &Game, tex: Tex) -> Option<u32> {
    let batch = g.list.batches.iter().find(|b| b.tex == tex)?;
    Some(g.list.vertices[batch.first as usize].color)
}

/// All tiles that were asked for since the last time.
fn tiles(g: &mut Game, now: &Snapshot) -> Vec<TileKey> {
    let mut all = Vec::new();
    for _ in 0..500 {
        let more = g.frame(now);
        all.extend(g.wanted.tiles.iter().copied());
        if !more {
            return all;
        }
    }
    panic!("never done");
}

/// Whose old paper is asked for beside the map.
fn sheet(g: &Game) -> Option<Tone> {
    match look(g, g.wanted.paper.look?).sheet {
        Some(Sheet::Old(tone)) => Some(tone),
        _ => None,
    }
}

fn look(g: &Game, number: u32) -> &MapLook {
    &g.wanted.looks.iter().find(|(n, _)| *n == number).unwrap().1
}

/// Whether all of these have the old paper in them.
fn on_paper(g: &Game, tiles: &[TileKey]) -> bool {
    tiles.iter().all(|tile| look(g, tile.look).sheet.is_some())
}

/// The place on the sheet for a place in map units: every other sheet is mirrored.
fn mirrored(units: [f32; 2]) -> [f32; 2] {
    units.map(|v| {
        let v = (v / 512.0).rem_euclid(2.0);
        if v > 1.0 { 2.0 - v } else { v }
    })
}

fn near(got: Option<[f32; 2]>, units: [f32; 2]) {
    let got = got.unwrap_or_else(|| panic!("no paper at {units:?}"));
    assert!(got.iter().zip(mirrored(units)).all(|(a, b)| (a - b).abs() < 2e-3), "{got:?} at {units:?}");
}

#[test]
fn it_goes_on_beyond_the_minimaps_map_without_a_hole_and_fits_the_tiles() {
    for (east, north) in [(0.0, 0.0), (505.0, 505.0), (-520.0, 100.0), (900.0, -1500.0)] {
        let (mut g, now) = (Game::themed(PAPER), in_zone(9, east, north));
        g.settle(&now);
        let (sin, cos) = (-now.heading).sin_cos();
        for i in 0..21 * 21 {
            let [x, y] = [i % 21 - 10, i / 21 - 10].map(|v| v as f32 * 12.3);
            if x.hypot(y) >= 128.0 {
                continue;
            }
            let at = [MIDDLE[0] + x, MIDDLE[1] + y];
            let units =
                [256.0 + 0.5 * east + (x * cos + y * sin) / 2.0, 256.0 - 0.5 * north + (y * cos - x * sin) / 2.0];
            near(g.renderer.paper(&g.list, at), units);
            if let Some((_, _, shown)) = g.renderer.shown(&g.list, at) {
                near(g.renderer.paper(&g.list, at), shown);
            }
        }
        // Cut to the shape of the minimap.
        assert!(g.list.batches.iter().all(|b| !matches!(b.tex, Tex::Paper(_)) || b.mask.is_some()));
    }
}

#[test]
fn it_goes_on_beyond_the_full_map_at_every_zoom() {
    let (mut g, now) = (Game::themed(PAPER), in_zone(9, 400.0, -300.0));
    g.settle(&now);
    g.core.act(Action::ToggleFull);
    (0..4).for_each(|_| g.core.act(Action::ZoomOut));
    for _ in 0..12 {
        (0..90).for_each(|_| _ = g.frame(&now));
        g.settle(&now);
        let (_, corner, scale) = g.renderer.view(&g.list).unwrap();
        let mut beyond = 0;
        for i in 0..40 * 20 {
            let at = [150.0 + (i % 40) as f32 * 41.0, 150.0 + (i / 40) as f32 * 40.0];
            let units = [corner[0] + at[0] / scale, corner[1] + at[1] / scale];
            near(g.renderer.paper(&g.list, at), units);
            let shown = g.renderer.shown(&g.list, at);
            beyond += u32::from(shown.is_none());
            assert_eq!(shown.is_some(), units.iter().all(|v| (0.0..=512.0).contains(v)), "{units:?}");
        }
        assert!(beyond > 0 || scale > 2.0);
        g.core.act(Action::ZoomIn);
    }
}

/// Only a theme that has some for these zones is drawn again.
#[test]
fn the_pictures_for_a_kind_of_zone_are_asked_for_there() {
    let (here, dynamis) = (in_zone(9, 0.0, 0.0), in_zone(10, 0.0, 0.0));
    for has in [false, true] {
        let mut g = Game::themed(PAPER);
        let mut files = read(PAPER, PAPER);
        for w in Widget::MAPS {
            files.worn[w].tones[Tone::Dynamis as usize] = has;
        }
        g.core.done(Done::Files(Box::new(files)));
        g.settle(&here);
        let of = |g: &Game| (g.wanted.art[Widget::Minimap].version, g.wanted.art[Widget::Minimap].tone);
        let before = of(&g);
        assert_eq!(before.1, Tone::Normal);
        g.settle(&dynamis);
        assert_eq!(of(&g), if has { (before.0 + 1, Tone::Dynamis) } else { before });
        g.core.act(Action::ToggleFull);
        g.settle(&dynamis);
        assert_eq!(g.wanted.labels.tone, if has { Tone::Dynamis } else { Tone::Normal });
        g.core.act(Action::ToggleFull);
        g.settle(&here);
        assert_eq!(of(&g).1, Tone::Normal);
    }
}

#[test]
fn another_theme_brings_its_colours_and_its_paper() {
    let (mut g, here, dynamis) = (Game::themed(PAPER), in_zone(9, 0.0, 0.0), in_zone(10, 0.0, 0.0));
    g.settle(&here);
    let asked = g.wanted.paper;
    assert_eq!(sheet(&g), Some(Tone::Normal));
    assert!(has_paper(&g));
    // Until the other paper is there, the colour of it, and never the old one.
    g.frame(&dynamis);
    assert!(!has_paper(&g));
    assert_eq!(colour(&g, Tex::Mask), Some(BROWN));
    assert_eq!((g.wanted.paper.version, sheet(&g)), (asked.version + 1, Some(Tone::Dynamis)));
    g.settle(&dynamis);
    assert!(has_paper(&g) && !has(&g, Tex::Mask));
    // One that was asked for before, and comes too late.
    g.core.done(Done::Paper { version: asked.version, part: 0, pixels: Pixels::default() });
    assert!(!g.frame(&dynamis));
    // Zone 12 is of no tone, so of the normal one.
    g.settle(&Snapshot { map: None, ..dynamis });
    assert_eq!(sheet(&g), Some(Tone::Dynamis));
    g.settle(&in_zone(12, 0.0, 0.0));
    assert_eq!(sheet(&g), Some(Tone::Normal));
}

/// The number of a pin has an edge in the colour of the paper that it lies on, in both views.
#[test]
fn the_edges_of_the_numbers_on_pins_follow_the_zone() {
    let mut g = Game::themed(PAPER);
    g.worker.start = [9, 10]
        .map(|zone| Pin {
            map: MapId { zone, map: 0 },
            at: Pin::place([20.0, 20.0]).unwrap(),
            look: Look { number: 4, ..Look::default() },
            name: String::new(),
        })
        .into();
    let [r, g_, b] = [16, 8, 0].map(|by| (BROWN >> by) as u8);
    let dynamis = rules("paper", Colour([r, g_, b, 0xFF]));
    for full in [false, true] {
        if full {
            g.core.act(Action::ToggleFull);
        }
        for (zone, is_dynamis) in [(9, false), (10, true), (9, false)] {
            g.settle(&in_zone(zone, 0.0, 0.0));
            assert!(has(&g, Tex::Pins));
            assert_eq!(g.wanted.pin_art.map_css.contains(&dynamis), is_dynamis, "zone {zone}, full map: {full}");
        }
    }
}

/// The letters beside the full map have the colour of the zone, and nothing is drawn again for that.
#[test]
fn the_letters_beside_the_map_go_with_the_tone() {
    let (mut g, here, dynamis) = (Game::themed(PAPER), in_zone(9, 0.0, 0.0), in_zone(10, 0.0, 0.0));
    let has = |g: &Game, color| g.list.vertices.iter().any(|v| v.color == color);
    g.settle(&here);
    g.core.act(Action::ToggleFull);
    g.settle(&here);
    let art = |g: &Game| g.wanted.art.iter().map(|(_, art)| art.version).collect::<Vec<_>>();
    let before = art(&g);
    assert!(has(&g, 0xFF4E_1904));
    g.settle(&dynamis);
    assert!(has(&g, 0xFF39_1204) && !has(&g, 0xFF4E_1904));
    assert_eq!(art(&g), before);
    let mut own = Game::themed(&format!("{PAPER}{MAP_LOOK}[colours]\non-ruler = \"#102030\""));
    own.settle(&dynamis);
    own.core.act(Action::ToggleFull);
    own.settle(&dynamis);
    assert!(has(&own, 0xFF10_2030));
}

#[test]
fn a_zone_without_a_map_has_its_theme_too() {
    let (mut g, nowhere) = (Game::themed(PAPER), Snapshot { map: None, ..in_zone(11, 0.0, 0.0) });
    g.settle(&in_zone(9, 0.0, 0.0));
    g.settle(&nowhere);
    g.core.act(Action::ToggleFull);
    g.settle(&nowhere);
    assert!(has_paper(&g));
    assert_eq!(sheet(&g), Some(Tone::Dynamis));
}

#[test]
fn the_setting_takes_it_away_and_leaves_the_colours() {
    let (mut g, now) = (Game::themed(PAPER), in_zone(10, 500.0, 0.0));
    let before = tiles(&mut g, &now);
    assert!(on_paper(&g, &before));
    g.core.act(Action::TogglePaper);
    let flat = tiles(&mut g, &now);
    assert!(!flat.is_empty() && flat.iter().all(|t| look(&g, t.look).sheet.is_none()));
    assert!(!has_paper(&g));
    assert_eq!((g.wanted.paper.look, colour(&g, Tex::Mask)), (None, Some(BROWN)));
    g.core.act(Action::TogglePaper);
    let again = tiles(&mut g, &now);
    assert!(on_paper(&g, &again) && has_paper(&g));
    // Their textures may be there still.
    assert!(again.iter().all(|t| t.look == before[0].look));
}

/// A theme with a look of its own for the maps has that in every zone, in the tiles and beside them.
#[test]
fn a_look_of_the_maps_goes_on_beside_them_in_all_zones() {
    let own = format!("{PAPER}{MAP_LOOK}[colours]\npaper = \"#102030\"\ngrid = \"#405060\"");
    let mut g = Game::themed(&own);
    let mut number = None;
    for zone in [9, 10] {
        let now = in_zone(zone, 500.0, 0.0);
        for tile in tiles(&mut g, &now) {
            assert_eq!(*number.get_or_insert(tile.look), tile.look);
            assert_eq!(look(&g, tile.look).colour(MapTint::Paper), Colour([0x10, 0x20, 0x30, 0xFF]));
        }
        assert!(has_paper(&g) && g.wanted.paper.look == number);
    }
}

/// Each widget has its own look, and what the other one has is not drawn again when it comes back.
#[test]
fn each_widget_has_its_own_look_of_the_maps() {
    let own = format!("{PAPER}{MAP_LOOK}[colours]\nwall = \"#102030\"");
    let (mut g, now) = (Game::themed(PAPER), in_zone(9, 0.0, 0.0));
    g.core.done(Done::Files(Box::new(read(PAPER, &own))));
    let wall = |g: &Game, tile: &TileKey| look(g, tile.look).colour(MapTint::Wall).0[0];
    let minimap = tiles(&mut g, &now);
    assert!(!minimap.is_empty() && minimap.iter().all(|t| wall(&g, t) == 0x43));
    g.core.act(Action::ToggleFull);
    let full = tiles(&mut g, &now);
    assert!(!full.is_empty() && full.iter().all(|t| wall(&g, t) == 0x10));
    g.core.act(Action::ToggleFull);
    assert_eq!(tiles(&mut g, &now), []);
    // The same look for both is one.
    g.core.done(Done::Files(Box::new(read(&own, &own))));
    let minimap = tiles(&mut g, &now);
    assert!(minimap.iter().all(|t| t.look == full[0].look));
}

#[test]
fn it_comes_back_after_lost_textures() {
    let (mut g, now) = (Game::themed(PAPER), in_zone(9, 500.0, 0.0));
    for frames in [0, 1, 2, 3, 5, 9, 60] {
        (0..frames).for_each(|_| _ = g.frame(&now));
        g.renderer.lose_everything();
        g.core.device_lost();
        // The renderer fails on a texture that is not there.
        g.settle(&now);
        assert!(has_paper(&g));
    }
}

#[test]
fn a_paper_that_never_comes_leaves_the_colour() {
    let (mut g, now) = (Game::themed(PAPER), in_zone(9, 500.0, 0.0));
    g.worker.no_paper = true;
    g.settle(&now);
    assert!(g.wanted.paper.look.is_some() && !has_paper(&g) && has(&g, Tex::Mask));
}
