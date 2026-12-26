//! What people write: the skins, the layouts and the settings, with the files that we ship.
use rm_core::{
    settings::Settings,
    state::Name,
    work::{Done, Files, Keep, Wanted},
};
use rm_raster::{Folders, Worker};
use std::{fs, path::PathBuf, sync::Arc, time::Duration};

/// Our data folder and a folder for the settings, to write in.
struct Here(PathBuf);

impl Here {
    fn new(name: &str) -> Self {
        let here = Self(std::env::temp_dir().join(format!("remapster2-files-{name}-{}", std::process::id())));
        let _ = fs::remove_dir_all(&here.0);
        for folder in ["skins/paper", "skins/paper/icons", "skins/paper/fonts", "layouts"] {
            fs::create_dir_all(here.0.join("data").join(folder)).unwrap();
            let from = PathBuf::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../../data")).join(folder);
            for file in fs::read_dir(from).unwrap().flatten().filter(|f| f.path().is_file()) {
                fs::copy(file.path(), here.0.join("data").join(folder).join(file.file_name())).unwrap();
            }
        }
        fs::create_dir_all(here.0.join("settings")).unwrap();
        here
    }

    /// The look for tests, beside ours.
    fn with_chalk(name: &str) -> Self {
        let here = Self::new(name);
        for folder in ["skins/chalk", "skins/chalk/icons", "layouts"] {
            let from = PathBuf::from(concat!(env!("CARGO_MANIFEST_DIR"), "/../../tests/looks")).join(folder);
            fs::create_dir_all(here.0.join("data").join(folder)).unwrap();
            for file in fs::read_dir(from).unwrap().flatten().filter(|f| f.path().is_file()) {
                fs::copy(file.path(), here.0.join("data").join(folder).join(file.file_name())).unwrap();
            }
        }
        here
    }

    fn start(&self) -> Run {
        let folder = |name| self.0.join(name);
        let mut worker =
            Worker::new(Folders { maps: folder("maps"), data: folder("data"), settings: folder("settings") });
        worker.look_every(Duration::ZERO);
        let wanted = Wanted { me: Name::new("Tester"), ..Default::default() };
        Run { worker, wanted, files: None, shared: Settings::default(), own: Settings::default() }
    }

    fn read(&self, file: &str) -> Option<String> {
        fs::read_to_string(self.0.join(file)).ok()
    }

    fn write(&self, file: &str, text: &str) {
        fs::create_dir_all(self.0.join(file).parent().unwrap()).unwrap();
        fs::write(self.0.join(file), text).unwrap();
    }

    /// Changes one place in a file.
    fn change(&self, file: &str, from: &str, to: &str) {
        let text = self.read(file).unwrap();
        assert_eq!(text.matches(from).count(), 1, "{from} in {file}");
        self.write(file, &text.replace(from, to));
    }
}

impl Drop for Here {
    fn drop(&mut self) {
        let _ = fs::remove_dir_all(&self.0);
    }
}

struct Run {
    worker: Worker,
    wanted: Wanted,
    files: Option<Box<Files>>,
    shared: Settings,
    own: Settings,
}

impl Run {
    /// Goes on until nothing is left to do. How often the look was new, and what was said.
    fn go(&mut self) -> (usize, Vec<String>) {
        let (mut quiet, mut new, mut said) = (0, 0, Vec::new());
        while quiet < 4 {
            match self.worker.step(&self.wanted, &mut Vec::new) {
                Some(Done::Files(files)) => {
                    new += 1;
                    self.shared = files.shared.clone().unwrap_or(std::mem::take(&mut self.shared));
                    if let Some((who, own)) = &files.own {
                        assert_eq!(*who, self.wanted.me);
                        self.own = own.clone();
                    }
                    self.files = Some(files);
                }
                Some(Done::Say(line)) => said.push(line),
                Some(_) => {}
                None => quiet += 1,
            }
        }
        (new, said)
    }

    /// Exactly one line about a mistake, with these in it, and nothing on the screen changes.
    #[track_caller]
    fn refuses(&mut self, parts: &[&str]) {
        let (new, said) = self.go();
        assert_eq!((new, said.len()), (0, 1), "{said:?}");
        assert!(parts.iter().all(|p| said[0].contains(p)), "{}", said[0]);
        assert_eq!(self.go(), (0, vec![]), "told once");
    }

    #[track_caller]
    fn takes(&mut self, parts: &[&str]) {
        let (new, said) = self.go();
        assert!(new > 0, "{said:?}");
        assert_eq!(said.len(), parts.len(), "{said:?}");
        assert!(said.iter().zip(parts).all(|(said, part)| said.contains(part)), "{said:?}");
    }

