//! Plays the tile thread and the renderer with made-up pixels. Each tile's first bytes say which one it is, so a test can ask
//! what any pixel of the screen shows.
#![allow(dead_code)] // each test file uses its own part
use rm_core::{Core, draw::*, state::*, work::*};
use std::collections::BTreeMap;

pub const SKIN: &str = include_str!("../../../../data/skin.toml");
pub const SCREEN: [u32; 2] = [1920, 1080];

/// Two zones: 9 with the maps 0 and 1, 10 with the map 0. The world's origin is the middle of each map.
pub fn index() -> Done {
    let map = r#"{ "file": "a", "name": null, "scale": 0.5, "off_x": -256, "off_y": -256 }"#;
    let zones = format!(
        r#"{{ "9": {{ "type": "dungeon", "maps": {{ "0": {map}, "1": {map} }} }}, "10": {{ "type": "city", "maps": {{ "0": {map} }} }} }}"#
    );
    Done::Index(
        serde_json::from_str(&format!(
            r#"{{ "format": 2, "zones": {zones}, "names": {{ "9": "Pso'Xja", "10": "Jeuno" }} }}"#
        ))
        .map(std::sync::Arc::new)
        .unwrap(),
    )
}

pub fn snapshot(number: u32, east: f32, north: f32, heading: f32) -> Snapshot {
    let at = World { east, north, height: 0.0 };
    Snapshot { number, visible: true, zone: 9, map: Some(0), at, heading, ..Default::default() }
}

/// Makes one thing at a time from the newest list, as the real one does.
#[derive(Default)]
pub struct Worker {
    art: u32,
    /// Tiles sent, by their number, that the core may not have received yet.
    sent: Vec<(u64, TileKey)>,
    count: u64,
}

impl Worker {
    pub fn step(&mut self, wanted: &Wanted) -> Option<Done> {
        if self.art != wanted.art.version {
            self.art = wanted.art.version;
            return Some(art(&wanted.art));
        }
        self.sent.retain(|(n, _)| *n > wanted.received);
        let key = *wanted.tiles.iter().find(|t| !self.sent.iter().any(|(_, s)| s == *t))?;
        self.count += 1;
        self.sent.push((self.count, key));
        let mut data = vec![0; (TILE * TILE * 4) as usize];
        data[..6].copy_from_slice(&[key.map.zone as u8, key.map.map, key.level, key.x, key.y, 1]);
        Some(Done::Tile { key, pixels: Pixels { w: TILE, h: TILE, data } })
    }
}

fn art(request: &ArtRequest) -> Done {
    let blank = |w: u32, h: u32| Pixels { w, h, data: vec![0; (w * h * 4) as usize] };
    let document = |svg: &str| {
        let side = svg.split("width=\"").nth(1).unwrap().split('"').next().unwrap().parse().unwrap();
        blank(side, side)
    };
    let (mut places, mut x, mut h) = (Vec::new(), 0, 1);
    for item in &request.items {
        let mut p = match item {
            Art::Icon { size, .. } => Place { w: *size, h: *size, ..Default::default() },
            Art::Text { text, size, .. } => {
                let w = text.len() as f32 * size * 0.6;
                Place { w: w as u32 + 1, h: *size as u32 + 1, dy: -0.8 * size, advance: w, ..Default::default() }
            }
        };
        p.x = x;
        x += p.w;
        h = p.h.max(h);
        places.push(p);
    }
    let sheet = blank(x.next_power_of_two(), h.next_power_of_two());
    Done::Art {
        version: request.version,
        sheet,
        places,
        mask: document(&request.mask),
        frame: document(&request.frame),
    }
}

#[derive(Default)]
pub struct Renderer {
    textures: BTreeMap<Tex, Pixels>,
}

impl Renderer {
    pub fn lose_everything(&mut self) {
        self.textures.clear();
    }

