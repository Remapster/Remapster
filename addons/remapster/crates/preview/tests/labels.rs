//! The names of the full map with real text sizes, over all maps of a pack. The pack is not in git, so CI cannot run these:
//!
//! ```text
//! PACK=<map pack folder> cargo test --release -p rm-preview --test labels -- --ignored --nocapture
//! PACK=<map pack folder> OUT=<folder> MAPS="230-0 9-1" ZOOMS="1.8 4" SCREEN=1080 SIZE=75 cargo test ... pictures -- --ignored
//! ```
use rm_core::{
    draw::{Batch, DrawList, Pixels, Rect, Tex, Upload, Vertex, WHITE},
    labels::{Labels, PICTURES_MEET},
    map_look::MapLook,
    pack::{Exit, Index, Label, Leader, Line, MapData, UNITS},
    scale::Scale,
    theme::Theme,
    view::View,
    widget::Widget,
    words::Words,
    work::{Art, ArtRequest, Done, MapId, OnSheet, TILE, TILE_MAP, TileKey, Wanted},
};
use rm_preview::{Painter, write_png};
use rm_raster::{Folders, Worker};
use std::{
    path::{Path, PathBuf},
    sync::Arc,
    time::{Duration, Instant},
};

/// A small screen, the usual one and 4K, and then the smallest and the largest interface.
const SCALES: [Scale; 5] = [
    Scale { screen: 2.0 / 3.0, size: 1.0 },
    Scale { screen: 1.0, size: 1.0 },
    Scale { screen: 2.0, size: 1.0 },
    Scale { screen: 1.0, size: 0.7 },
    Scale { screen: 2.0, size: 1.5 },
];

/// The theme's colours that names use.
const CSS: &str = ".fill-ink{fill:#33261b}.stroke-ink{stroke:#33261b}.stroke-gold{stroke:#dcb372}.fill-text{fill:#f4e3bd}\
                   .stroke-text{stroke:#f4e3bd}.fill-paper{fill:#edd08e}.stroke-paper{stroke:#edd08e}\
                   .fill-name{fill:#6e4523}.fill-name-water{fill:#6e4523}";

fn worker(maps: PathBuf) -> Worker {
    Worker::new(Folders { maps, themes: "".into(), settings: "".into() })
}

/// The next piece of work, after the files.
fn next(worker: &mut Worker, wanted: &Wanted) -> Option<Done> {
    loop {
        match worker.step(wanted, &mut Vec::new) {
            Some(Done::Files(_) | Done::Pins { .. } | Done::More) => {}
            Some(Done::Say(line) | Done::Console(line) | Done::Log(line)) => panic!("{line}"),
            other => return other,
        }
    }
}

struct Pack {
    worker: Worker,
    index: Arc<Index>,
    version: u32,
}

impl Pack {
    fn open() -> Self {
        let mut worker = worker(std::env::var("PACK").expect("PACK names the map pack").into());
        let Some(Done::Index(index)) = next(&mut worker, &Wanted::default()) else { panic!("no index") };
        assert_ne!(index.format, 0, "no pack there");
        Self { worker, index, version: 0 }
    }

    fn maps(&self) -> Vec<(MapId, String)> {
        let zones = self.index.zones.iter();
        zones
            .flat_map(|(zone, z)| z.maps.keys().map(|map| (MapId { zone: *zone, map: *map }, z.kind.clone())))
            .collect()
    }

    fn data(&mut self, map: MapId) -> Arc<MapData> {
        let wanted = Wanted { data: Some(map), ..Default::default() };
        let Some(Done::Data(_, data)) = next(&mut self.worker, &wanted) else { panic!("no data") };
        data
    }

    /// Draws the pictures of these names and gives them back to them.
    fn draw(&mut self, mut labels: Labels) -> (Labels, ArtRequest, Pixels, Vec<OnSheet>) {
        self.version += 1;
        let request = labels.request(self.version, Widget::Fullmap, CSS, CSS);
        let wanted = Wanted { labels: Arc::new(request.clone()), ..Default::default() };
        let Some(Done::Labels { sheet, places, .. }) = next(&mut self.worker, &wanted) else { panic!("no labels") };
        labels.drawn([sheet.w as f32, sheet.h as f32], places.clone());
        (labels, request, sheet, places)
    }

