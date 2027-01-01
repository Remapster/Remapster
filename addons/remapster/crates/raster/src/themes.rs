//! Which theme packages there are, and the themes that the widgets wear.
//!
//! All of it happens in small steps, so that the map goes on meanwhile: one package or one file at a time. A theme takes over only
//! when all of it was read, and the one before stays as long as the new one cannot be used.
use crate::{
    files::{Stamp, stamp},
    guarded,
    look::{self, Composed, Content, Contents, Look, Of, compose, replaces, stem},
    marker,
    package::{Kind, Open, Pack, Package, TEXT, Wrong, kind},
    paper,
    readable::Notes,
    ship::{self, Others},
    zip,
};
use rm_core::{
    package::parts,
    read::Mistake,
    settings::Choice,
    state::Name,
    widget::{PerWidget, Widget},
    work::{self, Worn},
};
use std::{
    collections::{BTreeMap, BTreeSet, VecDeque},
    fs,
    io::Write,
    path::{Path, PathBuf},
    rc::Rc,
    sync::Arc,
};

/// The packages that are looked at. More of them than anybody has.
const PACKAGES: usize = 100;
/// So often we try to put our packages into the folder, once for each look.
const TRIES: u32 = 5;
/// Of the mistakes that chat hears of at once.
const LINES: usize = 5;
/// Our theme that looks like the game's own windows. Its pack with this name is the first of their eight looks and stands in for all others.
/// Those are packs too, from `game-2` on, which it takes by itself. No list has them.
const GAME: &str = "game";
const LOOK: &str = "game-";
/// Of a file that makes us stumble. It costs that file, and not the map.
const BROKEN: &str = "The map cannot read this file.";

fn game(pack: &str) -> Choice {
    Choice::new(Name::new(GAME), Name::new(pack))
}

/// A zip or a folder in `themes`.
struct Found {
    is_zip: bool,
    stamp: Option<Stamp>,
    /// Of a folder: `Open::mark`.
    mark: u64,
    /// `None`: it cannot be used.
    package: Option<Package>,
    /// It is a zip that we wrote, and nobody changed it. Any other package with its name goes before it.
    is_ours: bool,
    /// Another program holds it, so each look tries again.
    later: bool,
}

/// A theme that a widget wears, or will: the package, the pack and its base.
#[derive(Clone, Debug, PartialEq)]
struct Use {
    of: Choice,
    package: PathBuf,
    is_zip: bool,
    pack: String,
    base: Option<String>,
}

/// `None` is what we have in memory.
type Uses = PerWidget<Option<Use>>;

/// The files of the next themes that are still to be read, last one first.
struct Loading {
    uses: Uses,
    open: BTreeMap<PathBuf, Open>,
    left: Vec<(PathBuf, String)>,
    /// Packages in use that are damaged or gone now: what was read of them stays.
    kept: BTreeSet<PathBuf>,
}

/// A mistake that somebody hears of when two looks in a row find the same file, as a program may still be writing it at the first.
struct Told {
    /// The file on the disk, which is the zip for what is in one.
    file: PathBuf,
    stamp: Option<Stamp>,
    line: String,
    told: bool,
    /// It was found when the package was looked at, and not when a theme was put together.
    of_package: bool,
}

pub struct Themes {
    folder: PathBuf,
    settings: PathBuf,
    /// Our package is still to be put into the folder.
    ships: bool,
    /// So often that did not work. Another program can hold a file for a moment.
    failed: u32,
    found: BTreeMap<PathBuf, Found>,
    /// Still to be looked at.
    left: VecDeque<PathBuf>,
    /// Counts the looks: each has another folder in it that nobody uses.
    turn: usize,
    chosen: PerWidget<Choice>,
    /// The look of the game's own windows, which our theme `game` follows.
    game_window: u8,
    /// Those that are not there for a widget, and whether that was told.
    missing: BTreeMap<(Widget, Choice), bool>,
    uses: Uses,
    pub worn: PerWidget<Worn>,
    looks: PerWidget<Rc<Look>>,
    /// The files of the packages in use.
    contents: BTreeMap<PathBuf, (Vec<(String, Stamp)>, Contents)>,
    loading: Option<Loading>,
    /// Something changed, so the themes are to be found and maybe read again.
    changed: bool,
    /// Nothing goes on before the next look.
    waits: bool,
    /// A file of a theme could not be read, as another program holds it. The next look tries again.
    unread: bool,
    pictures: u32,
    wrong: BTreeMap<PathBuf, Told>,
    /// Of two packages with one name, the one that does not count and the one that does, when that was told.
    twice: BTreeSet<[PathBuf; 2]>,
    /// Lines for chat.
    pub says: Vec<String>,
    /// And for the console of the launcher.
    pub console: Vec<String>,
    /// All that can be chosen. Ours is the first.
    pub packs: Arc<[work::Pack]>,
    /// The themes or the list are others than the last time that somebody asked.
    pub is_new: bool,
}

