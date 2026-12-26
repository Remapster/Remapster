//! The file of the pins, `pins.toml` beside the settings. The pins are the players' own work, so it is looked after with more care than
//! the settings: every change goes on the file as it is at that moment, with a lock, as another game may write it too. One that
//! cannot be read is never written over; what was changed waits until somebody has put it right.
use crate::files::{Stamp, beside, bytes, stamp};
use rm_core::{
    pins::{self, Change, FILE, Pin},
    read::Mistake,
    work::Done,
};
use std::{
    collections::{BTreeMap, VecDeque},
    fs::{self, File, TryLockError},
    io::{self, Write},
    path::PathBuf,
    sync::Arc,
    time::{Duration, Instant},
};

/// Between two looks at the file, and from the player's last change to its writing.
const EVERY: Duration = Duration::from_secs(1);
/// A pin that is dragged for a long time is written meanwhile, too.
const LONGEST: Duration = Duration::from_secs(10);
/// How often somebody asks for the lock at the end of a session, and how long.
const AGAIN: Duration = Duration::from_millis(10);
const AT_THE_END: Duration = Duration::from_secs(2);

pub struct PinFile {
    folder: PathBuf,
    every: Duration,
    looked: Option<Instant>,
    /// The file as it was read last, and what was in it.
    stamp: Option<Stamp>,
    pins: Vec<Pin>,
    /// It has a mistake, or cannot be read at all, and whether that was told. A mistake is told when two looks find it, as somebody may
    /// still be writing the file at the first.
    wrong: Option<(Mistake, bool)>,
    good: bool,

    /// What the core wants now, with when the last of it came and the first that waits.
    changes: Arc<Vec<Change>>,
    last: Option<Instant>,
    first: Option<Instant>,
    /// What is in the file of these changes, by their numbers: what they made of the pin by then.
    done: Vec<(u32, Option<Pin>)>,
    /// The file was kept as it was before this session changed it.
    kept: bool,
    cannot_write: bool,
    out: VecDeque<Done>,
}

/// Why something was not written.
enum Not {
    /// Another game writes just now.
    Now,
    Because(String),
}

impl From<io::Error> for Not {
    fn from(e: io::Error) -> Self {
        Self::Because(e.to_string())
    }
}

impl PinFile {
    /// `folder`: of the settings. Empty: there is none, as in a preview, and nothing is read or written.
    pub fn new(folder: PathBuf) -> Self {
        Self {
            folder,
            every: EVERY,
            looked: None,
            stamp: None,
            pins: Vec::new(),
            wrong: None,
            good: true,
            changes: Arc::default(),
            last: None,
            first: None,
            done: Vec::new(),
            kept: false,
            cannot_write: false,
            out: VecDeque::new(),
        }
    }

    pub fn look_every(&mut self, every: Duration) {
        self.every = every;
    }

    fn path(&self) -> PathBuf {
        self.folder.join("pins.toml")
    }

    /// `zones`: their names, for the comments in the file.
    pub fn step(&mut self, changes: &Arc<Vec<Change>>, zones: &BTreeMap<u16, String>) -> Option<Done> {
        self.take(changes);
        if self.looked.is_none_or(|t| t.elapsed() >= self.every) {
            self.look();
        }
        if self.waits() && self.good {
            let every = self.every;
            let since = |t: Option<Instant>, time| t.is_none_or(|t| t.elapsed() >= time);
            if since(self.last, every) || since(self.first, LONGEST) {
                match self.save(zones) {
                    Ok(()) => (self.first, self.cannot_write) = (None, false),
                    // Not at once again, so that nobody waits for this thread.
                    Err(Not::Now) => self.last = Some(Instant::now() - every + AGAIN.min(every)),
                    Err(Not::Because(why)) => {
                        self.last = Some(Instant::now());
                        self.first = self.last;
                        self.not_written(&why);
                    }
                }
            }
        }
        self.out.pop_front()
    }

    /// The last step: writes what is not written yet.
    pub fn finish(&mut self, changes: &Arc<Vec<Change>>, zones: &BTreeMap<u16, String>) {
        self.take(changes);
        let began = Instant::now();
        while self.waits() && self.looked.is_some() {
            match self.save(zones) {
                Err(Not::Now) if began.elapsed() < AT_THE_END => std::thread::sleep(AGAIN),
                _ => break,
            }
        }
    }

    fn take(&mut self, changes: &Arc<Vec<Change>>) {
        if !Arc::ptr_eq(changes, &self.changes) {
            // Those that the core has heard of are not among them any more.
            self.done.retain(|(id, _)| changes.iter().any(|c| c.id == *id));
            self.changes = changes.clone();
            if self.waits() {
                self.last = Some(Instant::now());
                self.first = self.first.or(self.last);
            }
        }
    }