    fn now(&self) -> &Files {
        self.files.as_deref().unwrap()
    }

    /// What the player does in the game.
    fn keep(&mut self, resets: u32, change: impl FnOnce(&mut Keep)) {
        let before = &self.wanted.keep;
        let mut keep = Keep {
            version: before.version + 1,
            who: self.wanted.me,
            own: self.own.clone(),
            shared: self.shared.clone(),
            resets: before.resets + resets,
            read: self.files.as_ref().map_or([0; 2], |f| f.read),
        };
        change(&mut keep);
        (self.own, self.shared) = (keep.own.clone(), keep.shared.clone());
        self.wanted.keep = Arc::new(keep);
    }
}

const SKIN: &str = "data/skins/paper/skin.toml";
const LAYOUT: &str = "data/layouts/default.toml";
const OWN: &str = "settings/Tester.toml";
const SHARED: &str = "settings/default.toml";

#[test]
fn what_we_ship_has_no_mistake_and_a_change_is_there_at_once() {
    let here = Here::new("change");
    let mut run = here.start();
    let (_, said) = run.go();
    assert_eq!(said, [""; 0]);
    assert_eq!(run.go(), (0, vec![]), "nothing to do while nothing changes");
    assert!(here.read(OWN).is_none() && here.read(SHARED).is_none(), "nothing is written before a change");

    here.change(SKIN, "gold = \"#dcb372\"", "gold = \"#123456\"");
    run.takes(&[]);
    assert!(run.now().skin.css().contains("#123456"));
    here.change(LAYOUT, "size = 260", "size = 300");
    run.takes(&[]);
    assert_eq!(run.now().places.minimap.size, 300.0);
    // An icon: the pictures have to be drawn again.
    let before = run.now().pictures;
    here.write("data/skins/paper/icons/arrow.svg", "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 9 9'/>");
    run.takes(&[]);
    assert_ne!(run.now().pictures, before);
}

#[test]
fn a_mistake_changes_nothing_and_is_told_once_with_its_line() {
    let here = Here::new("mistake");
    let mut run = here.start();
    run.go();
    let line = |file: &str, text: &str| {
        let whole = here.read(file).unwrap();
        format!("line {}:", 1 + whole.lines().position(|l| l.starts_with(text)).unwrap())
    };

    here.change(SKIN, "gold = \"#dcb372\"", "gold = \"dcb372\"");
    run.refuses(&["skins/paper/skin.toml", &line(SKIN, "gold"), "\"gold\"", "#", "Now it is \"dcb372\""]);
    // Another right change in the same file waits for the mistake.
    here.change(SKIN, "buttons = 30", "buttons = 40");
    run.refuses(&[&line(SKIN, "gold")]);
    here.change(SKIN, "gold = \"dcb372\"", "gold = \"#dcb373\"");
    run.takes(&["skins/paper/skin.toml is right again."]);
    assert!(run.now().skin.css().contains("#dcb373"));

    here.change(LAYOUT, "size = 260", "size = 2600");
    run.refuses(&["layouts/default.toml", &line(LAYOUT, "size"), "60 to 600", "2600"]);
    here.change(LAYOUT, "size = 2600", "sise = 260");
    run.refuses(&[&line(LAYOUT, "sise"), "Did you mean \"size\"?"]);
    here.change(LAYOUT, "sise = 260", "size = 260");
    let (_, said) = run.go();
    assert_eq!(said, ["layouts/default.toml is right again."]);

    here.change(SKIN, "font = \"Crimson Pro\"", "font = \"Arial\"");
    run.refuses(&[&line(SKIN, "font = \"Arial\""), "Crimson Pro", "Uncial Antiqua"]);
    here.change(SKIN, "font = \"Arial\"", "font = \"Uncial Antiqua\"");
    run.takes(&["right again"]);

    // A picture that is not one, and a colour that there is none of.
    here.write("data/skins/paper/icons/arrow.svg", "<svg xmlns='http://www.w3.org/2000/svg'><path></svg>");
    run.refuses(&["skins/paper/icons/arrow.svg", "line 1:"]);
    let svg = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 9 9'>\n<rect class='fill-golf' width='9' height='9'/></svg>";
    here.write("data/skins/paper/icons/arrow.svg", svg);
    run.refuses(&["arrow.svg", "line 2:", "golf", "gold"]);
    here.write("data/skins/paper/icons/arrow.svg", &svg.replace("golf", "gold"));
    run.takes(&["arrow.svg is right again."]);
}

