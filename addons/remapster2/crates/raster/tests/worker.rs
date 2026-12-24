//! The worker as the addon uses it, with a small map pack made here.
use rm_core::{
    draw::Pixels,
    work::{Art, ArtRequest, Done, MapId, Place, TILE, TileKey, Wanted},
};
use rm_raster::{Folders, Worker};
use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};
use std::{
    fs,
    path::{Path, PathBuf},
    sync::Arc,
};

const MAP: MapId = MapId { zone: 1, map: 0 };
const OTHER: MapId = MapId { zone: 1, map: 1 };
const PAPER: [u8; 4] = [0x8E, 0xD0, 0xED, 0xFF];

/// The kinds of shapes a real map has: paper, bands with whole-number edges, smooth lines, dashes, clipping, symbols and layers.
fn svg() -> String {
    let wave =
        |a: f32| (0..=64).map(|i| format!("L{},{} ", i * 8, 256.0 + a * (i as f32 * 0.7).sin())).collect::<String>();
    format!(
        "<svg xmlns='http://www.w3.org/2000/svg' width='2048' height='2048' viewBox='0 0 512 512'>\
         <defs><style>.line{{fill:none;stroke:#432206;stroke-width:.75;stroke-linejoin:round}}#shade{{mix-blend-mode:multiply}}</style>\
         <clipPath id='c'><path d='M0,512 {0} L512,512 Z'/></clipPath>\
         <symbol id='tree' viewBox='0 0 8 8'><circle cx='4' cy='4' r='3.3' fill='#4e2208'/></symbol></defs>\
         <rect width='512' height='512' fill='#edd08e'/>\
         <g id='shade' clip-path='url(#c)' opacity='.8'><path shape-rendering='crispEdges' fill='#8f8c62' d='M0,512 {1} L512,512 Z'/></g>\
         <path class='line' d='M0,256 {0}'/><path class='line' stroke-dasharray='1.25 .75' d='M0,250 {1}'/>\
         <path class='line' d='M10,10 C500,20 20,500 500,500'/><use href='#tree' x='250' y='250' width='13' height='13'/></svg>",
        wave(60.0),
        wave(90.0)
    )
}

struct Pack(PathBuf);

