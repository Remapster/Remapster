//! The icons as the game shows them, to look at after a change:
//!
//! ```text
//! OUT=<folder> cargo test --release -p rm-preview --test icons -- --ignored
//! ```
use rm_core::{
    draw::{Batch, DrawList, Pixels, Rect, Tex, Upload, Vertex, WHITE},
    theme::Theme,
    widget::Widget,
    work::{Art, ArtRequest, Done, OnSheet, Wanted},
};
use rm_preview::{Painter, write_png};
use rm_raster::{Folders, Worker};
use std::{path::Path, sync::Arc};

const ICONS: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../../themes/paper/paper/icons");
/// Paper, water and the panel: blue, green, red, alpha.
const GROUNDS: [[u8; 4]; 3] = [[0x8E, 0xD0, 0xED, 0xFF], [0x7A, 0xB0, 0xBF, 0xFF], [0x1A, 0x22, 0x2B, 0xFF]];
/// How many of its pixels each pixel of an icon takes in the large picture beside it.
const LARGE: usize = 4;
const COLUMNS: usize = 10;
/// At 1080 lines, as `sheet.rs` of the core has them. The marks of a dot are drawn around one, as in the game.
const DOTS: [(&str, f32); 9] = [
    ("dot-party", 14.0),
    ("dot-alliance", 14.0),
    ("dot-player", 12.0),
    ("dot-npc", 12.0),
    ("dot-monster", 12.0),
    ("edge", 18.0),
    ("edge-target", 18.0),
    ("above", 10.0),
    ("below", 10.0),
];

/// Icons on top of each other, each with its size and its place from the middle.
type Cell = Vec<(String, f32, [f32; 2])>;

fn cells() -> Vec<Cell> {
    let one = |name: &str, size: f32| vec![(name.to_string(), size, [0.0; 2])];
    let mut cells = vec![one("portal", 22.0), one("exit", 22.0)];
    cells.extend(DOTS.map(|(name, size)| one(name, size)));
    for dot in ["dot-monster", "dot-npc", "dot-player", "dot-party"] {
        for (mark, size) in [("target", 22.0), ("watched", 22.0)] {
            cells.push([one(mark, size), one(dot, 12.0)].concat());
        }
        cells.push([one(dot, 12.0), vec![("above".into(), 10.0, [11.0, -3.0])]].concat());
        cells.push([one(dot, 12.0), vec![("below".into(), 10.0, [11.0, 3.0])]].concat());
    }
    cells.push([one("watched", 22.0), one("target", 22.0), one("dot-party", 14.0)].concat());
    for layer in ["travel", "shops", "npcs", "monsters", "players", "party"] {
        cells.push(one(&format!("layer-{layer}"), 32.0));
    }
    cells
}

fn quad(list: &mut DrawList, at: Rect, part: Rect) {
    let corners = at.corners().into_iter().zip(part.corners());
    let c: Vec<_> = corners.map(|([x, y], [u, v])| Vertex { x, y, u, v, color: WHITE }).collect();
    list.vertices.extend([c[0], c[1], c[2], c[0], c[2], c[3]]);
}