/// A program that saves in two steps, and one that takes the file away for a moment.
#[test]
fn a_file_that_is_still_being_written_is_no_mistake() {
    let here = Here::new("half");
    let mut run = here.start();
    run.go();
    let whole = here.read(SKIN).unwrap().replace("buttons = 30", "buttons = 41");
    here.write(SKIN, &whole[..whole.find("buttons = 41").unwrap() + 9]);
    // One look at the half.
    assert!(run.worker.step(&run.wanted, &mut Vec::new).is_none());
    here.write(SKIN, &whole);
    run.takes(&[]);
    assert_eq!(run.now().skin.sizes.buttons, 41.0);
}

#[test]
fn at_the_start_what_is_right_in_a_file_counts() {
    let here = Here::new("start");
    here.change(LAYOUT, "size = 260", "size = 300");
    here.change(LAYOUT, "shape = \"circle\"", "shape = \"round\"");
    here.change(LAYOUT, "faded = 0.5", "faded = 5");
    here.write(OWN, "fades = 1\n[minimap]\nlocked = false\n");
    let mut run = here.start();
    let (_, said) = run.go();
    assert_eq!(said.len(), 2, "{said:?}");
    assert!(said[0].contains("circle, square") && said[0].contains("one more mistake"), "{said:?}");
    assert!(said[1].contains("settings/Tester.toml, line 1"), "{said:?}");
    assert_eq!((run.now().places.minimap.size, run.own.locked), (300.0, Some(false)));
    // The file with the mistake is not lost when the player changes something.
    run.keep(0, |k| k.own.size = Some(200.0));
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("settings/Tester with mistakes.toml"), "{said:?}");
    assert!(here.read("settings/Tester with mistakes.toml").unwrap().contains("fades = 1"));
    assert!(here.read(OWN).unwrap().contains("size = 200"));
}

#[test]
fn another_skin_is_a_copy_and_leaves_out_what_it_likes() {
    let here = Here::new("skins");
    here.write("data/skins/night/skin.toml", "[colours]\npaper = \"#101010\"\n");
    here.write("data/layouts/square.toml", "[minimap]\nshape = \"square\"\n[widgets]\nzoom-in = \"top\"\n");
    let mut run = here.start();
    run.go();
    let names = |all: &[Name]| all.iter().map(Name::text).collect::<Vec<_>>();
    assert_eq!(names(&run.now().skins), ["night", "paper"]);
    assert_eq!(names(&run.now().layouts), ["default", "square"]);
    run.keep(0, |k| (k.own.skin, k.own.layout) = (Some(Name::new("night")), Some(Name::new("square"))));
    run.takes(&[]);
    assert_eq!(run.now().names, [Name::new("night"), Name::new("square")]);
    assert!(run.now().skin.css().contains("#101010") && run.now().skin.css().contains("#dcb372"));
    assert_eq!(here.read(OWN).unwrap().lines().filter(|l| l.contains('=')).count(), 2);

    // One that is not there: the last one stays, and chat says which there are.
    run.keep(0, |k| k.own.skin = Some(Name::new("nihgt")));
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("\"nihgt\"") && said[0].contains("night, paper"), "{said:?}");
    assert_eq!(run.now().names[0], Name::new("night"));
    // It is there as soon as somebody makes it.
    here.write("data/skins/nihgt/skin.toml", "[colours]\npaper = \"#202020\"\n");
    run.takes(&[]);
    assert!(run.now().skin.css().contains("#202020"));

    // A new one with a name that cannot be one.
    here.write("data/skins/my skin/skin.toml", "");
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("\"my skin\" needs another name"), "{said:?}");
}

#[test]
fn settings_are_written_merged_and_reset() {
    let here = Here::new("settings");
    let mut run = here.start();
    run.go();
    run.keep(0, |k| (k.own.size, k.shared.fades) = (Some(200.0), Some(true)));
    run.go();
    assert!(here.read(OWN).unwrap().contains("size = 200") && !here.read(OWN).unwrap().contains("fades"));
    assert!(here.read(SHARED).unwrap().contains("fades = true"));
    assert!(!here.0.join("settings/Tester.new").exists());
    // It is there in the next session, and for others only what is for all.
    let mut again = here.start();
    again.go();
    assert_eq!((again.own.size, again.shared.fades), (Some(200.0), Some(true)));
    again.wanted.me = Name::new("Other");
    again.go();
    assert_eq!((again.own.size, again.shared.fades), (None, Some(true)));

    // A change from outside goes over what the player did just before.
    here.write(OWN, "# mine\n[minimap]\nsize = 222\n");
    run.takes(&[]);
    assert_eq!(run.own.size, Some(222.0));
    // What says the same is not written again: the note stays.
    run.keep(0, |_| {});
    run.go();
    assert!(here.read(OWN).unwrap().starts_with("# mine"));

    run.keep(1, |k| k.own = Settings::default());
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("settings/Tester before reset.toml"), "{said:?}");
    assert!(here.read(OWN).is_none() && here.read(SHARED).is_some());
    assert!(here.read("settings/Tester before reset.toml").unwrap().contains("222"));
    // As chat says: name it as before.
    fs::rename(here.0.join("settings/Tester before reset.toml"), here.0.join(OWN)).unwrap();
    run.takes(&[]);
    assert_eq!(run.own.size, Some(222.0));

    // The end of the session within the second after a change.
    run.worker.look_every(Duration::from_secs(100));
    run.keep(0, |k| k.own.size = Some(333.0));
    while run.worker.step(&run.wanted, &mut Vec::new).is_some() {}
    assert!(here.read(OWN).unwrap().contains("222"));
    run.worker.finish(&run.wanted);
    assert!(here.read(OWN).unwrap().contains("333"));
}

