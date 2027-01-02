//! The whole look in a few pictures, compared with those in `looks/`: our theme and those of `tests/themes`, on maps that are
//! made up. After a change that is meant, look at the new ones and keep them:
//!
//! ```text
//! KEEP=1 cargo test -p rm-preview --test looks
//! ```
use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};
use std::{
    fs,
    path::{Path, PathBuf},
    process::Command,
};

#[path = "../../../tests/window.rs"]
mod window;

const HERE: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/tests/looks");
const THEMES: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../../tests/themes");
/// What goes with the look for tests: it is set in another way, and has some other words.
const SETTINGS: &str = "[themes]\nminimap = \"chalk/chalk\"\nfullmap = \"chalk/chalk\"\n[minimap]\nturns = false\nlocked = false\n\
    over-menus = true\n[zoom]\ncity = 4\nworld = 1.4\n[layers]\nminimap = [\"travel\", \"players\", \"party\"]\n";
const WORDS: &str = "settings = \"Einstellungen\"\ntravel = \"Reisen\"\ncentre-here = \"Hier zentrieren\"\n";

const INDEX: &str = r#"{ "format": 4, "names": { "1": "Old Town", "2": "The Fields" },
    "regions": [{ "name": "The Coast", "regions": [{ "name": "Harbours", "zones": [1, 2] }] }], "zones": { "1": { "type": "city",
    "maps": { "0": { "file": "1-0", "name": "Harbour", "scale": 0.5, "off_x": -256, "off_y": -256 } } } },
    "kinds": { "home": { "icon": "homepoint", "layer": "travel", "name": "Home Point", "anchor": [0.5, 0.7907] },
        "inn": { "icon": "itemshop", "layer": "shops", "name": "Inn" } } }"#;
const MAP: &str = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path fill='#edd08e' d='M0 0H512V512H0Z'/>\
    <path fill='#f4e0b0' stroke='#4a2a12' stroke-width='3' d='M120 150H230V210H300V130H400V360H250V300H120Z'/>\
    <path fill='#d9b25a' stroke='#4a2a12' stroke-width='2' d='M320 160H370V220H320Z'/></svg>";
/// One whose shapes have the names of their colours, as those in the pack: a wall and an arrow under the grid, trees, water, light and
/// shade, and a way out that has them in its colours.
const NAMED: &str = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><style>#grid{mix-blend-mode:multiply}</style>\
    <path class=\"fill-paper\" fill='#edd08e' d='M0 0H512V512H0Z'/><path class=\"fill-ground\" fill='#eac883' d='M120 130H400V360H120Z'/>\
    <path class=\"fill-ground_edge\" fill='#e3bd73' d='M120 130H400V145H120Z'/><path class=\"fill-road\" fill='#f5e1b1' d='M120 210H400V235H120Z'/>\
    <g class=\"shading\" style='mix-blend-mode:multiply'><path class=\"fill-white-shadow-20\" fill='#ded7d1' d='M320 145H400V360H320Z'/></g>\
    <path class=\"fill-ground-shadow-20\" fill='#ccaa72' d='M400 280H440V340H400Z'/>\
    <path class=\"fill-water stroke-water_edge\" fill='#8f8c62' fill-opacity='.5' stroke='#432206' stroke-width='2' d='M140 260H220V330H140Z'/>\
    <path class=\"fill-building stroke-wall\" fill='#e8c058' stroke='#432206' stroke-width='3' d='M250 160H300V200H250Z'/>\
    <g class=\"is-tree\"><path class=\"fill-paper\" fill='#edd08e' d='M250 340L275 280L300 340Z'/><path class=\"fill-tree\" fill='#805c2e' d='M257 336L275 290L293 336Z'/></g>\
    <path class=\"stroke-wall\" fill='none' stroke='#432206' stroke-width='3' d='M440 280H400V130H120V360H400V340H440'/>\
    <path class=\"fill-one_way stroke-one_way_edge\" fill='#9c2f2a' stroke='#fff3cf' d='M330 320V270H320L335 245L350 270H340V320Z'/>\
    <g id='grid' class=\"stroke-grid\" stroke='#d8d0bb' stroke-width='1.5'><path d='M0 170H512M0 305H512M190 0V512M335 0V512'/></g></svg>";
