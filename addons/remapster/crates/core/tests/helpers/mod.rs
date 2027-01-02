//! Plays the tile thread and the renderer with made-up pixels. Each tile's first bytes say which one it is, so a test can ask
//! what any pixel of the screen shows.
#![allow(dead_code)] // each test file uses its own part
use rm_core::{
    Core,
    draw::*,
    input,
    map_look::{Looks, MapLook, Tone},
    pack::MapData,
    pins::{Change, Pin},
    settings::{Choice, Settings},
    state::*,
    theme::Theme,
    widget::{PerWidget, Widget},
    words::Words,
    work::*,
};
use std::{collections::BTreeMap, sync::Arc};

/// The settings as they are at the start, but at the size of 100 percent, and the files of the theme that we ship, in one text, so
/// that a test can change a value of any of them.
pub const PAPER: &str = concat!(
    r#"open = "alt+m"
interface-size = 100
[minimap]
turns = true
locked = true
over-menus = false
fades = false
[layers]
minimap = ["travel", "shops", "npcs", "monsters", "party", "pins"]
full = ["travel", "shops", "npcs", "monsters", "party", "pins"]
# next file
"#,
    include_str!("../../../../themes/paper/paper/theme.toml"),
    "\n# next file\n",
    include_str!("../../../../themes/paper/paper/minimap/theme.toml"),
    "\n# next file\n",
    include_str!("../../../../themes/paper/paper/fullmap/theme.toml"),
    "\n# next file\n",
    include_str!("../../../../themes/paper/paper/compass/theme.toml"),
);
/// The other look, which is as far from ours as it gets, and with everything set in another way.
pub const CHALK: &str = concat!(
    r#"open = "f9"
interface-size = 100
[minimap]
turns = false
locked = false
over-menus = true
[zoom]
city = 4
world = 1.4
[layers]
minimap = ["travel", "players", "party"]
# next file
"#,
    include_str!("../../../../tests/themes/chalk/chalk/theme.toml"),
    "\n# next file\n",
    include_str!("../../../../tests/themes/chalk/chalk/minimap/theme.toml"),
    "\n# next file\n",
    include_str!("../../../../tests/themes/chalk/chalk/fullmap/theme.toml"),
    "\n# next file\n",
    include_str!("../../../../tests/themes/chalk/chalk/compass/theme.toml"),
    "\n# map.toml\n",
    include_str!("../../../../tests/themes/chalk/chalk/map.toml"),
);
pub const SCREEN: [u32; 2] = [1920, 1080];

/// Something in a corner, a tiny floor near the middle, and one that is all of the sheet.
pub const DRAWN: [[f32; 4]; 3] = [[10.0, 180.0, 330.0, 490.0], [230.0, 220.0, 270.0, 250.0], [0.0, 0.0, 512.0, 512.0]];

/// Two zones: 9 with the maps 0 and 1, 10 with the map 0. The world's origin is the middle of each map. Zone 11 has a name only.
/// Of the maps of zone 12 only a part is drawn, as `DRAWN` says.
pub fn index() -> Done {
    index_of("", AREAS)
}

/// The same with other areas on 13-0.
pub fn index_with_rooms(areas: &str) -> Done {
    index_of("", areas)
}