    /// What is still to be written.
    fn left(&self) -> Vec<Change> {
        let left = self.changes.iter().filter_map(|change| {
            let done = self.done.iter().find(|(id, _)| *id == change.id);
            match done {
                Some((_, to)) if *to == change.to => None,
                // It went on after it was written.
                Some((_, to)) => Some(Change { from: to.clone(), ..change.clone() }),
                None => Some(change.clone()),
            }
        });
        left.collect()
    }

    fn waits(&self) -> bool {
        self.changes.iter().any(|c| !self.done.iter().any(|(id, to)| *id == c.id && *to == c.to))
    }

    fn tell(&mut self) {
        self.out.push_back(Done::Pins { pins: self.pins.clone(), applied: self.done.clone(), good: self.good });
    }

    fn say(&mut self, line: String) {
        self.out.push_back(Done::Say(line));
    }

    /// The folder and the name, as somebody finds it.
    fn shown(&self, name: &str) -> String {
        let folder = self.folder.file_name().unwrap_or_default().to_string_lossy();
        format!("{folder}/{name}")
    }

    /// Reads the file if it changed, or if something was wrong with it.
    fn look(&mut self) {
        let first = self.looked.replace(Instant::now()).is_none();
        let path = self.path();
        let now = if self.folder.as_os_str().is_empty() { None } else { stamp(&path) };
        if !first && now == self.stamp && self.good && self.wrong.as_ref().is_none_or(|(_, told)| *told) {
            return;
        }
        let same = now == self.stamp;
        self.stamp = now;
        let (read, unread) = match now.map(|_| read(&path)) {
            None => (pins::Read::default(), false),
            Some(Ok(read)) => (read, false),
            // Deleted between the two.
            Some(Err(e)) if e.kind() == io::ErrorKind::NotFound => (pins::Read::default(), false),
            Some(Err(e)) => {
                let says = format!("The map cannot read this file: {e}.");
                (pins::Read { broken: true, mistakes: vec![Mistake { line: 1, says }], ..Default::default() }, true)
            }
        };
        let good = !read.broken;
        let count = read.mistakes.len();
        match read.mistakes.into_iter().next() {
            None => {
                if self.wrong.take().is_some_and(|(_, told)| told) {
                    self.say(format!("{} is right again.", self.shown("pins.toml")));
                }
            }
            Some(mistake) => {
                let told = self.wrong.as_ref().is_some_and(|(before, told)| *told && *before == mistake && same);
                if !told && (first || same) {
                    let line = if unread { String::new() } else { format!(", line {}", mistake.line) };
                    let more =
                        if count > 1 { format!(" There are more mistakes: {count} in all.") } else { String::new() };
                    let so = if read.broken {
                        " Until that is right, the pins on the maps stay as they were, and none can be changed."
                    } else {
                        ""
                    };
                    self.say(format!("{}{line}: {}{more}{so}", self.shown("pins.toml"), mistake.says));
                }
                self.wrong = Some((mistake, told || first || same));
            }
        }
        let new = if good && read.pins != self.pins {
            self.pins = read.pins;
            true
        } else {
            false
        };
        if first || new || good != self.good {
            self.good = good;
            self.tell();
        }
    }

    /// Puts the changes on the file as it is now.
    fn save(&mut self, zones: &BTreeMap<u16, String>) -> Result<(), Not> {
        let left = self.left();
        let applied = self.changes.iter().map(|c| (c.id, c.to.clone())).collect();
        if self.folder.as_os_str().is_empty() {
            left.iter().for_each(|change| change.apply(&mut self.pins));
            self.done = applied;
            self.tell();
            return Ok(());
        }
        fs::create_dir_all(&self.folder)?;
        let lock = File::options().create(true).truncate(false).write(true).open(self.folder.join("pins.lock"))?;
        match lock.try_lock() {
            Ok(()) => {}
            Err(TryLockError::WouldBlock) => return Err(Not::Now),
            // A folder on a network drive may know no locks. Writing without one is better than not at all.
            Err(TryLockError::Error(_)) => {}
        }
        let path = self.path();
        let there = path.try_exists()?;
        let now = if there { read(&path)? } else { pins::Read::default() };
        if now.broken {
            // The next look tells about it.
            return Err(Not::Because("it cannot be read".into()));
        }
        let mut new = now.pins;
        left.iter().for_each(|change| change.apply(&mut new));
        // Another file first, so that there is always a whole one, whatever happens to the game.
        let next = self.folder.join("pins.new");
        let mut file = File::create(&next)?;
        file.write_all(pins::write(&new, zones).as_bytes())?;
        file.sync_all()?;
        drop(file);
        if there && !now.mistakes.is_empty() {
            let copy = beside(&path, " with mistakes");
            fs::copy(&path, &copy)?;
            let copy = copy.file_name().unwrap_or_default().to_string_lossy().into_owned();
            let line = format!(
                "{} is written new. The one with the mistakes is now {}.",
                self.shown("pins.toml"),
                self.shown(&copy)
            );
            self.say(line);
        } else if there && !self.kept {
            // For somebody who deletes the wrong pin.
            fs::copy(&path, self.folder.join("pins before.toml"))?;
        }
        fs::rename(&next, &path)?;
        self.kept = true;
        self.wrong = None;
        self.stamp = stamp(&path);
        drop(lock);
        (self.pins, self.done, self.good) = (new, applied, true);
        self.tell();
        Ok(())
    }