/// A bridge over water, which goes up in the middle, with the grid over both, and two lifts.
const PORT: &str = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path class=\"fill-water\" fill='#bcae76' d='M0 0H512V512H0Z'/>\
    <path class=\"fill-floor stroke-wall\" fill='#f5e1b1' stroke='#432206' stroke-width='1' d='M190 180H310V212H258V292H310V330H190V292H246V212H190Z'/>\
    <path class=\"stroke-grid\" stroke='#a4965f' stroke-width='1' d='M0 188H512M0 220H512M0 252H512M0 284H512M0 316H512M216 0V512M248 0V512M280 0V512'/></svg>";
const BRIDGE: &str = r#", "moving": [{ "door": "_1br", "move": "bridge", "at": [252, 252], "size": [13, 76], "under": [-1, 0], "arm": 60, "seconds": 5.1 },
    { "door": "@1la", "move": "lift", "at": [212, 196], "size": [16, 12], "turn": 0.3, "floors": [0] },
    { "door": "@1lb", "move": "lift", "at": [252, 228], "size": [10, 10], "turn": 0, "floors": [0], "round": true }], "ships": "airship" }"#;
/// On the same map a gate that the options close, and one that nobody knows.
const GATES: &str = r#", "moving": [{ "door": "_1ga", "move": "gate", "at": [252, 240], "size": [12, 3], "turn": 0, "seconds": 1 },
    { "door": "_1gb", "move": "gate", "at": [284, 196], "size": [30, 0.5], "turn": 1.9, "seconds": 1 }] }"#;
/// Gas: a large one and a small one that the options close, one that is not there now, and one that nobody knows.
const GASES: &str = r#", "moving": [{ "door": "_1sa", "move": "gas", "at": [252, 240], "size": [14, 8] },
    { "door": "_1sb", "move": "gas", "at": [232, 196], "size": [1, 0.2] },
    { "door": "_1sc", "move": "gas", "at": [252, 196], "size": [1, 0.2] },
    { "door": "_1sd", "move": "gas", "at": [272, 196], "size": [1, 0.2] }] }"#;
/// Rooms in two rows with a door between each and the next, clockwise from the left one at the top: the player is in the second.
const ROOMS: &str = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path class=\"fill-paper\" fill='#edd08e' d='M0 0H512V512H0Z'/>\
    <path class=\"fill-floor stroke-wall\" fill='#f5e1b1' stroke='#432206' stroke-width='2' d='M140 180H220V240H140ZM224 180H304V240H224ZM308 180H388V240H308Z\
    M140 244H220V304H140ZM224 244H304V304H224ZM308 244H388V304H308Z'/>\
    <path class=\"stroke-grid\" stroke='#d8d0bb' stroke-width='1' d='M0 188H512M0 220H512M0 252H512M0 284H512M0 316H512M152 0V512M184 0V512M216 0V512M248 0V512M280 0V512M312 0V512M344 0V512M376 0V512'/></svg>";
const AREAS: &str = r#""areas": { "count": 6, "parts": [
    { "of": [], "boxes": [[0, 0, 512, 177], [0, 307, 512, 205], [0, 177, 137, 130], [391, 177, 121, 130]] },
    { "of": [0], "boxes": [[137, 177, 85, 65]] }, { "of": [1], "boxes": [[222, 177, 84, 65]] }, { "of": [2], "boxes": [[306, 177, 85, 65]] },
    { "of": [3], "boxes": [[306, 242, 85, 65]] }, { "of": [4], "boxes": [[222, 242, 84, 65]] }, { "of": [5], "boxes": [[137, 242, 85, 65]] }],
    "doors": [{ "door": "_1ra", "at": [222, 210], "joins": [0, 1] }, { "door": "_1rb", "at": [306, 210], "joins": [1, 2] },
        { "door": "_1rc", "at": [348, 242], "joins": [2, 3] }, { "door": "_1rd", "at": [264, 242], "joins": [1, 4] },
        { "door": "_1re", "at": [180, 242], "joins": [0, 5] }] }, "#;
