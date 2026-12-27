//! The files that people write: the themes, the words and the players' settings. Reads them again when they change, says in plain
//! words what is wrong in one, and writes the settings.
//!
//! Each file has its own last good contents. While the map runs, one with a mistake changes nothing; at the start there is nothing
//! to go on with, so what is right in it counts. A mistake is told when two looks in a row find the same file, as a program may
//! still be writing it at the first.
use crate::{look::Look, themes::Themes};
use rm_core::{
    read::Mistake,
    settings::{self, Settings},
    state::Name,
    widget::{PerWidget, Widget},
    words::Words,
    work::{Done, Files as Loaded, Wanted},
};
use std::{
    collections::{BTreeMap, BTreeSet, VecDeque},
    fs,
    io::{self, Write},
    path::{Path, PathBuf},
    sync::Arc,
    time::{Duration, Instant, SystemTime},
};

/// Between two looks at the files, and from a player's last change to its writing.
const EVERY: Duration = Duration::from_secs(1);
/// So long the map waits for its theme. A package can take for ever, such as one on a disk that is not there now.
const LONGEST: Duration = Duration::from_secs(5);
/// The longest text file. Nobody writes a longer one by hand.
const TEXT_LIMIT: u64 = 256 << 10;
/// The longest line for chat, in bytes.
const LINE: usize = 900;
/// So many copies of one file get a number of their own.
const MANY: usize = 1000;

#[derive(Clone, Copy, Debug, PartialEq, Hash)]
pub struct Stamp {
    pub time: Option<SystemTime>,
    pub size: u64,
}

/// The settings and the words, and when they were changed.
type Stamps = BTreeMap<PathBuf, Stamp>;

pub struct Files {
    settings: PathBuf,
    every: Duration,
    looked: Option<Instant>,
    stamps: Stamps,
    /// Files with a mistake, as they were then, and whether that was told.
    wrong: BTreeMap<PathBuf, (Stamp, bool)>,
    /// Files that are there but could not be read, such as one that another program holds: each look tries again, and none of them
    /// is written over.
    unread: BTreeSet<PathBuf>,

    pub themes: Themes,
    words: Arc<Words>,
    /// Whose settings the core still has to hear of: they wait for the themes that they name.
    later: Option<[bool; 2]>,
    /// Since when.
    waits: Instant,
    /// The number of the last zip that somebody asked for.
    zips: u32,

    me: Name,
    own: Settings,
    shared: Settings,
    /// The version and the number of resets of the last `Keep`.
    kept: [u32; 2],
    /// How often `shared` and `own` came from their files.
    read: [u32; 2],
    /// The player's last change that is not written yet.
    changed: Option<Instant>,
    /// It is one of the settings of all characters, and maybe of both.
    shares: bool,
    /// Chat said that skins and layouts are themes now.
    told_old: bool,
    /// Texts that cannot be written were told once.
    cannot_write: bool,
    first_start: bool,
    out: VecDeque<Done>,
}

impl Files {
    pub fn new(themes: PathBuf, settings: PathBuf) -> Self {
        let themes = Themes::new(themes, settings.clone());
        Self {
            settings,
            every: EVERY,
            looked: None,
            stamps: Stamps::new(),
            wrong: BTreeMap::new(),
            unread: BTreeSet::new(),
            themes,
            words: Arc::new(Words::ours()),
            later: None,
            waits: Instant::now(),
            zips: 0,
            me: Name::default(),
            own: Settings::default(),
            shared: Settings::default(),
            kept: [0; 2],
            read: [0; 2],
            changed: None,
            shares: false,
            told_old: false,
            cannot_write: false,
            first_start: false,
            out: VecDeque::new(),
        }
    }

    /// For tests, which have no time.
    pub fn look_every(&mut self, every: Duration) {
        self.every = every;
    }

    pub fn look_of(&self, widget: Widget) -> &Look {
        self.themes.look_of(widget)
    }