impl Themes {
    /// `folder`: may be empty, and then there is only ours. `settings`: where to keep what we know of our package in it.
    pub fn new(folder: PathBuf, settings: PathBuf) -> Self {
        let ours = PerWidget::new(|widget| {
            let Composed { theme, looks, look, .. } = compose(widget, None);
            (
                Worn {
                    of: Choice::default(),
                    theme: Arc::new(theme),
                    looks: Arc::new(looks),
                    pictures: 1,
                    tones: look.tones(),
                },
                Rc::new(look),
            )
        });
        let choice = Choice::default();
        let pack = work::Pack { package: choice.package, name: choice.pack, has: PerWidget::new(|_| true) };
        Self {
            ships: !folder.as_os_str().is_empty(),
            failed: 0,
            folder,
            settings,
            found: BTreeMap::new(),
            left: VecDeque::new(),
            turn: 0,
            chosen: PerWidget::default(),
            game_window: 0,
            missing: BTreeMap::new(),
            uses: Uses::default(),
            worn: PerWidget::new(|w| ours[w].0.clone()),
            looks: PerWidget::new(|w| ours[w].1.clone()),
            contents: BTreeMap::new(),
            loading: None,
            changed: false,
            waits: false,
            unread: false,
            pictures: 1,
            wrong: BTreeMap::new(),
            twice: BTreeSet::new(),
            says: Vec::new(),
            console: Vec::new(),
            packs: Arc::new([pack]),
            is_new: false,
        }
    }

    pub fn look_of(&self, widget: Widget) -> &Look {
        &self.looks[widget]
    }

    /// Makes the folder, so that everybody finds it.
    pub fn make_folder(&self) {
        if !self.folder.as_os_str().is_empty() {
            _ = fs::create_dir_all(&self.folder);
        }
    }

    pub fn choose(&mut self, chosen: PerWidget<Choice>) {
        if self.chosen != chosen {
            self.chosen = chosen;
            self.missing.retain(|(widget, of), _| chosen[*widget] == *of);
            (self.changed, self.waits, self.loading) = (true, false, None);
        }
    }

    pub fn follow(&mut self, game_window: u8) {
        if self.game_window != game_window {
            self.game_window = game_window;
            if self.chosen.iter().any(|(_, of)| *of == game(GAME)) {
                (self.changed, self.waits, self.loading) = (true, false, None);
            }
        }
    }

    /// Nothing is on its way: what is worn is what was chosen, or what there is instead of it.
    pub fn settled(&self) -> bool {
        self.waits || !self.changed && !self.ships && self.left.is_empty() && self.loading.is_none()
    }

    // ---- What there is ----

    /// Looks for packages that are new, gone or others.
    pub fn look(&mut self) {
        if self.folder.as_os_str().is_empty() {
            return;
        }
        let settled = self.settled();
        self.waits = false;
        self.changed |= std::mem::take(&mut self.unread);
        self.ships |= (1..TRIES).contains(&self.failed);
        self.wrong.retain(|_, told| told.file.exists());
        let mut there = BTreeMap::new();
        for entry in fs::read_dir(&self.folder).into_iter().flatten().flatten().take(10 * PACKAGES) {
            let (path, name) = (entry.path(), entry.file_name());
            let Some(about) = entry.metadata().ok().filter(|_| !name.to_string_lossy().starts_with('.')) else {
                continue;
            };
            let is_zip = path.extension().is_some_and(|e| e.eq_ignore_ascii_case("zip"));
            if about.is_dir() || is_zip && about.is_file() {
                let stamp = Stamp { time: about.modified().ok(), size: about.len() };
                there.insert(path, (is_zip && about.is_file(), stamp));
            }
        }
        let before = self.found.len();
        self.found.retain(|path, _| there.contains_key(path));
        self.changed |= before != self.found.len();

        let folders: Vec<_> = there.iter().filter(|(_, (is_zip, _))| !is_zip).map(|(path, _)| path.clone()).collect();
        self.turn += 1;
        let its_turn = folders.get(self.turn % folders.len().max(1)).cloned();
        for (path, (is_zip, stamp)) in there.into_iter().take(PACKAGES) {
            let used = self.uses.iter().flat_map(|(_, of)| of).any(|of| of.package == path);
            let other = match self.found.get(&path) {
                None => true,
                Some(found) if found.later || found.is_zip != is_zip => true,
                Some(found) if is_zip => found.stamp != Some(stamp),
                Some(found) if used || its_turn.as_ref() == Some(&path) => {
                    Open::new(&path, false).map_or(0, |open| open.mark()) != found.mark
                }
                Some(_) => false,
            };
            if other && !self.left.contains(&path) {
                self.left.push_back(path);
            }
        }
        // What came just now may be the one that is missing.
        self.tell(settled && self.left.is_empty());
    }