    fn tile(&mut self, key: TileKey) -> Pixels {
        let looks = Arc::new(vec![(1, MapLook::ours(self.index.tone(key.map.zone)).clone())]);
        let wanted = Wanted { tiles: vec![key], looks, received: u64::MAX, ..Default::default() };
        match next(&mut self.worker, &wanted) {
            Some(Done::Tile { pixels, .. }) => pixels,
            other => panic!("{key:?}: {other:?}"),
        }
    }
}

fn quad(list: &mut DrawList, tex: Tex, at: Rect, part: Rect) {
    let first = list.vertices.len() as u32;
    let corners = at.corners().into_iter().zip(part.corners());
    let [a, b, c, d] = corners.map(|([x, y], [u, v])| Vertex { x, y, u, v, color: WHITE }).collect::<Vec<_>>()[..]
    else {
        unreachable!()
    };
    list.vertices.extend([a, b, c, a, c, d]);
    list.batches.push(Batch { tex, mask: None, first, count: 6 });
}

/// Pictures to look at: each map in the window of the full map, at each zoom.
#[test]
#[ignore = "needs a map pack"]
fn pictures() {
    let set = |name: &str, or: &str| std::env::var(name).unwrap_or(or.into());
    let mut pack = Pack::open();
    let high: f32 = set("SCREEN", "1080").parse().unwrap();
    let of = Scale::new(high, set("SIZE", "100").parse().unwrap());
    let scale = of.screen;
    let (w, h) = ((1700.0 * scale) as u32, (930.0 * scale) as u32);
    let clip = Rect { x: 0.0, y: 0.0, w: w as f32, h: h as f32 };
    for name in set("MAPS", "230-0").split(' ') {
        let (zone, map) = name.split_once('-').unwrap();
        let map = MapId { zone: zone.parse().unwrap(), map: map.parse().unwrap() };
        let labels = Labels::new(map, &pack.data(map), &pack.index, of, &Theme::ours(Widget::Fullmap), &Words::ours());
        let (labels, _, sheet, _) = pack.draw(labels);
        for zoom in set("ZOOMS", "1.8").split(' ') {
            let pixels = zoom.parse::<f32>().unwrap() * scale;
            let at = set("AT", "256 256").split(' ').map(|v| v.parse().unwrap()).collect::<Vec<f32>>();
            let view = View::new([at[0], at[1]], clip.middle(), pixels, 0.0);
            let mut list = DrawList::default();
            let level = (pixels * UNITS / TILE_MAP as f32).log2().round().max(0.0) as u8;
            let side = UNITS / (1u32 << level) as f32;
            for (x, y) in (0..1u8 << level).flat_map(|y| (0..1 << level).map(move |x| (x, y))) {
                let [left, top] = view.place([f32::from(x) * side, f32::from(y) * side]);
                let on = Rect { x: left, y: top, w: side * pixels, h: side * pixels };
                if on.and(clip).w > 0.0 && on.and(clip).h > 0.0 {
                    let tex = Tex::Tile(list.uploads.len() as u16);
                    list.uploads.push(Upload {
                        to: tex,
                        pixels: pack.tile(TileKey { map, level, x, y, look: 1, route: false }),
                    });
                    let (from, size) = (1.0 / TILE as f32, TILE_MAP as f32 / TILE as f32);
                    quad(&mut list, tex, on, Rect { x: from, y: from, w: size, h: size });
                }
            }
            list.uploads.push(Upload { to: Tex::Labels, pixels: sheet.clone() });
            let mouse = std::env::var("MOUSE").ok().map(|m| {
                let units: Vec<f32> = m.split(' ').map(|v| v.parse().unwrap()).collect();
                view.place([units[0], units[1]])
            });
            labels.draw(&mut list, &view, clip, mouse, &mut Vec::new());
            mouse.into_iter().for_each(|m| labels.draw_tip(&mut list, None, &view, clip, m));
            let mut picture = Pixels { w, h, data: [0x8E, 0xD0, 0xED, 0xFF].repeat((w * h) as usize) };
            Painter::default().paint(&list, &mut picture).unwrap();
            let file = Path::new(&set("OUT", ".")).join(format!("{name}-{high}-{zoom}.png"));
            write_png(&picture, &file).unwrap();
        }
    }
}