/// The pins are the player's work, and no setting.
#[test]
fn no_reset_touches_the_pins() {
    let here = Here::new("pins");
    let mut run = here.start();
    run.go();
    run.keep(0, |k| (k.own.size, k.shared.fades) = (Some(200.0), Some(true)));
    let text = "# mine\npins = [ { zone = 245, map = 0, at = [1, 2], symbol = \"circle\" } ]\n";
    here.write("settings/pins.toml", text);
    run.go();
    run.keep(1, |k| k.own = Settings::default());
    run.keep(1, |k| k.shared = Settings::default());
    run.go();
    run.worker.finish(&run.wanted);
    assert_eq!(here.read("settings/pins.toml").as_deref(), Some(text));
}

/// Such as one that another program holds.
#[cfg(unix)]
#[test]
fn a_file_that_cannot_be_read_is_never_written_over() {
    use std::os::unix::fs::PermissionsExt;
    let here = Here::new("locked");
    here.write(OWN, "[minimap]\nsize = 333\n");
    let lock = |file: &str, mode| fs::set_permissions(here.0.join(file), fs::Permissions::from_mode(mode)).unwrap();
    lock(OWN, 0o000);
    if fs::read(here.0.join(OWN)).is_ok() {
        return; // root reads everything
    }
    let mut run = here.start();
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("settings/Tester.toml") && said[0].contains("cannot read"), "{said:?}");
    run.keep(0, |k| k.own.locked = Some(false));
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("lost when the game ends"), "{said:?}");
    lock(OWN, 0o644);
    run.takes(&["right again"]);
    assert_eq!(run.own.size, Some(333.0));
    assert!(here.read(OWN).unwrap().contains("333"));

    // A skin that is locked at the look after somebody saved it.
    here.change(SKIN, "buttons = 30", "buttons = 42");
    lock(SKIN, 0o000);
    run.refuses(&["skins/paper/skin.toml", "cannot read"]);
    lock(SKIN, 0o644);
    run.takes(&["right again"]);
    assert_eq!(run.now().skin.sizes.buttons, 42.0);

    // A folder where nobody can write: told once, and written as soon as it can be.
    lock("settings", 0o555);
    run.keep(0, |k| k.own.size = Some(200.0));
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("cannot write settings/Tester.toml"), "{said:?}");
    // A reset cannot put the file aside, so there is none.
    run.keep(1, |k| k.own = Settings::default());
    let (_, said) = run.go();
    assert!(said.iter().any(|s| s.contains("Nothing is undone")), "{said:?}");
    assert_eq!(run.own.size, Some(200.0));
    lock("settings", 0o755);
    run.go();
    assert!(here.read(OWN).unwrap().contains("200"));
}

#[test]
fn what_somebody_saves_meanwhile_counts() {
    let here = Here::new("meanwhile");
    let mut run = here.start();
    run.go();
    run.worker.look_every(Duration::from_secs(100));
    run.keep(0, |k| k.own.size = Some(200.0));
    while run.worker.step(&run.wanted, &mut Vec::new).is_some() {}
    here.write(OWN, "[minimap]\nsize = 222\n");
    run.worker.finish(&run.wanted);
    assert!(here.read(OWN).unwrap().contains("222"));

    // The player changes something before the game knows of it.
    let mut run = here.start();
    run.go();
    let old = run.files.as_ref().unwrap().read;
    here.write(OWN, "[minimap]\nsize = 224\nfades = true\n");
    run.takes(&[]);
    run.keep(0, |k| (k.own.size, k.own.fades, k.read) = (Some(100.0), None, old));
    run.go();
    assert!(here.read(OWN).unwrap().contains("224"));
}