const ROOM_DOORS: &str = r#", "moving": [{ "door": "_1ra", "move": "gate", "at": [222, 210], "size": [8, 1], "turn": 1.5708, "seconds": 1 },
    { "door": "_1rb", "move": "gate", "at": [306, 210], "size": [8, 1], "turn": 1.5708, "seconds": 1 },
    { "door": "_1rc", "move": "gate", "at": [348, 242], "size": [8, 1], "turn": 0, "seconds": 1 },
    { "door": "_1rd", "move": "gate", "at": [264, 242], "size": [8, 1], "turn": 0, "seconds": 1 },
    { "door": "_1re", "move": "gate", "at": [180, 242], "size": [8, 1], "turn": 0, "seconds": 1 }] }"#;
const NAMES: &str = r##"{ "format": 4, "labels": [
        { "id": "a", "class": "rm-mt-exit", "anchor": "middle", "rotate": 0, "opacity": 1, "on_tint": false, "priority": 3,
          "style": { "font-size": "12px" }, "lines": [{ "text": "The Fields", "x": 80, "y": 230, "font-size": null }] },
        { "id": "b", "class": "rm-mt-area", "anchor": "start", "rotate": 0, "opacity": 1, "on_tint": false, "priority": 1,
          "style": { "font-size": "10px" }, "lines": [{ "text": "Lighthouse", "x": 420, "y": 180, "font-size": null }] }],
    "leaders": [{ "label": "b", "points": [[350, 190], [416, 177]], "colour": "#6e4523", "opacity": 1, "width": 0.6, "start": null }],
    "exits": [{ "label": "a", "kind": null, "x": 118, "y": 230, "zone": 2, "map": null }],
    "markers": [{ "kind": "home", "x": 200, "y": 180 }, { "kind": "inn", "x": 280, "y": 330 }] }"##;