/// Goes through the zooms of a screen from far too small to the largest, and stops at the first two names that overlap, that go
/// away again, or that depend on where the map is moved to. Returns how many show at each zoom.
fn check(labels: &Labels, request: &ArtRequest, sheet: &Pixels, places: &[OnSheet], of: Scale) -> Vec<(f32, usize)> {
    let scale = of.screen;
    let clip = Rect { x: 0.0, y: 0.0, w: 1920.0 * scale, h: 1080.0 * scale };
    let share = |p: &OnSheet| [p.x as f32 / sheet.w as f32, p.y as f32 / sheet.h as f32];
    // Where the letters and the plates are on the sheet. The glow may go beyond what a name covers, and lines go anywhere.
    let solid: Vec<_> = (request.items.iter().zip(places))
        .filter(|(art, p)| match art {
            Art::Icon { name, .. } | Art::Marker { name, .. } => name != "label-line",
            Art::Pin { .. } | Art::Moving { .. } | Art::None => false,
            Art::Text { style, .. } => !style.contains("stroke-paper") && p.w > 0,
        })
        .map(|(_, p)| (share(p), [p.w as f32 / sheet.w as f32, p.h as f32 / sheet.h as f32]))
        .collect();
    let mut before: Vec<usize> = Vec::new();
    let mut counts = Vec::new();
    let mut list = DrawList::default();
    for step in 0..160 {
        let zoom = 0.5 * 1.028_f32.powi(step);
        for n in 0..3u8 {
            // Never at whole pixels, so that each name is rounded its own way.
            let at = [f32::from(n) * 71.37 + 170.0, f32::from(n) * 47.91 + 190.0];
            let view = View::new(at, clip.middle(), zoom * scale, 0.0);
            let shown: Vec<_> = labels.shown(&view).collect();
            for (i, (a, ra)) in shown.iter().enumerate() {
                for (b, rb) in &shown[i + 1..] {
                    let both = ra.and(*rb);
                    let icons = labels.is_icon(*a) && labels.is_icon(*b);
                    let most =
                        if icons { [ra.w, ra.h, rb.w, rb.h].into_iter().fold(f32::INFINITY, f32::min) } else { 0.0 };
                    let most = most * PICTURES_MEET + if icons { 1.0 } else { 0.0 }; // by rounding
                    assert!(both.w <= most || both.h <= most, "{a} and {b} at zoom {zoom}: {ra:?} {rb:?}");
                }
            }
            assert_eq!(labels.on_arrows(&view), 0, "zoom {zoom}: a name lies on its own arrow");
            let which: Vec<_> = shown.iter().map(|(n, _)| *n).collect();
            assert!(n == 0 || which == before, "zoom {zoom}: moving the map changes {before:?} to {which:?}");
            assert!(before.iter().all(|n| which.contains(n)), "zoom {zoom}: {before:?} becomes {which:?}");
            before = which;

            // And what is drawn is where `shown` says.
            list.clear();
            labels.draw(&mut list, &view, clip, None, &mut Vec::new());
            for t in list.vertices.chunks(3) {
                let [u, v] = [t.iter().map(|v| v.u).sum::<f32>() / 3.0, t.iter().map(|v| v.v).sum::<f32>() / 3.0];
                let inside = |([x, y], [w, h]): &([f32; 2], [f32; 2])| *x < u && u < x + w && *y < v && v < y + h;
                if solid.iter().any(inside) {
                    let has = |r: &Rect| {
                        let (x, y) = (r.x - 0.01..=r.x + r.w + 0.01, r.y - 0.01..=r.y + r.h + 0.01);
                        t.iter().all(|v| x.contains(&v.x) && y.contains(&v.y))
                    };
                    assert!(shown.iter().any(|(_, r)| has(r)), "zoom {zoom}: {t:?} is beside its name");
                }
            }
        }
        counts.push((zoom, before.len()));
    }
    counts
}