    /// Told once, until something could be written again.
    fn not_written(&mut self, why: &str) {
        if !std::mem::replace(&mut self.cannot_write, true) {
            let file = self.shown("pins.toml");
            self.say(format!(
                "The map cannot write {file}: {why}. As long as that is so, what you change is lost when the game ends."
            ));
        }
    }
}

fn read(path: &std::path::Path) -> io::Result<pins::Read> {
    Ok(pins::read(&String::from_utf8_lossy(&bytes(path, FILE)?)))
}

#[cfg(test)]
mod tests {
    use super::*;
    use rm_core::{pins::Look, work::MapId};

    /// One game: what it wants and what it has heard.
    struct Game {
        file: PinFile,
        changes: Arc<Vec<Change>>,
        pins: Vec<i32>,
        good: bool,
        said: Vec<String>,
        ids: u32,
    }

    fn pin(east: i32) -> Pin {
        Pin { map: MapId { zone: 1, map: 0 }, at: [east, 0], look: Look::default(), name: String::new() }
    }

    impl Game {
        fn new(folder: &std::path::Path) -> Self {
            let mut file = PinFile::new(folder.into());
            file.look_every(Duration::ZERO);
            Self { file, changes: Arc::default(), pins: vec![], good: false, said: vec![], ids: 0 }
        }
        fn change(&mut self, from: Option<i32>, to: Option<i32>) {
            self.ids += 1;
            let new = Change { id: self.ids, from: from.map(pin), to: to.map(pin) };
            self.changes = Arc::new(self.changes.iter().cloned().chain([new]).collect());
        }
        fn step(&mut self) -> bool {
            let Some(done) = self.file.step(&self.changes, &BTreeMap::new()) else { return false };
            match done {
                Done::Pins { pins, applied, good } => {
                    let left = self.changes.iter().filter(|c| !applied.contains(&(c.id, c.to.clone())));
                    self.changes = Arc::new(left.cloned().collect());
                    (self.pins, self.good) = (pins.iter().map(|p| p.at[0]).collect(), good);
                }
                Done::Say(line) => self.said.push(line),
                _ => panic!(),
            }
            true
        }
        fn rest(&mut self) -> Vec<i32> {
            let mut quiet = 0;
            while quiet < 3 {
                quiet = if self.step() { 0 } else { quiet + 1 };
            }
            self.pins.clone()
        }
    }

    fn folder(name: &str) -> PathBuf {
        let folder = std::env::temp_dir().join(format!("rm-pins-{name}-{}", std::process::id())).join("settings");
        let _ = fs::remove_dir_all(&folder);
        folder
    }

    fn there(folder: &std::path::Path) -> Vec<i32> {
        read(&folder.join("pins.toml")).unwrap().pins.iter().map(|p| p.at[0]).collect()
    }

    #[test]
    fn two_games_do_not_lose_each_others_pins() {
        let folder = folder("two");
        let (mut a, mut b) = (Game::new(&folder), Game::new(&folder));
        assert!(a.rest().is_empty() && b.rest().is_empty() && a.good && !folder.exists());
        a.change(None, Some(1));
        b.change(None, Some(2));
        b.change(Some(2), Some(3));
        a.rest();
        assert_eq!((b.rest(), a.rest()), (vec![1, 3], vec![1, 3]));
        // Both change the same pin: one that is changed is not deleted, and of two changes both stay.
        a.change(Some(1), None);
        b.change(Some(1), Some(4));
        a.change(Some(3), Some(5));
        b.change(Some(3), Some(6));
        a.rest();
        b.rest();
        assert_eq!(a.rest(), b.rest());
        let mut all = a.pins.clone();
        all.sort();
        assert_eq!((all, a.said.len() + b.said.len()), (vec![4, 5, 6], 0));
        // The end of a session writes what waits.
        b.file.look_every(Duration::from_secs(9999));
        b.change(None, Some(7));
        b.file.finish(&b.changes.clone(), &BTreeMap::new());
        assert!(there(&folder).contains(&7));
        fs::remove_dir_all(folder.parent().unwrap()).unwrap();
    }

