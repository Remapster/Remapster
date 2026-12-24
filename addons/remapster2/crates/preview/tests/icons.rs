//! The icons as the game shows them, to look at after a change:
//!
//! ```text
//! OUT=<folder> cargo test --release -p rm-preview --test icons -- --ignored
//! ```
use rm_core::{
    Core,
    draw::{Batch, DrawList, Pixels, Rect, Tex, Upload, Vertex, WHITE},
    state::Snapshot,
    work::{Art, ArtRequest, Done, Place, Wanted},
};
use rm_preview::{Painter, write_png};
use rm_raster::{Folders, Worker};
use std::{collections::BTreeSet, path::Path, sync::Arc};

const DATA: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../../data");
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
    let markers = std::fs::read_to_string(Path::new(DATA).join("markers.toml")).unwrap();
    let icons = markers.lines().filter_map(|l| l.strip_prefix("icon = \"")?.strip_suffix('"'));
    let one = |name: &str, size: f32| vec![(name.to_string(), size, [0.0; 2])];
    let mut cells: Vec<Cell> =
        icons.collect::<BTreeSet<_>>().into_iter().chain(["portal", "exit"]).map(|name| one(name, 22.0)).collect();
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

#[test]
#[ignore = "makes pictures to look at"]
fn contact_sheets() {
    let out = std::env::var("OUT").expect("OUT names the folder for the pictures");
    let mut core = Core::new(&std::fs::read_to_string(Path::new(DATA).join("skin.toml")).unwrap()).unwrap();
    core.frame(0.0, [1920, 1080], &Snapshot::default(), &mut DrawList::default());
    let css = &core.wanted().unwrap().art.css;
    for (name, scale) in [("720p", 2.0 / 3.0), ("1080p", 1.0), ("4k", 2.0f32)] {
        let cells = cells();
        let mut worker = Worker::new(Folders { maps: ".".into(), data: DATA.into() });
        let px = |size: f32| (size * scale).round();
        let items =
            cells.iter().flatten().map(|(name, size, _)| Art::Icon { name: name.clone(), size: px(*size) as u32 });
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
                let Place { x, y, w, h, .. } = *places.next().unwrap();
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
