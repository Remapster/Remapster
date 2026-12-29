//! Packages that somebody made to do harm, or that broke on their way: none may end the game, take all of its memory or stop the
//! map. Thousands of them, made of a good one by chance. A short run belongs to the tests; a long one is
//!
//!     FUZZ=3600 SEED=7 cargo test --release -p rm-raster --test fuzz -- --nocapture
//!
//! which prints how far it is. A package that fails is kept in the folder for temporary files, and its name is printed. `FROM`
//! is the first round, to see one again, and `ALL=1` prints every panic, also those that are caught.
//! `SLOW=1` keeps each package that takes longer than all before it.
use rm_core::{
    map_look::{MapLook, Tone},
    settings::{Choice, Settings},
    state::Name,
    widget::{PerWidget, Widget},
    work::{Art, ArtRequest, Done, Files, Keep, MapId, TileKey, Wanted},
};
use rm_raster::{Folders, Worker, zip};
use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};
use std::{
    alloc::{GlobalAlloc, Layout, System},
    fs,
    path::{Path, PathBuf},
    sync::{
        Arc,
        atomic::{AtomicUsize, Ordering::Relaxed},
    },
    time::{Duration, Instant},
};

/// Counts what is in use, and the most that there was. The game is a 32-bit program whose memory is nearly full.
struct Counting;

static NOW: AtomicUsize = AtomicUsize::new(0);
static MOST: AtomicUsize = AtomicUsize::new(0);
static LARGEST: AtomicUsize = AtomicUsize::new(0);

fn count(size: usize) {
    MOST.fetch_max(NOW.fetch_add(size, Relaxed) + size, Relaxed);
    LARGEST.fetch_max(size, Relaxed);
}

// SAFETY: everything is handed on as it came.
unsafe impl GlobalAlloc for Counting {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        count(layout.size());
        // SAFETY: as above.
        unsafe { System.alloc(layout) }
    }

    unsafe fn dealloc(&self, at: *mut u8, layout: Layout) {
        NOW.fetch_sub(layout.size(), Relaxed);
        // SAFETY: as above.
        unsafe { System.dealloc(at, layout) }
    }
}

#[global_allocator]
static COUNTING: Counting = Counting;

/// A stack as the game's helper thread has it.
const STACK: usize = 512 << 10;
/// More than one package may ever take, with the pictures that are drawn of it.
const MEMORY: usize = 96 << 20;

struct Chance(u64);

impl Chance {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }

    fn below(&mut self, n: usize) -> usize {
        ((self.next() >> 16) % n.max(1) as u64) as usize
    }

    fn of<'a, T>(&mut self, all: &'a [T]) -> &'a T {
        &all[self.below(all.len())]
    }
}

