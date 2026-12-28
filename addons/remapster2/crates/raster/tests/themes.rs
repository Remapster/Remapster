//! Theme packages as they lie in the folder `themes`, zipped and not: which there are, what a widget wears, and what chat hears.
use rm_core::{
    draw::Pixels,
    map_look::{Looks, MapLook, MapTint, Sheet, Tone},
    parts::Shape,
    settings::{Choice, Settings},
    state::Name,
    theme::{Theme, Tint},
    widget::{PerWidget, Widget},
    work::{Art, ArtRequest, Done, Files, Keep, Wanted},
};
use rm_raster::{Folders, Worker, zip};
use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};
use std::{
    collections::BTreeSet,
    fs,
    io::Read,
    path::{Path, PathBuf},
    sync::Arc,
    time::Duration,
};

/// A folder for the settings and one for the themes, to write in.
struct Here(PathBuf);

impl Here {
    fn new(name: &str) -> Self {
        let here = Self(std::env::temp_dir().join(format!("remapster2-themes-{name}-{}", std::process::id())));
        let _ = fs::remove_dir_all(&here.0);
        fs::create_dir_all(here.0.join("settings")).unwrap();
        fs::create_dir_all(here.0.join("maps")).unwrap();
        let index = format!(r#"{{"format":{},"names":{{}},"zones":{{}}}}"#, rm_core::pack::FORMAT);
        fs::write(here.0.join("maps/index.json.zst"), compress_to_vec(index.as_bytes(), Fastest)).unwrap();
        here
    }

    fn start(&self) -> Run {
        let folder = |name: &str| self.0.join(name);
        let folders = Folders { maps: folder("maps"), themes: folder("themes"), settings: folder("settings") };
        let mut worker = Worker::new(folders);
        worker.look_every(Duration::ZERO);
        let wanted = Wanted { me: Name::new("Tester"), ..Default::default() };
        Run { worker, wanted, files: None, console: Vec::new() }
    }

    /// One that has chosen these: for the minimap and for the full map.
    fn wearing(&self, minimap: &str, fullmap: &str) -> Run {
        let mut run = self.start();
        assert_eq!(run.go().1, [""; 0]);
        run.choose(minimap, fullmap);
        run
    }

    fn write(&self, file: &str, data: impl AsRef<[u8]>) {
        let path = self.0.join("themes").join(file);
        fs::create_dir_all(path.parent().unwrap()).unwrap();
        fs::write(path, data).unwrap();
    }

    fn remove(&self, file: &str) {
        let path = self.0.join("themes").join(file);
        if path.is_dir() { fs::remove_dir_all(path).unwrap() } else { fs::remove_file(path).unwrap() }
    }

    /// Nobody can write into the folder, or everybody again. Windows writes into a folder that may only be read, so there a file is in
    /// its place.
    fn lock(&self, locked: bool) {
        let themes = self.0.join("themes");
        if cfg!(windows) {
            if locked {
                fs::write(themes, "").unwrap();
            } else {
                fs::remove_file(&themes).unwrap();
                fs::create_dir(themes).unwrap();
            }
            return;
        }
        fs::create_dir_all(&themes).unwrap();
        let mut may = fs::metadata(&themes).unwrap().permissions();
        may.set_readonly(locked);
        fs::set_permissions(&themes, may).unwrap();
    }

    fn is_there(&self, file: &str) -> bool {
        self.0.join("themes").join(file).exists()
    }

    /// A package with these files besides its package.toml.
    fn package(&self, name: &str, files: &[(&str, &str)]) {
        self.write(&format!("{name}/package.toml"), about(name, "1.0"));
        files.iter().for_each(|(file, text)| self.write(&format!("{name}/{file}"), text));
    }

    /// One of our examples, and what is in it.
    fn example(&self, name: &str) -> Vec<(String, Vec<u8>)> {
        let files = example(name);
        files.iter().for_each(|(file, data)| self.write(&format!("{name}/{file}"), data));
        files
    }
}

impl Drop for Here {
    fn drop(&mut self) {
        let _ = fs::remove_dir_all(&self.0);
    }
}

fn about(name: &str, version: &str) -> String {
    format!("name = \"{name}\"\nauthor = \"Me\"\nversion = \"{version}\"\nformat = 1\n")
}

fn example(name: &str) -> Vec<(String, Vec<u8>)> {
    files_in(&PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../tests/themes").join(name))
}

fn files_in(folder: &Path) -> Vec<(String, Vec<u8>)> {
    fn walk(folder: PathBuf, inside: &str, to: &mut Vec<(String, Vec<u8>)>) {
        for entry in fs::read_dir(folder).unwrap().flatten() {
            let name = format!("{inside}{}", entry.file_name().to_str().unwrap());
            if entry.path().is_dir() {
                walk(entry.path(), &format!("{name}/"), to);
            } else {
                to.push((name, fs::read(entry.path()).unwrap()));
            }
        }
    }
    let mut all = Vec::new();
    walk(folder.into(), "", &mut all);
    all.sort();
    all
}

fn zipped(files: &[(&str, &str)]) -> Vec<u8> {
    zip::write(&files.iter().map(|(name, text)| (name.to_string(), text.as_bytes().to_vec())).collect::<Vec<_>>())
}

struct Run {
    worker: Worker,
    wanted: Wanted,
    files: Option<Box<Files>>,
    /// What the console says.
    console: Vec<String>,
}

impl Run {
    /// Until nothing changes for a few looks. How often there were new ones, and what chat says.
    fn go(&mut self) -> (usize, Vec<String>) {
        let (mut quiet, mut new, mut said) = (0, 0, Vec::new());
        while quiet < 4 {
            match self.worker.step(&self.wanted, &mut Vec::new) {
                Some(Done::Files(files)) => {
                    new += 1;
                    self.files = Some(files);
                }
                Some(Done::Say(line)) => said.push(line),
                Some(Done::Console(line)) => self.console.push(line),
                Some(_) => {}
                None => quiet += 1,
            }
        }
        (new, said)
    }

    fn choose(&mut self, minimap: &str, fullmap: &str) {
        self.choose_all([minimap, fullmap, OURS]);
    }

    fn choose_all(&mut self, all: [&str; 3]) {
        let choice = |text: &str| {
            let (package, pack) = text.split_once('/').unwrap();
            Choice { package: Name::new(package), pack: Name::new(pack) }
        };
        let own = Settings { themes: PerWidget::new(|w| Some(choice(all[w as usize]))), ..Default::default() };
        let version = self.wanted.keep.version + 1;
        let read = self.files.as_ref().map_or([0; 2], |f| f.read);
        self.wanted.keep = Arc::new(Keep { version, who: self.wanted.me, own, read, ..Default::default() });
    }

    #[track_caller]
    fn says(&mut self, parts: &[&str]) -> usize {
        let (new, said) = self.go();
        assert_eq!(said.len(), parts.len(), "{said:#?}");
        assert!(said.iter().zip(parts).all(|(said, part)| said.contains(part)), "{said:#?}");
        assert_eq!(self.go().1, [""; 0], "told once");
        new
    }

    fn now(&self) -> &Files {
        self.files.as_deref().unwrap()
    }

    fn theme(&self, widget: Widget) -> &Theme {
        &self.now().worn[widget].theme
    }

    fn looks(&self, widget: Widget) -> &Looks {
        &self.now().worn[widget].looks
    }

    fn worn(&self) -> [String; 2] {
        Widget::MAPS.map(|w| self.now().worn[w].of.to_string())
    }

    /// All that can be chosen, but for those that are always there beside `paper`.
    fn packs(&self) -> Vec<String> {
        self.others().map(|p| format!("{}/{}", p.package.text(), p.name.text())).collect()
    }

    fn others(&self) -> impl Iterator<Item = &rm_core::work::Pack> {
        self.now()
            .packs
            .iter()
            .filter(|p| !["midnight", "blueprint", "dark-clean", "game"].contains(&p.package.as_str()))
    }

    /// Draws a picture as a widget has it.
    fn icon(&mut self, widget: Widget, name: &str) -> Pixels {
        self.drawn(widget, Art::Icon { name: name.into(), size: 32, on_map: false })
    }

    fn drawn(&mut self, widget: Widget, art: Art) -> Pixels {
        self.drawn_in(widget, art, Tone::Normal)
    }

    fn drawn_in(&mut self, widget: Widget, art: Art, tone: Tone) -> Pixels {
        let version = self.wanted.art[widget].version + 1;
        let (css, map_css) = (self.theme(widget).css(), self.theme(widget).map_css());
        let request = ArtRequest { version, widget, tone, css, map_css, items: vec![art], ..Default::default() };
        let other = self.wanted.art.clone();
        self.wanted.art = PerWidget::new(|w| if w == widget { Arc::new(request.clone()) } else { other[w].clone() });
        loop {
            if let Some(Done::Art { sheet, .. }) = self.worker.step(&self.wanted, &mut Vec::new) {
                return sheet;
            }
        }
    }
}

const MINI: Widget = Widget::Minimap;
const FULL: Widget = Widget::Fullmap;
const OURS: &str = "paper/paper";

/// A picture that is one colour, and a value in the same one.
fn square(colour: &str) -> String {
    format!(
        r#"<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 8 8"><rect width="8" height="8" fill="{colour}"/></svg>"#
    )
}

fn red(sheet: &Pixels) -> u8 {
    sheet.data[(16 * sheet.w as usize + 16) * 4 + 2]
}

/// The widget's folder in the pack, the pack, the same two of the base, and ours.
#[test]
fn a_value_a_picture_and_a_font_come_from_the_nearest_place() {
    let here = Here::new("nearest");
    // From the farthest, so that each one that comes has to win over all that are there.
    let places = ["below", "below/minimap", "above", "above/minimap"];
    here.package(
        "a",
        &[
            ("below/theme.toml", ""),
            ("below/minimap/theme.toml", ""),
            ("below/fullmap/theme.toml", ""),
            ("above/theme.toml", "base = \"below\"\n"),
            ("above/minimap/theme.toml", ""),
        ],
    );
    let mut run = here.wearing("a/above", "a/above");
    assert_eq!(run.go().1, [""; 0]);
    let ours = run.icon(MINI, "gear");
    assert_eq!(run.theme(MINI), &Theme::ours(MINI));
    let fonts = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../themes/paper/paper/fonts");
    let font = fs::read(fonts.join("UncialAntiqua-Regular.ttf")).unwrap();
    let letters = |run: &mut Run| {
        run.drawn(
            MINI,
            Art::Text {
                text: "gear".into(),
                size: 30.0,
                style: r##"font-family="Uncial Antiqua" fill="#fff""##.into(),
            },
        )
    };
    let before = letters(&mut run);
    for (n, place) in places.into_iter().enumerate() {
        let shade = 60 * (n as u8 + 1);
        let base = if place == "above" { "base = \"below\"\n" } else { "" };
        here.write(&format!("a/{place}/theme.toml"), format!("{base}[colours]\ngold = \"#{shade:02x}0000\"\n"));
        here.write(&format!("a/{place}/icons/Gear.svg"), square(&format!("#{shade:02x}0000")));
        // The same family with one thing changed that shows: how wide all letters are.
        here.write(&format!("a/{place}/fonts/f.ttf"), wider(&font, n as u16));
        assert_eq!(run.go().1, [""; 0]);
        assert_eq!(run.theme(MINI).colour(Tint::Gold).0[0], shade, "{place}");
        let drawn = run.icon(MINI, "gear");
        assert_eq!((red(&drawn), drawn == ours), (shade, false), "{place}");
        let now = letters(&mut run);
        assert!(now.w >= before.w && now != before, "{place}");
        // The other widget has only what is for both.
        let of_both = if n < 2 { 60 } else { 180 };
        assert_eq!(run.theme(FULL).colour(Tint::Gold).0[0], of_both);
        assert_eq!(red(&run.icon(FULL, "gear")), of_both);
    }
    // And back again, from the nearest.
    for (n, place) in places.into_iter().enumerate().skip(1).rev() {
        here.write(&format!("a/{place}/theme.toml"), if place == "above" { "base = \"below\"\n" } else { "" });
        here.remove(&format!("a/{place}/icons"));
        assert_eq!(run.go().1, [""; 0]);
        let shade = 60 * n as u8;
        assert_eq!((run.theme(MINI).colour(Tint::Gold).0[0], red(&run.icon(MINI, "gear"))), (shade, shade), "{place}");
    }
}

/// The map.toml of the widget, of the pack, and the same two of the base, each with the file of a tone over it.
#[test]
fn the_look_of_the_maps_comes_from_the_nearest_place() {
    let here = Here::new("map-look");
    let wall = |n: u8| format!("[colours]\nwall = \"#{n:02x}0000\"\n");
    here.package(
        "a",
        &[
            ("below/minimap/theme.toml", ""),
            ("below/fullmap/theme.toml", ""),
            ("above/theme.toml", "base = \"below\"\n"),
        ],
    );
    let mut run = here.wearing("a/above", "a/above");
    run.says(&[]);
    let walls = |run: &Run, widget, tone| run.looks(widget)[tone as usize].colour(MapTint::Wall).0[0];
    assert_eq!(run.looks(MINI), MapLook::all_ours());
    for (n, place) in ["below", "below/minimap", "above", "above/minimap"].into_iter().enumerate() {
        let n = 10 * (n as u8 + 1);
        here.write(&format!("a/{place}/map.toml"), wall(n));
        run.says(&[]);
        let of_both = if n < 30 { 10 } else { 30 };
        // One without a file for Dynamis looks the same there, and not as ours does.
        for tone in [Tone::Normal, Tone::Dynamis] {
            assert_eq!((walls(&run, MINI, tone), walls(&run, FULL, tone)), (n, of_both), "{place}");
        }
        assert_eq!(run.looks(MINI)[Tone::Dynamis as usize].sheet, Some(Sheet::Old(Tone::Normal)));
    }
    // The file of a tone goes over all that is for every zone, wherever it lies.
    here.write("a/below/map-dynamis.toml", wall(99));
    run.says(&[]);
    assert_eq!([Tone::Normal, Tone::Dynamis, Tone::Woe].map(|tone| walls(&run, MINI, tone)), [40, 99, 40]);
    let looks = run.looks(FULL);
    assert_eq!(looks[Tone::Dynamis as usize].sheet, Some(Sheet::Old(Tone::Dynamis)));
    assert_eq!(
        looks[Tone::Dynamis as usize].colour(MapTint::Water),
        MapLook::ours(Tone::Normal).colour(MapTint::Water)
    );
}

/// Without a map.toml of its own a theme has our looks, and what it says of Dynamis goes over ours of Dynamis.
#[test]
fn a_theme_can_change_only_the_maps_of_some_zones() {
    let here = Here::new("map-tone");
    here.package(
        "a",
        &[
            ("moon/map-dynamis.toml", "[show]\ntrees = false\n"),
            ("moon/minimap/theme.toml", ""),
            ("moon/fullmap/theme.toml", ""),
        ],
    );
    let mut run = here.wearing("a/moon", OURS);
    run.says(&[]);
    let mut wanted = MapLook::all_ours().clone();
    wanted[Tone::Dynamis as usize].show.trees = false;
    assert_eq!((run.looks(MINI), run.looks(FULL)), (&wanted, MapLook::all_ours()));
}

#[test]
fn chat_says_what_is_wrong_with_the_look_of_the_maps() {
    let here = Here::new("map-wrong");
    here.package(
        "a",
        &[
            ("moon/minimap/theme.toml", ""),
            ("moon/fullmap/theme.toml", ""),
            ("moon/map.toml", "[colours]\nwall = \"#ff0000\"\n"),
        ],
    );
    let mut run = here.wearing("a/moon", "a/moon");
    run.says(&[]);
    // What was right stays until it is right again.
    for (text, says) in [
        ("[colours]\nwall = \"red\"\n", "map.toml, line 2: "),
        ("[colours]\nwalls = \"#ff0000\"\n", "map.toml, line 2: "),
        ("[colours]\nwall = \"#ff000080\"\n", "without a strength"),
        ("[show]\nwalls = false\n", "map.toml, line 2: "),
        ("[shading]\nstrength = 2\n", "map.toml, line 2: "),
        ("[colours\n", "map.toml, line 1: "),
    ] {
        here.write("a/moon/map.toml", text);
        run.says(&[says]);
        assert_eq!(run.looks(MINI)[0].colour(MapTint::Wall).0[0], 0xFF, "{text}");
        here.write("a/moon/map.toml", "[colours]\nwall = \"#ff0000\"\n");
        run.says(&["right again"]);
    }
    here.write("a/moon/theme.toml", "[colours]\npaper = \"#ff0000\"\n");
    run.says(&["theme.toml, line 2: \"paper\" is a colour of the maps. Write it below [colours] in a file map.toml"]);
    here.write("a/moon/theme.toml", "");
    run.says(&["right again"]);
    here.write("a/moon/map-dynamics.toml", "");
    run.says(&["knows no zones for this file. Its name can be one of these: map.toml, map-shadowreign.toml"]);
}

const STARS: &[u8] = include_bytes!("../../../themes/midnight/midnight/pictures/stars.jpg");
const MIST: &[u8] = include_bytes!("../../../themes/midnight/midnight/pictures/mist.jpg");

/// The name of what lies over the maps, and how large its file is.
fn sheet(run: &Run, widget: Widget, tone: Tone) -> (String, usize) {
    match &run.looks(widget)[tone as usize].sheet {
        None => (String::new(), 0),
        Some(Sheet::Old(tone)) => (tone.name().into(), 0),
        Some(Sheet::Own(own)) => (own.name.clone(), own.data.len()),
    }
}

#[test]
fn a_picture_lies_over_the_maps_or_nothing_or_the_old_paper() {
    let here = Here::new("background");
    here.package(
        "a",
        &[
            ("below/minimap/theme.toml", ""),
            ("below/fullmap/theme.toml", ""),
            ("below/map.toml", "[background]\npicture = \"Stars.jpg\"\n"),
            ("below/map-dynamis.toml", "[background]\npicture = false\n"),
            ("below/map-escha.toml", "[background]\npicture = true\n"),
            ("below/map-woe.toml", "[show]\ntrees = false\n"),
            ("above/theme.toml", "base = \"below\"\n"),
        ],
    );
    here.write("a/below/pictures/stars.JPG", STARS);
    let mut run = here.wearing("a/above", "a/below");
    run.says(&[]);
    let stars = ("stars.jpg".to_string(), STARS.len());
    for widget in Widget::MAPS {
        let all = Tone::ALL.map(|(_, tone)| sheet(&run, widget, tone));
        let none = (String::new(), 0);
        assert_eq!(all, [stars.clone(), stars.clone(), stars.clone(), none, ("escha".into(), 0), stars.clone()]);
    }
    // It is in memory once.
    let data = |run: &Run, widget| match &run.looks(widget)[0].sheet {
        Some(Sheet::Own(own)) => own.data.clone(),
        _ => panic!(),
    };
    assert!(Arc::ptr_eq(&data(&run, MINI), &data(&run, FULL)));
    // One of the same name that is nearer goes before it.
    here.write("a/above/minimap/pictures/stars.jpg", MIST);
    run.says(&[]);
    assert_eq!((sheet(&run, MINI, Tone::Normal).1, sheet(&run, FULL, Tone::Normal).1), (MIST.len(), STARS.len()));
    run.wanted.zip = (1, Name::new("a"));
    let (_, said) = run.go();
    assert!(said[0].contains("a-1.0.zip is there now. Nothing is wrong with it, and you can share it."), "{said:?}");
    assert!(said.iter().any(|line| line.contains("stars.jpg") && line.contains("paper = \"#")), "{said:?}");
}

/// Those for a kind of zone go over all others, and a marker can have a plate and another size.
#[test]
fn markers_have_a_plate_a_size_and_other_pictures_in_some_zones() {
    let here = Here::new("markers");
    let markers = "[markers]\nscale = 1.5\nplate = \"Coin\"\nplate-size = 1.5\n";
    here.package(
        "a",
        &[
            ("below/theme.toml", markers),
            ("below/minimap/theme.toml", ""),
            ("below/icons/homepoint-1.svg", &square("#640000")),
            ("below/icons/coin.svg", &square("#320000")),
            ("below/icons-dynamis/homepoint-1.svg", &square("#960000")),
            ("above/theme.toml", "base = \"below\"\n"),
            ("above/icons/homepoint-1.svg", &square("#c80000")),
        ],
    );
    let mut run = here.wearing("a/above", "paper/paper");
    run.says(&[]);
    let theme = run.theme(MINI).markers.clone();
    assert_eq!((theme.size.scale, theme.size.plate, theme.plate.as_str()), (1.5, 1.5, "Coin"));
    let tones = |run: &Run, w| Tone::ALL.map(|(_, tone)| run.now().worn[w].drawn_in(tone));
    let mut some = [Tone::Normal; Tone::ALL.len()];
    assert_eq!(tones(&run, FULL), some);
    some[Tone::Dynamis as usize] = Tone::Dynamis;
    assert_eq!(tones(&run, MINI), some);
    // The plate is half as large again, so 20 pixels have 5 on each side.
    let mark = |plate| Art::Marker { name: "homepoint-1".into(), size: 20, whole: true, scale: 1.5, plate };
    let plate = Some(("Coin".to_string(), 1.5));
    let at = |sheet: &Pixels, x: u32| sheet.data[((15 * sheet.w + x) * 4 + 2) as usize];
    let mut drawn = |plate, tone| {
        let sheet = run.drawn_in(MINI, mark(plate), tone);
        [2, 7, 28].map(|x| at(&sheet, x))
    };
    assert_eq!(drawn(plate.clone(), Tone::Normal), [0x32, 0xc8, 0x32]);
    assert_eq!(drawn(plate, Tone::Dynamis), [0x32, 0x96, 0x32]);
    assert_eq!(drawn(None, Tone::Escha), [0xc8, 0xc8, 0]);
    run.wanted.zip = (1, Name::new("a"));
    let (_, said) = run.go();
    assert!(said[0].ends_with("Nothing is wrong with it, and you can share it."), "{said:?}");

    // A folder that no zones have is named once, however much is in it.
    for name in ["homepoint-1", "homepoint-2", "homepoint-3"] {
        here.write(&format!("a/above/icons-dynamics/{name}.svg"), square("#ffffff"));
    }
    run.says(&["The map knows no zones for this folder. Its name can be one of these: icons, icons-shadowreign"]);
}

/// The compass sees the file of all, but not the pictures of the two maps, and it has no use for them.
#[test]
fn a_picture_can_be_in_the_folders_of_the_two_maps() {
    let here = Here::new("background-of-each");
    let map = "[background]\npicture = \"stars.jpg\"\n";
    here.package("a", &[("moon/theme.toml", ""), ("moon/compass/theme.toml", ""), ("moon/map.toml", map)]);
    for (folder, file) in [("minimap", STARS), ("fullmap", MIST)] {
        here.write(&format!("a/moon/{folder}/theme.toml"), "");
        here.write(&format!("a/moon/{folder}/pictures/stars.jpg"), file);
    }
    here.write("a/moon/map-escha.toml", "[colours]\npaper = \"#ffffff\"\n");
    let mut run = here.wearing("a/moon", "a/moon");
    run.choose_all(["a/moon"; 3]);
    run.says(&[]);
    assert_eq!([MINI, FULL].map(|w| sheet(&run, w, Tone::Normal).1), [STARS.len(), MIST.len()]);
    run.wanted.zip = (1, Name::new("a"));
    let (_, said) = run.go();
    assert!(said[0].contains("Nothing is wrong with it"), "{said:?}");
    // One line for each picture, as they have different middle colours.
    assert_eq!(said.iter().filter(|line| line.contains("The maps of \"moon\" give the picture stars.jpg")).count(), 2);
}

/// The picture that shows and the red of the walls.
fn look_of_minimap(run: &Run) -> (usize, u8) {
    (sheet(run, MINI, Tone::Normal).1, run.looks(MINI)[0].colour(MapTint::Wall).0[0])
}

/// The compass has no use for the picture, so it finds no mistake. The file is not good for the maps because of that.
#[test]
fn a_mistake_in_the_maps_stays_one_when_the_compass_has_the_pack_too() {
    for compass in [false, true] {
        let here = Here::new(&format!("background-compass-{compass}"));
        let map =
            |wall: &str, name: &str| format!("[colours]\nwall = \"#{wall}0000\"\n[background]\npicture = \"{name}\"\n");
        here.package("a", &[("moon/theme.toml", ""), ("moon/map.toml", &map("11", "stars.jpg"))]);
        for widget in ["minimap", "fullmap", "compass"] {
            here.write(&format!("a/moon/{widget}/theme.toml"), "");
        }
        here.write("a/moon/pictures/stars.jpg", STARS);
        let mut run = here.wearing("a/moon", "a/moon");
        if compass {
            run.choose_all(["a/moon"; 3]);
        }
        run.says(&[]);
        assert_eq!(look_of_minimap(&run), (STARS.len(), 0x11));
        here.write("a/moon/map.toml", map("22", "sters.jpg"));
        run.says(&["map.toml, line 4: There is no picture \"sters.jpg\""]);
        assert_eq!(look_of_minimap(&run), (STARS.len(), 0x11));
        // Any other file of the theme: all is put together again.
        here.write("a/moon/icons/gear.svg", square("#320000"));
        run.says(&[]);
        assert_eq!(look_of_minimap(&run), (STARS.len(), 0x11), "compass: {compass}");
        here.write("a/moon/map.toml", map("33", "stars.jpg"));
        run.says(&["map.toml is right again"]);
        assert_eq!(look_of_minimap(&run), (STARS.len(), 0x33));
        // One that is gone is gone.
        here.remove("a/moon/pictures/stars.jpg");
        run.says(&["There is no picture \"stars.jpg\""]);
        assert_eq!(look_of_minimap(&run).0, 0);
    }
}

/// And not for one map because the other one has the picture.
#[test]
fn a_mistake_in_one_map_stays_one_when_the_other_has_the_picture() {
    let here = Here::new("background-of-one");
    let map =
        |wall: &str, name: &str| format!("[colours]\nwall = \"#{wall}0000\"\n[background]\npicture = \"{name}\"\n");
    let files = [("moon/minimap/theme.toml", ""), ("moon/fullmap/theme.toml", "")];
    here.package("a", &[&files[..], &[("moon/map.toml", &map("11", "stars.jpg"))]].concat());
    here.write("a/moon/pictures/stars.jpg", STARS);
    here.write("a/moon/fullmap/pictures/mist.jpg", MIST);
    let mut run = here.wearing("a/moon", "a/moon");
    run.says(&[]);
    here.write("a/moon/map.toml", map("22", "mist.jpg"));
    run.says(&["map.toml, line 4: There is no picture \"mist.jpg\""]);
    here.write("a/moon/icons/gear.svg", square("#320000"));
    run.says(&[]);
    assert_eq!(look_of_minimap(&run), (STARS.len(), 0x11));
    assert_eq!(sheet(&run, FULL, Tone::Normal), ("mist.jpg".into(), MIST.len()));
}

#[test]
fn chat_says_what_is_wrong_with_a_background() {
    let here = Here::new("background-wrong");
    let map = "[background]\npicture = \"stars.jpg\"\n";
    here.package("a", &[("moon/minimap/theme.toml", ""), ("moon/fullmap/theme.toml", ""), ("moon/map.toml", map)]);
    let mut run = here.wearing("a/moon", "a/moon");
    run.says(&["map.toml, line 2: There is no picture \"stars.jpg\" in the folder pictures"]);
    assert_eq!(sheet(&run, MINI, Tone::Normal), (String::new(), 0));
    // Another size, which the head of the file says: nothing is unpacked.
    let mut small = STARS.to_vec();
    let at = small.windows(2).position(|two| two[0] == 0xFF && (0xC0..0xC3).contains(&two[1])).unwrap() + 5;
    small[at] = 0x40;
    let long = [STARS, &vec![0; 3 << 20]].concat();
    for (file, says) in [
        (
            &small[..],
            "moon/pictures/stars.jpg: The map needs a JPEG of exactly 1024 by 1024 pixels here, and cannot use this file: it has 1024 by 16384",
        ),
        (&STARS[..200], "stars.jpg: The map needs a JPEG"),
        (b"\x89PNG", "it is no JPEG, or damaged"),
        (&long, "more than 2048 KB"),
    ] {
        here.write("a/moon/pictures/stars.jpg", file);
        let (_, said) = run.go();
        assert!(said.iter().any(|line| line.contains(says)), "{said:?}");
        assert_eq!(sheet(&run, MINI, Tone::Normal), (String::new(), 0));
    }
    here.write("a/moon/pictures/stars.jpg", STARS);
    run.says(&["right again"]);
    assert_eq!(sheet(&run, FULL, Tone::Dynamis), ("stars.jpg".into(), STARS.len()));
    // What was right stays, as with every other file.
    here.write("a/moon/pictures/stars.jpg", &small);
    run.says(&["1024 by 16384"]);
    assert_eq!(sheet(&run, MINI, Tone::Normal).1, STARS.len());
    here.write("a/moon/pictures/stars.jpg", STARS);
    run.says(&["right again"]);
    here.write("a/moon/pictures/moon.jpg", MIST);
    run.says(&[]);
    run.wanted.zip = (1, Name::new("a"));
    let (_, said) = run.go();
    assert!(said[0].contains("But the map uses no") && said[0].contains("pictures/moon.jpg"), "{said:?}");
}

/// A zip is made also of what nobody can read, and whoever made it hears of that.
#[test]
fn a_zip_comes_with_a_word_on_what_is_hard_to_see() {
    let here = Here::new("hard");
    here.package(
        "a",
        &[
            ("moon/minimap/theme.toml", ""),
            ("moon/fullmap/theme.toml", ""),
            ("moon/map.toml", "[colours]\nwall = \"#f1daa4\"\n"),
        ],
    );
    here.package("b", &[("moon/map.toml", "[colours]\nfloor = \"#808080\"\nground = \"#808080\"\npaper = \"#808080\"\nwall = \"#818181\"\nname = \"#828282\"\n"),
        ("moon/minimap/theme.toml", ""), ("moon/fullmap/theme.toml", ""), ("moon/theme.toml", "[colours]\nring = \"#808080\"\n")]);
    let mut run = here.start();
    run.says(&[]);
    run.wanted.zip = (1, Name::new("a"));
    run.says(&[
        "themes/a-1.0.zip is there now",
        "the walls on the floor of the",
        "the walls on the paper",
        "the walls on the ground",
    ]);
    run.wanted.zip = (2, Name::new("b"));
    run.says(&[
        "themes/b-1.0.zip is there now",
        "Hard to see",
        "Hard to see",
        "Hard to see",
        "Hard to see",
        "Hard to see",
        "2 more like these",
    ]);
    // Whoever wears it hears nothing.
    run.choose("a/moon", "b/moon");
    run.says(&[]);
}

/// All that we ship is there after the first start, can be worn by each widget, and nothing on its maps is hard to see.
#[test]
fn our_packages_are_there_to_choose() {
    let here = Here::new("shipped");
    let ours = ["paper", "midnight", "blueprint", "dark-clean", "game"];
    let source = |name: &str| Path::new(env!("CARGO_MANIFEST_DIR")).join("../../themes").join(name);
    let zip = |name: &str| fs::read(source(&format!("{name}.zip"))).unwrap();
    let there = |name: &str| fs::read(here.0.join(format!("themes/{name}.zip"))).ok();
    let mut run = here.start();
    run.says(&[]);
    for name in ours {
        assert!(there(name) == Some(zip(name)), "{name}");
        let of = format!("{name}/{name}");
        run.choose_all([&of; 3]);
        run.says(&[]);
        let worn = Widget::ALL.map(|widget| run.files.as_ref().unwrap().worn[widget].of.to_string());
        assert_eq!(worn, [&of; 3].map(String::from), "{name}");
        let looks: BTreeSet<_> = run.looks(MINI).iter().map(|look| look.colour(MapTint::Paper).0).collect();
        assert_eq!(looks.len(), Tone::ALL.len(), "{name}: each kind of zone has its own paper");
    }
    assert_eq!(run.console, [""; 0]);
    // What the player changed stays, one that is gone comes back, and a package of theirs with the name is left alone.
    here.write(
        "midnight.zip",
        zipped(&[("package.toml", &about("midnight", "2")), ("midnight/minimap/theme.toml", "")]),
    );
    here.remove("blueprint.zip");
    here.remove("dark-clean.zip");
    let all = ["minimap", "fullmap", "compass"].map(|widget| format!("dark-clean/{widget}/theme.toml"));
    here.package("dark-clean", &all.each_ref().map(|file| (file.as_str(), "")));
    here.start().says(&[]);
    assert!(there("midnight").is_some_and(|mine| mine != zip("midnight")));
    assert!(there("blueprint") == Some(zip("blueprint")) && there("dark-clean").is_none());

    // As somebody has it who makes a zip of the folder that they copied from data/themes.
    let here = Here::new("shipped-zip");
    for (n, name) in ours[1..].iter().enumerate() {
        for (file, data) in files_in(&source(name)) {
            here.write(&format!("{name}/{file}"), data);
        }
        let mut run = here.start();
        run.says(&[]);
        run.wanted.zip = (n as u32 + 1, Name::new(name));
        // The stars of midnight are red in Abyssea on purpose, and chat has a word on that.
        let (_, said) = run.go();
        assert!(said[0].ends_with("Nothing is wrong with it, and you can share it."), "{said:?}");
        assert!(
            said[1..].iter().all(|line| name == &"midnight" && line.contains("the colour of their paper")),
            "{said:?}"
        );
        here.remove(&format!("{name}-1.0.zip"));
    }
}

/// `game` takes the look that the windows of the game have, and its first one when nobody knows. Players only see the one theme.
#[test]
fn the_theme_game_follows_the_windows_of_the_game() {
    let here = Here::new("game");
    let mut run = here.start();
    run.choose_all(["game/game", "game/game", OURS]);
    run.says(&[]);
    let packs = run.now().packs.iter().filter(|pack| pack.package.as_str() == "game");
    assert_eq!(packs.map(|pack| pack.name.text()).collect::<Vec<_>>(), ["game"]);
    for (window, look) in [(0, 1), (3, 3), (1, 1), (2, 2), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 1)] {
        run.wanted.game_window = window;
        run.says(&[]);
        assert_eq!(run.worn(), ["game/game"; 2]);
        for widget in Widget::MAPS {
            assert_eq!(run.theme(widget).game.window, look as f32, "{window}");
            assert_eq!(
                run.theme(widget).place.shape == Shape::Square,
                widget == MINI,
                "{window}: what all have together"
            );
            assert!(run.looks(widget).iter().eq(MapLook::all_ours()), "{window}: the maps are those of our theme");
        }
        assert_eq!(run.theme(Widget::Compass).game.window, 0.0, "the player chose another one for it");
    }
    // A theme for all is one for the compass too, and it goes with the windows as well.
    run.choose_all(["game/game"; 3]);
    for (window, look) in [(6, 6), (0, 1), (7, 7)] {
        run.wanted.game_window = window;
        run.says(&[]);
        let theme = run.theme(Widget::Compass);
        assert_eq!((theme.game.window, theme.text.font.as_str()), (look as f32, "Liberation Sans"), "{window}");
    }
}

/// A font whose letters are all this much farther apart.
fn wider(font: &[u8], more: u16) -> Vec<u8> {
    let mut font = font.to_vec();
    let table = |font: &[u8], name: &[u8; 4]| {
        let entry = font[12..].chunks(16).find(|entry| entry[..4] == *name).unwrap();
        let of = |n: usize| u32::from_be_bytes(entry[n..n + 4].try_into().unwrap()) as usize;
        (of(8), of(12))
    };
    let (start, _) = table(&font, b"hmtx");
    let (head, _) = table(&font, b"hhea");
    let many = u16::from_be_bytes([font[head + 34], font[head + 35]]) as usize;
    for n in 0..many {
        let at = start + 4 * n;
        let width = u16::from_be_bytes([font[at], font[at + 1]]) + 300 * (more + 1);
        font[at..at + 2].copy_from_slice(&width.to_be_bytes());
    }
    font
}

#[test]
fn our_examples_work_zipped_and_not() {
    let here = Here::new("examples");
    let (moonlight, lantern) = (here.example("moonlight"), here.example("lantern"));
    let look = |run: &mut Run| {
        assert_eq!(run.go().1, [""; 0]);
        assert_eq!(run.packs(), [OURS, "lantern/lantern", "moonlight/moonlight", "moonlight/moonlight-square"]);
        let has: Vec<_> = run.others().map(|p| Widget::ALL.map(|w| p.has[w])).collect();
        assert_eq!(has, [[true; 3], [true, false, false], [true; 3], [true; 3]]);
        let mut seen = Vec::new();
        for (minimap, fullmap) in [
            ("moonlight/moonlight", "moonlight/moonlight"),
            ("moonlight/moonlight-square", "paper/paper"),
            ("lantern/lantern", "moonlight/moonlight-square"),
        ] {
            run.choose(minimap, fullmap);
            assert_eq!(run.go().1, [""; 0]);
            assert_eq!(
                run.worn(),
                [minimap, fullmap].map(|name| {
                    let (package, pack) = name.split_once('/').unwrap();
                    Choice { package: Name::new(package), pack: Name::new(pack) }.to_string()
                })
            );
            seen.push((Widget::ALL.map(|w| run.theme(w).clone()), Widget::ALL.map(|w| run.icon(w, "arrow"))));
        }
        // The compass of the moon, also through the base, and ours beside the other themes of the moon.
        assert!(seen.iter().all(|s| s.0[2] == Theme::ours(Widget::Compass)));
        for pack in ["moonlight/moonlight", "moonlight/moonlight-square"] {
            run.choose_all([OURS, OURS, pack]);
            assert_eq!((run.go().1, run.worn()), (vec![], [OURS; 2].map(String::from)));
            let theme = run.theme(Widget::Compass).clone();
            assert!(theme.place.width == 960.0 && theme.colour(Tint::Gold) == seen[0].0[0].colour(Tint::Gold));
            assert!(run.icon(Widget::Compass, "compass") != run.icon(MINI, "compass"));
        }
        // Both packs of the moon have one arrow, from the base; the lantern has ours.
        assert!(seen[0].1[0] == seen[1].1[0] && seen[0].1[0] == seen[2].1[1] && seen[1].1[1] != seen[0].1[1]);
        seen
    };
    let mut run = here.start();
    let unpacked = look(&mut run);
    here.remove("moonlight");
    here.remove("lantern");
    for (name, files) in [("moonlight", moonlight), ("lantern", lantern)] {
        // As the zip of a folder has it.
        let files: Vec<_> = files.into_iter().map(|(file, data)| (format!("{name}/{file}"), data)).collect();
        here.write(&format!("{name}-1.0.zip"), zip::write(&files));
    }
    assert!(look(&mut here.start()) == unpacked);
    // Without a restart too.
    assert!(look(&mut run) == unpacked);
}

/// Two packages can have packs with the same name. Of two packages with the same name one counts.
#[test]
fn packages_and_their_names() {
    let here = Here::new("names");
    here.package("a", &[("moon/theme.toml", "[sizes]\ndots = 12\n"), ("moon/minimap/theme.toml", "")]);
    here.write(
        "b.zip",
        zipped(&[
            ("package.toml", &about("b", "1")),
            ("moon/theme.toml", "[sizes]\ndots = 13\n"),
            ("moon/minimap/theme.toml", ""),
        ]),
    );
    let mut run = here.wearing("a/moon", OURS);
    assert_eq!(run.go().1, [""; 0]);
    assert_eq!((run.packs(), run.theme(MINI).sizes.dots), (vec![OURS.into(), "a/moon".into(), "b/moon".into()], 12.0));
    run.choose("b/moon", OURS);
    run.go();
    assert_eq!(run.theme(MINI).sizes.dots, 13.0);
    // The newest file, and chat says so.
    let old = fs::File::options().write(true).open(here.0.join("themes/b.zip")).unwrap();
    old.set_modified(std::time::SystemTime::now() - Duration::from_secs(100)).unwrap();
    here.write(
        "a-new.zip",
        zipped(&[
            ("package.toml", &about("B", "2")),
            ("moon/theme.toml", "[sizes]\ndots = 14\n"),
            ("moon/minimap/theme.toml", ""),
        ]),
    );
    run.says(&["themes/a-new.zip and themes/b.zip are packages with the same name. themes/a-new.zip is the one"]);
    assert_eq!(run.theme(MINI).sizes.dots, 14.0);
    // A folder before any zip, without a word when it is not older: somebody works on it.
    here.write("own/package.toml", about("b", "2"));
    here.write("own/moon/minimap/theme.toml", "[sizes]\ndots = 15\n");
    run.says(&[]);
    assert_eq!((run.theme(MINI).sizes.dots, run.packs().len()), (15.0, 3));
    here.remove("own");
    run.says(&["themes/a-new.zip is the one"]);
    assert_eq!(run.theme(MINI).sizes.dots, 14.0);
}

#[test]
fn what_is_gone_comes_back() {
    let here = Here::new("gone");
    let data = zipped(&[("package.toml", &about("a", "1")), ("moon/minimap/theme.toml", "[sizes]\nnorth = 40\n")]);
    here.write("a.zip", &data);
    let mut run = here.wearing("a/moon", OURS);
    run.says(&[]);
    assert_eq!(run.theme(MINI).sizes.north, 40.0);
    here.remove("a.zip");
    run.says(&["There is no theme \"a/moon\""]);
    assert_eq!((run.worn()[0].as_str(), run.packs().len()), ("paper/paper", 1));
    assert_eq!(run.theme(MINI), &Theme::ours(MINI));
    here.write("a.zip", &data);
    run.says(&[]);
    assert_eq!(run.theme(MINI).sizes.north, 40.0);
    // One that is damaged now: what was read of it stays, and chat says why.
    here.write("a.zip", &data[..data.len() / 2]);
    run.says(&["themes/a.zip: The map cannot use this zip"]);
    assert_eq!(run.theme(MINI).sizes.north, 40.0);
    // Not at the next start, as nothing was read of it.
    let mut again = here.start();
    again.says(&["cannot use this zip"]);
    assert_eq!(again.theme(MINI), &Theme::ours(MINI));
    here.write("a.zip", &data);
    assert_eq!(run.go().1.len(), 1, "it is right again");
    // Another one in its place at once: nobody hears of anything.
    here.remove("a.zip");
    assert!(run.worker.step(&run.wanted, &mut Vec::new).is_none_or(|d| matches!(d, Done::More)));
    here.write("a.zip", &data);
    run.says(&[]);
    // For a widget that the pack does not have.
    run.choose("a/moon", "a/moon");
    run.says(&["cannot use the theme \"a/moon\" for every widget"]);
    assert_eq!(run.worn(), ["a/moon", "paper/paper"]);
}

#[test]
fn a_mistake_changes_nothing_and_is_told_once() {
    let here = Here::new("mistakes");
    let good = "[colours]\ngold = \"#102030\"\n[sizes]\ndots = 12\n";
    here.package("a", &[("moon/theme.toml", good), ("moon/minimap/icons/gear.svg", &square("#500000"))]);
    let mut run = here.wearing("a/moon", OURS);
    run.says(&[]);
    let before = run.theme(MINI).clone();
    here.write("a/moon/theme.toml", good.replace("dots = 12", "dots = 12\ndotts = 3\nedge = \"x\""));
    run.says(&["themes/a/moon/theme.toml, line 5:"]);
    assert_eq!(run.theme(MINI), &before);
    here.write("a/moon/theme.toml", good);
    run.says(&["themes/a/moon/theme.toml is right again."]);
    here.write("a/moon/minimap/icons/gear.svg", "<svg");
    run.says(&["themes/a/moon/minimap/icons/gear.svg, line 1:"]);
    assert_eq!(red(&run.icon(MINI, "gear")), 0x50);
    here.write("a/moon/minimap/icons/gear.svg", square("#600000"));
    run.says(&["right again"]);
    assert_eq!(red(&run.icon(MINI, "gear")), 0x60);
    // Nobody hides the dots of others, neither with a picture nor with a colour.
    here.write("a/moon/icons/dot-player.svg", square("none"));
    run.says(&["dot-player.svg, line 1: Nobody can see this dot"]);
    assert!(run.icon(MINI, "dot-player").data.iter().any(|b| *b != 0));
    here.remove("a/moon/icons");
    run.says(&[]);
    here.write("a/moon/theme.toml", "[colours]\nplayer = \"#ffffff10\"\n");
    run.says(&["themes/a/moon/theme.toml, line 2:"]);
    // With a wrong base nobody can choose the pack, but who wears it keeps it.
    here.write("a/moon/theme.toml", good);
    run.says(&["right again"]);
    here.write("a/moon/theme.toml", format!("base = \"mos\"\n{good}"));
    run.says(&["themes/a/moon/theme.toml, line 1: \"base\" is \"mos\""]);
    assert_eq!((run.worn(), run.theme(MINI)), (["a/moon".into(), OURS.into()], &before));
    here.write("a/moon/theme.toml", "base = 3");
    run.says(&["themes/a/moon/theme.toml, line 1:"]);
    assert_eq!(run.theme(MINI), &before);
    here.write("a/moon/theme.toml", good);
    run.says(&["right again"]);
    // One that nobody can take apart changes nothing either, in the pack and in the folder of a widget.
    for file in ["a/moon/theme.toml", "a/moon/minimap/theme.toml"] {
        here.write(file, "[sizes]\ndots = \"");
        run.says(&["theme.toml, line 2: A text needs a quote"]);
        assert_eq!((run.worn()[0].as_str(), run.theme(MINI)), ("a/moon", &before), "{file}");
        here.write(file, if file.contains("minimap") { "" } else { good });
        run.says(&["right again"]);
    }
    // At the start what is right in it counts.
    here.write("a/moon/theme.toml", "[sizes]\ndots = 12\ndotts = 3\n");
    let mut again = here.start();
    again.says(&["line 3"]);
    assert_eq!(again.theme(MINI).sizes.dots, 12.0);
}

/// The chosen theme, then `paper` of the player's folder, then the one in memory. What a theme leaves out comes from the one in
/// memory, whatever the player made of theirs.
#[test]
fn what_stands_in_for_a_theme() {
    let here = Here::new("stands-in");
    assert_eq!(here.start().go().1, [""; 0]);
    let written = fs::read(here.0.join("themes/paper.zip")).unwrap();
    assert!(written == fs::read(concat!(env!("CARGO_MANIFEST_DIR"), "/../../themes/paper.zip")).unwrap());

    // The player's own, with one other value, and moss with another one.
    let mine = |files: &[(&str, &str)]| {
        let mut all = vec![("package.toml", "name = \"paper\"\nauthor = \"Me\"\nversion = \"1.0\"\nformat = 1\n")];
        all.extend(files);
        zipped(&all)
    };
    let own = mine(&[
        ("paper/theme.toml", "[sizes]\ndots = 15\n"),
        ("paper/minimap/theme.toml", ""),
        ("paper/fullmap/theme.toml", ""),
    ]);
    here.write("paper.zip", &own);
    here.package("moss", &[("moss/theme.toml", "[sizes]\narrow = 41\n"), ("moss/minimap/theme.toml", "")]);
    let sizes = |run: &Run, widget| (run.theme(widget).sizes.dots, run.theme(widget).sizes.arrow);
    let mut run = here.start();
    run.go();
    run.choose("moss/moss", OURS);
    run.says(&[]);
    assert_eq!((sizes(&run, MINI), sizes(&run, FULL)), ((11.0, 41.0), (15.0, 30.0)));
    assert_eq!(
        run.console,
        [
            "The map cannot use the theme \"paper/paper\": themes/paper.zip is not for every widget that was to have it.",
            "The one that is inside the addon stands in for it. Move themes/paper.zip to another folder and reload the addon to get a good one."
        ]
    );
    // A theme that cannot be read at the start: the player's paper has its place.
    for (file, text, reason) in [
        ("moss/moss/theme.toml", "[sizes]\narrow = \"", "themes/moss/moss/theme.toml, line 2: A text needs a quote"),
        ("moss/package.toml", "name = 3", "themes/moss/package.toml, line 1:"),
    ] {
        let good = fs::read(here.0.join("themes").join(file)).unwrap();
        here.write(file, text);
        let mut run = here.start();
        let said = run.go().1;
        assert_eq!((run.worn()[0].as_str(), sizes(&run, MINI)), (OURS, (15.0, 30.0)), "{file}");
        assert_eq!(said.iter().filter(|line| line.contains("moss")).count(), 1, "one short line: {said:?}");
        let told = run.console.iter().filter(|line| line.contains("\"moss/moss\"") && line.contains(reason)).count();
        assert_eq!(told, 1, "{:?}", run.console);
        here.write(file, good);
    }
    // And when that one is damaged as well, the one in memory. The file stays, whatever is in it.
    here.write("moss/moss/theme.toml", "[sizes]\narrow = \"");
    here.write("paper.zip", &own[..own.len() / 2]);
    let mut run = here.start();
    let said = run.go().1;
    assert_eq!((run.worn()[0].as_str(), run.theme(MINI)), (OURS, &Theme::ours(MINI)));
    assert!(run.console.len() == 3 && run.console[1].contains("themes/paper.zip: The map cannot use this zip"));
    assert_eq!(said.iter().filter(|line| line.contains("paper.zip")).count(), 1, "{said:?}");
    assert!(fs::read(here.0.join("themes/paper.zip")).unwrap() == own[..own.len() / 2]);
    // Each line has the fault of its own package only.
    here.write("moss/package.toml", "name = ");
    let mut run = here.start();
    run.go();
    let both = |line: &&String| line.contains("package.toml") && line.contains("paper.zip");
    assert!(run.console.len() == 3 && !run.console.iter().any(|line| both(&line)), "{:?}", run.console);
    // Deleted: the map goes on, and the next start brings the first one back.
    here.remove("paper.zip");
    here.remove("moss");
    run.choose(OURS, OURS);
    run.go();
    assert_eq!(run.theme(FULL), &Theme::ours(FULL));
    let mut run = here.start();
    assert_eq!((run.go().1, run.console.len()), (vec![], 0));
    assert!(fs::read(here.0.join("themes/paper.zip")).unwrap() == written);
}

/// A folder in which nobody can write: the map has its look, and only the console says something.
#[test]
fn a_folder_that_cannot_be_written() {
    let here = Here::new("read-only");
    here.lock(true);
    let mut run = here.start();
    let said = run.go().1;
    here.lock(false);
    assert_eq!((said, run.theme(MINI)), (vec![], &Theme::ours(MINI)));
    assert!(run.console.len() == 1 && run.console[0].contains("cannot write the file paper.zip"), "{:?}", run.console);
}

/// Another program held the folder for a moment only: nobody hears of it, and the package is there.
#[test]
fn a_folder_that_can_be_written_a_moment_later() {
    let here = Here::new("moment");
    here.lock(true);
    let mut run = here.start();
    // Each step has a look of its own here, and so one try.
    assert!((0..4).all(|_| !matches!(run.worker.step(&run.wanted, &mut Vec::new), Some(Done::Console(_)))));
    here.lock(false);
    assert!(!here.is_there("paper.zip"));
    assert_eq!((run.go().1, run.console.len()), (vec![], 0));
    assert!(here.is_there("paper.zip"));
}

/// The player works on a folder `paper`, with our zip beside it, and saves half of it. What they see stays, whether they chose it
/// or it stands in for a theme that is gone.
#[test]
fn a_paper_that_breaks_stays_worn() {
    let here = Here::new("breaks");
    assert_eq!(here.start().go().1, [""; 0]);
    let own = [
        ("paper/theme.toml", "[sizes]\ndots = 15\n"),
        ("paper/minimap/theme.toml", ""),
        ("paper/fullmap/theme.toml", ""),
        ("paper/compass/theme.toml", ""),
    ];
    here.package("paper", &own);
    here.package("moss", &[("moss/minimap/theme.toml", "[sizes]\narrow = 41\n")]);
    let mut run = here.wearing("moss/moss", OURS);
    run.says(&[]);
    here.remove("moss");
    run.says(&["There is no theme \"moss/moss\""]);
    let dots = |run: &Run| [MINI, FULL].map(|widget| run.theme(widget).sizes.dots);
    assert_eq!(dots(&run), [15.0; 2]);
    for (file, half) in [("paper/package.toml", "name = "), ("paper/paper/theme.toml", "[sizes]\ndots = \"")] {
        let good = fs::read(here.0.join("themes").join(file)).unwrap();
        here.write(file, half);
        run.go();
        assert_eq!(dots(&run), [15.0; 2], "{file}");
        here.write(file, good);
        run.go();
        assert_eq!(dots(&run), [15.0; 2], "{file}");
    }
}

/// The zip is ours and good, but the player's folder goes before it, and nobody can read that one at the start.
#[test]
fn a_folder_of_the_player_that_cannot_be_read() {
    let here = Here::new("folder");
    here.write("paper/package.toml", "name = ");
    let mut run = here.start();
    run.go();
    assert_eq!(run.theme(MINI), &Theme::ours(MINI));
    assert!(!here.is_there("paper.zip"));
    assert!(
        run.console.iter().any(|line| line.contains("Give the folder themes/paper another name")),
        "{:?}",
        run.console
    );
}

/// One package is held by another program. The other widget gets its new theme all the same.
#[cfg(unix)]
#[test]
fn a_held_package_stops_no_other() {
    use std::os::unix::fs::PermissionsExt;
    let here = Here::new("held");
    let one = |name: &str, dots: u32| {
        let theme = format!("[sizes]\ndots = {dots}\n");
        zipped(&[
            ("package.toml", &about(name, "1")),
            ("moon/theme.toml", &theme),
            ("moon/minimap/theme.toml", ""),
            ("moon/fullmap/theme.toml", ""),
        ])
    };
    here.write("a.zip", one("a", 14));
    here.write("b.zip", one("b", 16));
    let mut run = here.wearing("a/moon", OURS);
    run.says(&[]);
    let a = here.0.join("themes/a.zip");
    fs::set_permissions(&a, fs::Permissions::from_mode(0o0)).unwrap();
    run.choose("a/moon", "b/moon");
    // Each look tries the held one again, and here each step has one, so this never comes to rest.
    for _ in 0..50 {
        if let Some(Done::Files(files)) = run.worker.step(&run.wanted, &mut Vec::new) {
            run.files = Some(files);
        }
    }
    assert_eq!([MINI, FULL].map(|widget| run.theme(widget).sizes.dots), [14.0, 16.0]);
}

/// Of a friend, with the name of ours and older than ours.
#[test]
fn another_package_can_be_called_paper() {
    let here = Here::new("friend");
    let friend =
        zipped(&[("package.toml", &about("paper", "0.9")), ("paper/fullmap/theme.toml", "[sizes]\ndots = 16\n")]);
    here.write("paper-0.9.zip", &friend);
    here.start().go();
    assert!(!here.is_there("paper.zip"));
    here.remove("paper-0.9.zip");
    here.start().go();
    here.write("paper-0.9.zip", &friend);
    let old = std::time::SystemTime::now() - Duration::from_secs(1000);
    let file = fs::File::options().write(true).open(here.0.join("themes/paper-0.9.zip")).unwrap();
    file.set_modified(old).unwrap();
    let mut run = here.start();
    let said = run.go().1;
    assert_eq!(run.theme(FULL).sizes.dots, 16.0);
    // Everybody has ours, so only the console tells which one counts.
    assert!(!said.iter().any(|line| line.contains("same name")), "{said:?}");
    assert!(
        run.console.iter().any(|line| line.contains("themes/paper-0.9.zip is the one that counts")),
        "{:?}",
        run.console
    );
}

/// Each with one thing that is wrong, and what chat says of it. None of them can be chosen.
#[test]
fn packs_that_cannot_be_chosen() {
    let long = "x".repeat(17 << 10);
    let many: Vec<_> = (0..17).map(|n| (format!("p{n}/minimap/theme.toml"), String::new())).collect();
    let many: Vec<_> = many.iter().map(|(file, text)| (file.as_str(), text.as_str())).collect();
    let pictures: Vec<_> = (0..25).map(|n| format!("moon/pictures/{n}.jpg")).collect();
    let mut pictures: Vec<_> = pictures.iter().map(|file| (file.as_str(), "")).collect();
    pictures.push(("moon/minimap/theme.toml", ""));
    let cases: &[(&[(&str, &str)], &str)] = &[
        (
            &[("moon/theme.toml", "base = \"sun\""), ("moon/minimap/theme.toml", "")],
            "theme.toml, line 1: \"base\" is \"sun\", and this package has no such pack",
        ),
        (
            &[("a/theme.toml", "base = \"b\""), ("b/theme.toml", "base = \"c\""), ("c/minimap/theme.toml", "")],
            "which has a base itself",
        ),
        (&[("a/theme.toml", "base = \"a\""), ("a/minimap/theme.toml", "")], "which has a base itself"),
        (&[("moon/theme.toml", "base = 3"), ("moon/minimap/theme.toml", "")], "theme.toml, line 1:"),
        (&[("minimap/theme.toml", "")], "belongs into the folder of a pack"),
        (&[("theme.toml", "")], "one folder further down"),
        (&[("moon/theme.toml", "")], "no folder minimap, fullmap or compass"),
        (&[("m\u{f6}nd/minimap/theme.toml", "")], "needs another name"),
        (&[("moon/theme.toml", &long), ("moon/minimap/theme.toml", "")], "more than 16 KB"),
        (&[], "There is no theme pack in it"),
        (&many, "more than 16 theme packs"),
        (&pictures, "more than 24 files in its folders pictures"),
    ];
    std::thread::scope(|s| {
        for (n, (files, says)) in cases.iter().enumerate() {
            s.spawn(move || {
                let here = Here::new(&format!("bad{n}"));
                here.package("a", files);
                let mut run = here.start();
                let (_, said) = run.go();
                assert!(said.iter().any(|line| line.contains(says)), "{says}: {said:#?}");
                assert_eq!(run.go().1, [""; 0]);
                let broken = |p: &String| p.starts_with("a/") && !["a/b", "a/c"].contains(&p.as_str());
                assert!(!run.packs().iter().any(broken), "{says}: {:?}", run.packs());
            });
        }
        for (n, (text, says)) in [
            ("", "There is no \"name\" in it"),
            ("name = \"a\"\nauthor = \"b\"\nversion = \"1\"\nformat = 2\n", "newer version"),
            ("name = \"a/b\"\nauthor = \"b\"\nversion = \"1\"\nformat = 1\n", "line 1"),
            ("name = \"a\"\nauthor = \"b\"\nversion = \"../1\"\nformat = 1\n", "line 3"),
        ]
        .into_iter()
        .enumerate()
        {
            s.spawn(move || {
                let here = Here::new(&format!("about{n}"));
                here.write("a/package.toml", text);
                here.write("a/moon/minimap/theme.toml", "");
                let mut run = here.start();
                let (_, said) = run.go();
                assert!(said.len() == 1 && said[0].contains(says), "{says}: {said:?}");
                assert_eq!(run.packs(), [OURS]);
            });
        }
    });
}

/// Whatever lies in the folder besides packages, and links in one.
#[test]
fn what_else_lies_there() {
    let here = Here::new("else");
    here.write("readme.txt", "x");
    here.write(".hidden/package.toml", "x");
    here.write("a/package.toml", about("a", "1"));
    here.write("a/__MACOSX/moon/._theme.toml", "x");
    here.write("a/moon/minimap/theme.toml", "");
    here.write("a/moon/preview.png", "no picture, and not looked at");
    here.write("a/moon/minimap/Thumbs.db", "x");
    #[cfg(unix)]
    {
        here.write("../secret/theme.toml", "[sizes]\nnorth = 50\n");
        fs::create_dir_all(here.0.join("themes/a/moon/icons")).unwrap();
        std::os::unix::fs::symlink(here.0.join("secret/theme.toml"), here.0.join("themes/a/moon/theme.toml")).unwrap();
        std::os::unix::fs::symlink(here.0.join("themes"), here.0.join("themes/a/loop")).unwrap();
    }
    let mut run = here.wearing("a/moon", OURS);
    run.says(&[]);
    assert_eq!((run.packs().len(), run.theme(MINI).sizes.north), (2, Theme::ours(MINI).sizes.north));
    // Nothing there is damaged, however often it is looked at.
    here.write("empty.zip", "");
    run.says(&["themes/empty.zip: The map cannot use this zip"]);
    fs::create_dir_all(here.0.join("themes/just a folder")).unwrap();
    run.says(&["themes/just a folder: There is no package.toml in it"]);
}

#[test]
fn a_package_cannot_fill_the_chat_or_the_memory() {
    let here = Here::new("harm");
    here.write("a/package.toml", about("a", "1"));
    here.write("a/moon/minimap/theme.toml", "\u{1e}\u{2}Write to Xyz \u{202e}= \"\n");
    let mut run = here.start();
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("Write to Xyz  ="), "{said:?}");
    here.write("a/moon/minimap/theme.toml", "");
    run.choose("a/moon", OURS);
    run.says(&["right again"]);
    (0..50).for_each(|n| here.write(&format!("a/moon/minimap/icons/dot-{n}.svg"), "<"));
    let (_, said) = run.go();
    assert_eq!(said.len(), 6, "{said:#?}");
    assert!(said[5].starts_with("45 more files"), "{said:#?}");
    // Each file alone would do.
    for n in 0..4 {
        here.write(&format!("b/moon/fonts/{n}.ttf"), "");
        let file = fs::OpenOptions::new().write(true).open(here.0.join(format!("themes/b/moon/fonts/{n}.ttf")));
        file.unwrap().set_len(4 << 20).unwrap();
    }
    here.write("b/package.toml", about("b", "1"));
    run.says(&["more than 12 MB"]);
}

