//! Real maps against mapgen's own renderer, librsvg. They are not in git, so CI cannot run this:
//!
//! ```text
//! PACK=<map pack folder> RSVG=<rsvg-convert of mapgen's librsvg> cargo test --release -p rm-raster --test samples -- --ignored --nocapture
//! ```
use rm_core::{
    draw::Pixels,
    map_look::{MapLook, Picture, Sheet},
    work::{Done, MapId, TILE, TILE_MAP, TileKey, Wanted},
};
use rm_raster::{Folders, Worker};
use std::{fs::File, io::Read, path::Path, process::Command, sync::Arc};

#[test]
#[ignore = "needs sample maps and librsvg"]
fn real_maps_look_as_librsvg_draws_them() {
    let (pack, rsvg) = (std::env::var("PACK").unwrap(), std::env::var("RSVG").unwrap());
    let pack = Path::new(&pack);
    let mut worker = Worker::new(Folders { maps: pack.into(), themes: "".into(), settings: "".into() });
    let Some(Done::Index(index)) = worker.step(&Wanted::default(), &mut Vec::new) else { panic!("no index") };
    let temporary = std::env::temp_dir().join(format!("remapster2-samples-{}", std::process::id()));
    std::fs::create_dir_all(&temporary).unwrap();
    println!(
        "map level | largest step, mean step, pixels off by more than 8, more than 32, of 255 | overlap: largest, more than 4"
    );
    let mut worst = 0.0_f64;
    for (zone, z) in &index.zones {
        for (map, m) in &z.maps {
            let mut svg = String::new();
            let packed = File::open(pack.join(format!("{}.svg.zst", m.file))).unwrap();
            ruzstd::decoding::StreamingDecoder::new(packed).unwrap().read_to_string(&mut svg).unwrap();
            let (source, picture) = (temporary.join("map.svg"), temporary.join("map.png"));
            std::fs::write(&source, svg).unwrap();
            for level in [2, 3] {
                let side = (TILE_MAP << level).to_string();
                let drawn = Command::new(&rsvg)
                    .args(["--unlimited", "-w", &side, "-h", &side, "-o"])
                    .args([&picture, &source])
                    .status()
                    .unwrap();
                assert!(drawn.success());
                let whole = read_png(&picture);
                // The four tiles around the middle, where most of a map is.
                let middle = 1 << (level - 1);
                let mut tile = |x, y| {
                    let key = TileKey { map: MapId { zone: *zone, map: *map }, level, x, y, look: 1, route: false };
                    let looks = Arc::new(vec![(1, MapLook::ours(index.tone(*zone)).without_sheet())]);
                    let wanted = Wanted { tiles: vec![key], looks, received: u64::MAX, ..Default::default() };
                    match worker.step(&wanted, &mut Vec::new) {
                        Some(Done::Tile { pixels, .. }) => pixels,
                        other => panic!("{key:?}: {other:?}"),
                    }
                };
                let tiles = [(0, 0), (1, 0), (0, 1), (1, 1)].map(|(x, y)| (x, y, tile(middle - 1 + x, middle - 1 + y)));
                let mut steps = Vec::new();
                for (x, y, pixels) in &tiles {
                    let start = |n: &u8| u32::from(middle - 1 + n) * TILE_MAP - 1;
                    for (i, pixel) in pixels.data.as_chunks::<4>().0.iter().enumerate() {
                        let (i, w) = (i as u32, whole.w);
                        let at = (((start(y) + i / TILE) * w + start(x) + i % TILE) * 4) as usize;
                        steps.push(step(*pixel, whole.data[at..at + 4].try_into().unwrap()));
                    }
                }
                let (left, right, below) = (&tiles[0].2, &tiles[1].2, &tiles[2].2);
                let overlap: Vec<u8> = (0..TILE * 2)
                    .flat_map(|i| {
                        let (i, j) = (i / 2, i % 2);
                        [
                            step(at(left, TILE_MAP + j, i), at(right, j, i)),
                            step(at(left, i, TILE_MAP + j), at(below, i, j)),
                        ]
                    })
                    .collect();
                let share = |s: &[u8], over| s.iter().filter(|s| **s > over).count() as f64 * 100.0 / s.len() as f64;
                let mean = steps.iter().map(|s| f64::from(*s)).sum::<f64>() / steps.len() as f64;
                println!(
                    "{zone}-{map} {level} | {} {mean:.3} {:.3}% {:.4}% | {} {:.3}%",
                    steps.iter().max().unwrap(),
                    share(&steps, 8),
                    share(&steps, 32),
                    overlap.iter().max().unwrap(),
                    share(&overlap, 4)
                );
                worst = worst.max(share(&steps, 32));
            }
        }
    }
    std::fs::remove_dir_all(&temporary).unwrap();
    assert!(worst < 0.2, "{worst}% of the pixels of a map differ visibly");
}