const NUMBERS: &[&str] = &[
    "0",
    "-1",
    "1e9",
    "-1e30",
    "1e-30",
    "65536",
    "2147483648",
    "4294967295",
    "0.0000001",
    "nan",
    "99999999999999999999",
    "",
    "inf",
];
/// Pieces of SVG that lead somewhere, or cost much.
const PIECES: &[&str] = &[
    "<g>",
    "</g>",
    r#"<g transform="scale(1e6)">"#,
    r##"<use href="#a"/>"##,
    r##"<g id="a"><use href="#b"/><use href="#b"/></g><g id="b"><use href="#a"/></g>"##,
    r##"<g id="a"><use href="#b"/><use href="#b"/><use href="#b"/><use href="#b"/></g>"##,
    r##"<g id="b"><use href="#c"/><use href="#c"/><use href="#c"/><use href="#c"/></g><path id="c" d="M0 0H9V9Z"/>"##,
    r##"<mask id="m"><rect width="9" height="9" mask="url(#n)"/></mask><mask id="n"><rect width="9" height="9" mask="url(#m)"/></mask>"##,
    r##"<rect width="60" height="60" mask="url(#m)"/>"##,
    r##"<clipPath id="k"><path d="M0 0H9V9Z" clip-path="url(#k)"/></clipPath><rect width="60" height="60" clip-path="url(#k)"/>"##,
    r##"<pattern id="p" width=".001" height=".001"><rect width="1" height="1"/></pattern><rect fill="url(#p)" width="64" height="64"/>"##,
    r##"<filter id="f"><feGaussianBlur stdDeviation="1e5"/></filter><rect filter="url(#f)" width="64" height="64"/>"##,
    r##"<filter id="t" x="-1e6" y="-1e6" width="1e9" height="1e9"><feTurbulence numOctaves="99999"/></filter><rect filter="url(#t)" width="9" height="9"/>"##,
    r##"<linearGradient id="l" href="#l"><stop offset="0"/></linearGradient><rect fill="url(#l)" width="64" height="64"/>"##,
    r#"<path stroke="red" stroke-dasharray=".00001" d="M0 0H1000000"/>"#,
    r#"<path stroke="red" stroke-width="1e9" stroke-linejoin="round" d="M0 0A1e-9 1e9 0 0 1 64 64Q1e30 0 0 0"/>"#,
    r#"<text x="1" y="30" font-family="Crimson Pro" font-size="1e6">wide</text>"#,
    r#"<text font-size="20"><tspan rotate="1 2 3">a</tspan>\u{202e}\u{0301}</text>"#,
    r#"<image href="file:///etc/passwd" width="9" height="9"/>"#,
    r#"<image href="data:image/png;base64,iVBORw0KGgo=" width="9" height="9"/>"#,
    r#"<style>@import "x"; * { fill: url(x) }</style>"#,
    r#"<svg viewBox="0 0 0 0"><rect width="100%" height="100%"/></svg>"#,
    "<!DOCTYPE svg [<!ENTITY a \"aaaaaaaaaa\"><!ENTITY b \"&a;&a;&a;&a;&a;&a;&a;&a;&a;\"><!ENTITY c \"&b;&b;&b;&b;&b;&b;&b;&b;\">]>&c;&c;",
    r##"<mask id="m"><rect width="64" height="64"/></mask><style>* { mask: url(#m) }</style>"##,
    r##"<clipPath id="k"><path d="M0 0H9V9Z"/></clipPath><g clip-path="url( #k )" opacity=".9"><use href=" #a"/></g>"##,
    r#"<style>* { stroke-dasharray: 1 1 1 1 1 1 1 1; font-family: aaaaaaaaaaaaaaaaaaaa }</style>"#,
    r#"<g opacity=".9" transform="scale(1e-5 1e5)">"#,
    r#"<path stroke="red" stroke-width="9" d="M0 0a.01 9 0 1 1 9 0V64h.001V0h.001V64"/>"#,
    r##"<linearGradient id="l"><stop/><stop offset="1"/></linearGradient><rect rx="9" fill="url(#l)" stroke="url(#l)" width="64" height="64"/>"##,
    r#"<g fill="none" stroke="red" transform="scale(.00001 99999)">"#,
    r#"<path stroke="red" stroke-dasharray="1" pathLength="1" d="M0 0c99999 99999-99999 99999 0 9"/>"#,
    r#"<g font-size="99em" y:class="a"><ellipse stroke="red" rx="99em" ry="200%" transform="scale(1e-5)"/></g>"#,
    r#"<style>g > g .a[class~="a"], g:first-child { fill: red; stroke-width: 9em }</style>"#,
    r#"<svg viewBox="0 0 99999 1" preserveAspectRatio="none" width="200%"><circle r="100%" stroke="red"/></svg>"#,
    "<![CDATA[",
    "<!--",
];
const WORDS: &[&str] = &[
    "base = \"a\"",
    "[place]",
    "[buttons]",
    "zoom-in = { at = \"top\", shift = [1e9, -1e9], show = 3 }",
    "size = 1e300",
    "[[border.lines]]",
    "lines = [",
    "]",
    "{",
    "}",
    "\"\"\"",
    "[colours]",
    "gold = \"#12345\"",
    "smallest = 1e30",
    "a.b.c.d.e.f = 1",
    "\u{0}",
    "shape = \"square\"",
    "[show]",
    "trees = false",
    "[shading]",
    "strength = 1e30",
    "wall = \"#00000000\"",
];