impl Pack {
    fn new(name: &str, files: &[&[u8]]) -> Self {
        let folder = std::env::temp_dir().join(format!("remapster2-{name}-{}", std::process::id()));
        fs::create_dir_all(&folder).unwrap();
        let maps: Vec<String> = (0..files.len())
            .map(|i| format!(r#""{i}":{{"file":"1-{i}","name":null,"scale":0.4,"off_x":0,"off_y":0}}"#))
            .collect();
        let index =
            format!(r#"{{"format":2,"names":{{}},"zones":{{"1":{{"type":"city","maps":{{{}}}}}}}}}"#, maps.join(","));
        fs::write(folder.join("index.json.zst"), compress_to_vec(index.as_bytes(), Fastest)).unwrap();
        let pack = Self(folder);
        for (i, file) in files.iter().enumerate() {
            pack.write(i, file);
        }
        pack
    }

    fn write(&self, map: usize, file: &[u8]) {
        fs::write(self.0.join(format!("1-{map}.svg.zst")), file).unwrap();
    }

    /// Past the index.
    fn worker(&self) -> Worker {
        let data = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../data");
        let mut worker = Worker::new(Folders { maps: self.0.clone(), data });
        let Some(Done::Index(index)) = step(&mut worker, &Wanted::default()) else { panic!("the index comes first") };
        assert_eq!(index.format, 2);
        worker
    }
}

impl Drop for Pack {
    fn drop(&mut self) {
        let _ = fs::remove_dir_all(&self.0);
    }
}

fn step(worker: &mut Worker, wanted: &Wanted) -> Option<Done> {
    worker.step(wanted, &mut Vec::new)
}

fn key(map: MapId, level: u8, x: u8, y: u8) -> TileKey {
    TileKey { map, level, x, y }
}

fn wanted(tiles: &[TileKey], received: u64) -> Wanted {
    Wanted { tiles: tiles.to_vec(), received, ..Default::default() }
}

fn tile(done: Option<Done>) -> (TileKey, Pixels) {
    match done {
        Some(Done::Tile { key, pixels }) => (key, pixels),
        other => panic!("no tile: {other:?}"),
    }
}

fn at(p: &Pixels, x: u32, y: u32) -> [u8; 4] {
    let i = ((y * p.w + x) * 4) as usize;
    p.data[i..i + 4].try_into().unwrap()
}

#[test]
fn a_tile_is_drawn_once_and_again_when_it_was_lost() {
    let pack = Pack::new("again", &[&compress_to_vec(svg().as_bytes(), Fastest)]);
    let mut worker = pack.worker();
    let (a, b, c) = (key(MAP, 0, 0, 0), key(MAP, 1, 0, 0), key(MAP, 1, 1, 0));
    assert_eq!(tile(step(&mut worker, &wanted(&[a, b], 0))).0, a);
    assert_eq!(tile(step(&mut worker, &wanted(&[a, b], 0))).0, b);
    assert!(step(&mut worker, &wanted(&[a, b], 0)).is_none(), "both are on their way");
    // The core has a, and asks before b reached it.
    assert_eq!(tile(step(&mut worker, &wanted(&[b, c], 1))).0, c);
    // It received all three and lost them in a device reset.
    let all = wanted(&[a, b, c], 3);
    for want in [a, b, c] {
        assert_eq!(tile(step(&mut worker, &all)).0, want);
    }
    assert!(step(&mut worker, &all).is_none());
}

#[test]
fn a_bad_map_is_told_once_and_the_others_go_on() {
    let good = compress_to_vec(svg().as_bytes(), Fastest);
    let pack = Pack::new("bad", &[&good, b"<svg/>"]);
    let mut worker = pack.worker();
    let missing = MapId { zone: 9, map: 0 };
    let mut both = wanted(&[key(OTHER, 0, 0, 0), key(missing, 0, 0, 0), key(MAP, 0, 0, 0)], 0);
    assert!(matches!(step(&mut worker, &both), Some(Done::NoMap(OTHER))));
    assert!(matches!(step(&mut worker, &both), Some(Done::NoMap(map)) if map == missing));
    tile(step(&mut worker, &both));
    both.map = Some(OTHER);
    assert!(step(&mut worker, &both).is_none());
}

#[test]
fn a_map_without_wanted_tiles_is_checked_too() {
    let pack = Pack::new("early", &[b""]);
    let early = Wanted { map: Some(MAP), ..Default::default() };
    assert!(matches!(step(&mut pack.worker(), &early), Some(Done::NoMap(MAP))));
}

#[test]
fn a_missing_or_newer_index_has_format_0() {
    let pack = Pack::new("index", &[]);
    for index in [&b""[..], &compress_to_vec(&br#"{"format":3,"names":{},"zones":{}}"#[..], Fastest)] {
        fs::write(pack.0.join("index.json.zst"), index).unwrap();
        let mut worker = Worker::new(Folders { maps: pack.0.clone(), data: PathBuf::new() });
        assert!(matches!(step(&mut worker, &Wanted::default()), Some(Done::Index(i)) if i.format == 0));
        assert!(step(&mut worker, &Wanted::default()).is_none());
    }
}

/// At level 0 a tile has all four borders at the map's edge.
#[test]
fn a_tile_has_the_right_place_colours_and_borders() {
    let pack = Pack::new("place", &[&compress_to_vec(svg().as_bytes(), Fastest)]);
    let mut spare = Some(vec![7; 3]);
    let mut worker = pack.worker();
    let done = worker.step(&wanted(&[key(MAP, 0, 0, 0)], 0), &mut || spare.take().unwrap());
    let whole = tile(done).1;
    assert_eq!((whole.w, whole.h, whole.data.len()), (TILE, TILE, (TILE * TILE * 4) as usize));
    assert_eq!([at(&whole, 1, 1), at(&whole, 510, 1)], [PAPER; 2]);
    assert_eq!([at(&whole, 0, 0), at(&whole, 1, 0), at(&whole, 511, 511), at(&whole, 511, 1)], [[0; 4]; 4]);
}

#[test]
fn damaged_files_are_no_maps_and_the_thread_goes_on() {
    let whole = compress_to_vec(svg().as_bytes(), Fastest);
    let pack = Pack::new("damage", &[&whole, &whole]);
    let mut seed = 0x9E37_79B9_u32;
    let mut random = move |below: usize| {
        seed ^= seed << 13;
        seed ^= seed >> 17;
        seed ^= seed << 5;
        seed as usize % below
    };
    let (mut refused, mut drawn) = (0, 0);
    for n in 0..400 {
        let file = if n % 2 == 0 {
            // The file itself: the checksum has to notice.
            let mut file = whole.clone();
            damage(&mut file, &mut random);
            file
        } else {
            // The text before it was packed, as if our own tools had written nonsense.
            let mut text = svg().into_bytes();
            damage(&mut text, &mut random);
            compress_to_vec(&text[..], Fastest)
        };
        pack.write(1, &file);
        let mut worker = pack.worker();
        let want = wanted(&[key(OTHER, 2, 1, 1), key(MAP, 0, 0, 0)], 0);
        match step(&mut worker, &want) {
            Some(Done::NoMap(OTHER)) => refused += 1,
            Some(Done::Tile { .. }) if n % 2 == 1 || file == whole => drawn += 1,
            other => panic!("copy {n}: {other:?}"),
        }
        if n % 20 == 0 {
            assert_eq!(tile(step(&mut worker, &want)).0.map, MAP);
        }
    }
    assert!(refused >= 200 && drawn > 0, "{refused} refused, {drawn} drawn");
}

fn damage(file: &mut Vec<u8>, random: &mut impl FnMut(usize) -> usize) {
    if random(4) == 0 {
        file.truncate(random(file.len()));
        return;
    }
    for _ in 0..=random(8) {
        let i = random(file.len());
        file[i] ^= 1 << random(8);
    }
}

fn art(items: Vec<Art>, css: &str) -> (Pixels, Vec<Place>, Pixels, Pixels) {
    let request = ArtRequest {
        version: 7,
        css: css.into(),
        items,
        mask: "<svg xmlns='http://www.w3.org/2000/svg' width='100' height='64'><rect width='100' height='64' fill='#fff'/></svg>"
            .into(),
        frame: "not a document".into(),
    };
    let pack = Pack::new("art", &[]);
    let mut worker = pack.worker();
    let want = Wanted { art: Arc::new(request), ..Default::default() };
    let Some(Done::Art { version: 7, sheet, places, mask, frame }) = step(&mut worker, &want) else { panic!("no art") };
    assert!(step(&mut worker, &want).is_none(), "art of one version is drawn once");
    (sheet, places, mask, frame)
}

fn text(text: &str, size: f32, style: &str) -> Art {
    Art::Text { text: text.into(), size, style: style.into() }
}

/// The part of the sheet at a place, as rows of alpha.
fn alpha(sheet: &Pixels, p: Place) -> Vec<Vec<u8>> {
    (p.y..p.y + p.h).map(|y| (p.x..p.x + p.w).map(|x| at(sheet, x, y)[3]).collect()).collect()
}

/// One test for all art, since a pack folder belongs to one test.
#[test]
fn art_is_drawn_with_the_skin_and_can_be_put_together() {
    let items = vec![
        text("(H-8)", 32.0, ""),
        text("(", 32.0, ""),
        text("H", 32.0, ""),
        text(" ", 32.0, ""),
        text("g", 32.0, ""),
        text("H", 32.0, "font-family=\"Uncial Antiqua\""),
        text("H", 32.0, "class=\"glow\""),
        text("<&>", 32.0, ""),
        text("H", 5000.0, ""),
        Art::Icon { name: "none".into(), size: 24 },
    ];
    let (sheet, places, mask, frame) = art(items, "text{fill:#ff0000}.glow{stroke:#00f;stroke-width:6}");
    let [whole, open, h, space, g, uncial, glow, escaped, huge, missing] = places[..] else { panic!() };

    assert!(sheet.w.is_power_of_two() && sheet.h.is_power_of_two());
    for (i, a) in places.iter().enumerate().filter(|(_, a)| a.w > 0) {
        assert!(a.x + a.w <= sheet.w && a.y + a.h <= sheet.h);
        for b in places[i + 1..].iter().filter(|b| b.w > 0) {
            let apart = a.x + a.w < b.x || b.x + b.w < a.x || a.y + a.h < b.y || b.y + b.h < a.y;
            assert!(apart, "{a:?} touches {b:?}");
        }
    }
    // The style rules colour it: B, G, R, A.
    let middle = (0..h.w * h.h).map(|i| at(&sheet, h.x + i % h.w, h.y + i / h.w)).max_by_key(|c| c[3]).unwrap();
    assert_eq!(middle, [0, 0, 255, 255]);
    // On one base line: H stands on it, g reaches below, and H is as high in the font as its drawing.
    assert_eq!(h.dy + h.h as f32, 0.0);
    assert!(g.dy + g.h as f32 > 5.0 && g.dy > h.dy);
    // Widths add up, and a space has one though there is nothing to see.
    assert!((whole.advance - open.advance - h.advance) > 10.0 && open.advance > 5.0);
    assert!(space.w == 0 && space.advance > 4.0, "{space:?}");
    assert_ne!(alpha(&sheet, h), alpha(&sheet, uncial));
    // The outline is not cut off.
    assert_eq!((glow.w, glow.dx), (h.w + 6, h.dx - 3.0));
    assert!(escaped.w > 40);
    assert_eq!((huge.w, missing.w), (0, 0));

    assert_eq!((mask.w, mask.h, at(&mask, 99, 63), at(&mask, 100, 63)), (128, 64, [255; 4], [0; 4]));
    assert_eq!(frame, Pixels { w: 1, h: 1, data: vec![0; 4] });
}