/// The number of a pin can be read on every ground: between it and the map there is always some of its edge, also at the borders of
/// the picture.
#[test]
fn the_numbers_of_the_pins_have_an_edge_all_around() {
    let css = Theme::ours(Widget::Fullmap).css();
    for size in [21, 32, 64] {
        let pin = |number| Art::Pin { symbol: "square".into(), css: String::new(), number, size };
        let items = (0..=9).map(pin).collect();
        let pin_art = Arc::new(ArtRequest { version: 1, map_css: css.clone(), items, ..Default::default() });
        let mut worker = Worker::new(Folders { maps: ".".into(), themes: "".into(), settings: "".into() });
        let wanted = Wanted { pin_art, ..Default::default() };
        let (sheet, places) = std::iter::from_fn(|| worker.step(&wanted, &mut Vec::new))
            .find_map(|done| match done {
                Done::PinArt { sheet, places, .. } => Some((sheet, places)),
                _ => None,
            })
            .unwrap();
        let pixel = |n: usize, x: u32, y: u32| {
            let at = ((places[n].y + y) * sheet.w + places[n].x + x) as usize * 4;
            <[u8; 4]>::try_from(&sheet.data[at..at + 4]).unwrap()
        };
        let all = || (0..size).flat_map(|y| (0..size).map(move |x| (x, y)));
        for n in 1..=9 {
            let (mut ink, mut edge) = (0, 0);
            for (x, y) in all().filter(|(x, y)| pixel(n, *x, *y) != pixel(0, *x, *y)) {
                let [_, green, _, alpha] = pixel(n, x, y);
                let last = x == size - 1 || y == size - 1;
                assert!(!last || alpha < 0xFF, "{n} is cut off at {size}: {x}, {y}");
                edge += u32::from(alpha == 0xFF && green > 0x90);
                // Not the line around the symbol, which was there before.
                let new = pixel(0, x, y)[1] > 0x40 || pixel(0, x, y)[3] < 0x40;
                if alpha == 0xFF && green < 0x40 && new && !last {
                    ink += 1;
                    let beside = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)];
                    assert!(
                        beside.iter().all(|(x, y)| pixel(n, *x, *y)[3] > 0xC0),
                        "{n} at {size} is bare at {x}, {y}"
                    );
                }
            }
            assert!(ink > 0 && edge > size / 3, "{n} at {size}: {ink} of ink, {edge} of its edge");
        }
    }
}

#[test]
#[ignore = "makes pictures to look at"]
fn contact_sheets() {
    let out = std::env::var("OUT").expect("OUT names the folder for the pictures");
    let css = Theme::ours(Widget::Fullmap).css();
    for (name, scale) in [("720p", 2.0 / 3.0), ("1080p", 1.0), ("4k", 2.0f32)] {
        let cells = cells();
        let mut worker = Worker::new(Folders { maps: ".".into(), themes: "".into(), settings: "".into() });
        let px = |size: f32| (size * scale).round();
        let items = cells.iter().flatten().map(|(name, size, _)| Art::Icon {
            name: name.clone(),
            size: px(*size) as u32,
            on_map: false,
        });
        let labels =
            Arc::new(ArtRequest { version: 1, css: css.clone(), items: items.collect(), ..Default::default() });
        let wanted = Wanted { labels, ..Default::default() };
        let (sheet, places) = std::iter::from_fn(|| worker.step(&wanted, &mut Vec::new))
            .find_map(|done| match done {
                Done::Labels { sheet, places, .. } => Some((sheet, places)),
                _ => None,
            })
            .unwrap();
        assert!(places.iter().all(|p| p.w > 0), "an icon cannot be drawn");

        // Each cell at its real size, for all grounds.
        let side = (36.0 * scale).ceil() as usize;
        let rows = cells.len().div_ceil(COLUMNS);
        let (w, h) = (COLUMNS * side, rows * side);
        let mut list = DrawList::default();
        let mut places = places.iter();
        for (n, cell) in cells.iter().enumerate() {
            let middle = [(n % COLUMNS * side + side / 2) as f32, (n / COLUMNS * side + side / 2) as f32];
            for (_, _, [dx, dy]) in cell {
                let OnSheet { x, y, w, h, .. } = *places.next().unwrap();
                let (sw, sh) = (sheet.w as f32, sheet.h as f32);
                let left = |at: f32, by: f32, size: u32| (at + by * scale - size as f32 / 2.0).floor();
                let at = Rect { x: left(middle[0], *dx, w), y: left(middle[1], *dy, h), w: w as f32, h: h as f32 };
                quad(&mut list, at, Rect { x: x as f32 / sw, y: y as f32 / sh, w: w as f32 / sw, h: h as f32 / sh });
            }
        }
        list.uploads.push(Upload { to: Tex::Labels, pixels: sheet });
        list.batches.push(Batch { tex: Tex::Labels, mask: None, first: 0, count: list.vertices.len() as u32 });

        // The real size beside the large one, one ground below the other.
        let (cell_w, cell_h) = (side * (1 + LARGE), side * LARGE);
        let (all_w, all_h) = (cell_w * COLUMNS, cell_h * rows);
        let mut all = Vec::with_capacity(all_w * all_h * 4 * GROUNDS.len());
        for ground in GROUNDS {
            let mut small = Pixels { w: w as u32, h: h as u32, data: ground.repeat(w * h) };
            Painter::default().paint(&list, &mut small).unwrap();
            for (y, x) in (0..all_h).flat_map(|y| (0..all_w).map(move |x| (y, x))) {
                let ((row, y), (column, x)) = ((y / cell_h, y % cell_h), (x / cell_w, x % cell_w));
                let at = if x >= side { Some([(x - side) / LARGE, y / LARGE]) } else { (y < side).then_some([x, y]) };
                let pixel = at.map(|[x, y]| ((row * side + y) * w + column * side + x) * 4);
                all.extend(pixel.map_or(&ground[..], |i| &small.data[i..i + 4]));
            }
        }
        let all = Pixels { w: all_w as u32, h: (all_h * GROUNDS.len()) as u32, data: all };
        write_png(&all, &Path::new(&out).join(format!("icons-{name}.png"))).unwrap();
    }
}