/// A font with the same face so many times.
fn many_faces(font: &[u8], count: u8) -> Vec<u8> {
    let (mut font, start) = (font.to_vec(), 12 + 4 * u32::from(count));
    let tables = usize::from(font[5]);
    for entry in font[12..].chunks_mut(16).take(tables) {
        let at = u32::from_be_bytes([entry[8], entry[9], entry[10], entry[11]]) + start;
        entry[8..12].copy_from_slice(&at.to_be_bytes());
    }
    let starts = start.to_be_bytes().repeat(count.into());
    [&b"ttcf\0\x01\0\0\0\0\0"[..], &[count], &starts, &font].concat()
}

#[test]
fn a_font_that_would_hold_up_the_map_is_left_out_and_chat_names_it() {
    let here = Here::new("slow-fonts");
    here.example("moonlight");
    let mut run = here.wearing("moonlight/moonlight", OURS);
    run.says(&[]);
    // One face of it was drawn for minutes.
    let mut slow = Vec::new();
    let packed = &include_bytes!("../../../tests/slow-letters.ttc.zst")[..];
    ruzstd::decoding::StreamingDecoder::new(packed).unwrap().read_to_end(&mut slow).unwrap();
    slow[11] = 1;
    here.write("moonlight/moonlight/fonts/slow.ttc", &slow);
    run.says(&["themes/moonlight/moonlight/fonts/slow.ttc: The letters of this font take too long to draw."]);
    here.remove("moonlight/moonlight/fonts/slow.ttc");
    run.go();
    // Each of these is a good one, and all together they have 240 faces. Without some of them there is room for the others.
    let ours =
        PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../themes/paper/paper/fonts/UncialAntiqua-Regular.ttf");
    let faces = many_faces(&fs::read(ours).unwrap(), 8);
    let name = |n: usize| format!("moonlight/moonlight/fonts/{n:02}.ttc");
    (0..30).for_each(|n| here.write(&name(n), &faces));
    let (_, said) = run.go();
    assert!(!said.is_empty() && said[0].contains("take too long together"), "{said:#?}");
    (0..20).for_each(|n| here.remove(&name(n)));
    let (_, said) = run.go();
    assert!(!said.iter().any(|line| line.contains("too long")), "{said:#?}");
    here.write("moonlight/moonlight/theme.toml", "[text]\nfont = \"Uncial Antiqua\"\n");
    assert_eq!(run.go().1, [""; 0]);
    assert_eq!(run.theme(MINI).text.font, "Uncial Antiqua");
}