    /// What is new in the files or was changed by the player.
    pub fn step(&mut self, wanted: &Wanted) -> Option<Done> {
        if self.looked.is_none() {
            // Before anything is written. Only the folder of the themes can be there, with one that somebody else made.
            let files = fs::read_dir(&self.settings).into_iter().flatten().flatten();
            self.first_start = !files.into_iter().any(|entry| entry.path().is_file());
            self.themes.make_folder();
            self.look();
        }
        self.take(wanted);
        if self.looked.is_none_or(|t| t.elapsed() >= self.every) {
            self.themes.look();
            let [shared, own, words] = self.look_again();
            if shared || own || words {
                self.tell(shared, own);
            }
        }
        if self.changed.is_some_and(|t| t.elapsed() >= self.every) {
            self.save();
        }
        if wanted.zip.0 != self.zips {
            self.zips = wanted.zip.0;
            let says = self.themes.zip(wanted.zip.1);
            self.say(says);
        }
        for line in std::mem::take(&mut self.themes.says) {
            self.say(line);
        }
        for line in std::mem::take(&mut self.themes.console) {
            self.out.push_back(Done::Console(plain(line)));
        }
        if std::mem::take(&mut self.themes.is_new) {
            self.tell(false, false);
        }
        if let Some([shared, own]) = self.later.take_if(|_| self.themes.settled() || self.waits.elapsed() > LONGEST) {
            self.tell(shared, own);
        }
        self.out.pop_front()
    }

    /// The last step: writes what is not written yet.
    pub fn finish(&mut self, wanted: &Wanted) {
        if self.looked.is_some() {
            self.take(wanted);
            self.save();
        }
    }

    /// A line for chat.
    fn say(&mut self, line: String) {
        self.out.push_back(Done::Say(plain(line)));
    }

    fn wait(&mut self) {
        if self.later.is_none() {
            (self.later, self.waits) = (Some([false; 2]), Instant::now());
        }
    }

    fn tell(&mut self, shared: bool, own: bool) {
        if let Some(later) = &mut self.later {
            (later[0], later[1]) = (later[0] || shared, later[1] || own);
            return;
        }
        self.read[0] += u32::from(shared);
        self.read[1] += u32::from(own);
        self.out.push_back(Done::Files(Box::new(Loaded {
            worn: self.themes.worn.clone(),
            words: self.words.clone(),
            packs: self.themes.packs.clone(),
            shared: shared.then(|| self.shared.clone()),
            own: own.then(|| (self.me, self.own.clone())),
            read: self.read,
            first_start: std::mem::take(&mut self.first_start),
        })));
    }

    // ---- What the player does ----

    fn take(&mut self, wanted: &Wanted) {
        let keep = &wanted.keep;
        if keep.version != self.kept[0] {
            let mine = keep.who == self.me;
            let reset = keep.resets != self.kept[1];
            if reset {
                // The file as it was, with the last changes.
                self.save();
            }
            self.kept = [keep.version, keep.resets];
            // Both or none, as "use for all characters" moves what is in one to the other. A file that was changed since then
            // wins, and the core hears of it.
            let mut counts = keep.read[0] == self.read[0] && (!mine || keep.read[1] == self.read[1]);
            if reset && counts {
                let shared = (keep.shared != self.shared).then(|| self.shared_path());
                let own = self.path_of(self.me).filter(|_| mine);
                counts = self.put_aside(own) && self.put_aside(shared);
            }
            if counts {
                self.shares |= keep.shared != self.shared;
                self.shared = keep.shared.clone();
                if mine {
                    self.own = keep.own.clone();
                } else if let Some(path) = self.path_of(keep.who) {
                    // Somebody else plays by now.
                    self.write(&path, &keep.own);
                }
            }
            self.changed = Some(Instant::now());
            self.choose();
            if !counts {
                self.tell(true, mine);
            }
        }
        if wanted.me != self.me && !wanted.me.is_empty() {
            self.save();
            (self.me, self.own) = (wanted.me, Settings::default());
            if let Some(path) = self.path_of(self.me) {
                self.own = self.read_settings(&path, None);
                self.stamps.extend(stamp(&path).map(|s| (path, s)));
            }
            self.choose();
            // So that nobody sees another theme first than their own.
            self.wait();
            self.tell(false, true);
        }
    }

    /// The themes that the settings name.
    fn choose(&mut self) {
        self.themes.choose(PerWidget::new(|widget| {
            self.own.themes[widget].or(self.shared.themes[widget]).unwrap_or_default()
        }));
    }

    // ---- What is in the folders ----

    fn shared_path(&self) -> PathBuf {
        self.settings.join("default.toml")
    }

    fn words_path(&self) -> PathBuf {
        self.settings.join("my-words.toml")
    }