fn change(chance: &mut Chance, name: &str, data: &mut Vec<u8>) {
    let (svg, toml) = (name.ends_with(".svg"), name.ends_with(".toml"));
    for _ in 0..=chance.below(4) {
        let at = chance.below(data.len() + 1);
        match chance.below(if svg || toml { 9 } else { 6 }) {
            0 => data.truncate(at),
            1 | 2 if at < data.len() => data[at] = chance.next() as u8,
            3 if at < data.len() => data[at] ^= 1 << chance.below(8),
            4 => {
                let many = chance.below(200).min(data.len() - at);
                let piece = data[at..at + many].to_vec();
                let to = chance.below(data.len());
                data.splice(to..to, piece);
            }
            5 if at + 4 <= data.len() => {
                let number = [0_u32, 1, 0xFFFF, 0x7FFF_FFFF, 0xFFFF_FFFF, 0x1_0000][chance.below(6)];
                data[at..at + 4].copy_from_slice(&number.to_be_bytes());
            }
            // Another number in place of one.
            6 => {
                let digits = |d: &u8| d.is_ascii_digit() || *d == b'.';
                if let Some(from) = (at..data.len()).find(|n| digits(&data[*n])) {
                    let to = (from..data.len()).find(|n| !digits(&data[*n])).unwrap_or(data.len());
                    data.splice(from..to, chance.of(NUMBERS).bytes());
                }
            }
            // Where a tag or a line ends.
            _ if svg || toml => {
                let end = if svg { b'>' } else { b'\n' };
                let to = (at..data.len()).find(|n| data[*n] == end).map_or(data.len(), |n| n + 1);
                let piece = chance.of(if svg { PIECES } else { WORDS });
                let many = if chance.below(40) == 0 { 3000 } else { 1 };
                let all = std::iter::repeat_n(format!("{piece}\n"), many).collect::<String>();
                data.splice(to..to, all.bytes());
            }
            _ => {}
        }
    }
}

/// With one file of each kind.
fn good() -> Vec<(String, Vec<u8>)> {
    let data = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../themes/paper/paper");
    let ours = |name: &str| fs::read(data.join(name)).unwrap();
    let about = "name = \"a\"\nauthor = \"b\"\nversion = \"1.0\"\nformat = 1\n";
    let mut files = vec![
        ("package.toml".to_string(), about.into()),
        ("moon/theme.toml".into(), ours("theme.toml")),
        ("moon/minimap/theme.toml".into(), ours("minimap/theme.toml")),
        ("moon/fullmap/theme.toml".into(), ours("fullmap/theme.toml")),
        ("moon/map.toml".into(), ours("map.toml")),
        ("moon/map-dynamis.toml".into(), ours("map-dynamis.toml")),
        ("half/fullmap/map.toml".into(), b"[show]\ntrees = false\n[shading]\nstrength = 0.5\n".to_vec()),
        ("moon/minimap/map.toml".into(), b"[background]\npicture = \"a.jpg\"\n".to_vec()),
        ("moon/pictures/a.jpg".into(), include_bytes!("../../../themes/midnight/midnight/pictures/mist.jpg").to_vec()),
        ("moon/icons-dynamis/armorshop.png".into(), ours("icons/armorshop.png")),
        ("moon/icons-dynamis/arrow.svg".into(), ours("icons/arrow.svg")),
        ("moon/icons/shop.png".into(), ours("icons/armorshop.png")),
        ("moon/fonts/f.ttf".into(), ours("fonts/UncialAntiqua-Regular.ttf")),
        ("half/theme.toml".into(), b"base = \"moon\"\n".to_vec()),
        ("half/minimap/theme.toml".into(), b"[place]\nshape = \"square\"\n".to_vec()),
    ];
    files.extend(ICONS.map(|name| (format!("moon/icons/{name}.svg"), ours(&format!("icons/{name}.svg")))));
    files
}

