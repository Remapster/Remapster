//! The whole look in a few pictures, compared with those in `looks/`: our theme and the one of `tests/themes/chalk`, on a map that is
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

const HERE: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/tests/looks");
const CHALK: &str = concat!(env!("CARGO_MANIFEST_DIR"), "/../../tests/themes/chalk");
/// What goes with the look for tests: it is set in another way, and has some other words.
const SETTINGS: &str = "[themes]\nminimap = \"chalk/chalk\"\nfullmap = \"chalk/chalk\"\n[minimap]\nturns = false\nlocked = false\n\
    over-menus = true\n[zoom]\ncity = 4\nworld = 1.4\n[layers]\nminimap = [\"travel\", \"players\", \"party\"]\n";
const WORDS: &str = "settings = \"Einstellungen\"\ntravel = \"Reisen\"\ncentre-here = \"Hier zentrieren\"\n";

const INDEX: &str = r#"{ "format": 4, "names": { "1": "Old Town", "2": "The Fields" }, "zones": { "1": { "type": "city",
    "maps": { "0": { "file": "1-0", "name": "Harbour", "scale": 0.5, "off_x": -256, "off_y": -256 } } } },
    "kinds": { "home": { "icon": "homepoint", "layer": "travel", "name": "Home Point", "anchor": [0.5, 0.7907] },
        "inn": { "icon": "itemshop", "layer": "shops", "name": "Inn" } } }"#;
const MAP: &str = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 512 512'><path fill='#edd08e' d='M0 0H512V512H0Z'/>\
    <path fill='#f4e0b0' stroke='#4a2a12' stroke-width='3' d='M120 150H230V210H300V130H400V360H250V300H120Z'/>\
    <path fill='#d9b25a' stroke='#4a2a12' stroke-width='2' d='M320 160H370V220H320Z'/></svg>";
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
const SHEET: &[u8] = include_bytes!("../../../tests/paper.jpg.zst");

/// Each with what the preview tool gets. What begins with "old" has the tone, and what begins with "test" the look for tests.
const LOOKS: [(&str, &str); 13] = [
    ("old-full", "--full --crowd 9 --eye 6,43"),
    ("paper", "--crowd 9 --mouse 100,100 --eye 6,43 --camera 300"),
    (
        "paper-square",
        "--do shape --do clock --do day --do weather --at 754 --weather 7 --crowd 9 --turn camera --camera 200 --eye 6,43 --do cone-from-you",
    ),
    ("paper-settings", "--settings"),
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
    fs::create_dir_all(folder.join("settings")).unwrap();
    fs::write(folder.join("settings/default.toml"), SETTINGS).unwrap();
    fs::write(folder.join("settings/my-words.toml"), WORDS).unwrap();
    copy(Path::new(CHALK), &folder.join("themes/chalk")); // the map writes its own theme beside it
    let old = INDEX.replace(r#""zones": { "1": {"#, TONE);
    // As the maps of Dynamis are in the pack: on the ground of their paper.
    let brown = MAP.replacen("#edd08e", "#b99e80", 1);
    for (pack, index, map) in [("pack", INDEX, MAP), ("old", &old, &brown)] {
        fs::create_dir_all(folder.join(pack)).unwrap();
        for (name, text) in [("index.json", index), ("1-0.svg", map), ("1-0.json", NAMES)] {
            fs::write(folder.join(pack).join(format!("{name}.zst")), compress_to_vec(text.as_bytes(), Fastest))
                .unwrap();
        }
    }
    fs::write(folder.join("old/paper-dynamis.jpg.zst"), SHEET).unwrap();
    let mut wrong = Vec::new();
    std::thread::scope(|s| {
        let all = LOOKS.map(|(name, options)| {
            let folder = &folder;
            s.spawn(move || {
                let new = folder.join(format!("{name}.png"));
                let mut tool = Command::new(env!("CARGO_BIN_EXE_rm-preview"));
                tool.arg(folder.join(if name.starts_with("old") { "old" } else { "pack" }))
                    .args("1-0 -10 10 20 0 960x540".split(' '))
                    .arg(&new);
                if name.starts_with("test") {
                    tool.arg("--themes").arg(folder.join("themes"));
                    tool.arg("--player").arg(folder.join("settings"));
                }
                let done = tool.args(options.split(' ')).output().unwrap();
                let said = String::from_utf8_lossy(&done.stderr);
                // The small pack here has the old paper of one tone only.
                let fine = |line: &str| line.starts_with("The paper \"default\" of the maps is flat");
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