/// "Use for all characters" moves everything from one file to the other, so half of it would lose the rest.
#[test]
fn a_share_counts_as_a_whole_or_not_at_all() {
    let here = Here::new("share");
    // Somebody saves a file after the share, or before it and the core did not know.
    for (file, before) in [(SHARED, false), (OWN, false), (SHARED, true), (OWN, true)] {
        let _ = fs::remove_file(here.0.join(SHARED));
        here.write(OWN, "[minimap]\nsize = 333\n");
        let mut run = here.start();
        run.go();
        let read = run.now().read;
        let share = |k: &mut Keep| {
            (k.shared, k.read) = (k.own.clone(), read);
            k.own = Settings::default();
        };
        let edit = if file == OWN { "[minimap]\nsize = 334\n" } else { "[minimap]\nfades = true\n" };
        if before {
            here.write(file, edit);
            run.go();
            run.keep(0, share);
        } else {
            run.worker.look_every(Duration::from_secs(100));
            run.keep(0, share);
            while run.worker.step(&run.wanted, &mut Vec::new).is_some() {}
            here.write(file, edit);
            run.worker.look_every(Duration::ZERO);
        }
        run.go();
        run.worker.finish(&run.wanted);
        assert!(here.read(OWN).is_some_and(|t| t.contains("size = 33")), "{file} {before}");
        assert_eq!(run.own.size, Some(if file == OWN { 334.0 } else { 333.0 }), "{file} {before}");
        assert_eq!(run.shared.fades, (file == SHARED).then_some(true), "{file} {before}");
    }
}

/// The settings of this character go only when those for all are written.
#[test]
fn a_share_that_cannot_be_written_leaves_the_own_file() {
    let here = Here::new("share-fails");
    here.write(OWN, "[minimap]\nsize = 333\n");
    fs::create_dir(here.0.join("settings/default.new")).unwrap();
    let mut run = here.start();
    run.go();
    run.keep(0, |k| {
        k.shared = k.own.clone();
        k.own = Settings::default();
    });
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("cannot write settings/default.toml"), "{said:?}");
    assert!(here.read(OWN).unwrap().contains("333"));
    fs::remove_dir(here.0.join("settings/default.new")).unwrap();
    run.go();
    assert!(here.read(OWN).is_none() && here.read(SHARED).unwrap().contains("333"));
}

/// A file with a mistake is copied before it is written over, and only when it is.
#[test]
fn a_write_that_fails_leaves_nothing_behind() {
    let here = Here::new("copies");
    here.write(OWN, "sise = 3\n");
    let mut run = here.start();
    run.go();
    // A folder in the place of the new file.
    fs::create_dir(here.0.join("settings/Tester.new")).unwrap();
    run.keep(0, |k| k.own.size = Some(200.0));
    for _ in 0..3 {
        run.go();
    }
    assert_eq!(fs::read_dir(here.0.join("settings")).unwrap().count(), 2);
    fs::remove_dir(here.0.join("settings/Tester.new")).unwrap();
    run.go();
    assert_eq!(fs::read_dir(here.0.join("settings")).unwrap().count(), 2);
    assert!(here.read("settings/Tester with mistakes.toml").unwrap().contains("sise"));
}

#[test]
fn a_font_that_is_damaged_leaves_the_last_good_one() {
    let here = Here::new("font");
    here.change(SKIN, "font = \"Crimson Pro\"", "font = \"Uncial Antiqua\"");
    let mut run = here.start();
    run.go();
    let font = here.0.join("data/skins/paper/fonts/UncialAntiqua-Regular.ttf");
    let whole = fs::read(&font).unwrap();
    fs::write(&font, &whole[..200]).unwrap();
    run.refuses(&["UncialAntiqua-Regular.ttf", "no font"]);
    here.change(SKIN, "buttons = 30", "buttons = 43");
    run.takes(&[]);
    fs::write(&font, whole).unwrap();
    run.takes(&["right again"]);
}

#[test]
fn every_reset_keeps_its_own_copy() {
    let here = Here::new("resets");
    let mut run = here.start();
    run.go();
    for size in [200.0, 201.0] {
        run.keep(0, |k| k.own.size = Some(size));
        run.go();
        run.keep(1, |k| k.own = Settings::default());
        run.go();
    }
    assert!(here.read("settings/Tester before reset.toml").unwrap().contains("200"));
    assert!(here.read("settings/Tester before reset 2.toml").unwrap().contains("201"));
}