const INDEX: &str = r#"{"format":4,"names":{},"tones":{"1":"dynamis"},"zones":{"1":{"type":"city","maps":{"0":{"file":"1-0","name":null,"scale":0.4,"off_x":0,"off_y":0}}}}}"#;
const MAP: &str = r##"<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path class="fill-paper" fill="#b99e80" d="M0 0H512V512H0Z"/>
    <g class="shading" opacity="1"><path class="fill-white-shadow-20" fill="#808080" d="M9 9H200V200H9Z"/></g><path class="is-tree fill-tree stroke-wall" d="M9 9H20V20H9Z"/>
    <g id="grid"><path class="fill-grid" fill="#eee" d="M50 0H51V512H50Z"/></g><path class="fill-ground-ground_edge-40-light-10" d="M300 9H400V99Z"/></svg>"##;

const ICONS: [&str; 5] = ["gear", "dot-player", "arrow", "panel", "weather-rain"];

struct Run {
    worker: Worker,
    wanted: Wanted,
    files: Option<Box<Files>>,
    slowest: Duration,
    /// How many tiles came.
    drawn: usize,
}

impl Run {
    fn new(folder: &Path) -> Self {
        let folder = |name: &str| folder.join(name);
        let folders = Folders { maps: folder("maps"), themes: folder("themes"), settings: folder("settings") };
        let mut worker = Worker::new(folders);
        worker.look_every(Duration::ZERO);
        let mut run = Self { worker, wanted: Wanted::default(), files: None, slowest: Duration::ZERO, drawn: 0 };
        run.wanted.me = Name::new("Tester");
        run.go();
        let choice = |pack| Some(Choice { package: Name::new("a"), pack: Name::new(pack) });
        let own = Settings {
            themes: PerWidget::new(|w| choice(if w == Widget::Minimap { "half" } else { "moon" })),
            ..Default::default()
        };
        let read = run.files.as_ref().unwrap().read;
        run.wanted.keep = Arc::new(Keep { version: 1, who: run.wanted.me, own, read, ..Default::default() });
        run
    }

    fn step(&mut self) -> Option<Done> {
        let start = Instant::now();
        let done = self.worker.step(&self.wanted, &mut Vec::new);
        self.slowest = self.slowest.max(start.elapsed());
        done
    }

    /// Reads all of it, and draws with it.
    fn go(&mut self) {
        let mut quiet = 0;
        for n in 0.. {
            assert!(n < 10_000, "there is no end to it");
            match self.step() {
                Some(Done::Files(files)) => self.files = Some(files),
                Some(Done::Tile { .. }) => self.drawn += 1,
                Some(_) => {}
                None if quiet == 3 => break,
                None => quiet += 1,
            }
        }
    }

    fn draw(&mut self) {
        let Some(files) = &self.files else { return };
        let art = |widget: Widget| {
            let theme = &files.worn[widget].theme;
            let mut items: Vec<_> = [24, 200]
                .into_iter()
                .flat_map(|size| ICONS.map(|name| Art::Icon { name: name.into(), size, on_map: false }))
                .collect();
            let style = theme.style(500.0, rm_core::theme::Tint::Text);
            items.push(Art::Text { text: "A line (H-8)".into(), size: 34.0, style });
            items.push(Art::Marker {
                name: "armorshop".into(),
                size: 40,
                whole: true,
                scale: theme.markers.size.scale,
                plate: Some(("arrow".into(), theme.markers.size.plate)),
            });
            items.push(Art::Icon { name: "arrow".into(), size: 1300, on_map: false }); // as large as a border on the largest screen
            let version = self.wanted.art[widget].version + 1;
            Arc::new(ArtRequest {
                version,
                widget,
                tone: Tone::Dynamis,
                css: theme.css(),
                map_css: theme.map_css(),
                items,
                ..Default::default()
            })
        };
        self.wanted.art = PerWidget::new(art);
        // A map in the looks of both.
        let looks = Widget::MAPS.map(|w| files.worn[w].looks[Tone::Dynamis as usize].clone());
        let number = self.wanted.looks.last().map_or(0, |(number, _)| *number);
        self.wanted.looks = Arc::new((number + 1..).zip(looks).collect());
        let key = |(look, _): &(u32, MapLook)| TileKey {
            map: MapId { zone: 1, map: 0 },
            level: 0,
            x: 0,
            y: 0,
            look: *look,
            route: false,
        };
        self.wanted.tiles = self.wanted.looks.iter().map(key).collect();
        self.drawn = 0;
        self.go();
        assert_eq!(self.drawn, 2, "whatever a theme says, there is a map");
    }
}