#[test]
fn a_zip_is_made_of_a_folder_that_has_no_mistake() {
    let here = Here::new("zip");
    here.example("moonlight");
    here.write("moonlight/README.txt", "Made at night.");
    here.write("moonlight/\u{130}.txt", "Longer in small letters than in large ones.");
    here.write("moonlight/.git/config", "secret");
    here.write("moonlight/notes.docx", "secret");
    let mut run = here.start();
    run.says(&[]);
    let zip = |run: &mut Run, name: &str| {
        run.wanted.zip = (run.wanted.zip.0 + 1, Name::new(name));
        let (_, said) = run.go();
        assert_eq!(said.len(), 1, "{said:?}");
        said[0].clone()
    };
    assert!(zip(&mut run, "sun").contains("There can be: moonlight."));
    // Also in a pack that nobody wears.
    let bad = "moonlight/moonlight-square/minimap/theme.toml";
    let good = fs::read_to_string(here.0.join("themes").join(bad)).unwrap();
    here.write(bad, "[place]\nshape = \"star\"\n");
    let said = zip(&mut run, "moonlight");
    assert!(said.starts_with("There is no zip yet.") && said.contains("minimap/theme.toml, line 2"), "{said}");
    assert!(!here.is_there("moonlight-1.0.zip"));
    here.write(bad, good);
    assert!(zip(&mut run, "Moonlight").contains("themes/moonlight-1.0.zip is there now"));
    // It says what nobody will ever see.
    let more = |files: &[&str]| {
        let there = Here::new("zip3");
        there.package("a", &[("moon/minimap/theme.toml", "[border]\npicture = \"Ring\"\n")]);
        for name in
            ["moon/icons/ring.svg", "moon/icons/Gear.svg", "moon/readme.txt", "moon/preview.png"].iter().chain(files)
        {
            there.write(&format!("a/{name}"), square("#500000"));
        }
        let mut run = there.start();
        run.says(&[]);
        zip(&mut run, "a")
    };
    assert!(more(&[]).ends_with("you can share it."), "{}", more(&[]));
    // The map had these once.
    assert!(more(&["moon/icons/floor.svg", "moon/icons/plus.svg"]).ends_with("you can share it."));
    assert!(more(&["moon/icons/geer.svg"]).contains("uses no themes/a/moon/icons/geer.svg."));
    let said = more(&["moon/icon/gear.svg", "moon/theme.toml.txt"]);
    assert!(said.contains("2 files in it") && said.contains("themes/a/moon/icon/gear.svg"), "{said}");
    let made = fs::read(here.0.join("themes/moonlight-1.0.zip")).unwrap();
    let names: Vec<_> = zip::Zip::open(made.clone()).unwrap().files.iter().map(|f| f.name.clone()).collect();
    assert!(names.contains(&"package.toml".into()) && names.contains(&"README.txt".into()), "{names:?}");
    assert!(!names.iter().any(|n| n.contains("git") || n.contains("docx")), "{names:?}");
    let said = zip(&mut run, "moonlight");
    assert!(said.contains("already, and nothing is written over it") && said.contains("higher version"), "{said}");
    assert!(fs::read(here.0.join("themes/moonlight-1.0.zip")).unwrap() == made);
    // Those who get it have the same.
    run.choose("moonlight/moonlight-square", "moonlight/moonlight");
    run.go();
    let (mine, worn) = (Widget::ALL.map(|w| run.theme(w).clone()), run.worn());
    let there = Here::new("zip2");
    there.write("moonlight-1.0.zip", made);
    let mut run = there.wearing("moonlight/moonlight-square", "moonlight/moonlight");
    run.says(&[]);
    assert!(run.worn() == worn && Widget::ALL.map(|w| run.theme(w).clone()) == mine);
}