fn at(p: &Pixels, x: u32, y: u32) -> [u8; 4] {
    let i = ((y * p.w + x) * 4) as usize;
    p.data[i..i + 4].try_into().unwrap()
}

fn step(a: [u8; 4], b: [u8; 4]) -> u8 {
    a.iter().zip(b).map(|(a, b)| a.abs_diff(b)).max().unwrap()
}

/// librsvg writes red, green and blue, without alpha as the paper covers everything.
fn read_png(file: &Path) -> Pixels {
    let mut reader = png::Decoder::new(std::io::BufReader::new(File::open(file).unwrap())).read_info().unwrap();
    let mut data = vec![0; reader.output_buffer_size().unwrap()];
    let info = reader.next_frame(&mut data).unwrap();
    assert_eq!((info.color_type, info.bit_depth), (png::ColorType::Rgb, png::BitDepth::Eight));
    let data = data.as_chunks::<3>().0.iter().flat_map(|[r, g, b]| [*b, *g, *r, 255]).collect();
    Pixels { w: info.width, h: info.height, data }
}

/// What a tile of the real maps costs on this thread, flat, with the old paper and with a theme's picture, and reading that
/// paper.
#[test]
#[ignore = "needs a map pack"]
fn what_the_paper_costs() {
    let pack = std::env::var("PACK").unwrap();
    let stars = include_bytes!("../../../themes/midnight/midnight/pictures/stars.jpg");
    let own = Picture { name: "stars.jpg".into(), data: Arc::new(stars.to_vec()) };
    let mut worker = Worker::new(Folders { maps: (&pack).into(), themes: "".into(), settings: "".into() });
    let index = loop {
        if let Some(Done::Index(index)) = worker.step(&Wanted::default(), &mut Vec::new) {
            break index;
        }
    };
    let maps = index.zones.iter().flat_map(|(zone, z)| z.maps.keys().map(|map| MapId { zone: *zone, map: *map }));
    let (mut times, mut read, mut received, mut last) = ([(); 4].map(|_| [vec![], vec![], vec![]]), vec![], 0, None);
    for map in maps.step_by(6) {
        // The first tile of a map also reads the map, and the first of a tone its paper.
        for (level, x, y) in (0..4u8).flat_map(|level| [(level, 0, 0), (level, (1 << level) / 2, (1 << level) / 2)]) {
            for (round, sheet) in [0, 1, 2, 0, 1, 2].into_iter().enumerate() {
                let ours = MapLook::ours(index.tone(map.zone));
                let mut with_own = ours.clone();
                with_own.sheet = Some(Sheet::Own(own.clone()));
                let looks = Arc::new(vec![(0, ours.without_sheet()), (1, ours.clone()), (2, with_own)]);
                let key = TileKey { map, level, x, y, look: sheet, route: false };
                let wanted = Wanted { tiles: vec![key], looks, received, ..Default::default() };
                let mut memory = vec![0; (TILE * TILE * 4) as usize];
                // The player's pins and the themes come first.
                let took = loop {
                    let start = std::time::Instant::now();
                    if let Some(Done::Tile { .. }) = worker.step(&wanted, &mut || std::mem::take(&mut memory)) {
                        break start.elapsed().as_secs_f64() * 1e3;
                    }
                };
                received += 1;
                if round >= 3 {
                    times[usize::from(level)][sheet as usize].push(took);
                }
                let tone = index.tone(map.zone);
                if round == 1 && Some(tone) != last {
                    last = Some(tone);
                    read.push(took);
                }
            }
        }
    }
    let middle = |all: &mut Vec<f64>| {
        all.sort_by(f64::total_cmp);
        all[all.len() / 2]
    };
    for (level, [flat, paper, own]) in times.iter_mut().enumerate() {
        let [flat, paper, own] = [flat, paper, own].map(middle);
        println!("level {level}: {flat:.2} ms flat, {paper:.2} ms with the paper, {own:.2} ms with a theme's picture");
    }
    println!("the first tile of another tone: {read:.1?} ms");
}