#[test]
fn chat_gets_no_endless_and_no_repeated_lines() {
    let here = Here::new("chat");
    here.write(OWN, "skin = \"gone\"\n");
    let mut run = here.start();
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("no skin \"gone\""), "{said:?}");
    let svg = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 9 9'/>";
    for n in 1..4 {
        here.write("data/skins/paper/icons/arrow.svg", &format!("{svg}{}", " ".repeat(n)));
        assert_eq!(run.go().1, [""; 0]);
    }
    let long = format!("<svg xmlns='http://www.w3.org/2000/svg'><path class='fill-{}'/></svg>", "a".repeat(1 << 20));
    here.write("data/skins/paper/icons/arrow.svg", &long);
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].len() < 1000, "{}", said.len());
    // As Illustrator writes them.
    here.write(
        "data/skins/paper/icons/arrow.svg",
        &format!("<?xml version='1.0'?>\n<!DOCTYPE svg PUBLIC 'a' 'b'>\n{svg}"),
    );
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("line 2") && said[0].contains("Take out"), "{said:?}");
    let entity = format!("<!DOCTYPE svg [\n<!ENTITY a 'b'>\n]>{}\u{e4}<path>", "a".repeat(3950));
    here.write("data/skins/paper/icons/arrow.svg", &entity);
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("line 1") && said[0].contains("to the next ]>"), "{said:?}");
    // Too long to be a layout, and as long as one can be, with nothing right in it.
    let many: String = (0..30_000).map(|n| format!("k{n} = 1\n")).collect();
    here.write(LAYOUT, &many);
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("more than 256 KB"), "{said:?}");
    let start = std::time::Instant::now();
    here.write(LAYOUT, many[..200_000].rsplit_once("\n").unwrap().0);
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("line 1:") && start.elapsed().as_secs() < 2, "{said:?}");
}

/// The rings around watched names belong to dots that show.
#[test]
fn a_skin_cannot_hide_the_dots() {
    let here = Here::new("dots");
    let mut run = here.start();
    run.go();
    here.change(SKIN, "monster = \"#d63a2c\"", "monster = \"#d63a2c00\"");
    run.refuses(&["\"monster\" needs a colour that can be seen"]);
    here.change(SKIN, "monster = \"#d63a2c00\"", "monster = \"#d63a2c\"");
    run.go();

    let dot = "data/skins/paper/icons/dot-monster.svg";
    let good = here.read(dot).unwrap();
    let picture = |shape: &str| format!("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>{shape}</svg>");
    for hidden in [
        "",
        "<circle class='fill-monster' cx='32' cy='32' r='30' opacity='0'/>",
        "<circle fill='#ff0000' fill-opacity='0.3' cx='32' cy='32' r='30'/>",
        "<circle class='fill-monster' cx='32' cy='32' r='3'/>",
        "<circle class='fill-monster' cx='320' cy='32' r='30'/>",
    ] {
        here.write(dot, &picture(hidden));
        run.refuses(&["skins/paper/icons/dot-monster.svg, line 1: Nobody can see this dot."]);
        here.write(dot, &good);
        run.go();
    }
    // Other pictures may be empty: a skin can do without its ornaments.
    here.write("data/skins/paper/icons/ring.svg", &picture(""));
    run.takes(&[]);
    here.write(dot, &picture("<circle class='fill-monster' cx='32' cy='32' r='12'/>"));
    run.takes(&[]);
}

/// The steps of GUIDE.md, with the lines that are in it.
#[test]
fn the_guide_says_what_is_there() {
    let here = Here::new("guide");
    let guide = include_str!("../../../data/GUIDE.md");
    let blocks: Vec<String> = guide
        .split("```")
        .skip(1)
        .step_by(2)
        .map(|b| b.lines().skip(1).map(str::trim).collect::<Vec<_>>().join("\n").trim().to_string())
        .collect();
    let [colour, green, gear, lock, moved] = &blocks[..] else { panic!("{blocks:?}") };
    let mut run = here.start();
    run.go();
    here.change(SKIN, colour, green);
    here.write("data/skins/paper/icons/gear.svg", gear);
    here.change(LAYOUT, &format!("\n{lock}\n"), &format!("\n{moved}\n"));
    run.takes(&[]);
    let line = 1 + here.read(SKIN).unwrap().lines().position(|l| l == green).unwrap();
    here.change(SKIN, "\"#2f9e5b\"", "\"2f9e5b\"");
    let (_, said) = run.go();
    assert!(
        said.len() == 1
            && guide.contains(&format!("> {}", said[0].replace("paper", "moss")))
            && said[0].contains(&format!("line {line}:")),
        "{said:?}"
    );
}