/// The steps of GUIDE.md: each file in it is written as it is there, in the order of the guide.
#[test]
fn the_guide_says_what_is_there() {
    let guide = include_str!("../../../themes/GUIDE.md");
    let here = Here::new("guide");
    let mut run = here.start();
    run.says(&[]);
    // What stands between two of them, and each second one is a text for a file whose name was the last one before it.
    let (mut before, mut files) = (String::new(), Vec::new());
    for (n, part) in guide.split("```").enumerate() {
        if n % 2 == 0 {
            before = part.into();
        } else if let Some(text) = part.strip_prefix("toml\n").or(part.strip_prefix("svg\n")) {
            let is_file = |name: &&str| name.starts_with("moss/") && name.contains('.');
            let name = before.split('`').rfind(is_file).unwrap_or_else(|| panic!("a file has no name: {text}"));
            let text: String = text.lines().map(|l| format!("{}\n", l.trim())).collect();
            files.push((name.to_string(), text));
        }
    }
    let count = |end: &str| files.iter().filter(|(name, _)| name.ends_with(end)).count();
    assert_eq!((files.len(), count("package.toml"), count(".svg")), (15, 1, 1));
    here.write("moss/moss/pictures/bark.jpg", STARS);
    for (n, (name, text)) in files.iter().enumerate() {
        // This one goes to the end of the file.
        let is_more = text.starts_with("[background]");
        let before = is_more.then(|| fs::read_to_string(here.0.join("themes").join(name)).unwrap());
        here.write(name, before.unwrap_or_default() + text);
        let is_green = |run: &Run, widget| run.theme(widget).colour(Tint::Arrow).0[..3] == [0x2f, 0x9e, 0x5b];
        // The smallest theme.
        if n == 1 {
            run.says(&[]);
            assert_eq!(run.packs(), [OURS, "moss/moss"]);
            run.choose("moss/moss", OURS);
            run.says(&[]);
            assert!(is_green(&run, MINI) && !is_green(&run, FULL));
        }
        if n == 3 {
            run.choose("moss/moss", "moss/moss");
        }
        if n > 3 {
            assert!(is_green(&run, MINI));
            run.says(&[]);
            assert_eq!(run.worn(), ["moss/moss"; 2], "{name}");
        }
        if is_more {
            assert_eq!(sheet(&run, FULL, Tone::Dynamis), ("bark.jpg".into(), STARS.len()));
        }
        if text.contains("[cone]") {
            let [cone, ours] = [run.theme(FULL).cone, run.theme(MINI).cone];
            assert!((cone.strength, cone.length, cone.edge) == (0.2, 60.0, 0.0) && ours == Theme::ours(MINI).cone);
        }
    }
    // The compass came later, so it is chosen then.
    run.choose_all(["moss/moss"; 3]);
    run.says(&[]);
    let compass = run.theme(Widget::Compass).clone();
    assert_eq!((compass.place.width, compass.bar.letters, compass.bar.quiet), (700.0, 19.0, 0.5));
    assert_eq!(compass.colour(Tint::Panel).0[..3], [0x1c, 0x2b, 0x21]);
    let green = [0x2f, 0x9e, 0x5b];
    assert_eq!(run.theme(FULL).colour(Tint::Arrow).0[..3], green);
    assert_eq!(run.theme(MINI).colour(Tint::Panel).0[..3], [0x1c, 0x2b, 0x21]);
    let gear = run.icon(FULL, "gear");
    assert_eq!(gear.data[(16 * gear.w as usize + 16) * 4..][..3], [0x5b, 0x9e, 0x2f]);
    let theme = run.theme(MINI);
    assert!(theme.place.size == 280.0 && theme.buttons != Theme::ours(MINI).buttons);
    run.choose("moss/moss-square", "moss/moss-square");
    run.says(&[]);
    assert_eq!(run.worn(), ["moss/moss-square"; 2]);
    assert_eq!(run.theme(FULL).colour(Tint::Arrow).0[..3], green);

    // What a mistake looks like.
    let theme = "moss/moss/theme.toml";
    let good = files.iter().rfind(|(name, _)| name == theme).unwrap().1.clone();
    here.write(theme, good.replace("\"#2f9e5b\"", "\"2f9e5b\""));
    let (_, said) = run.go();
    assert!(said.len() == 1 && guide.contains(&format!("> {}", said[0])), "{said:?}");
    here.write(theme, good);
    run.says(&["right again"]);

    run.wanted.zip = (1, Name::new("moss"));
    // The guide's paper is for a picture of bark, and here it is one of stars.
    run.says(&[
        "themes/moss-1.0.zip is there now",
        "The maps of \"moss\" give the picture bark.jpg the colour of their paper",
    ]);
}