    /// Only for a name that can be one of a file. One that is ours or that Windows keeps for itself gets a _ behind it.
    fn path_of(&self, who: Name) -> Option<PathBuf> {
        let name = who.as_str();
        let ours = ["default", "pins"].iter().any(|own| name.eq_ignore_ascii_case(own));
        let taken = ours || settings::is_device(name);
        let file = if taken { format!("{name}_") } else { settings::folder(name)?.text() };
        Some(self.settings.join(format!("{file}.toml")))
    }

    fn list(&self) -> Stamps {
        let all = [Some(self.shared_path()), self.path_of(self.me), Some(self.words_path())];
        all.into_iter().flatten().filter_map(|path| Some((path.clone(), stamp(&path)?))).collect()
    }

    // ---- Reading ----

    /// The first look: everything.
    fn look(&mut self) {
        self.looked = Some(Instant::now());
        self.stamps = self.list();
        self.shared = self.read_settings(&self.shared_path(), None);
        self.read_words(true);
        self.choose();
        self.themes.look();
        // Nobody sees another look first than their own, and each of them is a package.
        self.wait();
        self.tell(true, false);
    }

    /// Reads what changed since the last look, and what had a mistake then. Says whether the settings of all characters, those of
    /// this one, or the words are new.
    fn look_again(&mut self) -> [bool; 3] {
        self.looked = Some(Instant::now());
        let now = self.list();
        let doubts: Vec<_> =
            self.wrong.iter().filter(|(_, (_, told))| !told).map(|(path, (stamp, _))| (path.clone(), *stamp)).collect();
        if now == self.stamps && doubts.is_empty() && self.unread.is_empty() {
            return [false; 3];
        }
        let unread = std::mem::take(&mut self.unread);
        let before = std::mem::replace(&mut self.stamps, now.clone());
        let other = |path: &Path| {
            now.get(path) != before.get(path) || unread.contains(path) || doubts.iter().any(|(doubt, _)| doubt == path)
        };
        let (shared_path, own_path) = (self.shared_path(), self.path_of(self.me));
        let [shared, own] = [other(&shared_path), own_path.as_deref().is_some_and(&other)];
        let words = other(&self.words_path());

        let mut new = [false; 3];
        if shared {
            let read = self.read_settings(&shared_path, Some(self.shared.clone()));
            new[0] = read != self.shared;
            self.shared = read;
        }
        if let Some(path) = own_path.filter(|_| own) {
            let read = self.read_settings(&path, Some(self.own.clone()));
            new[1] = read != self.own;
            self.own = read;
            // Whoever wrote the file meant it, whatever the player did in the last second.
            self.changed.take_if(|_| new[1] && !self.shares);
        }
        if self.changed.is_some() && self.shares && (new[0] || new[1]) {
            // Half of that would lose what was to move from one file to the other, so both are as they are written.
            self.shared = self.read_settings(&shared_path, Some(self.shared.clone()));
            if let Some(path) = self.path_of(self.me) {
                self.own = self.read_settings(&path, Some(self.own.clone()));
            }
            (new[0], new[1], self.changed, self.shares) = (true, true, None, false);
        }
        if words {
            new[2] = self.read_words(false);
        }
        if new[0] || new[1] {
            self.choose();
        }
        // Nobody needs these any more: they are gone.
        for (path, stamp) in doubts {
            if self.wrong.get(&path) == Some(&(stamp, false)) {
                self.wrong.remove(&path);
            }
        }
        new
    }

    /// The words that the player has instead of ours. Says whether any is another one now.
    fn read_words(&mut self, first: bool) -> bool {
        let (path, mut words) = (self.words_path(), Words::ours());
        let counts = match text(&path) {
            Ok(text) => {
                let mistakes = words.read(&text).0;
                self.judge(&path, &mistakes, first)
            }
            Err(e) if e.kind() == io::ErrorKind::NotFound => {
                self.wrong.remove(&path);
                true
            }
            Err(e) => {
                self.unreadable(&path, &e, first);
                false
            }
        };
        let new = counts && *self.words != words;
        if new {
            self.words = Arc::new(words);
        }
        new
    }

