//! The worker as the addon uses it, with a small map pack made here.
use rm_core::{
    draw::Pixels,
    map_look::{MapLook, Tone},
    pack::{Index, MapData},
    scale::{SIZES, Scale},
    sheet,
    theme::Theme,
    widget::{PerWidget, Widget},
    words::Words,
    work::{Art, ArtRequest, Done, MapId, OnSheet, PaperRequest, TILE, TileKey, Wanted},
};
use rm_raster::{Folders, Worker};
use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};
use std::{fs, path::PathBuf, sync::Arc};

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
            format!(r#"{{"format":4,"names":{{}},"zones":{{"1":{{"type":"city","maps":{{{}}}}}}}}}"#, maps.join(","));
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
        let mut worker =
            Worker::new(Folders { maps: self.0.clone(), themes: PathBuf::new(), settings: PathBuf::new() });
        assert_eq!(index(&mut worker).format, 4);
        worker
    }
}

impl Drop for Pack {
    fn drop(&mut self) {
        let _ = fs::remove_dir_all(&self.0);
    }
}

/// The files come first, with what is to be said about them, and then the index.
fn index(worker: &mut Worker) -> Arc<Index> {
    let mut files = false;
    loop {
        match step(worker, &Wanted::default()) {
            Some(Done::Files(_)) => files = true,
            Some(Done::Say(_) | Done::Log(_)) => {}
            Some(Done::Index(index)) if files => return index,
            other => panic!("no index: {other:?}"),
        }
    }
}

fn step(worker: &mut Worker, wanted: &Wanted) -> Option<Done> {
    // The pins come first, and are looked at in the tests of their file.
    match worker.step(wanted, &mut Vec::new) {
        Some(Done::Pins { .. }) => worker.step(wanted, &mut Vec::new),
        other => other,
    }
}

/// What comes after a file that cannot be used: a line in the log, and one in chat for the first file.
fn told(worker: &mut Worker, first: bool, file: &str) {
    if first {
        assert!(matches!(step(worker, &Wanted::default()), Some(Done::Say(line)) if line.contains("damaged")));
    }
    let done = step(worker, &Wanted::default());
    assert!(matches!(&done, Some(Done::Log(line)) if line.contains(&format!("\"{file}\""))), "{done:?}");
}

/// Flat, as most of the packs here have no old paper.
fn key(map: MapId, level: u8, x: u8, y: u8) -> TileKey {
    TileKey { map, level, x, y, look: 2, route: false }
}

fn wanted(tiles: &[TileKey], received: u64) -> Wanted {
    Wanted { tiles: tiles.to_vec(), looks: looks(), received, ..Default::default() }
}