    /// Uploads at most this many, as if the frame was cut short after them. Then checks what every list must fulfil.
    pub fn draw(&mut self, list: &mut DrawList, uploads: usize) {
        let tiles = list.uploads.iter().filter(|u| matches!(u.to, Tex::Tile(_))).count();
        assert!(tiles <= 2, "{tiles} tiles in one frame");
        for u in list.uploads.drain(..uploads.min(list.uploads.len())) {
            assert!(u.pixels.w.is_power_of_two() && u.pixels.h.is_power_of_two());
            self.textures.insert(u.to, u.pixels);
        }
        if !list.uploads.is_empty() {
            return; // cut short: nothing is drawn
        }
        let mut next = 0;
        for b in &list.batches {
            assert!(b.first == next && b.count > 0 && b.count % 3 == 0, "{b:?}");
            next += b.count;
            assert!(self.textures.contains_key(&b.tex), "{:?} was never uploaded", b.tex);
        }
        assert_eq!(next as usize, list.vertices.len());
    }

    /// The map, the level and the map units that the tiles show at a place of the screen.
    pub fn shown(&self, list: &DrawList, at: [f32; 2]) -> Option<(MapId, u8, [f32; 2])> {
        list.batches.iter().filter(|b| matches!(b.tex, Tex::Tile(_))).find_map(|b| {
            let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
            let [u, v] = corners.chunks(3).find_map(|t| inside(t, at))?;
            let k = &self.textures[&b.tex].data;
            assert_eq!(k[5], 1);
            let map = MapId { zone: k[0].into(), map: k[1] };
            let units = |uv: f32, tile: u8| {
                let pixel = uv * TILE as f32 - 1.0;
                assert!((-0.01..=TILE_MAP as f32 + 0.01).contains(&pixel), "shows the border: {pixel}");
                (f32::from(tile) + pixel / TILE_MAP as f32) * 512.0 / (1u32 << k[2]) as f32
            };
            Some((map, k[2], [units(u, k[3]), units(v, k[4])]))
        })
    }
}

/// The texture place of a point in a triangle.
fn inside(t: &[Vertex], [x, y]: [f32; 2]) -> Option<[f32; 2]> {
    let area = |a: [f32; 2], b: [f32; 2], c: [f32; 2]| (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1]);
    let p = |i: usize| [t[i].x, t[i].y];
    let all = area(p(0), p(1), p(2));
    if all.abs() < 1e-3 {
        return None;
    }
    let w = [area([x, y], p(1), p(2)) / all, area(p(0), [x, y], p(2)) / all, area(p(0), p(1), [x, y]) / all];
    let mix = |f: fn(&Vertex) -> f32| w.iter().zip(t).map(|(w, v)| w * f(v)).sum();
    w.iter().all(|w| *w >= -1e-4).then(|| [mix(|v| v.u), mix(|v| v.v)])
}

/// The core with both of them, in one thread.
pub struct Game {
    pub core: Core,
    pub worker: Worker,
    pub renderer: Renderer,
    pub wanted: Wanted,
    pub list: DrawList,
    pub clock: f64,
    pub screen: [u32; 2],
}

impl Game {
    pub fn new(skin: &str) -> Self {
        let mut core = Core::new(skin).unwrap();
        core.done(index());
        Self {
            core,
            worker: Worker::default(),
            renderer: Renderer::default(),
            wanted: Wanted::default(),
            list: DrawList::default(),
            clock: 100.0,
            screen: SCREEN,
        }
    }

    /// One frame, and one piece of work after it. True while there is more to do.
    pub fn frame(&mut self, now: &Snapshot) -> bool {
        self.clock += 1.0 / 60.0;
        self.core.frame(self.clock, self.screen, now, &mut self.list);
        let uploads = !self.list.uploads.is_empty();
        self.renderer.draw(&mut self.list, usize::MAX);
        let new = self.core.wanted();
        let changed = new.is_some();
        self.wanted = new.unwrap_or(std::mem::take(&mut self.wanted));
        let done = self.worker.step(&self.wanted);
        let working = done.is_some();
        done.into_iter().for_each(|d| self.core.done(d));
        uploads || changed || working
    }

    /// Frames until nothing is left to do.
    pub fn settle(&mut self, now: &Snapshot) {
        for _ in 0..500 {
            if !self.frame(now) {
                return;
            }
        }
        panic!("never done: {:?}", self.wanted.tiles);
    }
}
