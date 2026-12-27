//! The settings of the players and their own words. The themes are in `themes.rs`.
use rm_core::{
    parts::{Part, Place},
    settings::{Choice, Settings},
    state::Name,
    widget::Widget,
    words::Word,
    work::{Done, Files, Keep, Wanted},
};
use rm_raster::{Folders, Worker};
use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};
use std::{
    fs,
    path::{Path, PathBuf},
    sync::Arc,
    time::Duration,
};

/// A folder for the settings and one for the themes, to write in.
struct Here(PathBuf);

impl Here {
    fn new(name: &str) -> Self {
        let here = Self(std::env::temp_dir().join(format!("remapster2-files-{name}-{}", std::process::id())));
        let _ = fs::remove_dir_all(&here.0);
        fs::create_dir_all(here.0.join("settings")).unwrap();
        fs::create_dir_all(here.0.join("maps")).unwrap();
        let index = format!(r#"{{"format":{},"names":{{}},"zones":{{}}}}"#, rm_core::pack::FORMAT);
        fs::write(here.0.join("maps/index.json.zst"), compress_to_vec(index.as_bytes(), Fastest)).unwrap();
        here
    }

    fn start(&self) -> Run {
        let folder = |name| self.0.join(name);
        let mut worker =
            Worker::new(Folders { maps: folder("maps"), themes: folder("themes"), settings: folder("settings") });
        worker.look_every(Duration::ZERO);
        let wanted = Wanted { me: Name::new("Tester"), ..Default::default() };
        Run { worker, wanted, files: None, shared: Settings::default(), own: Settings::default(), first_start: false }
    }

    fn read(&self, file: &str) -> Option<String> {
        fs::read_to_string(self.0.join(file)).ok()
    }

    fn write(&self, file: &str, text: &str) {
        fs::create_dir_all(self.0.join(file).parent().unwrap()).unwrap();
        fs::write(self.0.join(file), text).unwrap();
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
    /// One of them said that nobody was here before.
    first_start: bool,
}

impl Run {
    /// Goes on until nothing is left to do. How often the look was new, and what was said.
    fn go(&mut self) -> (usize, Vec<String>) {
        let (mut quiet, mut new, mut said) = (0, 0, Vec::new());
        while quiet < 4 {
            match self.worker.step(&self.wanted, &mut Vec::new) {
                Some(Done::Files(files)) => {
                    new += 1;
                    self.first_start |= files.first_start;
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

const WORDS: &str = "settings/my-words.toml";
const OWN: &str = "settings/Tester.toml";
const SHARED: &str = "settings/default.toml";

#[test]
fn settings_are_written_merged_and_reset() {
    let here = Here::new("settings");
    let mut run = here.start();
    run.go();
    run.keep(0, |k| (k.own.stands[Widget::Minimap].size, k.shared.fades) = (Some(200.0), Some(true)));
    run.go();
    assert!(here.read(OWN).unwrap().contains("size = 200") && !here.read(OWN).unwrap().contains("fades"));
    assert!(here.read(SHARED).unwrap().contains("fades = true"));
    let mut all = fs::read_dir(here.0.join("settings")).unwrap().flatten();
    assert!(!all.any(|e| e.file_name().to_string_lossy().ends_with(".new")));
    // It is there in the next session, and for others only what is for all.
    let mut again = here.start();
    again.go();
    assert_eq!((again.own.stands[Widget::Minimap].size, again.shared.fades), (Some(200.0), Some(true)));
    again.wanted.me = Name::new("Other");
    again.go();
    assert_eq!((again.own.stands[Widget::Minimap].size, again.shared.fades), (None, Some(true)));

    // A change from outside goes over what the player did just before.
    here.write(OWN, "# mine\n[minimap]\nsize = 222\n");
    run.takes(&[]);
    assert_eq!(run.own.stands[Widget::Minimap].size, Some(222.0));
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
    assert_eq!(run.own.stands[Widget::Minimap].size, Some(222.0));

    // The end of the session within the second after a change.
    run.worker.look_every(Duration::from_secs(100));
    run.keep(0, |k| k.own.stands[Widget::Minimap].size = Some(333.0));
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
    run.keep(0, |k| (k.own.stands[Widget::Minimap].size, k.shared.fades) = (Some(200.0), Some(true)));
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
    assert_eq!(run.own.stands[Widget::Minimap].size, Some(333.0));
    assert!(here.read(OWN).unwrap().contains("333"));

    // The words, locked at the look after somebody saved them.
    here.write(WORDS, "lock = \"Riegel\"\n");
    run.takes(&[]);
    here.write(WORDS, "lock = \"Schloss\"\n");
    lock(WORDS, 0o000);
    run.refuses(&["settings/my-words.toml", "cannot read"]);
    lock(WORDS, 0o644);
    run.takes(&["right again"]);
    assert_eq!(run.now().words.get(Word::Lock), "Schloss");

    // A folder where nobody can write: told once, and written as soon as it can be.
    lock("settings", 0o555);
    run.keep(0, |k| k.own.stands[Widget::Minimap].size = Some(200.0));
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("cannot write settings/Tester.toml"), "{said:?}");
    // A reset cannot put the file aside, so there is none.
    run.keep(1, |k| k.own = Settings::default());
    let (_, said) = run.go();
    assert!(said.iter().any(|s| s.contains("Nothing is undone")), "{said:?}");
    assert_eq!(run.own.stands[Widget::Minimap].size, Some(200.0));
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
    run.keep(0, |k| k.own.stands[Widget::Minimap].size = Some(200.0));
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
    run.keep(0, |k| (k.own.stands[Widget::Minimap].size, k.own.fades, k.read) = (Some(100.0), None, old));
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
        assert_eq!(
            run.own.stands[Widget::Minimap].size,
            Some(if file == OWN { 334.0 } else { 333.0 }),
            "{file} {before}"
        );
        assert_eq!(run.shared.fades, (file == SHARED).then_some(true), "{file} {before}");
    }
}

/// The file cannot be written until the function that comes back is called: on Windows somebody has it open, elsewhere nobody may write
/// into its folder.
fn held(path: &Path) -> impl FnOnce() + use<> {
    #[cfg(windows)]
    {
        use std::os::windows::fs::OpenOptionsExt;
        let open = fs::File::options().read(true).share_mode(1).open(path).unwrap(); // others may read it, and no more
        move || drop(open)
    }
    #[cfg(not(windows))]
    {
        let folder = path.parent().unwrap().to_path_buf();
        let before = fs::metadata(&folder).unwrap().permissions();
        let mut locked = before.clone();
        locked.set_readonly(true);
        fs::set_permissions(&folder, locked).unwrap();
        move || fs::set_permissions(&folder, before).unwrap()
    }
}

/// The settings of this character go only when those for all are written.
#[test]
fn a_share_that_cannot_be_written_leaves_the_own_file() {
    let here = Here::new("share-fails");
    here.write(OWN, "[minimap]\nsize = 333\n");
    let mut run = here.start();
    run.go();
    fs::create_dir(here.0.join(SHARED)).unwrap(); // in the way of the file
    run.keep(0, |k| {
        k.shared = k.own.clone();
        k.own = Settings::default();
    });
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("cannot write settings/default.toml"), "{said:?}");
    assert!(here.read(OWN).unwrap().contains("333"));
    fs::remove_dir(here.0.join(SHARED)).unwrap();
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
    let release = held(&here.0.join(OWN));
    run.keep(0, |k| k.own.stands[Widget::Minimap].size = Some(200.0));
    for _ in 0..3 {
        run.go();
    }
    // With shipped-themes.toml and three more, which say what the addon wrote into the folder themes.
    assert_eq!(fs::read_dir(here.0.join("settings")).unwrap().count(), 5);
    release();
    run.go();
    assert_eq!(fs::read_dir(here.0.join("settings")).unwrap().count(), 6);
    assert!(here.read("settings/Tester with mistakes.toml").unwrap().contains("sise"));
}

#[test]
fn every_reset_keeps_its_own_copy() {
    let here = Here::new("resets");
    let mut run = here.start();
    run.go();
    for size in [200.0, 201.0] {
        run.keep(0, |k| k.own.stands[Widget::Minimap].size = Some(size));
        run.go();
        run.keep(1, |k| k.own = Settings::default());
        run.go();
    }
    assert!(here.read("settings/Tester before reset.toml").unwrap().contains("200"));
    assert!(here.read("settings/Tester before reset 2.toml").unwrap().contains("201"));
}

/// Names that Windows keeps for itself in every folder.
#[test]
fn a_character_can_have_the_name_of_a_device() {
    let here = Here::new("device");
    let mut run = here.start();
    run.wanted.me = Name::new("Nul");
    run.go();
    run.keep(0, |k| k.own.stands[Widget::Minimap].size = Some(200.0));
    run.go();
    // Windows would find its device under the other name, in every folder.
    let files: Vec<_> = fs::read_dir(here.0.join("settings")).unwrap().map(|f| f.unwrap().file_name()).collect();
    assert!(files.contains(&"Nul_.toml".into()) && !files.contains(&"Nul.toml".into()), "{files:?}");
    let mut again = here.start();
    again.wanted.me = Name::new("Nul");
    again.go();
    assert_eq!(again.own.stands[Widget::Minimap].size, Some(200.0));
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
    here.write(SHARED, "open = \"f5\"\n[themes]\nminimap = \"a/b\"\n[zoom]\ncity = 3\n");
    here.write(OWN, "watched = [\"A\"]\n[minimap]\nsize = 222\n[widgets]\nlock = { at = 3, show = false }\n");
    here.write(WORDS, "lock = \"Riegel\"\nday = \"Tag\"\n# more\nclock = \"Uhr\"\n");
    let files = [WORDS, SHARED, OWN].map(|f| (f, fs::read(here.0.join(f)).unwrap()));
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
    assert_eq!(run.now().words.get(Word::Clock), "Uhr");
    assert_eq!(run.own.stands[Widget::Minimap].size, Some(222.0));
}

#[test]
fn a_player_can_have_words_of_their_own() {
    let here = Here::new("words");
    let mut run = here.start();
    assert_eq!(run.go().1, [""; 0]);
    assert_eq!(run.now().words.get(Word::Clock), "Clock");
    assert!(run.go() == (0, vec![]) && here.read(OWN).is_none(), "nothing is written before a change");
    here.write(WORDS, "clock = \"Uhr\"\n");
    run.takes(&[]);
    assert_eq!((run.now().words.get(Word::Clock), run.now().words.get(Word::Day)), ("Uhr", "Day and moon"));
    here.write(WORDS, "clock = \"Uhr\"\nclok = 3\n");
    run.refuses(&["settings/my-words.toml, line 2:", "Did you mean \"clock\"?"]);
    here.write(WORDS, "clock = \"Uhr\"\n");
    let (new, said) = run.go();
    assert!(new == 0 && said.len() == 1 && said[0].contains("right again"), "{said:?}");
    // Half of it, for one look.
    here.write(WORDS, "clock = \"Uh");
    assert!(run.worker.step(&run.wanted, &mut Vec::new).is_none());
    here.write(WORDS, "clock = \"Zeit\"\n");
    run.takes(&[]);
    assert_eq!(run.now().words.get(Word::Clock), "Zeit");
    fs::remove_file(here.0.join(WORDS)).unwrap();
    run.takes(&[]);
    assert_eq!(run.now().words.get(Word::Clock), "Clock");
    // At the start what is right in it counts.
    here.write(WORDS, "clock = \"Uhr\"\nday = 3\n");
    let mut run = here.start();
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("line 2"), "{said:?}");
    assert_eq!(run.now().words.get(Word::Clock), "Uhr");
}

/// Files as 0.2.0 wrote them.
#[test]
fn settings_of_0_2_0_survive() {
    let here = Here::new("old");
    let shared =
        "# mine\nskin = \"paper\"\nlayout = \"default\"\n[minimap]\nsize = 300\n[widgets]\nclock = { show = true }\n";
    let own =
        "skin = \"moss\"\nlayout = \"corners\"\nopen = \"f7\"\n[minimap]\nfades = true\n[widgets]\nlock = { at = 3 }\n";
    here.write(SHARED, shared);
    here.write(OWN, own);
    let mut run = here.start();
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("are themes now"), "{said:?}");
    assert!(said[0].contains("settings/Tester before themes.toml"), "{said:?}");
    assert_eq!(here.read("settings/Tester before themes.toml").as_deref(), Some(own));
    assert_eq!(here.read(SHARED).as_deref(), Some(shared), "nothing in it says anything else now");
    let new = here.read(OWN).unwrap();
    assert!(!new.contains("skin") && !new.contains("widgets") && new.contains("[buttons.\"paper/paper\"]"), "{new}");
    let check = |run: &Run| {
        assert_eq!(run.shared.stands[Widget::Minimap].size, Some(300.0));
        assert_eq!((run.shared.shows[Part::Clock as usize], run.own.fades), (Some(true), Some(true)));
        let moved = run.own.buttons[&Choice::default()];
        assert_eq!(moved.at[Part::Lock as usize], Some(Place::Rim(3.0)));
        assert!(run.own.open.flatten().is_some());
    };
    check(&run);
    // The next session has nothing to say.
    let mut again = here.start();
    assert_eq!(again.go().1, [""; 0]);
    check(&again);
    assert_eq!(fs::read_dir(here.0.join("settings")).unwrap().count(), 7);

    // One with a mistake as well stays as it is until the player changes something.
    here.write(OWN, "skin = \"moss\"\nopen = 7\n");
    let mut run = here.start();
    let (_, said) = run.go();
    assert!(said.len() == 1 && said[0].contains("line 2"), "{said:?}");
    assert!(here.read(OWN).unwrap().contains("moss"));
}

/// Whoever unpacked only a part of the zip has to hear of that, and not only see that there are no maps.
#[test]
fn a_pack_that_is_missing_or_damaged_is_told_once_without_the_folder() {
    for break_it in [
        |maps: &PathBuf| fs::remove_dir_all(maps).unwrap(),
        |maps: &PathBuf| fs::write(maps.join("index.json.zst"), b"").unwrap(),
        |maps: &PathBuf| {
            let old = compress_to_vec(&br#"{"format":1,"names":{},"zones":{}}"#[..], Fastest);
            fs::write(maps.join("index.json.zst"), old).unwrap();
        },
    ] {
        let here = Here::new("damaged");
        break_it(&here.0.join("maps"));
        let mut run = here.start();
        let (mut said, mut logged) = (vec![], vec![]);
        for _ in 0..200 {
            match run.worker.step(&run.wanted, &mut Vec::new) {
                Some(Done::Say(line)) => said.push(line),
                Some(Done::Log(line)) => logged.push(line),
                _ => {}
            }
        }
        assert!(said.len() == 1 && said[0].contains("unpack the whole zip"), "{said:?}");
        assert!(logged.len() == 1 && logged[0].contains("\"index\""), "{logged:?}");
        assert!(!logged[0].contains(here.0.to_str().unwrap()), "{logged:?}");
    }
}

#[test]
fn only_a_player_without_any_file_of_ours_is_new() {
    let here = Here::new("new");
    // A package that somebody put there first.
    fs::create_dir_all(here.0.join("settings/themes")).unwrap();
    let is_new = || {
        let mut run = here.start();
        run.go();
        run.first_start
    };
    assert_eq!([is_new(), is_new()], [true, false]);
    let old = Here::new("not-new");
    old.write("settings/Tester.toml", "");
    let mut run = old.start();
    run.go();
    assert!(!run.first_start);
}