    /// One step of the work. False when there is none.
    pub fn step(&mut self) -> bool {
        // Not before the first look, or nobody knows what is there.
        if self.waits || self.turn == 0 {
            return false;
        }
        if let Some(path) = self.left.pop_front() {
            self.look_into(&path);
        } else if std::mem::take(&mut self.ships) {
            self.ship();
        } else if let Some(mut loading) = self.loading.take() {
            if let Some((package, key)) = loading.left.pop() {
                self.read(&loading.open[&package], &key);
                self.loading = Some(loading);
            } else {
                self.wear(loading);
            }
        } else if std::mem::take(&mut self.changed) {
            self.list();
            self.start();
        } else {
            return false;
        }
        true
    }

    /// Puts our packages into the folder, once and when all that is there was looked at. The next steps find them.
    fn ship(&mut self) {
        let mut failed = None;
        for (name, zip) in look::SHIPPED {
            let file = ship::file(name);
            let is_other = |path: &Path| path.file_name().is_none_or(|name| !name.eq_ignore_ascii_case(&file));
            let has_name = |found: &Found| found.package.as_ref().is_some_and(|p| p.about.name.is(&Name::new(name)));
            let others: Vec<_> = self.found.iter().filter(|(path, found)| is_other(path) && has_name(found)).collect();
            let others = if self.folder.join(name).exists() || others.iter().any(|(_, found)| !found.is_zip) {
                Others::Folder
            } else if others.is_empty() {
                Others::None
            } else {
                Others::Zip
            };
            match ship::ship(&self.folder, &self.settings, (name, zip), others) {
                Ok(is_new) => {
                    // Another game may have written it just now, and then nobody here has seen it yet.
                    let path = self.folder.join(file);
                    let is_unseen = path.is_file() && !self.found.contains_key(&path);
                    self.left.extend((is_new || is_unseen).then_some(path));
                }
                Err(why) => failed = failed.or(Some(why)),
            }
        }
        let Some(why) = failed else {
            self.failed = 0;
            return;
        };
        self.failed += 1;
        if self.failed == TRIES {
            let ours = if self.find(Choice::default()).is_none() {
                " Until it can, it uses the theme that is inside the addon."
            } else {
                ""
            };
            self.console.push(format!("{why}{ours}"));
        }
    }

    /// Finds out what a package has.
    fn look_into(&mut self, path: &Path) {
        let is_zip = path.is_file();
        let mut found = Found { is_zip, stamp: stamp(path), mark: 0, package: None, is_ours: false, later: false };
        let whole = |says: String| vec![(path.into(), Mistake { line: 0, says })];
        let looked = guarded(|| {
            Ok(Open::new(path, is_zip).map(|open| {
                found.is_ours = look::SHIPPED.iter().any(|(_, zip)| open.is(zip));
                (if is_zip { 0 } else { open.mark() }, Package::new(&open))
            }))
        });
        let wrong = match looked {
            Ok(Ok((mark, Ok((package, wrong))))) => {
                (found.mark, found.package) = (mark, Some(package));
                wrong
            }
            Ok(Ok((mark, Err(wrong)))) => {
                found.mark = mark;
                wrong
            }
            Ok(Err(trouble)) => {
                found.later = trouble.later;
                whole(trouble.says)
            }
            Err(_) => whole(BROKEN.into()),
        };
        self.judge(wrong, true, |file| file.starts_with(path), |_| true);
        self.found.insert(path.into(), found);
        self.loading = None;
        self.changed = true;
    }

    /// The packages whose names nobody else has. Of two with the same one the folder counts, as somebody works on it, and then the
    /// newest file.
    fn named(&self) -> BTreeMap<String, (&Path, &Found, &Package)> {
        let mut all = BTreeMap::<String, (&Path, &Found, &Package)>::new();
        for (path, found) in &self.found {
            let Some(package) = &found.package else { continue };
            let rank = |found: &Found| (!found.is_ours, !found.is_zip, found.stamp.and_then(|s| s.time));
            let key = package.about.name.text().to_lowercase();
            if all.get(&key).is_none_or(|(_, other, _)| rank(other) < rank(found)) {
                all.insert(key, (path, found, package));
            }
        }
        all
    }