/// As Notepad and PowerShell write them.
#[test]
fn a_text_can_begin_with_a_mark() {
    let here = Here::new("mark");
    here.write("a/package.toml", format!("\u{feff}{}", about("a", "1").replace('\n', "\r\n")));
    here.write("a/moon/minimap/theme.toml", "\u{feff}[sizes]\r\nnorth = 40\r\n");
    here.write("a/moon/theme.toml", "\u{feff}# x\r\n[sizes]\r\ndots = 12\r\n");
    let mut run = here.wearing("a/moon", OURS);
    run.says(&[]);
    assert_eq!((run.theme(MINI).sizes.north, run.theme(MINI).sizes.dots), (40.0, 12.0));
    let wide: Vec<u8> = "\u{feff}[sizes]\r\n".encode_utf16().flat_map(|c| c.to_le_bytes()).collect();
    here.write("a/moon/theme.toml", wide);
    run.says(&["theme.toml, line 1: This line cannot be read"]);
}

/// The same package as other programs zip it. `libarchive` is what macOS, Linux and new versions of Windows have. The one that is
/// like Finder's has its sizes behind the contents and a shadow of each file.
#[test]
fn zips_of_other_programs() {
    let here = Here::new("programs");
    let file = |name: &str| fs::read(format!("{}/tests/zips/{name}.zip", env!("CARGO_MANIFEST_DIR"))).unwrap();
    for name in ["7-zip", "7-zip-inside", "libarchive", "like-finder"] {
        here.write("moss.zip", file(name));
        let mut run = here.wearing("moss/moss", OURS);
        run.says(&[]);
        assert_eq!((run.theme(MINI).place.size, run.packs().len()), (280.0, 2), "{name}");
        assert_eq!(run.theme(MINI).colour(Tint::Arrow).0[..3], [0x2f, 0x9e, 0x5b], "{name}");
        let _ = fs::remove_dir_all(here.0.join("settings"));
    }
    here.remove("moss.zip");
    here.write("a.zip", file("lzma"));
    here.write("b.zip", file("password"));
    here.start().says(&["themes/a.zip: The map cannot use this zip: ", "themes/b.zip: The map cannot use this zip: "]);
}

