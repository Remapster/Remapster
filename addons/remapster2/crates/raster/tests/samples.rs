//! Real maps against mapgen's own renderer, librsvg. They are not in git, so CI cannot run this:
//!
//! ```text
//! PACK=<map pack folder> RSVG=<rsvg-convert of mapgen's librsvg> cargo test --release -p rm-raster --test samples -- --ignored --nocapture
//! ```
use rm_core::{
    draw::Pixels,
    work::{Done, MapId, TILE, TILE_MAP, TileKey, Wanted},
};
use rm_raster::{Folders, Worker};
use std::{fs::File, io::Read, path::Path, process::Command};

#[test]
#[ignore = "needs sample maps and librsvg"]
fn real_maps_look_as_librsvg_draws_them() {
    let (pack, rsvg) = (std::env::var("PACK").unwrap(), std::env::var("RSVG").unwrap());
    let pack = Path::new(&pack);
    let data = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../data");
    let mut worker = Worker::new(Folders { maps: pack.into(), data, settings: "".into() });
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
                    let key = TileKey { map: MapId { zone: *zone, map: *map }, level, x, y, paper: false };
                    let wanted = Wanted { tiles: vec![key], received: u64::MAX, ..Default::default() };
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