    /// What can be chosen, and which packages do not count.
    fn list(&mut self) {
        let named = self.named();
        let mut packs: Vec<_> = self.packs[..1].to_vec();
        for (.., package) in named.values() {
            let of = package.about.name;
            // That of ours is there already, and for every widget: what the player's one lacks comes from the one in memory.
            let is_look = |pack: &Pack| of.is(&Name::new(GAME)) && pack.key.starts_with(LOOK);
            let others = package.packs.iter().filter(|pack| !Choice::new(of, pack.name).is_ours() && !is_look(pack));
            packs.extend(others.map(|pack| work::Pack { package: of, name: pack.name, has: pack.has }));
        }
        let mut twice = BTreeSet::new();
        for (path, found) in &self.found {
            let Some(package) = &found.package else { continue };
            let (first, winner, of) = named[&package.about.name.text().to_lowercase()];
            // A folder and the zip that was made of it are no surprise.
            let version = |package: &Package| parts(&package.about.version);
            if first != path && (winner.is_zip || version(of) < version(package)) {
                twice.insert([path.clone(), first.to_path_buf()]);
            }
        }
        for [other, first] in twice.difference(&self.twice) {
            let [path, first] = [other, first].map(|path| self.shown(path));
            let line = format!("{first} and {path} are packages with the same name. {first} is the one that counts.");
            // Everybody has ours, so chat says nothing of it.
            let is_ours = self.found.get(other).is_some_and(|found| found.is_ours);
            if is_ours { &mut self.console } else { &mut self.says }.push(line);
        }
        self.twice = twice;
        if packs[..] != self.packs[..] {
            (self.packs, self.is_new) = (packs.into(), true);
        }
    }

    fn find(&self, of: Choice) -> Option<(&Path, &Found, &Pack)> {
        let named = self.named();
        let (path, found, package) = named.get(of.package.as_str())?;
        Some((path, found, package.packs.iter().find(|pack| pack.key == of.pack.as_str())?))
    }

    // ---- Reading what was chosen ----

    fn usable(&self, of: Choice, widget: Widget) -> Option<Use> {
        let look = (of == game(GAME)).then(|| self.find(game(&format!("{LOOK}{}", self.game_window)))).flatten();
        let (path, found, pack) = look.or_else(|| self.find(of)).filter(|(.., pack)| pack.has[widget])?;
        Some(Use { of, package: path.into(), is_zip: found.is_zip, pack: pack.key.clone(), base: pack.base.clone() })
    }

    /// The theme for a widget: the chosen one, or else `paper` of the player's folder, or else the one in memory.
    fn resolve(&mut self, widget: Widget) -> Option<Use> {
        let of = self.chosen[widget];
        // It is there but cannot be used now, the package or only this pack, so the one from before stays.
        let before = self.uses[widget].clone().filter(|before| before.of == of);
        if before.as_ref().is_some_and(|before| self.is_broken(before, widget)) {
            return before;
        }
        if let Some(new) = self.usable(of, widget) {
            self.missing.remove(&(widget, of));
            return Some(new);
        }
        // The next look decides, as somebody may just put a new one in its place.
        let told = self.missing.contains_key(&(widget, of));
        if !told {
            self.missing.insert((widget, of), false);
        }
        before.filter(|_| !told).or_else(|| self.stand_in(widget))
    }

    /// `paper` of the player's folder, and also when it breaks while it is worn.
    fn stand_in(&self, widget: Widget) -> Option<Use> {
        let before = self.uses[widget].clone().filter(|before| before.of.is_ours() && self.is_broken(before, widget));
        before.or_else(|| self.usable(Choice::default(), widget))
    }

    /// The package of a theme that is worn is still there, and nobody can use it now, or that pack of it.
    fn is_broken(&self, worn: &Use, widget: Widget) -> bool {
        let is_it = |key: &String| {
            let (pack, inside) = key.split_once('/').unwrap_or((key, widget.name()));
            (pack == worn.pack || Some(pack) == worn.base.as_deref()) && inside == widget.name()
        };
        let broken = |found: &Found| found.package.as_ref().is_none_or(|package| package.broken.iter().any(is_it));
        self.found.get(&worn.package).is_some_and(broken)
    }

    /// Chat hears of what is missing at the second look. `all_seen`: nothing new is there that nobody looked into.
    fn tell(&mut self, all_seen: bool) {
        let missing: BTreeSet<_> =
            self.missing.iter().filter(|(_, told)| all_seen && !**told).map(|((_, of), _)| *of).collect();
        self.missing.values_mut().for_each(|told| *told |= all_seen);
        for of in missing {
            self.changed = true;
            // It never was there, as nobody could write it. The console hears why.
            if of.is_ours() && self.failed > 0 && self.uses.iter().all(|(_, of)| of.is_none()) {
                continue;
            }
            self.report(of);
        }
        let mut more = 0;
        for told in self.wrong.values_mut().filter(|told| !told.told && stamp(&told.file) == told.stamp) {
            told.told = true;
            more += 1;
            if more <= LINES {
                self.says.push(told.line.clone());
            }
        }
        if more > LINES {
            self.says.push(format!("{} more files in the folder themes have a mistake.", more - LINES));
        }
    }