    /// Whether what was read of a file counts, and tells what is wrong with it. `first`: there is nothing to go on with.
    fn judge(&mut self, path: &Path, mistakes: &[Mistake], first: bool) -> bool {
        let shown = self.shown(path);
        let Some(mistake) = mistakes.first() else {
            if let Some((_, true)) = self.wrong.remove(path) {
                self.say(format!("{shown} is right again."));
            }
            return true;
        };
        let stamp = stamp(path).unwrap_or(Stamp { time: None, size: 0 });
        let same = self.wrong.get(path).copied().filter(|(before, _)| *before == stamp);
        let told = same.is_some_and(|(_, told)| told);
        let tells = !told && (same.is_some() || first);
        self.wrong.insert(path.into(), (stamp, told || tells));
        if tells {
            let more = match mistakes.len() - 1 {
                0 => String::new(),
                1 => " There is one more mistake below it.".into(),
                n => format!(" There are {n} more mistakes below it."),
            };
            self.say(format!("{shown}, line {}: {}{more}", mistake.line, mistake.says));
        }
        first
    }

    /// One that is there but cannot be read. `judge` says whether that is told and what counts.
    fn unreadable(&mut self, path: &Path, why: &io::Error, first: bool) -> bool {
        // One that is too large stays so until it changes.
        if why.kind() != io::ErrorKind::FileTooLarge {
            self.unread.insert(path.into());
        }
        let says = format!("The map cannot read this file: {why}.");
        self.judge(path, &[Mistake { line: 1, says }], first)
    }

    /// As somebody finds it: the path inside our folder.
    fn shown(&self, path: &Path) -> String {
        let above = self.settings.parent().unwrap_or(&self.settings);
        path.strip_prefix(above).unwrap_or(path).to_string_lossy().replace('\\', "/")
    }

    // ---- The settings ----

    /// `before`: what counts while there is a mistake in the file. `None`: it is read for the first time.
    fn read_settings(&mut self, path: &Path, before: Option<Settings>) -> Settings {
        let text = match text(path) {
            Ok(text) => text,
            // Without the file all is as at the start.
            Err(e) if e.kind() == io::ErrorKind::NotFound => {
                self.wrong.remove(path);
                return Settings::default();
            }
            Err(e) => {
                self.unreadable(path, &e, before.is_none());
                return before.unwrap_or_default();
            }
        };
        self.cannot_write = false; // whatever comes now is to be told
        let mut read = Settings::default();
        let (mistakes, old) = read.read(&text);
        if old && mistakes.is_empty() {
            self.move_old(path, &read);
        }
        if self.judge(path, &mistakes, before.is_none()) { read } else { before.unwrap_or_default() }
    }

    /// A file of 0.2.0 that names a skin or a layout which we do not have: the player's own. It is written without them, after a copy.
    fn move_old(&mut self, path: &Path, settings: &Settings) {
        let copy = beside(path, " before themes");
        let kept = fs::copy(path, &copy).is_ok();
        if !std::mem::replace(&mut self.told_old, true) {
            let more =
                if kept { format!(" Your settings as they were are in {}.", self.shown(&copy)) } else { String::new() };
            self.say(format!(
                "Skins and layouts are themes now, so your own one is not used any more. GUIDE.md in the folder data/themes says how to make a theme of it. \
                 Its files stay where they are.{more}"
            ));
        }
        if kept {
            self.write(path, settings);
        }
    }

    /// Writes what the player changed, if that is not in the files yet.
    fn save(&mut self) {
        let (own, shared) = (self.path_of(self.me), self.shared_path());
        // Somebody else may have written them since the last look.
        let other = |path: &PathBuf| stamp(path) != self.stamps.get(path).copied();
        if self.changed.is_some() && (own.as_ref().is_some_and(other) || other(&shared)) {
            let [shared, own, look] = self.look_again();
            if shared || own || look {
                self.tell(shared, own);
            }
        }
        if self.changed.take().is_none() {
            return;
        }
        // What moves to the settings of all characters has to be there before it goes from those of this one.
        let done = (!self.shares || self.write(&shared, &self.shared.clone()))
            && own.is_none_or(|path| self.write(&path, &self.own.clone()));
        // Again in a moment.
        self.changed = (!done).then(Instant::now);
        self.shares &= !done;
    }