/// Made-up maps, far fuller than real ones, so that names are hidden for every reason there is.
#[test]
fn no_two_names_overlap_on_made_up_maps() {
    let mut seed = 0x9E37_79B9_u32;
    let mut random = move |below: u32| {
        seed ^= seed << 13;
        seed ^= seed >> 17;
        seed ^= seed << 5;
        seed % below
    };
    let words = ["Lift", "Southern San d'Oria", "Residential", "Area", "Sea of Shumeyo", "To the Pit", "Gygax", "Moat"];
    let mut pack = Pack { worker: worker("no such folder".into()), index: Arc::default(), version: 0 };
    // The index, and that there is none.
    while pack.worker.step(&Wanted::default(), &mut Vec::new).is_some() {}
    let (mut hidden, mut all) = (0, 0);
    for n in 0..12 {
        let mut data = MapData::default();
        for i in 0..40 {
            let at = [0; 2].map(|_: u32| 100.0 + random(3200) as f32 / 10.0);
            let size = [6.5, 8.5, 10.5, 12.0][random(4) as usize];
            let line = |i: u32, text: u32| Line {
                text: words[text as usize].into(),
                x: at[0],
                y: at[1] + i as f32 * size * 1.05,
                font_size: None,
            };
            let lines = (0..=random(3)).map(|i| line(i, random(8))).collect();
            let id = format!("{i}");
            if random(3) == 0 {
                let points = vec![[at[0] + 40.0, at[1] + 60.0], [at[0] + 40.0, at[1]], [at[0] + 2.0, at[1]]];
                let opacity = 1.0;
                data.leaders.push(Leader { label: id.clone(), points, opacity, width: 0.5, start: None });
            }
            if random(4) == 0 {
                let label = (random(2) == 0).then(|| id.clone());
                data.exits.push(Exit {
                    label,
                    kind: None,
                    x: at[0],
                    y: at[1],
                    zone: random(300) as u16,
                    map: None,
                    arrow: None,
                });
            }
            data.labels.push(Label {
                colour: "name".into(),
                id,
                class: "rm-mt-area".into(),
                anchor: ["start", "middle", "end"][random(3) as usize].into(),
                rotate: [0.0, 0.0, -90.0, 45.0][random(4) as usize],
                opacity: 1.0,
                style: [("font-size".to_string(), format!("{size}px"))].into(),
                lines,
                priority: random(4) as u8,
            });
        }
        let of = SCALES[n % SCALES.len()];
        let (labels, request, sheet, places) = pack.draw(Labels::new(
            MapId { zone: 1, map: 0 },
            &data,
            &pack.index,
            of,
            &Theme::ours(Widget::Fullmap),
            &Words::ours(),
        ));
        let counts = check(&labels, &request, &sheet, &places, of);
        hidden += labels.count() - counts[45].1;
        all += labels.count();
    }
    assert!(hidden > all / 3 && hidden < all, "{hidden} of {all} hidden where the whole map fits on the screen");
}

#[test]
#[ignore = "needs a map pack"]
fn no_two_names_overlap_on_any_map() {
    let mut pack = Pack::open();
    let mut seen = 0;
    println!(
        "map kind | names and exits, shown at 0.5, 1.0, where the map fits (1.75), zoom that shows all | sheet at 2160 | draw | new and drawn"
    );
    for (map, kind) in pack.maps() {
        for of in SCALES {
            let data = pack.data(map);
            let start = Instant::now();
            let labels = Labels::new(map, &data, &pack.index, of, &Theme::ours(Widget::Fullmap), &Words::ours());
            let new = start.elapsed();
            let (mut labels, request, sheet, places) = pack.draw(labels);
            let start = Instant::now();
            labels.drawn([sheet.w as f32, sheet.h as f32], places.clone());
            let once = new + start.elapsed();
            let counts = check(&labels, &request, &sheet, &places, of);
            seen += labels.count();
            assert!(sheet.w.max(sheet.h) <= 2048);
            if of == SCALES[2] {
                let at = |zoom: f32| counts.iter().find(|(z, _)| *z >= zoom).unwrap().1;
                let all = counts.iter().find(|(_, n)| *n == labels.count()).map(|(z, _)| *z);
                println!(
                    "{}-{} {kind} | {} {} {} {} {all:?} | {}x{} | {:?} | {once:?}",
                    map.zone,
                    map.map,
                    labels.count(),
                    at(0.5),
                    at(1.0),
                    at(1.75),
                    sheet.w,
                    sheet.h,
                    time(&labels)
                );
            }
        }
    }
    assert!(seen > 0);
}

/// Of one `draw` with the whole map in the window.
fn time(labels: &Labels) -> Duration {
    let clip = Rect { x: 0.0, y: 0.0, w: 3400.0, h: 1860.0 };
    let view = View::new([256.0; 2], clip.middle(), 3.6, 0.0);
    let (mut list, mut buttons) = (DrawList::default(), Vec::new());
    let start = Instant::now();
    for _ in 0..1000 {
        list.clear();
        buttons.clear();
        labels.draw(&mut list, &view, clip, Some(clip.middle()), &mut buttons);
        labels.draw_tip(&mut list, None, &view, clip, clip.middle());
    }
    start.elapsed() / 1000
}