    #[test]
    fn many_threads_at_once_lose_nothing() {
        let folder = folder("many");
        std::thread::scope(|s| {
            for game in 0..4 {
                let folder = &folder;
                s.spawn(move || {
                    let mut own = Game::new(folder);
                    for n in 0..25 {
                        own.change(None, Some(game * 100 + n));
                        own.step();
                    }
                    while !own.changes.is_empty() {
                        own.step();
                        std::thread::sleep(Duration::from_millis(1));
                    }
                });
            }
        });
        let mut all = there(&folder);
        all.sort();
        assert_eq!(all, (0..4).flat_map(|g| (0..25).map(move |n| g * 100 + n)).collect::<Vec<_>>());
        fs::remove_dir_all(folder.parent().unwrap()).unwrap();
    }

    #[test]
    fn a_change_that_goes_on_after_it_was_written_is_no_second_pin() {
        let folder = folder("grows");
        let mut a = Game::new(&folder);
        a.change(None, Some(1));
        // It is written, but the core has not heard of that when the same change grows.
        let changes = a.changes.clone();
        assert!(a.file.step(&changes, &BTreeMap::new()).is_some());
        a.file.step(&changes, &BTreeMap::new());
        assert_eq!(there(&folder), [1]);
        a.changes = Arc::new(vec![Change { id: 1, from: None, to: Some(pin(2)) }]);
        assert_eq!((a.rest(), there(&folder)), (vec![2], vec![2]));
        assert!(a.changes.is_empty());
        fs::remove_dir_all(folder.parent().unwrap()).unwrap();
    }

    #[test]
    fn a_file_that_cannot_be_read_is_never_written_over() {
        let folder = folder("broken");
        fs::create_dir_all(&folder).unwrap();
        let path = folder.join("pins.toml");
        let mut a = Game::new(&folder);
        a.change(None, Some(1));
        assert_eq!(a.rest(), [1]);
        for broken in ["pins = [ { zone = 1, ".to_string(), "# ".repeat(FILE as usize)] {
            fs::write(&path, &broken).unwrap();
            assert_eq!((a.rest(), a.good), (vec![1], false), "what was there still shows");
            a.change(None, Some(5));
            a.rest();
            a.file.finish(&a.changes.clone(), &BTreeMap::new());
            assert_eq!(fs::read_to_string(&path).unwrap(), broken);
            // At the start too.
            let mut b = Game::new(&folder);
            assert!(b.rest().is_empty() && !b.good && b.said.len() == 1, "{:?}", b.said);
            // Somebody puts it right, and what was changed meanwhile comes to it.
            fs::write(&path, pins::write(&[pin(1), pin(2)], &BTreeMap::new())).unwrap();
            assert_eq!((a.rest(), a.good), (vec![1, 2, 5], true));
            assert_eq!(there(&folder), [1, 2, 5]);
            a.change(Some(5), None);
            a.change(Some(2), None);
            a.rest();
        }
        assert_eq!(a.said.len(), 4, "{:?}", a.said);
        assert!(a.said[0].starts_with("settings/pins.toml, line 1: ") && a.said[1].ends_with("is right again."));
        fs::remove_dir_all(folder.parent().unwrap()).unwrap();
    }

    #[test]
    fn a_file_with_a_mistake_is_kept() {
        let folder = folder("mistake");
        fs::create_dir_all(&folder).unwrap();
        let bad = "pins = [\n{ zone = 1, map = 0, at = [0.01, 0] },\n{ zone = 1, at = [0.02, 0] } ]";
        fs::write(folder.join("pins.toml"), bad).unwrap();
        let mut a = Game::new(&folder);
        assert_eq!((a.rest(), a.good), (vec![1], true));
        assert!(a.said.len() == 1 && a.said[0].contains("line 3"), "{:?}", a.said);
        a.change(None, Some(3));
        assert_eq!((a.rest(), there(&folder)), (vec![1, 3], vec![1, 3]));
        assert_eq!(fs::read_to_string(folder.join("pins with mistakes.toml")).unwrap(), bad);
        assert!(a.said.len() == 2 && a.said[1].contains("pins with mistakes.toml"));
        // What the file was before a session changed it is there to go back to.
        let mut b = Game::new(&folder);
        b.change(Some(1), None);
        b.change(None, Some(4));
        b.rest();
        assert_eq!(read(&folder.join("pins before.toml")).unwrap().pins, [pin(1), pin(3)]);
        fs::remove_dir_all(folder.parent().unwrap()).unwrap();
    }
}