/// Everything on the screen comes from files: with others nothing is left of ours.
#[test]
fn another_look_is_made_only_of_files() {
    let here = Here::with_chalk("chalk");
    here.write(OWN, "skin = \"chalk\"\nlayout = \"corners\"\n");
    let mut run = here.start();
    let (_, said) = run.go();
    assert_eq!(said, [""; 0]);
    let (chalk, paper) = (run.now().skin.css(), rm_core::skin::Skin::paper().css());
    assert_eq!(run.now().names, [Name::new("chalk"), Name::new("corners")]);
    assert_ne!(chalk, paper);
    // Every picture that the core asks for is there, in both skins.
    for name in ["chalk", "paper"] {
        run.keep(0, |k| k.own.skin = Some(Name::new(name)));
        run.go();
        let mut core = rm_core::Core::new();
        core.done(Done::Files(Box::new((*run.now()).clone())));
        let now = rm_core::state::Snapshot { visible: true, ..Default::default() };
        core.frame(0.0, [1920, 1080], &now, &mut Default::default());
        run.wanted.art = core.wanted().unwrap().art;
        assert!(run.wanted.art.items.len() > 200);
        run.wanted.art =
            Arc::new(rm_core::work::ArtRequest { version: name.len() as u32, ..(*run.wanted.art).clone() });
        assert_eq!(run.go().1, [""; 0]);
    }
}

/// Another skin and a picture of the one before, saved at once.
#[test]
fn a_new_skin_comes_with_its_own_pictures() {
    let here = Here::with_chalk("both");
    let mut run = here.start();
    run.go();
    here.write("data/skins/paper/icons/gear.svg", "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 9 9'/>");
    here.write(OWN, "skin = \"chalk\"\n");
    run.go();
    let art = |name: &str| rm_core::work::Art::Icon { name: name.into(), size: 32 };
    let mut drawn = |worker: &mut Worker| {
        let items = vec![art("arrow"), art("gear")];
        let version = run.wanted.art.version + 1;
        run.wanted.art = Arc::new(rm_core::work::ArtRequest { version, css: "".into(), items, ..Default::default() });
        loop {
            if let Some(Done::Art { sheet, .. }) = worker.step(&run.wanted, &mut Vec::new) {
                return sheet.data;
            }
        }
    };
    let now = drawn(&mut run.worker);
    let mut fresh = here.start();
    fresh.go();
    assert!(now == drawn(&mut fresh.worker));
}