/// Our look as it is, flat, and in the colours of Dynamis.
fn looks() -> Arc<Vec<(u32, MapLook)>> {
    let [ours, dynamis] = [Tone::Normal, Tone::Dynamis].map(MapLook::ours);
    Arc::new(vec![(1, ours.clone()), (2, ours.without_sheet()), (3, dynamis.clone())])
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
    assert!(matches!(step(&mut worker, &both), Some(Done::Say(line)) if line.contains("damaged")));
    assert!(matches!(step(&mut worker, &both), Some(Done::Log(line)) if line.contains("\"1-1\"")));
    assert!(
        matches!(step(&mut worker, &both), Some(Done::NoMap(map)) if map == missing),
        "it is not in the pack at all"
    );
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
    for file in [&b""[..], &compress_to_vec(&br#"{"format":5,"names":{},"zones":{}}"#[..], Fastest)] {
        fs::write(pack.0.join("index.json.zst"), file).unwrap();
        let mut worker =
            Worker::new(Folders { maps: pack.0.clone(), themes: PathBuf::new(), settings: PathBuf::new() });
        assert_eq!(index(&mut worker).format, 0);
        told(&mut worker, true, "index");
        assert!(step(&mut worker, &Wanted::default()).is_none());
    }
}

#[test]
fn a_box_that_makes_no_sense_is_left_out_and_the_map_stays() {
    let read = |bounds: &str| {
        let pack = Pack::new("box", &[]);
        let map = format!(r#"{{ "file": "a", "name": null, "scale": 1, "off_x": 0, "off_y": 0{bounds} }}"#);
        let file = format!(
            r#"{{ "format": 4, "names": {{}}, "zones": {{ "9": {{ "type": "city", "maps": {{ "0": {map} }} }} }} }}"#
        );
        fs::write(pack.0.join("index.json.zst"), compress_to_vec(file.as_bytes(), Fastest)).unwrap();
        let mut worker =
            Worker::new(Folders { maps: pack.0.clone(), themes: PathBuf::new(), settings: PathBuf::new() });
        index(&mut worker).zones[&9].maps[&0].drawn
    };
    assert_eq!(read(r#", "box": [0, 12.5, 512, 300]"#), Some([0.0, 12.5, 512.0, 300.0]));
    assert_eq!(read(""), None);
    for bad in
        ["[-1, 0, 9, 9]", "[0, 0, 513, 9]", "[9, 0, 9, 9]", "[0, 9, 9, 3]", "[0, 0, 9, 1e99]", "[-1e99, 0, 9, 9]"]
    {
        assert_eq!(read(&format!(r#", "box": {bad}"#)), None, "{bad}");
    }
}

#[test]
fn decks_that_make_no_sense_are_left_out_and_the_zone_stays() {
    let read = |decks: &str| {
        let pack = Pack::new("decks", &[]);
        let map = r#"{ "file": "a", "name": null, "scale": 1, "off_x": 0, "off_y": 0 }"#;
        let file = format!(
            r#"{{ "format": 4, "names": {{}}, "zones": {{ "9": {{ "type": "city", "maps": {{ "0": {map} }}{decks} }} }} }}"#
        );
        fs::write(pack.0.join("index.json.zst"), compress_to_vec(file.as_bytes(), Fastest)).unwrap();
        let mut worker =
            Worker::new(Folders { maps: pack.0.clone(), themes: PathBuf::new(), settings: PathBuf::new() });
        let zone = index(&mut worker).zones[&9].clone();
        assert_eq!(zone.maps.len(), 1, "{decks}");
        zone.decks.len()
    };
    let good = r#"{ "map": 101, "x": [-10, 10], "n": [null, 21], "h": [0, null] }"#;
    assert_eq!(read(&format!(r#", "decks": [{good}, {good}]"#)), 2);
    assert_eq!(read(""), 0);
    for bad in [
        r#"{ "map": 1, "x": [10, -10], "n": [0, 1], "h": [0, 1] }"#,
        r#"{ "map": 1, "x": [0, 1], "n": [0, 1e99], "h": [0, 1] }"#,
        r#"{ "map": 1, "x": [0, 1], "n": [0, 1] }"#,
        r#"{ "map": 1, "x": [0, 1, 2], "n": [0, 1], "h": [0, 1] }"#,
        r#"{ "map": 1, "x": ["0", 1], "n": [0, 1], "h": [0, 1] }"#,
        r#"{ "map": 256, "x": [0, 1], "n": [0, 1], "h": [0, 1] }"#,
        r#"{ "map": -1, "x": [0, 1], "n": [0, 1], "h": [0, 1] }"#,
        "7",
    ] {
        // One bad box and all of them go: what comes after it would hold places that are not its own.
        assert_eq!(read(&format!(r#", "decks": [{good}, {bad}]"#)), 0, "{bad}");
    }
    for bad in ["7", "null", "{}", "\"x\""] {
        assert_eq!(read(&format!(r#", "decks": {bad}"#)), 0, "{bad}");
    }
    // Every character is looked for in each of them.
    assert_eq!(read(&format!(r#", "decks": [{}]"#, vec![good; 1000].join(","))), 0);
}

/// At level 0 a tile has all four borders at the map's edge.
#[test]
fn a_tile_has_the_right_place_colours_and_borders() {
    let pack = Pack::new("place", &[&compress_to_vec(svg().as_bytes(), Fastest)]);
    let mut spare = Some(vec![7; 3]);
    let mut worker = pack.worker();
    assert!(matches!(worker.step(&Wanted::default(), &mut Vec::new), Some(Done::Pins { .. })));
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
    let mut random = random();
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
            Some(Done::NoMap(OTHER)) => {
                refused += 1;
                told(&mut worker, true, "1-1");
            }
            Some(Done::Tile { .. }) if n % 2 == 1 || file == whole => drawn += 1,
            other => panic!("copy {n}: {other:?}"),
        }
        if n % 20 == 0 {
            assert_eq!(tile(step(&mut worker, &want)).0.map, MAP);
        }
    }
    assert!(refused >= 200 && drawn > 0, "{refused} refused, {drawn} drawn");
}

fn random() -> impl FnMut(usize) -> usize {
    let mut seed = 0x9E37_79B9_u32;
    move |below: usize| {
        seed ^= seed << 13;
        seed ^= seed >> 17;
        seed ^= seed << 5;
        seed as usize % below
    }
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

/// One label and its leader, one exit, one marker.
const LABELS: &str = r##"{"format":4,"labels":[{"id":"a","class":"rm-mt-exit","anchor":"end","rotate":0.0,"opacity":1.0,
    "on_tint":false,"style":{"font-size":"10.5px"},"lines":[{"text":"There","x":163.4,"y":360.24}],"priority":6}],
    "leaders":[{"label":"a","points":[[10,20],[30.5,40]],"colour":"#6e4523","opacity":1.0,"width":0.5,
    "start":{"r":0.6,"colour":"#6e4523","opacity":1.0}}],
    "exits":[{"label":"a","kind":null,"x":160,"y":350,"zone":2,"map":null}],"markers":[{"kind":"inn","x":9,"y":9}]}"##;

fn data(done: Option<Done>, of: MapId) -> Arc<MapData> {
    match done {
        Some(Done::Data(map, data)) if map == of => data,
        other => panic!("no data of {of:?}: {other:?}"),
    }
}

#[test]
fn data_is_sent_once_and_bad_data_is_empty() {
    let pack = Pack::new("data", &[b"", b""]);
    let write = |map: usize, text: &str| {
        fs::write(pack.0.join(format!("1-{map}.json.zst")), compress_to_vec(text.as_bytes(), Fastest)).unwrap();
    };
    write(0, LABELS);
    let mut worker = pack.worker();
    let want = |map| Wanted { data: map, ..Default::default() };
    let good = data(step(&mut worker, &want(Some(MAP))), MAP);
    assert_eq!((good.labels[0].lines[0].x, good.leaders[0].points[1], good.exits[0].zone), (163.4, [30.5, 40.0], 2));
    assert!(step(&mut worker, &want(Some(MAP))).is_none(), "it is on its way");
    // The other map has no file, and a third is not in the index.
    for map in [OTHER, MapId { zone: 7, map: 7 }] {
        assert_eq!(*data(step(&mut worker, &want(Some(map))), map), MapData::default());
        if map == OTHER {
            told(&mut worker, true, "1-1");
        }
        assert!(step(&mut worker, &want(Some(map))).is_none());
    }
    // Wanted again: after another one, and after none.
    assert_eq!(data(step(&mut worker, &want(Some(MAP))), MAP), good);
    assert!(step(&mut worker, &want(None)).is_none());
    assert_eq!(data(step(&mut worker, &want(Some(MAP))), MAP), good);

    let long = format!("\"{}\"", "x".repeat(301));
    let many = format!("\"exits\":[{}", r#"{"label":null,"kind":null,"x":1,"y":1,"zone":2,"map":null},"#.repeat(200));
    for (from, to) in [
        ("163.4", "1e39"),
        ("163.4", "-1e39"),
        ("163.4", "2000"),
        ("360.24", "1e999"),
        ("30.5", "-3000"),
        ("160", "1e30"),
        ("\"x\":9", "\"x\":1e38"),
        ("\"rotate\":0.0", "\"rotate\":1e39"),
        ("\"opacity\":1.0,\n    \"on", "\"opacity\":-1,\n    \"on"),
        ("\"width\":0.5", "\"width\":1e9"),
        ("\"r\":0.6", "\"r\":1e9"),
        ("\"There\"", &long),
        ("\"10.5px\"", &long),
        ("\"exits\":[", &many),
        ("\"format\":4", "\"format\":3"),
    ] {
        assert!(LABELS.contains(from), "{from}");
        write(1, &LABELS.replacen(from, to, 1));
        let mut worker = pack.worker();
        assert_eq!(*data(step(&mut worker, &want(Some(OTHER))), OTHER), MapData::default(), "{from} as {to}");
        told(&mut worker, true, "1-1");
        // The thread goes on.
        assert_eq!(data(step(&mut worker, &want(Some(MAP))), MAP), good);
    }
}

#[test]
fn damaged_data_is_empty_or_sound() {
    let pack = Pack::new("damaged-data", &[b""]);
    let mut random = random();
    let (mut empty, mut sound) = (0, 0);
    for n in 0..2000 {
        let mut file = LABELS.as_bytes().to_vec();
        // The text before it was packed, or the packed file.
        if n % 2 == 0 {
            damage(&mut file, &mut random);
        }
        let mut file = compress_to_vec(&file[..], Fastest);
        if n % 2 == 1 {
            damage(&mut file, &mut random);
        }
        fs::write(pack.0.join("1-0.json.zst"), file).unwrap();
        let got = data(step(&mut pack.worker(), &Wanted { data: Some(MAP), ..Default::default() }), MAP);
        let far = |v: f32| !v.is_finite() || v.abs() > 1024.0;
        assert!(!got.labels.iter().flat_map(|l| &l.lines).any(|l| far(l.x) || far(l.y)), "{got:?}");
        assert!(!got.leaders.iter().flat_map(|l| &l.points).flatten().any(|v| far(*v)), "{got:?}");
        assert!(!got.exits.iter().any(|e| far(e.x) || far(e.y)), "{got:?}");
        *(if *got == MapData::default() { &mut empty } else { &mut sound }) += 1;
    }
    assert!(empty >= 1000 && sound > 0, "{empty} empty, {sound} sound");
}

/// After the data and the first look at the map, before what makes it sharper.
#[test]
fn names_come_right_after_the_coarsest_tile() {
    let pack = Pack::new("order", &[&compress_to_vec(svg().as_bytes(), Fastest)]);
    let mut worker = pack.worker();
    let names = |version| Arc::new(ArtRequest { version, items: vec![text("There", 20.0, "")], ..Default::default() });
    let tiles = [key(MAP, 0, 0, 0), key(MAP, 2, 1, 1), key(MAP, 2, 2, 1)];
    let mut want = Wanted { data: Some(MAP), labels: names(1), ..wanted(&tiles, 0) };
    data(step(&mut worker, &want), MAP);
    told(&mut worker, true, "1-0");
    assert_eq!(tile(step(&mut worker, &want)).0, tiles[0]);
    let labels = |done| match done {
        Some(Done::Labels { version, sheet, places }) => {
            (version, sheet.w > 1 && places.len() == 1 && places[0].w > 20)
        }
        other => panic!("no labels: {other:?}"),
    };
    assert_eq!(labels(step(&mut worker, &want)), (1, true));
    assert_eq!(tile(step(&mut worker, &want)).0, tiles[1]);
    // Another map's names, then none, then without any tile.
    want.labels = names(2);
    assert_eq!(labels(step(&mut worker, &want)), (2, true));
    want.labels = Arc::default();
    assert_eq!(tile(step(&mut worker, &want)).0, tiles[2]);
    assert!(step(&mut worker, &want).is_none(), "version 0 asks for nothing");
    assert_eq!(
        labels(step(&mut worker, &Wanted { labels: names(3), data: Some(MAP), ..Default::default() })),
        (3, true)
    );
}

/// Most of it has room, and what has none is at the end of the request.
#[test]
fn a_sheet_that_is_full_leaves_out_the_last_ones() {
    let pack = Pack::new("full", &[]);
    let mut worker = pack.worker();
    // Large and small ones by turns, so that a sheet filled by size alone would leave out others.
    let items: Vec<_> =
        (0..400).map(|i| text(&format!("Southern San d'Oria {i}"), if i % 3 == 0 { 90.0 } else { 40.0 }, "")).collect();
    let few = ArtRequest { version: 1, items: items[..12].to_vec(), ..Default::default() };
    let many = ArtRequest { version: 2, items, ..Default::default() };
    let mut draw = |request| match step(&mut worker, &Wanted { labels: Arc::new(request), ..Default::default() }) {
        Some(Done::Labels { sheet, places, .. }) => (sheet, places),
        other => panic!("no labels: {other:?}"),
    };
    let (sheet, places) = draw(few);
    assert!(sheet.h < 2048 && places.iter().all(|p| p.w > 0));
    let (sheet, places) = draw(many);
    assert_eq!((sheet.w, sheet.h, places.len()), (2048, 2048, 400));
    let drawn = places.iter().position(|p| p.w == 0).unwrap();
    assert!(places[drawn..].iter().all(|p| *p == OnSheet::default()));
    let used: u32 = places.iter().map(|p| p.w * p.h).sum();
    assert!(used > 2048 * 2048 / 2, "{drawn} of 400 cover {used} pixels");
}

/// Chat says once that something is missing, but not while two maps have one sheet, as each of them gets its own then.
#[test]
fn chat_says_when_a_sheet_is_full() {
    let pack = Pack::new("no-room", &[]);
    let mut worker = pack.worker();
    let items: Vec<_> = (0..400).map(|i| text(&format!("Southern San d'Oria {i}"), 90.0, "")).collect();
    let mut draw = |version, joined| {
        let request = Arc::new(ArtRequest { version, joined, items: items.clone(), ..Default::default() });
        let art = PerWidget::new(|w| if w == Widget::Minimap { request.clone() } else { Default::default() });
        let want = Wanted { art, ..Default::default() };
        let mut all = std::iter::from_fn(|| step(&mut worker, &want));
        let Some(Done::Art { places, left_out, .. }) = all.next() else { panic!("no art") };
        assert_eq!(left_out, places.iter().filter(|p| p.w == 0).count());
        assert!(left_out > 0);
        all.filter(|done| matches!(done, Done::Say(line) if line.contains("too large together"))).count()
    };
    assert_eq!([draw(1, true), draw(2, false), draw(3, false)], [0, 1, 0]);
}

/// 4K with the largest interface: all pictures of both widgets that show the maps are on one sheet.
#[test]
fn the_largest_interface_has_room_on_one_sheet() {
    let markers = include_str!("../../../data/markers.toml").lines().filter_map(|l| l.strip_prefix("icon = \""));
    let mut marks: Vec<_> = markers.filter_map(|l| l.split('"').next()).map(|l| l.replace("{N}", "1")).collect();
    marks.sort();
    marks.dedup();
    let scale = Scale::new(2160.0, *SIZES.end());
    let of = |widget| ArtRequest {
        version: 1,
        items: sheet::items(widget, &Theme::ours(widget), &Words::ours(), scale, &marks),
        ..Default::default()
    };
    let [mut minimap, mut full] = [of(Widget::Minimap), of(Widget::Fullmap)];
    assert!(minimap.join(&mut full));
    let minimap = Arc::new(minimap);
    let art = PerWidget::new(|w| if w == Widget::Minimap { minimap.clone() } else { Default::default() });
    let pack = Pack::new("largest", &[]);
    let Some(Done::Art { sheet, left_out, .. }) = step(&mut pack.worker(), &Wanted { art, ..Default::default() })
    else {
        panic!("no art")
    };
    assert_eq!(left_out, 0);
    assert!(sheet.w.max(sheet.h) <= 2048, "{} by {}", sheet.w, sheet.h);
}

fn art(items: Vec<Art>, css: &str) -> (Pixels, Vec<OnSheet>, Pixels, Pixels) {
    let request = ArtRequest {
        version: 7,
        css: css.into(),
        map_css: css.into(),
        items,
        mask: "<svg xmlns='http://www.w3.org/2000/svg' width='100' height='64'><rect width='100' height='64' fill='#fff'/></svg>"
            .into(),
        frame: "not a document".into(),
        ..Default::default()
    };
    let pack = Pack::new("art", &[]);
    let mut worker = pack.worker();
    let request = Arc::new(request);
    let want = Wanted {
        art: PerWidget::new(|w| if w == Widget::Minimap { request.clone() } else { Default::default() }),
        ..Default::default()
    };
    let Some(Done::Art {
        widget: Widget::Minimap,
        version: 7,
        sheet,
        places,
        left_out: 0,
        around: Some([mask, frame]),
    }) = step(&mut worker, &want)
    else {
        panic!("no art")
    };
    match step(&mut worker, &want) {
        Some(Done::Say(line)) => assert!(line.contains("none.svg"), "{line}"),
        other => panic!("nobody was told about the picture that is not there: {other:?}"),
    }
    assert!(step(&mut worker, &want).is_none(), "art of one version is drawn once");
    (sheet, places, mask, frame)
}

fn text(text: &str, size: f32, style: &str) -> Art {
    Art::Text { text: text.into(), size, style: style.into() }
}

/// The part of the sheet at a place, as rows of alpha.
fn alpha(sheet: &Pixels, p: OnSheet) -> Vec<Vec<u8>> {
    (p.y..p.y + p.h).map(|y| (p.x..p.x + p.w).map(|x| at(sheet, x, y)[3]).collect()).collect()
}

/// One test for all art, since a pack folder belongs to one test.
#[test]
fn art_is_drawn_with_the_theme_and_can_be_put_together() {
    let items = vec![
        text("(H-8)", 32.0, ""),
        text("(", 32.0, ""),
        text("H", 32.0, ""),
        text(" ", 32.0, ""),
        text("g", 32.0, ""),
        text("H", 32.0, "font-family=\"Uncial Antiqua\""),
        text("H", 32.0, "class=\"glow\""),
        text("<&>", 32.0, ""),
        text("H", 32.0, "transform=\"scale(2 1)\""),
        text("H", 5000.0, ""),
        Art::Icon { name: "none".into(), size: 24, on_map: false },
        Art::Moving { name: "ship-airship".into(), size: 320 },
    ];
    let (sheet, places, mask, frame) = art(items, "text{fill:#ff0000}.glow{stroke:#00f;stroke-width:6}");
    let [whole, open, h, space, g, uncial, glow, escaped, wide, huge, missing, ship] = places[..] else { panic!() };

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
    // The letters beside the full map are wider than the font has them.
    assert!(
        wide.h == h.h && wide.w.abs_diff(2 * h.w) <= 1 && (wide.advance - 2.0 * h.advance).abs() < 0.01,
        "{wide:?}"
    );
    assert_eq!((huge.w, missing.w), (0, 0));
    // A ship is long and thin. Of what is beside it only one empty pixel is on the sheet, and its middle is still known.
    let rows = alpha(&sheet, ship);
    let last = [rows.len() - 1, ship.w as usize - 1];
    let ends = [0, 1, last[0] - 1, last[0]].map(|y| rows[y].iter().any(|a| *a > 0));
    let sides = [0, 1, last[1] - 1, last[1]].map(|x| rows.iter().any(|row| row[x] > 0));
    assert_eq!([ends, sides], [[false, true, true, false]; 2]);
    assert!(ship.h > 300 && ship.h <= 322 && ship.w < 210, "{ship:?}");
    assert!((ship.dx + ship.w as f32 / 2.0).abs() <= 1.0 && ship.dy < -150.0, "{ship:?}");

    assert_eq!((mask.w, mask.h, at(&mask, 99, 63), at(&mask, 100, 63)), (128, 64, [255; 4], [0; 4]));
    assert_eq!(frame, Pixels { w: 1, h: 1, data: vec![0; 4] });
}

/// A paper of four flat fields, packed: the plain colour of `PAPER`, 0.8 of it to the right, 0.6 below and 0.9 across.
const SHEET: &[u8] = include_bytes!("../../../tests/paper.jpg.zst");

/// Two maps on two papers, `first` and `second`: zone 1 is normal, zone 2 has a tone of its own.
fn two_tones(name: &str, first: Option<&[u8]>, second: Option<&[u8]>) -> Pack {
    // Each in the colour that the paper of its tone has.
    let [normal, dynamis] = ["#edd08e", "#b99e80"].map(|paper| {
        let map = format!("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path fill='{paper}' d='M0 0H512V512H0Z'/></svg>");
        compress_to_vec(map.as_bytes(), Fastest)
    });
    let pack = Pack::new(name, &[&normal, &dynamis]);
    let maps = |file| format!(r#""maps":{{"0":{{"file":"1-{file}","name":null,"scale":0.4,"off_x":0,"off_y":0}}}}"#);
    let [first_maps, second_maps] = [0, 1].map(maps);
    let index = format!(
        r##"{{"format":4,"names":{{}},"tones":{{"2":"dynamis"}},
            "zones":{{"1":{{"type":"city",{first_maps}}},"2":{{"type":"city",{second_maps}}}}}}}"##
    );
    fs::write(pack.0.join("index.json.zst"), compress_to_vec(index.as_bytes(), Fastest)).unwrap();
    for (name, file) in [("default", first), ("dynamis", second)] {
        if let Some(file) = file {
            fs::write(pack.0.join(format!("paper-{name}.jpg.zst")), file).unwrap();
        }
    }
    pack
}

fn asks(look: u32, version: u32) -> Wanted {
    Wanted { paper: PaperRequest { version, look: Some(look) }, looks: looks(), ..Default::default() }
}

/// The colours in the middle of the four fields.
fn fields(p: &Pixels) -> [[u8; 4]; 4] {
    [[1, 1], [3, 1], [1, 3], [3, 3]].map(|[x, y]| at(p, x * p.w / 4, y * p.h / 4))
}

fn has_shares(p: &Pixels, shares: [f32; 4]) {
    for (got, share) in fields(p).iter().zip(shares) {
        let want = [0, 1, 2].map(|n| f32::from(PAPER[n]) * share);
        assert!((0..3).all(|n| (f32::from(got[n]) - want[n]).abs() < 3.0) && got[3] == 255, "{got:?}, not {want:?}");
    }
}

const FIELDS: [f32; 4] = [1.0, 0.8, 0.6, 0.9];

#[test]
fn a_tile_has_the_paper_in_it_and_the_sheet_comes_once_for_each_version() {
    let pack = two_tones("paper", Some(SHEET), Some(SHEET));
    let mut worker = pack.worker();
    let whole = key(MAP, 0, 0, 0);
    has_shares(&tile(step(&mut worker, &wanted(&[TileKey { look: 1, ..whole }], 0))).1, FIELDS);
    has_shares(&tile(step(&mut worker, &wanted(&[whole], 1))).1, [1.0; 4]);
    // All of the tile lies in the field on the right.
    has_shares(&tile(step(&mut worker, &wanted(&[TileKey { look: 1, ..key(MAP, 1, 1, 0) }], 2))).1, [0.8; 4]);
    for (tone, version) in [(1, 1), (1, 2), (3, 3)] {
        for (part, share) in FIELDS.into_iter().enumerate() {
            let Some(Done::Paper { version: got, part: which, pixels }) = step(&mut worker, &asks(tone, version))
            else {
                panic!()
            };
            assert_eq!((got, usize::from(which), pixels.w, pixels.h), (version, part, TILE, TILE));
            has_shares(&pixels, [share; 4]);
        }
        assert!(step(&mut worker, &asks(tone, version)).is_none());
    }
}

#[test]
fn without_its_paper_a_theme_is_flat_and_the_log_says_so_once() {
    let short = compress_to_vec(&b"no picture at all"[..], Fastest);
    for (name, file) in
        [("none", None), ("bad", Some(&short[..])), ("cut", Some(&SHEET[..60])), ("empty", Some(&[][..]))]
    {
        let pack = two_tones(name, file, Some(SHEET));
        let mut worker = pack.worker();
        let two = key(MapId { zone: 2, map: 0 }, 0, 0, 0);
        let all = [(key(MAP, 0, 0, 0), 1), (key(MAP, 1, 0, 0), 1), (two, 3), (key(MAP, 1, 1, 0), 1)]
            .map(|(key, look)| TileKey { look, ..key });
        let (mut log, mut tiles) = (Vec::new(), Vec::new());
        while let Some(done) = step(&mut worker, &Wanted { tiles: all.to_vec(), ..asks(1, 1) }) {
            match done {
                Done::Log(line) => log.push(line),
                Done::Tile { key, pixels } => {
                    has_shares(&pixels, if key.map.zone == 2 { FIELDS } else { [1.0; 4] });
                    tiles.push(key);
                }
                other => panic!("{other:?}"),
            }
        }
        assert_eq!(tiles, all, "{name}");
        assert!(log.len() == 1 && log[0].contains("\"default\""), "{name}: {log:?}");
        assert!(!log[0].contains(&pack.0.display().to_string()), "{log:?}");
    }
}

#[test]
fn a_damaged_paper_never_stops_the_thread() {
    let mut sheet = Vec::new();
    std::io::Read::read_to_end(&mut ruzstd::decoding::StreamingDecoder::new(SHEET).unwrap(), &mut sheet).unwrap();
    let pack = two_tones("damaged-paper", None, None);
    let on_paper = TileKey { look: 1, ..key(MAP, 0, 0, 0) };
    let mut random = random();
    for round in 0..20 {
        let mut file = sheet.clone();
        if round % 2 == 0 {
            // Its head, where all the sizes are.
            let n = random(700);
            file[n] = random(256) as u8;
        } else {
            damage(&mut file, &mut random);
        }
        fs::write(pack.0.join("paper-default.jpg.zst"), compress_to_vec(&file[..], Fastest)).unwrap();
        let mut worker = pack.worker();
        let first = step(&mut worker, &wanted(&[on_paper], 0));
        let logged = matches!(first, Some(Done::Log(_)));
        tile(if logged { step(&mut worker, &wanted(&[on_paper], 0)) } else { first });
    }
}

/// A square of 2048, of which `ink` says which pixels are blue and half see-through.
fn way(ink: impl Fn(u32, u32) -> bool) -> Vec<u8> {
    let mut file = Vec::new();
    let mut encoder = png::Encoder::new(&mut file, 2048, 2048);
    encoder.set_color(png::ColorType::Rgba);
    let pixels = (0..2048 * 2048).flat_map(|n| if ink(n % 2048, n / 2048) { [0, 0, 255, 128] } else { [0; 4] });
    encoder.write_header().unwrap().write_image_data(&pixels.collect::<Vec<u8>>()).unwrap();
    file
}

#[test]
fn a_hand_drawn_way_lies_where_it_was_drawn_at_every_level() {
    let flat = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><rect width='512' height='512' fill='#edd08e'/></svg>";
    let pack = Pack::new("route", &[&compress_to_vec(flat.as_bytes(), Fastest)]);
    let file = way(|x, y| (1200..1600).contains(&x) && (1101..1500).contains(&y));
    fs::write(pack.0.join("route-1-0.png.zst"), compress_to_vec(&file[..], Fastest)).unwrap();
    // Two pixels of the picture are up to 64 on the finest level.
    lies_where_it_was_drawn(&pack, |level| 2 + (1u32 << level) / 2);

    // The drawing goes before the picture, and is as sharp at every level.
    let drawing = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 2048 2048'>\
                   <rect x='1200' y='1101' width='400' height='399' fill='#00f' fill-opacity='.502'/></svg>";
    fs::write(pack.0.join("route-1-0.svg.zst"), compress_to_vec(drawing.as_bytes(), Fastest)).unwrap();
    fs::write(pack.0.join("route-1-0.png.zst"), "way").unwrap();
    lies_where_it_was_drawn(&pack, |_| 2);
}

/// `soft`: how many pixels beside its edge it has its whole colour or none.
fn lies_where_it_was_drawn(pack: &Pack, soft: impl Fn(u8) -> u32) {
    let mut worker = pack.worker();
    let blue = [0x8E, 0xD0, 0xED].map(|c: u8| c / 2);
    let blue = [blue[0] + 128, blue[1], blue[2]];
    for (sent, level) in (0..7).enumerate() {
        // The tile with the upper left corner of the ink.
        let side = f64::from(510u32 << level);
        let corner = [1200.0, 1101.0].map(|v| v / 2048.0 * side);
        let [x, y] = corner.map(|v| (v / 510.0) as u8);
        let key = TileKey { route: true, ..key(MAP, level, x, y) };
        let (_, tile) = tile(step(&mut worker, &wanted(&[key], sent as u64)));
        let [left, top] = [corner[0] - f64::from(x) * 510.0, corner[1] - f64::from(y) * 510.0].map(|v| v as u32 + 1);
        let near = |got: [u8; 4], want: [u8; 3]| (0..3).all(|n| got[n].abs_diff(want[n]) <= 3) && got[3] == 255;
        let soft = soft(level);
        let inside = [left + soft, top + soft].map(|v| v.min(511));
        assert!(near(at(&tile, inside[0], inside[1]), blue), "{level}: {:?}", at(&tile, inside[0], inside[1]));
        for [x, y] in [[left.saturating_sub(soft), inside[1]], [inside[0], top.saturating_sub(soft)]] {
            assert!(near(at(&tile, x, y), [PAPER[0], PAPER[1], PAPER[2]]), "{level}: {:?}", at(&tile, x, y));
        }
    }
    let off = tile(step(&mut worker, &wanted(&[key(MAP, 2, 2, 2)], 7))).1;
    assert_eq!(at(&off, 300, 300), PAPER, "the switch is off");
}

#[test]
fn a_way_that_cannot_be_read_leaves_the_map_as_it_is() {
    let good = way(|x, y| x == y);
    let small = {
        let mut file = Vec::new();
        png::Encoder::new(&mut file, 1, 1).write_header().unwrap().write_image_data(&[0]).unwrap();
        file
    };
    let drawing =
        |size: &str, body: &str| format!("<svg xmlns='http://www.w3.org/2000/svg' {size}>{body}</svg>").into_bytes();
    let square = "viewBox='0 0 512 512'";
    for (name, ending, file) in [
        ("none", "png", None),
        ("text", "png", Some(&b"way"[..])),
        ("cut", "png", Some(&good[..good.len() / 2])),
        ("small", "png", Some(&small)),
        ("empty", "png", Some(&way(|_, _| false))),
        ("svg-text", "svg", Some(b"way")),
        ("svg-long", "svg", Some(&drawing("viewBox='0 0 512 500'", "<rect width='9' height='9'/>"))),
        ("svg-empty", "svg", Some(&drawing(square, ""))),
        ("svg-blur", "svg", Some(&drawing(square, "<filter id='f'/><rect width='9' height='9'/>"))),
        ("svg-large", "svg", Some(&drawing(square, &"<rect width='9' height='9'/>".repeat(50_001)))),
    ] {
        let pack = Pack::new(&format!("route-{name}"), &[&compress_to_vec(svg().as_bytes(), Fastest)]);
        if let Some(file) = file {
            fs::write(pack.0.join(format!("route-1-0.{ending}.zst")), compress_to_vec(file, Fastest)).unwrap();
        }
        let mut worker = pack.worker();
        let tiles = [0, 1].map(|level| TileKey { route: true, ..key(MAP, level, 0, 0) });
        let got = tile(step(&mut worker, &wanted(&tiles, 0))).1;
        let Some(Done::Log(line)) = step(&mut worker, &wanted(&tiles, 0)) else { panic!("{name}: nothing in the log") };
        assert!(line.contains("1/0") && !line.contains(&pack.0.display().to_string()), "{line}");
        tile(step(&mut worker, &wanted(&tiles[1..], 1)));
        assert!(step(&mut worker, &wanted(&tiles[1..], 1)).is_none(), "{name}: it is said once");
        let without = tile(step(&mut worker, &wanted(&[key(MAP, 0, 0, 0)], 2))).1;
        assert!(got == without, "{name}");
    }
}