fn number(name: &str) -> Option<u64> {
    std::env::var(name).ok()?.parse().ok()
}

/// Empty but for one map.
fn prepare(folder: &Path) {
    let _ = fs::remove_dir_all(folder);
    fs::create_dir_all(folder.join("themes")).unwrap();
    fs::create_dir_all(folder.join("maps")).unwrap();
    for (name, text) in [("index.json", INDEX), ("1-0.svg", MAP)] {
        fs::write(folder.join(format!("maps/{name}.zst")), compress_to_vec(text.as_bytes(), Fastest)).unwrap();
    }
}

fn fuzz(what: &str, changed: impl Fn(&mut Chance, &[(String, Vec<u8>)]) -> Vec<u8>) {
    let (length, seed) = (Duration::from_secs(number("FUZZ").unwrap_or(3)), number("SEED").unwrap_or(1));
    let folder = std::env::temp_dir().join(format!("remapster2-fuzz-{what}-{}", std::process::id()));
    prepare(&folder);
    let (good, file) = (good(), folder.join("themes/a.zip"));
    let (start, mut told, mut rounds, mut worn) = (Instant::now(), Instant::now(), number("FROM").unwrap_or(0), 0_u64);
    let mut slowest = Duration::ZERO;
    let mut run = Run::new(&folder);
    let base = NOW.load(Relaxed);
    // A slow computer has done only a few by then, and of those none may be good enough.
    while start.elapsed() < length || worn == 0 && rounds < 200 {
        // Each round has a seed of its own, so that it can be done alone.
        let mut chance = Chance((seed << 32 | (rounds + 1)).wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1);
        // A new session now and then, as at the start more counts than what is all right.
        if rounds % 8 == 7 {
            drop(run);
            let _ = fs::remove_dir_all(folder.join("settings"));
            run = Run::new(&folder);
        }
        let zip = changed(&mut chance, &good);
        fs::write(&file, &zip).unwrap();
        let kept =
            Kept { file: &file, to: std::env::temp_dir().join(format!("remapster2-fuzz-{what}-{seed}-{rounds}.zip")) };
        MOST.store(NOW.load(Relaxed), Relaxed);
        run.slowest = Duration::ZERO;
        run.go();
        run.draw();
        let most = MOST.load(Relaxed).saturating_sub(base);
        assert!(most < MEMORY, "{what} {rounds}: {} MB", most >> 20);
        // Four times that in a build without optimizing.
        let limit = Duration::from_secs(if cfg!(debug_assertions) { 20 } else { 5 });
        assert!(run.slowest < limit, "{what} {rounds}: one step took {:?}", run.slowest);
        if run.slowest > slowest && std::env::var_os("SLOW").is_some() {
            println!("{what} {rounds}: {:?}", run.slowest);
            drop(kept);
        } else {
            std::mem::forget(kept);
        }
        slowest = slowest.max(run.slowest);
        worn += u64::from(run.files.as_ref().is_some_and(|f| !f.worn[Widget::Minimap].of.is_ours()));
        rounds += 1;
        if told.elapsed() > Duration::from_secs(60) {
            told = Instant::now();
            println!("{what}: {rounds} packages, {worn} worn, the slowest step {slowest:?}");
        }
    }
    let _ = fs::remove_dir_all(&folder);
    println!(
        "{what}: {rounds} packages, {worn} worn, the slowest step {slowest:?}, the largest piece {} KB",
        LARGEST.load(Relaxed) >> 10
    );
    assert!(rounds > 0 && worn > 0, "{what}: {rounds} packages, {worn} worn");
}