/// It is drawn for each marker, so what is fine for one picture is too much there.
#[test]
fn a_heavy_plate_is_left_out() {
    let here = Here::new("heavy-plate");
    let heavy = format!(
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 8 8'><path fill='#f00' d='M0 0{}z'/></svg>",
        "L8 1 0 7 8 8".repeat(300)
    );
    let files = [("moon/minimap/theme.toml", ""), ("moon/fullmap/theme.toml", "")];
    here.package("a", &files);
    here.write("a/moon/icons/coin.svg", &heavy);
    here.write("a/moon/icons-dynamis/coin.svg", &heavy);
    let mut run = here.wearing("a/moon", "a/moon");
    run.says(&[]);
    here.write("a/moon/theme.toml", "[markers]\nplate = \"Coin\"\n");
    run.says(&["icons/coin.svg, line 1: This picture lies under every marker", "icons-dynamis/coin.svg, line 1: This"]);
    here.write("a/moon/theme.toml", "");
    run.says(&["coin.svg is right again", "coin.svg is right again"]);
}

#[test]
fn a_plate_can_have_any_name() {
    let here = Here::new("plate-name");
    let files = [
        ("moon/theme.toml", "[markers]\nplate = \"MÜNZE\"\n"),
        ("moon/minimap/theme.toml", ""),
        ("moon/fullmap/theme.toml", ""),
    ];
    here.package("a", &files);
    here.write("a/moon/icons/Münze.svg", square("#320000"));
    let mut run = here.wearing("a/moon", "a/moon");
    run.says(&[]);
    let mark = |plate: &str| Art::Marker {
        name: "homepoint-1".into(),
        size: 20,
        whole: true,
        scale: 1.0,
        plate: Some((plate.into(), 1.5)),
    };
    let (with, without) = (run.drawn(MINI, mark("MÜNZE")), run.drawn(MINI, mark("no\u{202e}gvs")));
    assert!(with.data[2] == 0x32 && with != without);
    run.says(&["needs a picture nogvs.svg in its folder icons"]);
}