    /// Something else stands in for a theme. Chat hears that in short, and the console also why.
    fn report(&mut self, of: Choice) {
        let ours = Choice::default();
        let why = |of: Choice| {
            // Of its own package, or of all those that cannot be read, as nobody knows their names.
            let its = self.named().get(of.package.as_str()).map(|(path, ..)| *path).or_else(|| self.damaged(of));
            let is_about = |file: &Path| match its {
                Some(path) => file.starts_with(path),
                None => self.found.iter().any(|(path, found)| found.package.is_none() && file.starts_with(path)),
            };
            let wrong = self.wrong.iter().filter(|(file, told)| told.of_package && is_about(file));
            let wrong: Vec<_> = wrong.map(|(_, told)| told.line.trim_end_matches('.')).collect();
            match (wrong.is_empty(), self.find(of)) {
                (false, _) => wrong.join(". "),
                (true, Some((path, ..))) => format!("{} is not for every widget that was to have it", self.shown(path)),
                (true, None) => "no package in the folder themes has it".into(),
            }
        };
        let of_ours = "The one that is inside the addon stands in for it.";
        let file = self.folder.join(ship::file(ours.package.as_str()));
        let there = self.named().get(ours.package.as_str()).map(|(path, ..)| path.to_path_buf());
        let there = there.or_else(|| file.exists().then_some(file));
        let again = match &there {
            Some(file) => format!("Move {} to another folder and reload the addon", self.shown(file)),
            None if self.folder.join(ours.package.as_str()).exists() => {
                "Give the folder themes/paper another name and reload the addon".into()
            }
            None => "Reload the addon".into(),
        };
        let (mut says, mut console) = (None, Vec::new());
        if of.is_ours() {
            // One that is damaged has its own line in chat.
            if !there.is_some_and(|there| self.wrong.keys().any(|path| path.starts_with(&there))) {
                says = Some(format!(
                    "The map cannot find all of its theme \"{of}\" in the folder themes. {of_ours} {again} to get it back."
                ));
            }
        } else if !self.is_told(of) {
            says = Some(match self.find(of) {
                Some(_) => {
                    format!(
                        "The map cannot use the theme \"{of}\" for every widget that was to have it. Paper stands in for it."
                    )
                }
                None => format!(
                    "There is no theme \"{of}\" in the folder themes that the map can use. Paper stands in for it until it is there."
                ),
            });
        }
        if !of.is_ours() {
            console.push(format!("The map cannot use the theme \"{of}\": {}. Paper stands in for it.", why(of)));
        }
        if of.is_ours() || self.find(ours).is_none() {
            // Two lines, as the console of Windower breaks none.
            console.push(format!("The map cannot use the theme \"{ours}\": {}.", why(ours)));
            console.push(format!("{of_ours} {again} to get a good one."));
        }
        self.says.extend(says);
        // More than one theme can fall as far as ours.
        console.retain(|line| !self.console.contains(line));
        self.console.extend(console);
    }

    /// The package of this theme that cannot be read. So nobody knows its name, and that of the zip or folder has to do, maybe with a
    /// version.
    fn damaged(&self, of: Choice) -> Option<&Path> {
        let is_its = |path: &Path| {
            let file = path.file_name().unwrap_or_default().to_string_lossy().to_lowercase();
            let more = file.strip_prefix(&of.package.text().to_lowercase()).map(str::to_string);
            more.is_some_and(|more| more.is_empty() || more.starts_with(['-', '.']))
        };
        self.found.iter().find(|(path, found)| found.package.is_none() && is_its(path)).map(|(path, _)| path.as_path())
    }

    /// Chat hears which file of this theme is damaged, and that is enough.
    fn is_told(&self, of: Choice) -> bool {
        let its = match self.named().get(of.package.as_str()) {
            Some((path, _, package)) => {
                let is_it = |key: &String| key.split('/').next() == Some(of.pack.as_str());
                package.broken.iter().any(is_it).then_some(*path)
            }
            None => self.damaged(of),
        };
        its.is_some_and(|package| self.wrong.keys().any(|file| file.starts_with(package)))
    }