/// The package of a round, copied when that fails.
struct Kept<'a> {
    file: &'a Path,
    to: PathBuf,
}

impl Drop for Kept<'_> {
    fn drop(&mut self) {
        let _ = fs::copy(self.file, &self.to);
        eprintln!("kept as {}", self.to.display());
    }
}

/// Files that once took all of the memory, or minutes.
fn known() {
    let folder = std::env::temp_dir().join(format!("remapster2-known-{}", std::process::id()));
    let svg = |body: &str| format!("<svg xmlns='http://www.w3.org/2000/svg' width='64' height='64'>{body}</svg>");
    let groups = |n: usize| ["<g>", "</g>"].map(|tag| tag.repeat(n)).concat();
    // Each of its names is a table of its own. With 256 KB of it one file took 143 MB.
    let names = format!("x = [{}]", format!("{{{}a=1}},", "a.".repeat(74)).repeat(105));
    assert!((15 << 10..16 << 10).contains(&names.len()));
    let looks = ["", "minimap/", "fullmap/"].map(|place| {
        ["map", "map-dynamis", "map-shadowreign", "map-abyssea", "map-escha", "map-woe"]
            .map(|name| format!("moon/{place}{name}.toml"))
    });
    for (what, places, text) in [
        // With 3000 of them it was 3 GB.
        (
            "a group that shows itself",
            vec!["moon/icons/gear.svg".to_string()],
            svg(&format!("<g id='a'>{}<use href='#a'/></g>", "<g/>".repeat(300))),
        ),
        (
            "a rule with many ways",
            vec!["moon/icons/gear.svg".into()],
            svg(&format!("<style>x g g g{{fill:red}}</style>{}", groups(880))),
        ),
        ("a text with many names", looks.concat(), names),
    ] {
        prepare(&folder);
        let mut files = good();
        files.retain(|(name, _)| !places.contains(name));
        files.extend(places.into_iter().map(|place| (place, text.clone().into_bytes())));
        fs::write(folder.join("themes/a.zip"), zip::write(&files)).unwrap();
        let before = NOW.load(Relaxed);
        MOST.store(before, Relaxed);
        let mut run = Run::new(&folder);
        run.go();
        run.draw();
        let most = MOST.load(Relaxed) - before;
        assert!(most < MEMORY, "{what}: {} MB", most >> 20);
        assert!(run.slowest < Duration::from_secs(5), "{what}: one step took {:?}", run.slowest);
    }
    let _ = fs::remove_dir_all(&folder);
}

/// One after the other, as the memory is counted for the whole program.
#[test]
fn no_package_does_harm() {
    // What the libraries give up on is caught, and that is all right.
    let told = std::panic::take_hook();
    std::panic::set_hook(Box::new(move |panic| {
        // Such as those of unsafe code, which end the program.
        if panic.location().is_some_and(|at| at.file().ends_with("fuzz.rs")) || !panic.to_string().contains(".rs:") {
            told(panic);
        }
        if std::env::var_os("ALL").is_some() {
            eprintln!("{panic}");
        }
    }));
    let run = || {
        known();
        // The zip itself. Its checksums stop nearly all of these, so contents are changed below before they are zipped.
        let whole = zip::write(&good());
        fuzz("zip", |chance, _| {
            let mut zip = whole.clone();
            if chance.below(20) == 0 {
                return zip; // so that there is something to lose
            }
            // The list at the end is where most can go wrong.
            let from = if chance.below(3) > 0 { zip.len().saturating_sub(2000) } else { 0 };
            let mut part = zip.split_off(from);
            change(chance, "", &mut part);
            zip.append(&mut part);
            zip
        });
        fuzz("contents", |chance, good| {
            let mut files = good.to_vec();
            for _ in 0..=chance.below(3) {
                let n = chance.below(files.len());
                let (name, data) = &mut files[n];
                change(chance, name, data);
            }
            zip::write(&files)
        });
    };
    std::thread::Builder::new()
        .stack_size(if cfg!(debug_assertions) { 4 * STACK } else { STACK })
        .spawn(run)
        .unwrap()
        .join()
        .unwrap();
}
