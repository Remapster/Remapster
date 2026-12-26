//! The old paper of the maps and the colours of the tones, in both views.
mod stand_in;
use rm_core::{
    draw::*,
    pins::{Look, Pin},
    read::Colour,
    state::*,
    theme::rules,
    work::*,
};
use stand_in::*;

const MIDDLE: [f32; 2] = [1920.0 - 28.0 - 130.0, 88.0 + 130.0];
const PAST: u32 = 0xFF77_6847;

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

#[test]
fn another_theme_brings_its_colours_and_its_paper() {
    let (mut g, here, past) = (Game::themed(PAPER), in_zone(9, 0.0, 0.0), in_zone(10, 0.0, 0.0));
    g.settle(&here);
    let asked = g.wanted.paper;
    assert_eq!(asked.tone, Some(Name::new("default")));
    assert!(has_paper(&g));
    // Until the other paper is there, the colour of it, and never the old one.
    g.frame(&past);
    assert!(!has_paper(&g));
    assert_eq!(colour(&g, Tex::Mask), Some(PAST));
    assert_eq!(g.wanted.paper, PaperRequest { version: asked.version + 1, tone: Some(Name::new("past")) });
    g.settle(&past);
    assert!(has_paper(&g) && !has(&g, Tex::Mask));
    // One that was asked for before, and comes too late.
    g.core.done(Done::Paper { version: asked.version, part: 0, pixels: Pixels::default() });
    assert!(!g.frame(&past));
    // Zone 12 is of no tone, so of the normal one.
    g.settle(&Snapshot { map: None, ..past });
    assert_eq!(g.wanted.paper.tone, Some(Name::new("past")));
    g.settle(&in_zone(12, 0.0, 0.0));
    assert_eq!(g.wanted.paper.tone, Some(Name::new("default")));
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
    let [r, g_, b] = [16, 8, 0].map(|by| (PAST >> by) as u8);
    let past = rules("paper", Colour([r, g_, b, 0xFF]));
    for full in [false, true] {
        if full {
            g.core.act(Action::ToggleFull);
        }
        for (zone, is_past) in [(9, false), (10, true), (9, false)] {
            g.settle(&in_zone(zone, 0.0, 0.0));
            assert!(has(&g, Tex::Pins));
            assert_eq!(g.wanted.pin_art.css.contains(&past), is_past, "zone {zone}, full map: {full}");
        }
    }
}

/// The letters beside the full map have the colour of the zone, and nothing is drawn again for that.
#[test]
fn the_letters_beside_the_map_go_with_the_tone() {
    let (mut g, here, past) = (Game::themed(PAPER), in_zone(9, 0.0, 0.0), in_zone(10, 0.0, 0.0));
    let has = |g: &Game, color| g.list.vertices.iter().any(|v| v.color == color);
    g.settle(&here);
    g.core.act(Action::ToggleFull);
    g.settle(&here);
    let art = |g: &Game| g.wanted.art.iter().map(|(_, art)| art.version).collect::<Vec<_>>();
    let before = art(&g);
    assert!(has(&g, 0xFF4E_1904));
    g.settle(&past);
    // Half of each, as the paper's.
    assert!(has(&g, 0xFF27_0D02) && !has(&g, 0xFF4E_1904));
    assert_eq!(art(&g), before);
    let mut own = Game::themed(&PAPER.replace("on-ruler = \"#4e1904", "on-ruler = \"#102030"));
    own.settle(&past);
    own.core.act(Action::ToggleFull);
    own.settle(&past);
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
    assert_eq!(g.wanted.paper.tone, Some(Name::new("past")));
}

#[test]
fn the_setting_takes_it_away_and_leaves_the_colours() {
    let (mut g, now) = (Game::themed(PAPER), in_zone(10, 500.0, 0.0));
    assert!(tiles(&mut g, &now).iter().all(|t| t.paper));
    g.core.act(Action::TogglePaper);
    let flat = tiles(&mut g, &now);
    assert!(!flat.is_empty() && flat.iter().all(|t| !t.paper));
    assert!(!has_paper(&g));
    assert_eq!((g.wanted.paper.tone, colour(&g, Tex::Mask)), (None, Some(PAST)));
    g.core.act(Action::TogglePaper);
    assert!(tiles(&mut g, &now).iter().all(|t| t.paper));
    assert!(has_paper(&g));
}

#[test]
fn an_old_pack_and_a_theme_with_a_paper_of_its_own_have_a_flat_one() {
    let (mut old, now) = (Game::new(PAPER), in_zone(9, 500.0, 0.0));
    assert!(tiles(&mut old, &now).iter().all(|t| !t.paper));
    assert!(!has_paper(&old) && old.wanted.paper.tone.is_none());
    assert_eq!(colour(&old, Tex::Mask), Some(0xFFED_D08E));
    // The maps themselves keep theirs.
    let mut own = Game::themed(&PAPER.replace("paper = \"#edd08e\"", "paper = \"#102030\""));
    for zone in [9, 10] {
        let now = in_zone(zone, 500.0, 0.0);
        assert!(tiles(&mut own, &now).iter().all(|t| t.paper));
        assert!(!has_paper(&own) && own.wanted.paper.tone.is_none());
        assert_eq!(colour(&own, Tex::Mask), Some(0xFF10_2030));
    }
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
    assert!(g.wanted.paper.tone.is_some() && !has_paper(&g) && has(&g, Tex::Mask));
}