    fn start(&mut self) {
        let uses = PerWidget::new(|widget| self.resolve(widget));
        let mut loading = Loading { uses, open: BTreeMap::new(), left: Vec::new(), kept: BTreeSet::new() };
        for of in loading.uses.iter().filter_map(|(_, of)| of.clone()) {
            if loading.open.contains_key(&of.package) {
                continue;
            }
            if self.found.get(&of.package).is_none_or(|found| found.package.is_none()) {
                loading.kept.insert(of.package);
                continue;
            }
            let Ok(open) = Open::new(&of.package, of.is_zip) else {
                // What is worn of it already can stay, so that nothing else has to wait.
                let is_worn = |(widget, new): (Widget, &Option<Use>)| {
                    new.as_ref().is_none_or(|new| new.package != of.package) || *new == self.uses[widget]
                };
                if loading.uses.iter().all(is_worn) {
                    loading.kept.insert(of.package);
                    self.unread = true;
                    continue;
                }
                // It changed since somebody looked. The next look finds that.
                (self.changed, self.waits) = (true, true);
                return;
            };
            loading.open.insert(of.package.clone(), open);
        }
        for (path, open) in &loading.open {
            let read = self.contents.get(path);
            let broken = self.found.get(path).and_then(|found| found.package.as_ref()).map(|package| &package.broken);
            for (key, item) in open.files.iter().filter(|(key, _)| kind(key).is_some()) {
                let used = loading
                    .uses
                    .iter()
                    .any(|(widget, of)| of.as_ref().is_some_and(|of| of.package == *path && has(of, widget, key)));
                let same = read.is_some_and(|(stamps, _)| stamps.iter().any(|(k, s)| k == key && *s == item.stamp));
                // With a mistake that keeps anybody from choosing the pack, its text stays as it was for those who wear it.
                let stays = read.is_some_and(|(_, contents)| contents.contains_key(key))
                    && broken.is_some_and(|all| all.iter().any(|pack| *key == format!("{pack}/theme.toml")));
                if used && !same && !stays {
                    loading.left.push((path.clone(), key.clone()));
                }
            }
        }
        self.loading = Some(loading);
    }

    /// Reads one file and looks at it.
    fn read(&mut self, open: &Open, key: &str) {
        let (stamps, contents) = self.contents.entry(open.path.clone()).or_default();
        let (content, later) = read(open, key, contents);
        stamps.retain(|(other, _)| other != key);
        // Once there are fewer fonts it may fit, so whatever changes in the package next, it is looked at again.
        if !later && !content.is_too_many {
            stamps.push((key.into(), open.files[key].stamp));
        }
        self.unread |= later;
        contents.insert(key.into(), content);
    }

    /// All is read: puts the themes together and uses them.
    fn wear(&mut self, loading: Loading) {
        self.contents.retain(|path, (stamps, contents)| {
            let Some(open) = loading.open.get(path) else { return loading.kept.contains(path) };
            contents.retain(|key, _| open.files.contains_key(key));
            stamps.retain(|(key, _)| open.files.contains_key(key));
            true
        });
        let (mut wrong, mut new, mut good) = (Vec::new(), Vec::new(), Vec::new());
        for (widget, of) in loading.uses.iter() {
            let files = of.as_ref().and_then(|of| self.contents.get(&of.package));
            let from =
                of.as_ref().zip(files).map(|(of, (_, files))| Of { files, pack: &of.pack, base: of.base.as_deref() });
            let composed = compose(widget, from);
            wrong.extend(composed.wrong);
            if let Some(of) = of.as_ref() {
                good.extend(composed.good.into_iter().map(|key| (of.package.clone(), key)));
            }
            new.push((
                widget,
                of.as_ref().map(|of| of.of).unwrap_or_default(),
                composed.theme,
                composed.looks,
                composed.look,
            ));
        }
        // A text is good only when no widget found a mistake in it.
        for (package, key) in good {
            if let Some(content) = self.contents.get_mut(&package).and_then(|(_, files)| files.get_mut(&key))
                && !wrong.iter().any(|(shown, _)| *shown == content.shown)
            {
                content.good = content.now.clone();
            }
        }
        for (widget, of, theme, looks, look) in new {
            // The same number for the same pictures, also when the other widget has them, so that nothing is drawn again.
            let same =
                Widget::ALL.into_iter().filter(|w| *w <= widget).chain(Widget::ALL).find(|w| *self.looks[*w] == look);
            let same = same.map(|w| (self.worn[w].pictures, self.looks[w].clone()));
            let (pictures, look) = same.unwrap_or_else(|| {
                self.pictures += 1;
                (self.pictures, Rc::new(look))
            });
            let before = &self.worn[widget].theme;
            let theme = if **before == theme { before.clone() } else { Arc::new(theme) };
            let before = &self.worn[widget].looks;
            let looks = if **before == looks { before.clone() } else { Arc::new(looks) };
            let worn = Worn { of, theme, looks, pictures, tones: look.tones() };
            self.is_new |= worn != self.worn[widget];
            (self.worn[widget], self.looks[widget]) = (worn, look);
        }
        self.uses = loading.uses;
        let there: BTreeSet<_> =
            loading.open.values().flat_map(|open| open.files.keys().map(|key| open.shown(key))).collect();
        self.judge(wrong, false, |_| true, |file| there.contains(file));
    }

