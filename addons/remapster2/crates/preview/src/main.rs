//! Writes a picture of a map as the minimap shows it. For now it lists the tiles by itself; the core will.
use rm_core::{
    draw::{Batch, DrawList, Pixels, Tex, Upload, Vertex, WHITE},
    pack::UNITS,
    state::World,
    work::{Done, LEVELS, MapId, TILE, TILE_MAP, TileKey, Wanted},
};
use rm_preview::{Painter, write_png};
use rm_raster::{Folders, Worker};
use std::path::Path;

const USAGE: &str = "rm-preview PACK ZONE-MAP EAST NORTH HEADING ZOOM SIZE OUT.png
  EAST NORTH   the place in the middle, in yalms
  HEADING      what points up, in degrees: 0 north, 90 east
  ZOOM         screen pixels per map unit; a map is 512 units wide
  SIZE         width and height of the picture in pixels";

fn main() {
    if let Err(e) = run() {
        eprintln!("{e}");
        std::process::exit(1);
    }
}

fn run() -> Result<(), String> {
    let arguments: Vec<String> = std::env::args().skip(1).collect();
    let [pack, map, east, north, heading, zoom, size, out] = &arguments[..] else { return Err(USAGE.into()) };
    let number = |text: &String| text.parse::<f32>().map_err(|_| format!("not a number: {text}\n{USAGE}"));
    let (zone, map) = map.split_once('-').ok_or(USAGE)?;
    let id = MapId { zone: zone.parse().map_err(|_| USAGE)?, map: map.parse().map_err(|_| USAGE)? };
    let (zoom, size) = (number(zoom)?, size.parse::<u16>().map_err(|_| USAGE)?.max(1));
    if zoom.is_nan() || zoom <= 0.0 {
        return Err(USAGE.into());
    }

    let data = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../data");
    let mut worker = Worker::new(Folders { maps: pack.into(), data });
    let Some(Done::Index(index)) = worker.step(&Wanted::default(), &mut Vec::new) else {
        return Err("no memory".into());
    };
    let map = index.zones.get(&id.zone).and_then(|z| z.maps.get(&id.map)).ok_or("the pack does not have this map")?;
    let middle = map.units(World { east: number(east)?, north: number(north)?, height: 0.0 });

    // The coarsest level that is as sharp as the screen.
    let level = (0..LEVELS).find(|n| (TILE_MAP << n) as f32 >= UNITS * zoom).unwrap_or(LEVELS - 1);
    let tile = UNITS / (1 << level) as f32;
    let (half, (sin, cos)) = (f32::from(size) / 2.0, number(heading)?.to_radians().sin_cos());
    let screen = |x: f32, y: f32| {
        let (dx, dy) = ((x - middle[0]) * zoom, (y - middle[1]) * zoom);
        [half + dx * cos + dy * sin, half - dx * sin + dy * cos]
    };
    // Every tile that may touch the picture, however it is turned.
    let reach = half * std::f32::consts::SQRT_2 / zoom;
    let range = |at: f32| {
        let last = (1 << level) - 1;
        (((at - reach) / tile).floor().max(0.0) as u8)..=(((at + reach) / tile).floor().min(last as f32) as u8)
    };
    let tiles: Vec<_> =
        range(middle[1]).flat_map(|y| range(middle[0]).map(move |x| TileKey { map: id, level, x, y })).collect();

    let wanted = Wanted { tiles, ..Default::default() };
    let mut list = DrawList::default();
    while let Some(done) = worker.step(&wanted, &mut Vec::new) {
        let Done::Tile { key, pixels } = done else { return Err("this map cannot be drawn".into()) };
        let (to, first) = (Tex::Tile(list.uploads.len() as u16), list.vertices.len() as u32);
        list.uploads.push(Upload { to, pixels });
        let corner = |x: u8, y: u8| {
            let [px, py] = screen((key.x + x) as f32 * tile, (key.y + y) as f32 * tile);
            // Without the border.
            let inside = |n: u8| (1.0 + f32::from(n) * TILE_MAP as f32) / TILE as f32;
            Vertex { x: px, y: py, u: inside(x), v: inside(y), color: WHITE }
        };
        let [a, b, c, d] = [corner(0, 0), corner(1, 0), corner(0, 1), corner(1, 1)];
        list.vertices.extend([a, b, c, c, b, d]);
        list.batches.push(Batch { tex: to, mask: None, first, count: 6 });
    }

    let size = u32::from(size);
    let mut picture = Pixels { w: size, h: size, data: vec![0; (size * size * 4) as usize] };
    Painter::default().paint(&list, &mut picture)?;
    write_png(&picture, Path::new(out))
}