/// The same with two tones: the zones 10 and 11 are of Dynamis.
pub fn themed() -> Done {
    index_of(r##""tones": { "10": "dynamis", "11": "dynamis" },"##, AREAS)
}

fn index_of(tones: &str, areas: &str) -> Done {
    let map = r#"{ "file": "a", "name": null, "scale": 0.5, "off_x": -256, "off_y": -256 }"#;
    let of = |file: &str| map.replace(r#""a""#, &format!("{file:?}"));
    let part = |file: &str, drawn: [f32; 4]| of(file).replace(" }", &format!(r#", "box": {drawn:?} }}"#));
    let [corner, tiny, all] = [part("a", DRAWN[0]), part("b", DRAWN[1]), part("c", DRAWN[2])];
    let (upstairs, rooms) = (of("b"), map.replace(" }", &format!(r#", "areas": {areas} }}"#)));
    let parts = format!(r#"{{ "0": {corner}, "1": {tiny}, "2": {all} }}"#);
    let zones = format!(
        r#"{{ "9": {{ "type": "dungeon", "maps": {{ "0": {map}, "1": {upstairs} }} }}, "10": {{ "type": "city", "maps": {{ "0": {map} }} }},
            "12": {{ "type": "dungeon", "maps": {parts} }}, "13": {{ "type": "dungeon", "maps": {{ "0": {rooms}, "1": {upstairs} }} }} }}"#
    );
    Done::Index(
        serde_json::from_str(&format!(
            r#"{{ "format": 4, {tones} "zones": {zones}, "regions": [
                {{ "name": "Quon", "regions": [{{ "name": "Fauregandi", "zones": [9] }}] }},
                {{ "name": "Elsewhere", "regions": [{{ "name": "Jeuno", "zones": [10, 11] }}, {{ "name": "Tests", "zones": [12] }}] }}],
                "names": {{ "9": "Pso'Xja", "10": "Jeuno", "11": "Nowhere" }},
                "kinds": {{ "homepoint_1": {{ "icon": "home", "layer": "travel", "name": "Home Point #1" }},
                    "inn": {{ "icon": "bed", "layer": "shops", "name": "Inn" }} }} }}"#
        ))
        .map(std::sync::Arc::new)
        .unwrap(),
    )
}

/// On 13-0 four rooms in a row, each 90 units or 180 yalms wide, from 76 to 436 across the map and from 200 to 300 down. The next one is
/// behind a door, in the middle of a line of 4 units. Beyond them there is nothing.
pub const AREAS: &str = r#"{ "count": 4, "parts": [
    { "of": [], "boxes": [[0, 0, 512, 200], [0, 300, 512, 212], [0, 200, 76, 100], [436, 200, 76, 100]] },
    { "of": [0], "boxes": [[76, 200, 88, 100]] }, { "of": [0, 1], "boxes": [[164, 200, 4, 100]] },
    { "of": [1], "boxes": [[168, 200, 86, 100]] }, { "of": [1, 2], "boxes": [[254, 200, 4, 100]] },
    { "of": [2], "boxes": [[258, 200, 86, 100]] }, { "of": [2, 3], "boxes": [[344, 200, 4, 100]] },
    { "of": [3], "boxes": [[348, 200, 88, 100]] }],
    "doors": [{ "door": "_da0", "at": [166, 250], "joins": [0, 1] }, { "door": "_db0", "at": [256, 250], "joins": [1, 2] },
        { "door": "_dc0", "at": [346, 250], "joins": [2, 3] }] }"#;

/// On 9-0, from 170 to 230 down the map. It takes five seconds.
const BRIDGE: &str = r#"{ "door": "_9ab", "move": "bridge", "at": [256, 200], "size": [20, 60], "under": [-1, 0], "arm": 40, "seconds": 5 }"#;

/// Beside it, and turned a little. The ground there is 10 yalms up.
const LIFT: &str =
    r#"{ "door": "@9ab", "move": "lift", "at": [276, 206], "size": [12, 8], "turn": 0.5, "floors": [10] }"#;

/// From north to south across the map 9-1, and thinner than the map shows it.
const GATE: &str =
    r#"{ "door": "_9gt", "move": "gate", "at": [252.05, 206], "size": [16, 1], "turn": 1.5708, "seconds": 1 }"#;

/// On the same map, and larger than its picture has to be.
const GAS: &str = r#"{ "door": "_9gs", "move": "gas", "at": [232, 190], "size": [6, 8] }"#;

/// How that bridge stands: whether it is down.
pub fn bridge(down: bool) -> Moving {
    Moving { zone: 9, doors: vec![(Door(*b"_9ab"), down)], ..Default::default() }
}

/// From 9-0 a named way leads to 10-0 and an icon to zone 11, and from 10-0 a named way back to 9-0.
fn data(map: MapId) -> MapData {
    let way = |label: &str, x: f32, zone: u16, map: &str| {
        format!(r#"{{ "label": {label}, "kind": null, "x": {x}, "y": 200, "zone": {zone}, "map": {map} }}"#)
    };
    let exits = match (map.zone, map.map) {
        (9, 0) => way(r#""a""#, 350.0, 10, "0") + "," + &way("null", 300.0, 11, "null"),
        (10, _) => way(r#""a""#, 350.0, 9, "0"),
        _ => String::new(),
    };
    let label = r#"{ "id": "a", "class": "x", "anchor": "middle", "rotate": 0, "opacity": 1, "on_tint": false, "style": {},
        "lines": [{ "text": "Way", "x": 350, "y": 200, "font-size": null }], "priority": 1 }"#;
    let mark = |kind: &str, x: f32| format!(r#"{{ "kind": "{kind}", "x": {x}, "y": 300 }}"#);
    let markers = match (map.zone, map.map) {
        (9, 0) => [mark("homepoint_1", 240.0), mark("inn", 280.0), mark("unheard_of", 256.0)].join(","),
        _ => String::new(),
    };
    let moving = match (map.zone, map.map) {
        (9, 0) => [BRIDGE, LIFT].join(","),
        (9, 1) => [&LIFT.replace("[10]", "[10], \"round\": true"), GATE, GAS].join(","),
        (13, 0) => {
            let gate = |(door, x)| {
                format!(
                    r#"{{ "door": "{door}", "move": "gate", "at": [{x}, 250], "size": [4, 1], "turn": 1.5708, "seconds": 1 }}"#
                )
            };
            [("_da0", 166), ("_db0", 256), ("_dc0", 346)].map(gate).join(",")
        }
        _ => String::new(),
    };
    let text = format!(
        r#"{{ "format": 4, "labels": [{label}], "leaders": [], "exits": [{exits}], "markers": [{markers}], "moving": [{moving}], "ships": "ferry" }}"#
    );
    serde_json::from_str(&text).unwrap()
}

/// After this a text such as `PAPER` can have the `map.toml` of a theme.
pub const MAP_LOOK: &str = "\n# map.toml\n";

fn looks(text: &str) -> Looks {
    let Some((_, own)) = text.split_once(MAP_LOOK) else { return MapLook::all_ours().clone() };
    let mut look = MapLook::ours(Tone::Normal).clone();
    assert_eq!(look.read(own), []);
    Tone::ALL.map(|_| look.clone())
}

/// The settings and the theme of a widget, from a text such as `PAPER`.
pub fn parts(text: &str, widget: Widget) -> (Settings, Theme) {
    let text = text.split(MAP_LOOK).next().unwrap();
    let files: Vec<_> = text.split("\n# next file\n").collect();
    let (mut settings, mut theme) = (Settings::default(), Theme::ours(widget));
    assert_eq!(settings.read(files[0]), vec![]);
    assert_eq!(theme.read(files[1], None).0, []);
    assert_eq!(theme.read(files[2 + widget as usize], Some(widget)).0, []);
    (settings, theme)
}

/// What the tile thread reads at the start. `text`: as `PAPER`.
pub fn files(text: &str) -> Done {
    Done::Files(Box::new(read(text, text)))
}

/// The same with another look for the full map and the compass.
pub fn read(minimap: &str, fullmap: &str) -> Files {
    let worn = PerWidget::new(|w| {
        let text = if w == Widget::Minimap { minimap } else { fullmap };
        let of = if text.contains("Uncial") { choice("chalk/chalk") } else { Choice::default() };
        let looks = Arc::new(looks(text));
        let theme = Arc::new(parts(text, w).1.on(&looks[0]));
        Worn { of, theme, looks, pictures: 1 + u32::from(!of.is_ours()), tones: Default::default() }
    });
    let settings = parts(minimap, Widget::Minimap).0;
    let packs = ["paper/paper", "chalk/chalk"].map(|name| {
        let Choice { package, pack } = choice(name);
        Pack { package, name: pack, has: PerWidget::new(|_| true) }
    });
    let words = Arc::new(Words::ours());
    Files { worn, words, packs: Arc::new(packs), shared: Some(settings), ..Default::default() }
}

pub fn choice(name: &str) -> Choice {
    Choice::read(name).unwrap()
}

pub fn snapshot(number: u32, east: f32, north: f32, heading: f32) -> Snapshot {
    let at = World { east, north, height: 0.0 };
    Snapshot { number, visible: true, zone: 9, map: Some(0), at, heading, ..Default::default() }
}

/// Makes one thing at a time from the newest list, as the real one does.
#[derive(Default)]
pub struct Worker {
    art: PerWidget<u32>,
    labels: u32,
    paper: u32,
    papers: u8,
    pin_art: u32,
    moving_art: u32,
    /// The file of the pins: `None` until it was read for the first time. While it is no `good` nothing is written to it.
    pins: Option<Vec<Pin>>,
    pub start: Vec<Pin>,
    pub bad_pins: bool,
    applied: Vec<(u32, Option<Pin>)>,
    /// The file of the paper is missing.
    pub no_paper: bool,
    /// So many pictures have room on a sheet. 0: as many as there are.
    pub room: usize,
    data: Option<MapId>,
    /// Tiles sent, by their number, that the core may not have received yet.
    sent: Vec<(u64, TileKey)>,
    count: u64,
}

impl Worker {
    /// What the file of the pins has.
    pub fn pins(&self) -> Vec<Pin> {
        self.pins.clone().unwrap_or_default()
    }

    fn pin_file(&mut self, wanted: &Wanted) -> Option<Done> {
        let done = |all: &[Pin], applied, bad: bool| Done::Pins { pins: all.to_vec(), applied, good: !bad };
        let Some(all) = &mut self.pins else {
            self.pins = Some(self.start.clone());
            return self.pins.as_ref().map(|all| done(all, vec![], self.bad_pins));
        };
        let new: Vec<_> =
            wanted.pins.iter().filter(|c| !self.applied.contains(&(c.id, c.to.clone()))).cloned().collect();
        if self.bad_pins || new.is_empty() {
            return None;
        }
        for change in &new {
            let before = self.applied.iter().rfind(|(id, _)| *id == change.id).map(|(_, to)| to.clone());
            Change { from: before.unwrap_or(change.from.clone()), ..change.clone() }.apply(all);
            self.applied.push((change.id, change.to.clone()));
        }
        Some(done(all, self.applied.clone(), false))
    }

    pub fn step(&mut self, wanted: &Wanted) -> Option<Done> {
        if let Some(done) = self.pin_file(wanted) {
            return Some(done);
        }
        let front = wanted.front;
        for widget in [front].into_iter().chain(Widget::ALL.into_iter().filter(|w| *w != front)) {
            if self.art[widget] != wanted.art[widget].version {
                self.art[widget] = wanted.art[widget].version;
                return Some(art(&wanted.art[widget], self.room));
            }
        }
        if self.pin_art != wanted.pin_art.version {
            self.pin_art = wanted.pin_art.version;
            let (sheet, places) = sheet(&wanted.pin_art);
            return Some(Done::PinArt { version: self.pin_art, sheet, places });
        }
        if self.moving_art != wanted.moving_art.version {
            self.moving_art = wanted.moving_art.version;
            let (sheet, places) = sheet(&wanted.moving_art);
            return Some(Done::MovingArt { version: self.moving_art, sheet, places });
        }
        if self.data != wanted.data {
            self.data = wanted.data;
            if let Some(map) = wanted.data {
                return Some(Done::Data(map, std::sync::Arc::new(data(map))));
            }
        }
        if self.labels != wanted.labels.version {
            self.labels = wanted.labels.version;
            let (sheet, places) = sheet(&wanted.labels);
            return Some(Done::Labels { version: self.labels, sheet, places });
        }
        if self.paper != wanted.paper.version {
            self.paper = wanted.paper.version;
            self.papers = if wanted.paper.look.is_some() && !self.no_paper { PAPER_PARTS } else { 0 };
        }
        self.sent.retain(|(n, _)| *n > wanted.received);
        let next = wanted.tiles.iter().find(|t| !self.sent.iter().any(|(_, s)| s == *t));
        if self.papers > 0 && next.is_none_or(|key| key.level > 0) {
            self.papers -= 1;
            return Some(Done::Paper { version: self.paper, part: self.papers, pixels: blank(TILE, TILE) });
        }
        let key = *next?;
        self.count += 1;
        self.sent.push((self.count, key));
        let mut data = vec![0; (TILE * TILE * 4) as usize];
        data[..6].copy_from_slice(&[key.map.zone as u8, key.map.map, key.level, key.x, key.y, 1]);
        Some(Done::Tile { key, pixels: Pixels { w: TILE, h: TILE, data } })
    }
}

fn blank(w: u32, h: u32) -> Pixels {
    // A 32-bit program has no room for all that a screen without sense asks for.
    let bytes = (u64::from(w) * u64::from(h) * 4).min(1 << 27);
    Pixels { w, h, data: vec![0; bytes as usize] }
}

fn art(request: &ArtRequest, room: usize) -> Done {
    let count = request.items.iter().filter(|art| **art != Art::None).count();
    let document = |svg: &str| {
        let side = svg.split("width=\"").nth(1).unwrap().split('"').next().unwrap().parse().unwrap();
        blank(side, side)
    };
    let (sheet, places) = sheet(request);
    Done::Art {
        widget: request.widget,
        version: request.version,
        sheet,
        places,
        left_out: if room == 0 { 0 } else { count.saturating_sub(room) },
        around: (!request.mask.is_empty()).then(|| [&request.mask, &request.frame].map(|svg| document(svg))),
    }
}

/// Everything in one row.
fn sheet(request: &ArtRequest) -> (Pixels, Vec<OnSheet>) {
    let (mut places, mut x, mut h) = (Vec::new(), 0, 1);
    for item in &request.items {
        let mut p = match item {
            Art::None => OnSheet::default(),
            Art::Moving { name, size } => {
                // A ship is half as wide as it is long.
                let w = if name.starts_with("ship") { size / 2 } else { *size };
                let [dx, dy] = [w, *size].map(|v| v as f32 / -2.0);
                OnSheet { w, h: *size, dx, dy, ..Default::default() }
            }
            Art::Icon { size, .. } | Art::Marker { size, .. } | Art::Pin { size, .. } => {
                OnSheet { w: *size, h: *size, ..Default::default() }
            }
            Art::Text { text, size, .. } => {
                let w = text.len() as f32 * size * 0.6;
                OnSheet { w: w as u32 + 1, h: *size as u32 + 1, dy: -0.8 * size, advance: w, ..Default::default() }
            }
        };
        p.x = x;
        x += p.w;
        h = p.h.max(h);
        places.push(p);
    }
    (blank(x.next_power_of_two(), h.next_power_of_two()), places)
}

#[derive(Default)]
pub struct Renderer {
    textures: BTreeMap<Tex, Pixels>,
    /// What came with the last frame.
    pub came: Vec<Tex>,
}

impl Renderer {
    pub fn lose_everything(&mut self) {
        self.textures.clear();
    }

    /// Uploads at most this many, as if the frame was cut short after them. Then checks what every list must fulfil.
    pub fn draw(&mut self, list: &mut DrawList, uploads: usize) {
        let tiles = list.uploads.iter().filter(|u| matches!(u.to, Tex::Tile(_))).count();
        assert!(tiles <= 2, "{tiles} tiles in one frame");
        self.came = list.uploads.iter().map(|u| u.to).collect();
        for u in list.uploads.drain(..uploads.min(list.uploads.len())) {
            assert!(u.pixels.w.is_power_of_two() && u.pixels.h.is_power_of_two());
            self.textures.insert(u.to, u.pixels);
        }
        if !list.uploads.is_empty() {
            return; // cut short: nothing is drawn
        }
        assert!(list.over.start <= list.over.end && list.over.end <= list.batches.len());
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
        // What was drawn last lies on top.
        tiles(list).rev().find_map(|b| {
            let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
            let uv = corners.chunks(3).rev().find_map(|t| inside(t, at))?;
            Some(self.units(b.tex, uv))
        })
    }

    /// The place on the old paper that shows at a place of the screen, where 1 is all of the sheet.
    pub fn paper(&self, list: &DrawList, at: [f32; 2]) -> Option<[f32; 2]> {
        list.batches.iter().find_map(|b| {
            let Tex::Paper(part) = b.tex else { return None };
            let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
            let uv = corners.chunks(3).find_map(|t| inside(t, at))?;
            let tile = [part % 2, part / 2].map(f32::from);
            Some([0, 1].map(|n| {
                let pixel = uv[n] * TILE as f32 - 1.0;
                assert!((-0.1..=TILE_MAP as f32 + 0.1).contains(&pixel), "shows the border: {pixel}");
                (tile[n] + pixel / TILE_MAP as f32) / 2.0
            }))
        })
    }

    /// The map that a view which does not turn shows, the map units at the screen's top left corner, and the pixels for a map
    /// unit. All tiles have to agree.
    pub fn view(&self, list: &DrawList) -> Option<(MapId, [f32; 2], f32)> {
        let mut all = None;
        for b in tiles(list) {
            let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
            let far = |a: &&Vertex, b: &&Vertex| (a.x + a.y).total_cmp(&(b.x + b.y));
            let (a, z) = (corners.iter().min_by(far).unwrap(), corners.iter().max_by(far).unwrap());
            if z.x - a.x < 20.0 || z.y - a.y < 20.0 {
                continue; // too small to measure
            }
            let ((map, _, from), (_, _, to)) = (self.units(b.tex, [a.u, a.v]), self.units(b.tex, [z.u, z.v]));
            let scale = (z.x - a.x) / (to[0] - from[0]);
            let corner = [from[0] - a.x / scale, from[1] - a.y / scale];
            let (first, at, size) = *all.get_or_insert((map, corner, scale));
            assert_eq!(map, first);
            assert!((scale / size - 1.0).abs() < 1e-3, "{scale} and {size}");
            assert!((0..2).all(|i| (corner[i] - at[i]).abs() < 0.5), "{corner:?} and {at:?}");
        }
        all
    }

    /// Whether the coarsest tile of a map is in one of the textures.
    pub fn has_all_of(&self, map: MapId) -> bool {
        self.textures.values().any(|t| t.w == TILE && t.data[..6] == [map.zone as u8, map.map, 0, 0, 0, 1])
    }

    fn units(&self, tex: Tex, [u, v]: [f32; 2]) -> (MapId, u8, [f32; 2]) {
        let k = &self.textures[&tex].data;
        assert_eq!(k[5], 1);
        let units = |uv: f32, tile: u8| {
            let pixel = uv * TILE as f32 - 1.0;
            assert!((-0.1..=TILE_MAP as f32 + 0.1).contains(&pixel), "shows the border: {pixel}");
            (f32::from(tile) + pixel / TILE_MAP as f32) * 512.0 / (1u32 << k[2]) as f32
        };
        (MapId { zone: k[0].into(), map: k[1] }, k[2], [units(u, k[3]), units(v, k[4])])
    }
}

fn tiles(list: &DrawList) -> impl DoubleEndedIterator<Item = &Batch> {
    list.batches.iter().filter(|b| matches!(b.tex, Tex::Tile(_)))
}

/// The icons that were drawn from one of the two sheets, in their order, with the middle of what shows of each.
pub fn icons_of(list: &DrawList, request: &ArtRequest, tex: Tex) -> Vec<(String, [f32; 2])> {
    let name =
        |art: &Art| if let Art::Icon { name, .. } | Art::Marker { name, .. } = art { Some(name.clone()) } else { None };
    pictures(list, request, tex).into_iter().filter_map(|(art, at)| Some((name(art)?, at))).collect()
}

/// Those from the sheets of the widgets.
pub fn icons(list: &DrawList, wanted: &Wanted) -> Vec<(String, [f32; 2])> {
    wanted.art.iter().flat_map(|(w, art)| icons_of(list, art, Tex::Sheet(w))).collect()
}

/// The request that the pictures of the full map are in, and its texture. The minimap has the same one while they look the same.
pub fn of_full(wanted: &Wanted) -> (&ArtRequest, Tex) {
    let one = wanted.art[Widget::Fullmap].items.is_empty();
    let widget = if one { Widget::Minimap } else { Widget::Fullmap };
    (&wanted.art[widget], Tex::Sheet(widget))
}

/// The letters and numbers beside the cells of the full map, in the same way.
pub fn headings(list: &DrawList, wanted: &Wanted) -> Vec<(String, [f32; 2])> {
    let (request, tex) = of_full(wanted);
    // They are the first ones that get their colour when they are drawn. The numbers of the maps and the letters of names do too.
    let white = |art: &&Art| matches!(art, Art::Text { style, .. } if style.contains("fill-white"));
    let ruler: Vec<_> = request.items.iter().filter(white).take(2 * Cell::GRID).collect();
    let name = |art: &Art| match art {
        Art::Text { text, .. } if ruler.iter().any(|one| std::ptr::eq(*one, art)) => Some(text.clone()),
        _ => None,
    };
    pictures(list, request, tex).into_iter().filter_map(|(art, at)| Some((name(art)?, at))).collect()
}

/// The pins that were drawn, and after them the symbols in the window of one: symbol, colour and number.
pub fn pins(list: &DrawList, request: &ArtRequest) -> Vec<(String, String, u8)> {
    let one = |art: &Art| match art {
        Art::Pin { symbol, css, number, .. } => Some((symbol.clone(), css.clone(), *number)),
        _ => None,
    };
    pictures(list, request, Tex::Pins).into_iter().filter_map(|(art, _)| one(art)).collect()
}

/// Everything from the sheet of a widget in its order: the name of the picture or the text, where it is, and its colour.
pub fn shapes(list: &DrawList, wanted: &Wanted, of: Widget) -> Vec<(String, Rect, Argb)> {
    let name = |art: &Art| match art {
        Art::Icon { name, .. } | Art::Marker { name, .. } => name.clone(),
        Art::Text { text, .. } => text.clone(),
        _ => String::new(),
    };
    all_of(list, &wanted.art[of], Tex::Sheet(of)).into_iter().map(|(art, at, color)| (name(art), at, color)).collect()
}

/// The same of what moves on the map.
pub fn moving_shapes(list: &DrawList, wanted: &Wanted) -> Vec<(String, Rect, Argb)> {
    let all = all_of(list, &wanted.moving_art, Tex::Moving).into_iter();
    all.map(|(art, at, color)| {
        let Art::Moving { name, .. } = art else { panic!("{art:?}") };
        (name.clone(), at, color)
    })
    .collect()
}

/// The letters of the names of pins and their colours, without the glow under each.
pub fn pin_letters(list: &DrawList, request: &ArtRequest) -> Vec<(String, Argb)> {
    let one = |(art, _, colour): (&Art, Rect, Argb)| match art {
        Art::Text { text, style, .. } if !style.contains("stroke") => Some((text.clone(), colour)),
        _ => None,
    };
    all_of(list, request, Tex::Pins).into_iter().filter_map(one).collect()
}

fn pictures<'a>(list: &DrawList, request: &'a ArtRequest, tex: Tex) -> Vec<(&'a Art, [f32; 2])> {
    let middle = |r: Rect| [r.x + r.w / 2.0, r.y + r.h / 2.0];
    all_of(list, request, tex).into_iter().map(|(art, at, _)| (art, middle(at))).collect()
}

fn all_of<'a>(list: &DrawList, request: &'a ArtRequest, tex: Tex) -> Vec<(&'a Art, Rect, Argb)> {
    let (pixels, places) = sheet(request);
    let mut all = Vec::new();
    for b in list.batches.iter().filter(|b| b.tex == tex) {
        let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
        // Each is a fan of triangles around its first corner.
        for fan in corners.as_chunks::<3>().0.chunk_by(|a, b| a[0] == b[0] && a[2] == b[1]) {
            let ends = |f: fn(&Vertex) -> f32| {
                let all = fan.iter().flatten().map(f);
                (all.clone().fold(f32::INFINITY, f32::min), all.fold(f32::NEG_INFINITY, f32::max))
            };
            let ((from, to), x, y) = (ends(|v| v.u), ends(|v| v.x), ends(|v| v.y));
            let u = (from + to) / 2.0 * pixels.w as f32;
            let n = places.iter().position(|p| (p.x as f32..(p.x + p.w) as f32).contains(&u)).unwrap();
            let at = Rect { x: x.0, y: y.0, w: x.1 - x.0, h: y.1 - y.0 };
            all.push((&request.items[n], at, fan[0][0].color));
        }
    }
    all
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
    /// How the doors stand in every frame.
    pub moving: Moving,
    pub screen: [u32; 2],
    /// How many frames each piece of work takes. The tile thread only looks at what is wanted when it has finished one.
    pub slow: u32,
    work: Option<(u32, Done)>,
}

impl Game {
    pub fn new(look: &str) -> Self {
        let mut core = Core::new();
        core.done(files(look));
        core.done(index());
        Self {
            core,
            worker: Worker::default(),
            renderer: Renderer::default(),
            wanted: Wanted::default(),
            list: DrawList::default(),
            clock: 100.0,
            moving: Moving::default(),
            screen: SCREEN,
            slow: 0,
            work: None,
        }
    }

    /// With a pack that has tones.
    pub fn themed(look: &str) -> Self {
        let mut game = Self::new(look);
        game.core.done(themed());
        game
    }

    /// One frame, and some work after it. True while there is more to do.
    pub fn frame(&mut self, now: &Snapshot) -> bool {
        self.clock += 1.0 / 60.0;
        self.core.moving(&self.moving);
        self.core.frame(self.clock, self.screen, now, &mut self.list);
        let uploads = !self.list.uploads.is_empty();
        self.renderer.draw(&mut self.list, usize::MAX);
        let new = self.core.wanted();
        let changed = new.is_some();
        self.wanted = new.unwrap_or(std::mem::take(&mut self.wanted));
        self.work = self.work.take().or_else(|| Some((self.slow, self.worker.step(&self.wanted)?)));
        let working = self.work.is_some();
        match &mut self.work {
            Some((left @ 1.., _)) => *left -= 1,
            _ => self.work.take().into_iter().for_each(|(_, d)| self.core.done(d)),
        }
        uploads || changed || working
    }

    /// What can be clicked, when that changed.
    pub fn hits(&mut self) -> Option<input::Hits> {
        let mut hits = Default::default();
        self.core.hits(&mut hits).then_some(hits)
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

/// This many characters of all kinds within 50 yalms, on both floors of zone 9, who walk as the seconds pass.
pub fn crowd(count: u16, seconds: f32) -> Vec<Someone> {
    let one = |i: u16| {
        let (angle, far) = (f32::from(i) * 2.4 + seconds * 0.1, f32::from(i * 7 % 50));
        Someone {
            index: 1000 - i,
            kind: [Kind::Player, Kind::Npc, Kind::Monster][usize::from(i % 3)],
            group: match i {
                0..=4 => Group::Party,
                5..=16 => Group::Alliance,
                _ => Group::None,
            },
            at: World { east: far * angle.sin(), north: far * angle.cos(), height: f32::from(i % 5) * 5.0 - 10.0 },
            map: Some(u8::from((i + (seconds / 3.0) as u16) % 4 == 3)),
            name: Name::new(&format!("Somebody{i}")),
        }
    };
    (0..count).map(one).collect()
}