    // ---- Mistakes ----

    /// Takes over what is wrong now, of the files that this is about. `there`: whether a file that had a mistake still counts, so
    /// that chat says when it is right.
    fn judge(
        &mut self,
        wrong: Vec<Wrong>,
        of_package: bool,
        about: impl Fn(&Path) -> bool,
        there: impl Fn(&Path) -> bool,
    ) {
        let mut now = BTreeMap::new();
        for (path, mistake) in wrong {
            let line = if mistake.line > 0 { format!(", line {}", mistake.line) } else { String::new() };
            now.entry(path.clone()).or_insert(format!("{}{line}: {}", self.shown(&path), mistake.says));
        }
        let before: Vec<_> = self
            .wrong
            .iter()
            .filter(|(path, told)| told.of_package == of_package && about(path) && !now.contains_key(*path))
            .map(|(path, told)| (path.clone(), told.told))
            .collect();
        for (path, told) in before {
            self.wrong.remove(&path);
            if told && there(&path) && path.starts_with(&self.folder) {
                self.says.push(format!("{} is right again.", self.shown(&path)));
            }
        }
        for (path, line) in now {
            let file = path.ancestors().find(|p| p.exists()).unwrap_or(&path).to_path_buf();
            let stamp = stamp(&file);
            let told = self.wrong.get(&path).is_some_and(|b| b.told && b.stamp == stamp && b.line == line);
            self.wrong.insert(path, Told { file, stamp, line, told, of_package });
        }
    }

    /// As somebody finds it: from the folder `themes` on.
    fn shown(&self, path: &Path) -> String {
        let above = self.folder.parent().unwrap_or(&self.folder);
        path.strip_prefix(above).unwrap_or(path).to_string_lossy().replace('\\', "/")
    }

    // ---- Making a zip ----

    /// Makes a zip of a package that lies there as a folder, if nothing in it is wrong. Says how that went, and what is hard to see.
    pub fn zip(&self, name: Name) -> Vec<String> {
        let folders = || self.found.iter().filter(|(_, found)| !found.is_zip);
        let is_it = |package: &Package| package.about.name.is(&name);
        let Some((path, _)) = folders().find(|(_, found)| found.package.as_ref().is_some_and(is_it)) else {
            let all: Vec<_> = folders().filter_map(|(_, f)| f.package.as_ref()).map(|p| p.about.name.text()).collect();
            let all =
                if all.is_empty() { "There is none now".into() } else { format!("There can be: {}", all.join(", ")) };
            return vec![format!("There is no package \"{}\" as a folder in the folder themes. {all}.", name.text())];
        };
        match guarded(|| self.zip_of(path)) {
            Ok((file, unused, notes)) => {
                let more = match unused.len() {
                    0 => String::new(),
                    1 => format!(" But the map uses no {}. Is that its right name and place?", unused[0]),
                    n => format!(
                        " But there are {n} files in it that the map does not use, such as {}. Do they have the right names?",
                        unused[0]
                    ),
                };
                let done = format!(
                    "{} is there now. Nothing is wrong with it, and you can share it.{more}",
                    self.shown(&file)
                );
                [done].into_iter().chain(notes.lines()).collect()
            }
            Err(why) => vec![why],
        }
    }