/// The same maps in Dynamis, on an old paper of four flat fields.
const TONE: &str = r##""tones": { "1": "dynamis" }, "zones": { "1": {"##;
/// The same as a ship with two decks: what is different in its index. The preview stands on the lower one, at the height 0.
const DECKS: [(&str, &str); 2] = [
    (
        r#""0": { "file": "1-0", "name": "Harbour","#,
        r#""101": { "file": "1-101", "name": "Lower Deck", "scale": 0.5, "off_x": -256, "off_y": -256 },
            "0": { "file": "1-0", "name": "Main Deck","#,
    ),
    ("} } } },", r#"} }, "decks": [{ "map": 101, "x": [null, null], "n": [-99, 99], "h": [-1, 4] }] } },"#),
];
const SHEET: &[u8] = include_bytes!("../../../tests/paper.jpg.zst");

/// Each with what the preview tool gets. What begins with "old" has the tone, what begins with "test" the look for tests, and what
/// begins with "named" the map with the names of its colours. "bridge" has a bridge: after four seconds it is on its way up.
/// "gate" has gates, and those that begin with "gate-" are close enough for their colour.
const LOOKS: [(&str, &str); 46] = [
    ("bridge", "--turn you --close _1br,4"),
    ("bridge-full", "--full --close _1br,9"),
    ("bridge-dark", "--turn you --theme dark-clean/dark-clean --close _1br,9"),
    ("bridge-dark-full", "--full --theme dark-clean/dark-clean --close _1br,4"),
    // A ship at the edge of the round minimap, one that comes from outside the map, and one in other colours.
    ("bridge-ship", "--turn you --ship 100,30,300"),
    ("bridge-ship-dark", "--theme dark-clean/dark-clean --ship 20,-10,30"),
    ("bridge-ship-full", "--full --ship -20,60,75 --ship 490,-60,270"),
    // A lift that is there, and one that is up and on its way.
    ("bridge-lift", "--turn you --lift @1la,1,0 --lift @1lb,9,-1"),
    ("bridge-lift-full", "--full --lift @1la,9,0 --lift @1lb,1,1"),
    ("bridge-lift-blueprint", "--full --theme blueprint/blueprint --lift @1la,9,1 --lift @1lb,1,0"),
    ("bridge-ship-blueprint", "--full --theme blueprint/blueprint --ship 20,30,200"),
    ("gate", "--turn you --close _1ga,9"),
    ("gate-full", "--full --close _1ga,0.4"),
    ("gate-dark-full", "--full --theme dark-clean/dark-clean --close _1ga,0"),
    ("gas", "--turn you --close _1sa,9 --close _1sb,9 --free _1sc"),
    ("gas-full", "--full --close _1sa,9 --close _1sb,9 --free _1sc"),
    ("gas-dark-full", "--full --theme dark-clean/dark-clean --close _1sa,9 --close _1sb,9 --free _1sc"),
    // The door above the player is open, of the two behind it the right one is closed and the left one not known. An enemy is in the
    // room to the right, to which the player knows no way.
    ("rooms", "--turn you --free _1rd --shut _1rb"),
    ("rooms-fade", "--turn you --free _1rd --shut _1rb --do fade"),
    ("rooms-full", "--full --free _1rd --shut _1rb"),
    ("rooms-foe-full", "--full --free _1rd --shut _1rb --foe 190,-50"),
    ("rooms-dark-full", "--full --theme dark-clean/dark-clean --free _1rd --shut _1rb"),
    ("decks", "--full"),
    // The lists of the title. In the look for tests it is below the map, and they go up.
    ("decks-list", "--full --list map --mouse 230,55"),
    ("paper-full-list", "--full --list zone"),
    ("test-full-list", "--full --list region"),
    ("old-full", "--full --crowd 9 --eye 6,43"),
    ("paper", "--crowd 9 --mouse 100,100 --eye 6,43 --camera 300"),
    (
        "paper-square",
        "--do shape --do clock --do day --do weather --at 754 --weather 7 --crowd 9 --turn camera --camera 200 --eye 6,43 --do cone-from-you",
    ),
    ("paper-settings", "--settings"),
    ("paper-settings-full", "--settings --tab full"),
    ("paper-settings-minimap", "--settings --tab minimap"),
    ("paper-settings-compass", "--settings --tab compass"),
    ("paper-edit", "--edit"),
    ("paper-full", "--full --crowd 9 --menu 520,330 --eye 6,43"),
    (
        "paper-compass",
        "--do compass --do minimap --crowd 60 --camera 200 --watch Name11 --scan 3 --track 31 --mouse 665,16",
    ),
    ("test", "--at 754 --weather 12 --crowd 9 --eye 6,43"),
    ("test-full", "--full --crowd 9 --menu 520,330"),
    // What is written on ink: the name in the window of a pin, the seconds of the widescan, and the note at a marker.
    ("test-full-pin", "--full --pins 6 --pin-at 459,240 --type Meet"),
    ("named", "--full"),
    ("named-midnight", "--full --theme midnight/midnight"),
    ("named-blueprint", "--full --theme blueprint/blueprint"),
    // With a made-up window of the game, and without one.
    ("named-game", "--full --settings --theme game/game --game . --game-window 1"),
    ("named-game-2", "--full --settings --theme game/game --game . --game-window 2"),
    ("named-game-list", "--full --theme game/game --game . --game-window 1 --list zone"),
    ("test-full-notes", "--full --pins 6 --scan 0.2 --mouse 416,190"),
];

fn pixels(file: &Path) -> (u32, u32, Vec<u8>) {
    let file = fs::File::open(file).unwrap_or_else(|e| panic!("{}: {e}", file.display()));
    let mut reader = png::Decoder::new(std::io::BufReader::new(file)).read_info().unwrap();
    let mut data = vec![0; reader.output_buffer_size().unwrap()];
    let about = reader.next_frame(&mut data).unwrap();
    (about.width, about.height, data)
}

fn copy(from: &Path, to: &Path) {
    fs::create_dir_all(to).unwrap();
    for entry in fs::read_dir(from).unwrap().flatten() {
        let (path, to) = (entry.path(), to.join(entry.file_name()));
        if path.is_dir() { copy(&path, &to) } else { _ = fs::copy(path, to).unwrap() }
    }
}

#[test]
fn the_looks_are_as_they_were() {
    let folder = PathBuf::from(env!("CARGO_TARGET_TMPDIR")).join("looks");
    let _ = fs::remove_dir_all(&folder);
    let old = INDEX.replace(r#""zones": { "1": {"#, TONE);
    // As the maps of Dynamis are in the pack: on the ground of their paper.
    let brown = MAP.replacen("#edd08e", "#b99e80", 1);
    let ship = DECKS.into_iter().fold(INDEX.to_string(), |index, (from, to)| index.replace(from, to));
    let [bridge, gates, gases, doors] =
        [BRIDGE, GATES, GASES, ROOM_DOORS].map(|moving| NAMES.replace(" }] }", &format!(" }}]{moving}")));
    for (pack, index, map, data) in [
        ("pack", INDEX, MAP, NAMES),
        ("old", &old, &brown, NAMES),
        ("named", INDEX, NAMED, NAMES),
        ("decks", &ship, MAP, NAMES),
        ("bridge", INDEX, PORT, &bridge),
        ("gate", INDEX, PORT, &gates),
        ("gas", INDEX, PORT, &gases),
        ("rooms", &INDEX.replace(r#""scale""#, &format!(r#"{AREAS}"scale""#)), ROOMS, &doors),
    ] {
        fs::create_dir_all(folder.join(pack)).unwrap();
        let files =
            [("index.json", index), ("1-0.svg", map), ("1-0.json", data), ("1-101.svg", map), ("1-101.json", data)];
        for (name, text) in files {
            fs::write(folder.join(pack).join(format!("{name}.zst")), compress_to_vec(text.as_bytes(), Fastest))
                .unwrap();
        }
    }
    fs::write(folder.join("old/paper-dynamis.jpg.zst"), SHEET).unwrap();
    fs::create_dir_all(folder.join("ROM/0")).unwrap();
    fs::write(folder.join("ROM/0/14.DAT"), window::file()).unwrap();
    let mut wrong = Vec::new();
    std::thread::scope(|s| {
        let all = LOOKS.map(|(name, options)| {
            let folder = &folder;
            s.spawn(move || {
                let new = folder.join(format!("{name}.png"));
                // Each has its own player: one writes a pin after a second, and another would show it.
                let player = folder.join(format!("player-{name}"));
                fs::create_dir_all(player.join("settings")).unwrap();
                fs::write(player.join("settings/default.toml"), SETTINGS).unwrap();
                fs::write(player.join("settings/my-words.toml"), WORDS).unwrap();
                copy(&Path::new(THEMES).join("chalk"), &player.join("themes/chalk")); // the map writes its own themes beside it
                let mut tool = Command::new(env!("CARGO_BIN_EXE_rm-preview"));
                tool.current_dir(folder); // where it leaves its own theme
                let pack = ["old", "named", "decks", "bridge", "gate", "gas", "rooms"]
                    .into_iter()
                    .find(|pack| name.starts_with(pack))
                    .unwrap_or("pack");
                let place =
                    if name.starts_with("gate-") { "1-0 -10 10 20 4 1920x1080" } else { "1-0 -10 10 20 0 960x540" };
                tool.arg(folder.join(pack)).args(place.split(' ')).arg(&new);
                if options.contains("--theme ") || name.starts_with("test") {
                    tool.arg("--themes").arg(player.join("themes"));
                }
                if name.starts_with("test") {
                    tool.arg("--player").arg(player.join("settings"));
                }
                let done = tool.args(options.split(' ')).output().unwrap();
                let said = String::from_utf8_lossy(&done.stderr);
                // The small pack here has the old paper of one tone only.
                let fine = |line: &str| {
                    line.starts_with("The paper \"default\" of the maps is flat")
                        || name == "named-game-2" && line.starts_with("The windows of the game cannot be read")
                };
                assert!(done.status.success() && said.lines().all(|l| l.is_empty() || fine(l)), "{name}: {said}");
                let kept = Path::new(HERE).join(format!("{name}.png"));
                if std::env::var_os("KEEP").is_some() {
                    fs::create_dir_all(HERE).unwrap();
                    fs::copy(&new, kept).unwrap();
                    return None;
                }
                let ((w, h, a), (w2, h2, b)) = (pixels(&kept), pixels(&new));
                // Another processor may round a colour the other way.
                let other =
                    a.chunks(4).zip(b.chunks(4)).filter(|(a, b)| a.iter().zip(*b).any(|(a, b)| a.abs_diff(*b) > 12));
                let other = if (w, h) == (w2, h2) { other.count() } else { usize::MAX };
                (other > 20).then(|| format!("{other} pixels are others than in {name}.png: see {}", new.display()))
            })
        });
        wrong.extend(all.into_iter().filter_map(|t| t.join().unwrap()));
    });
    assert!(wrong.is_empty(), "{}", wrong.join("\n"));
}