    /// False when it is still to be written.
    fn write(&mut self, path: &Path, settings: &Settings) -> bool {
        if self.settings.as_os_str().is_empty() {
            return true; // the preview has none
        }
        let old = match text(path) {
            Ok(old) => Some(old),
            Err(e) if e.kind() == io::ErrorKind::NotFound => None,
            // Never over something that nobody has read.
            Err(e) => return self.not_written(path, &e.to_string()),
        };
        if self.unread.contains(path) {
            return self.not_written(path, "it could not be read before");
        }
        // One that says the same may have comments in it that somebody wrote.
        let same = |old: &String| {
            let mut there = Settings::default();
            there.read(old) == (vec![], false) && there == *settings
        };
        if old.as_ref().is_some_and(same) || old.is_none() && *settings == Settings::default() {
            return true;
        }
        let copy = beside(path, " with mistakes");
        let wrong = self.wrong.contains_key(path);
        let write = || -> io::Result<()> {
            let keep = || if wrong { fs::copy(path, &copy).map(|_| ()) } else { Ok(()) };
            let Some(text) = settings.write() else { return keep().and_then(|()| fs::remove_file(path)) };
            fs::create_dir_all(&self.settings)?;
            // Another file first, so that there is always a whole one, whatever happens to the game.
            let new = path.with_extension("new");
            let mut file = fs::File::create(&new)?;
            file.write_all(text.as_bytes())?;
            file.sync_all()?;
            drop(file);
            keep()?;
            fs::rename(&new, path)
        };
        if let Err(e) = write() {
            if wrong {
                _ = fs::remove_file(&copy); // the next try makes another one
            }
            return self.not_written(path, &e.to_string());
        }
        self.cannot_write = false;
        if self.wrong.remove(path).is_some() {
            let copy = self.shown(&copy);
            self.say(format!("{} is written new. The one with the mistakes is now {copy}.", self.shown(path)));
        }
        self.stamps.remove(path);
        self.stamps.extend(stamp(path).map(|s| (path.into(), s)));
        true
    }

    /// Told once, until something could be written again.
    fn not_written(&mut self, path: &Path, why: &str) -> bool {
        if !std::mem::replace(&mut self.cannot_write, true) {
            self.say(format!(
                "The map cannot write {}: {why}. As long as that is so, what you change is lost when the game ends.",
                self.shown(path)
            ));
        }
        false
    }

    /// Before a reset: somebody may want it back. False when it has to stay, and nothing is reset.
    fn put_aside(&mut self, path: Option<PathBuf>) -> bool {
        let Some(path) = path.filter(|p| p.is_file()) else { return true };
        let to = beside(&path, " before reset");
        let done = fs::rename(&path, &to);
        let [from, to] = [&path, &to].map(|p| self.shown(p));
        if let Err(e) = done {
            self.say(format!("Nothing is undone, as the map cannot give {from} the name {to}: {e}."));
            return false;
        }
        self.wrong.remove(&path);
        self.stamps.remove(&path);
        self.say(format!("All is as at the start. What you had is now {to}; to get it back, name it {from} again."));
        true
    }
}

/// As a line for chat, cut when a file has something endless in it.
fn plain(mut line: String) -> String {
    // Some have a meaning for the game's chat, and some turn the direction of the text. A line can have pieces of a file.
    line.retain(|c| {
        !c.is_control() && !matches!(c, '\u{200b}'..='\u{200f}' | '\u{2028}'..='\u{202e}' | '\u{2060}'..='\u{206f}')
    });
    if line.len() > LINE {
        let end = (0..=LINE).rev().find(|n| line.is_char_boundary(*n)).unwrap_or(0);
        line.truncate(end);
        line.push_str("...");
    }
    line
}

/// The same file with something after its name, and a number when there is one like that already.
pub fn beside(path: &Path, more: &str) -> PathBuf {
    let name = path.file_stem().unwrap_or_default().to_string_lossy();
    let nth = |n: usize| {
        path.with_file_name(format!("{name}{more}{}.toml", if n > 1 { format!(" {n}") } else { String::new() }))
    };
    (1..MANY).map(nth).find(|p| !p.exists()).unwrap_or_else(|| nth(MANY))
}

fn text(path: &Path) -> io::Result<String> {
    Ok(String::from_utf8_lossy(&bytes(path, TEXT_LIMIT)?).into_owned())
}

pub fn bytes(path: &Path, most: u64) -> io::Result<Vec<u8>> {
    if fs::metadata(path)?.len() > most {
        return Err(io::Error::new(io::ErrorKind::FileTooLarge, format!("it has more than {} KB", most >> 10)));
    }
    fs::read(path)
}

pub fn stamp(path: &Path) -> Option<Stamp> {
    let about = fs::metadata(path).ok().filter(|m| m.is_file())?;
    Some(Stamp { time: about.modified().ok(), size: about.len() })
}