    /// Also gives the files that somebody made for a theme, by their looks, and that no theme uses.
    fn zip_of(&self, path: &Path) -> Result<(PathBuf, Vec<String>, Notes), String> {
        let first = |(path, mistake): &Wrong| {
            let line = if mistake.line > 0 { format!(", line {}", mistake.line) } else { String::new() };
            format!("There is no zip yet. {}{line}: {}", self.shown(path), mistake.says)
        };
        let package = |open: &Open| match Package::new(open) {
            Ok((package, wrong)) if wrong.is_empty() => Ok(package),
            Ok((_, wrong)) | Err(wrong) => Err(wrong.first().map_or(String::new(), first)),
        };
        let open = Open::new(path, false).map_err(|trouble| trouble.says)?;
        let about = package(&open)?;
        let mut contents = Contents::new();
        for key in open.files.keys().filter(|key| kind(key).is_some()) {
            let content = read(&open, key, &contents).0;
            if let Some(mistake) = &content.mistake {
                return Err(first(&(content.shown.clone(), mistake.clone())));
            }
            contents.insert(key.clone(), content);
        }
        let (mut chosen, mut used, mut notes) = (BTreeSet::new(), BTreeSet::new(), Notes::default());
        for pack in &about.packs {
            for widget in Widget::ALL.into_iter().filter(|widget| pack.has[*widget]) {
                let of = Of { files: &contents, pack: &pack.key, base: pack.base.as_deref() };
                let Composed { theme, looks, wrong, .. } = compose(widget, Some(of));
                if let Some(wrong) = wrong.first() {
                    return Err(first(wrong));
                }
                if Widget::MAPS.contains(&widget) {
                    used.extend(
                        looks.iter().filter_map(|look| look.sheet.as_ref()).map(|sheet| sheet.name().to_string()),
                    );
                    notes.look(&pack.key, widget, &theme, &looks);
                }
                chosen.extend([&theme.border.picture, &theme.markers.plate].map(|name| name.to_lowercase()));
            }
        }
        let is_unused = |key: &&String| match kind(key) {
            Some(Kind::Svg | Kind::Png) => !replaces(key) && !chosen.contains(stem(key)),
            Some(Kind::Picture) => !key.rsplit('/').next().is_some_and(|name| used.contains(name)),
            Some(_) => false,
            None => {
                let ending = |ends: &[&str]| ends.iter().any(|end| key.ends_with(end));
                key.contains('/') && ending(&[".toml", ".toml.txt", ".svg", ".jpg", ".jpeg", ".ttf", ".otf", ".ttc"])
            }
        };
        let unused = open.files.keys().filter(is_unused).map(|key| self.shown(&open.shown(key))).collect();
        let mut files = Vec::new();
        for (key, item) in &open.files {
            // Without an outer folder.
            let name = open.name(item).to_string();
            files.push((
                name,
                open.read(key, zip::FILE).map_err(|t| format!("{}: {}", self.shown(&open.shown(key)), t.says))?,
            ));
        }
        let data = zip::write(&files);
        // As those will read it who get it.
        let again = zip::Zip::open(data.clone()).and_then(|zip| {
            zip.files.iter().map(|file| Ok((file.name.clone(), zip.read(file)?))).collect::<Result<Vec<_>, String>>()
        });
        match again {
            Ok(again) if again == files => {}
            Ok(_) => return Err("There is no zip yet: what was in it was something else.".into()),
            Err(why) => return Err(format!("There is no zip yet, as nobody could use it: {why}.")),
        }
        let file = self.folder.join(format!("{}-{}.zip", about.about.name.text(), about.about.version));
        let shown = self.shown(&file);
        let mut new = match fs::File::create_new(&file) {
            Ok(new) => new,
            Err(_) if file.exists() => {
                return Err(format!(
                    "There is a {shown} already, and nothing is written over it. Write a higher version into package.toml."
                ));
            }
            Err(e) => return Err(format!("The map cannot make {shown}: {e}.")),
        };
        let written = new.write_all(&data).and_then(|()| new.sync_all());
        drop(new);
        let written = written.and_then(|()| fs::read(&file)).map_err(|e| e.to_string());
        if written.as_ref().is_ok_and(|there| *there == data) {
            return Ok((file, unused, notes));
        }
        _ = fs::remove_file(&file); // it is ours, and only half of it
        Err(format!(
            "The map cannot write {shown}: {}.",
            written.err().unwrap_or_else(|| "not all of it is there".into())
        ))
    }
}

/// Whether a file is part of the theme that a widget wears.
fn has(of: &Use, widget: Widget, key: &str) -> bool {
    let mut parts = key.split('/');
    let pack = parts.next().unwrap_or_default();
    let inside = parts.next().unwrap_or_default();
    (pack == of.pack || of.base.as_deref() == Some(pack))
        && (inside == widget.name() || !rm_core::widget::FOLDERS.contains(&inside))
}

/// Also whether it is worth another try in a moment.
fn read(open: &Open, key: &str, contents: &Contents) -> (Content, bool) {
    let most = match kind(key) {
        Some(Kind::Theme | Kind::Map) => TEXT,
        Some(Kind::Png) => marker::LIMIT,
        Some(Kind::Picture) => paper::LIMIT,
        _ => zip::FILE,
    };
    let read = guarded(|| Ok(open.read(key, most))).unwrap_or_else(|_| Err(BROKEN.to_string().into()));
    let later = read.as_ref().is_err_and(|trouble| trouble.later);
    let (before, others) = (contents.get(key), look::fonts_cost(contents, key, open));
    (Content::new(key, open.shown(key), read.map_err(|trouble| trouble.says), before, others), later)
}