/// Each picture of a marker as the game draws it on the paper's colour: `half/<name>.png` on smaller screens, `whole/<name>.png` at 4K.
#[test]
#[ignore = "makes pictures to look at"]
fn markers() {
    let out = std::env::var("OUT").expect("OUT names the folder for the pictures");
    let files = std::fs::read_dir(ICONS).unwrap().map(|f| f.unwrap().path());
    let names: Vec<String> = files
        .filter(|f| f.extension().is_some_and(|e| e == "png"))
        .map(|f| f.file_stem().unwrap().to_str().unwrap().into())
        .collect();
    for (folder, whole) in [("half", false), ("whole", true)] {
        let mut worker = Worker::new(Folders { maps: ".".into(), themes: "".into(), settings: "".into() });
        let items = names
            .iter()
            .map(|name| Art::Marker { name: name.clone(), size: 20, whole, scale: 1.0, plate: None })
            .collect();
        let wanted =
            Wanted { labels: Arc::new(ArtRequest { version: 1, items, ..Default::default() }), ..Default::default() };
        let (sheet, places) = std::iter::from_fn(|| worker.step(&wanted, &mut Vec::new))
            .find_map(|done| if let Done::Labels { sheet, places, .. } = done { Some((sheet, places)) } else { None })
            .unwrap();
        println!("{folder}: a sheet of {} by {} for {}", sheet.w, sheet.h, names.len());
        std::fs::create_dir_all(Path::new(&out).join(folder)).unwrap();
        for (name, p) in names.iter().zip(places) {
            assert!(p.w > 0, "{name} cannot be drawn");
            let [x, y, w, h] = [p.x, p.y, p.w, p.h].map(|v| v as f32);
            let (sw, sh) = (sheet.w as f32, sheet.h as f32);
            let mut list = DrawList::default();
            quad(&mut list, Rect { x: 0.0, y: 0.0, w, h }, Rect { x: x / sw, y: y / sh, w: w / sw, h: h / sh });
            list.uploads.push(Upload { to: Tex::Labels, pixels: sheet.clone() });
            list.batches.push(Batch { tex: Tex::Labels, mask: None, first: 0, count: 6 });
            let mut picture = Pixels { w: p.w, h: p.h, data: GROUNDS[0].repeat((p.w * p.h) as usize) };
            Painter::default().paint(&list, &mut picture).unwrap();
            write_png(&picture, &Path::new(&out).join(folder).join(format!("{name}.png"))).unwrap();
        }
    }
}