/// The picture of a marker: that of the skin if it is good, else that of the skin that we ship.
#[test]
fn a_marker_has_an_svg_or_a_png_and_a_bad_one_is_told_once() {
    let png = |side: u32, extra: usize| {
        let mut file = Vec::new();
        let mut encoder = png::Encoder::new(&mut file, side, side);
        encoder.set_color(png::ColorType::Rgba);
        encoder.write_header().unwrap().write_image_data(&vec![255; (side * side * 4) as usize]).unwrap();
        file.resize(file.len() + extra, 0);
        file
    };
    let here = Here::new("marker");
    // A copy of the skin from before there were such pictures, with one that nobody needs any more.
    here.write("data/skins/moss/skin.toml", "");
    here.write("data/skins/moss/icons/crystal.svg", "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 9 9'/>");
    here.write(OWN, "skin = \"moss\"\n");
    let mut run = here.start();
    assert_eq!(run.go().1, [""; 0]);
    // The sizes that this name and an unknown one have, and what is said.
    let mut version = 0;
    let mut drawn = |run: &mut Run, name: &str| {
        version += 1;
        let marker = |name: &str| rm_core::work::Art::Marker { name: name.into(), size: 20, whole: false };
        let items = vec![marker(name)];
        run.wanted.art = Arc::new(rm_core::work::ArtRequest { version, items, ..Default::default() });
        let (mut size, mut said) = (None, Vec::new());
        for _ in 0..12 {
            match run.worker.step(&run.wanted, &mut Vec::new) {
                Some(Done::Art { places, .. }) => size = Some((places[0].w, places[0].h)),
                Some(Done::Say(line)) => said.push(line),
                _ => {}
            }
        }
        (size.unwrap(), said)
    };
    let (pin, sign, none) = ((24, 43), (39, 39), Vec::<String>::new());
    assert_eq!(drawn(&mut run, "homepoint"), (pin, none.clone()));
    assert_eq!(drawn(&mut run, "itemshop"), (sign, none.clone()));

    let own = here.0.join("data/skins/moss/icons/homepoint.png");
    fs::write(&own, png(30, 0)).unwrap();
    run.takes(&[]);
    assert_eq!(drawn(&mut run, "homepoint"), ((30, 30), none.clone()));
    // Too many pixels, too many bytes, half a file: the last good one stays, as with an SVG.
    let half = &png(31, 0)[..60];
    for (bad, why) in [(&png(97, 0)[..], "97 by 97"), (&png(9, 70_000), "more than 64 KB"), (half, "has to be a PNG")] {
        fs::write(&own, bad).unwrap();
        run.refuses(&["skins/moss/icons/homepoint.png: ", why]);
        assert_eq!(drawn(&mut run, "homepoint"), ((30, 30), none.clone()));
    }
    let mut fresh = here.start();
    let (_, said) = fresh.go();
    assert!(said.len() == 1 && said[0].starts_with("skins/moss/icons/homepoint.png: "), "{said:?}");
    assert_eq!(drawn(&mut fresh, "homepoint"), (pin, none.clone()), "that of paper");
    // An SVG counts before a PNG.
    here.write("data/skins/moss/icons/homepoint.svg", "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 9 9'/>");
    fresh.go();
    assert_eq!(drawn(&mut fresh, "homepoint"), ((20, 20), none.clone()));

    // Those that we ship: one line for one that is not there, and one for one that is damaged.
    fs::remove_file(here.0.join("data/skins/paper/icons/outpost.png")).unwrap();
    fs::write(here.0.join("data/skins/moss/icons/outpost.png"), half).unwrap();
    fresh.go();
    let (size, said) = drawn(&mut fresh, "outpost");
    assert!(size == (0, 0) && said.len() == 1 && said[0].contains("outpost.png"), "{said:?}");
    assert_eq!(drawn(&mut fresh, "outpost"), ((0, 0), none.clone()));
    fs::write(here.0.join("data/skins/paper/icons/bcnm.png"), half).unwrap();
    let mut fresh = here.start();
    let (_, said) = fresh.go();
    assert!(said.iter().filter(|s| s.contains("paper/icons/bcnm.png")).count() == 1, "{said:?}");
    assert_eq!(drawn(&mut fresh, "bcnm"), ((0, 0), none));
    // What is not a marker has a size that the skin says, so it stays an SVG.
    fs::write(here.0.join("data/skins/moss/icons/gear.png"), png(30, 0)).unwrap();
    let (_, said) = fresh.go();
    assert!(said.len() == 1 && said[0].contains("gear.png: This picture has to be an SVG."), "{said:?}");
}

/// Names that Windows keeps for itself in every folder.
#[test]
fn a_character_can_have_the_name_of_a_device() {
    let here = Here::new("device");
    let mut run = here.start();
    run.wanted.me = Name::new("Nul");
    run.go();
    run.keep(0, |k| k.own.size = Some(200.0));
    run.go();
    assert!(here.read("settings/Nul.toml").is_none() && here.read("settings/Nul_.toml").is_some());
    let mut again = here.start();
    again.wanted.me = Name::new("Nul");
    again.go();
    assert_eq!(again.own.size, Some(200.0));
}

/// Files with nonsense in them: the look stays or is a whole one, and the thread goes on.
#[test]
fn damaged_files_do_no_harm() {
    let here = Here::new("damage");
    let mut run = here.start();
    run.go();
    let mut seed = 0x9E37_79B9_u32;
    let mut random = |below: usize| {
        seed ^= seed << 13;
        seed ^= seed >> 17;
        seed ^= seed << 5;
        seed as usize % below
    };
    here.write(OWN, "watched = [\"A\"]\n[minimap]\nsize = 222\n[widgets]\nlock = { at = 3, show = false }\n");
    let files = [SKIN, LAYOUT, OWN].map(|f| (f, fs::read(here.0.join(f)).unwrap()));
    for _ in 0..400 {
        let (file, whole) = &files[random(3)];
        let mut bytes = whole.clone();
        for _ in 0..=random(3) {
            let at = random(bytes.len());
            match random(4) {
                0 => bytes.truncate(at.max(1)),
                1 => bytes[at] ^= 1 << random(8),
                2 => bytes[at] = b"\"[]{}=#\n,.-0"[random(12)],
                _ => drop(bytes.drain(at..(at + random(40)).min(bytes.len()))),
            }
            if bytes.is_empty() {
                break;
            }
        }
        fs::write(here.0.join(file), bytes).unwrap();
        let (_, said) = run.go();
        assert!(said.len() <= 2, "{said:?}");
    }
    for (file, whole) in &files {
        fs::write(here.0.join(file), whole).unwrap();
    }
    run.go();
    assert_eq!(run.now().places.minimap.size, 260.0);
    assert_eq!(run.own.size, Some(222.0));
}
