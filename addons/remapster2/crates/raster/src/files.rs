//! The files that people write: the skins, the layouts and the players' settings. Reads them again when they change, says in plain
//! words what is wrong in one, and writes the settings.
//!
//! Each file has its own last good contents. While the map runs, one with a mistake changes nothing; at the start there is nothing
//! to go on with, so what is right in it counts. A mistake is told when two looks in a row find the same file, as a program may
//! still be writing it at the first.
use crate::{guarded, pack, svg};
use resvg::usvg::{FontdbResolver, fontdb::Database};
use rm_core::{
    places::Places,
    read::Mistake,
    settings::{self, Settings},
    skin::{Skin, Tint},
    state::Name,
    work::{Done, Files as Loaded, Wanted},
};
use std::{
    collections::{BTreeMap, VecDeque},
    fs, io,
    path::{Path, PathBuf},
    sync::Arc,
    time::{Duration, Instant, SystemTime},
};

/// Between two looks at the files, and from a player's last change to its writing.
const EVERY: Duration = Duration::from_secs(1);
/// So many files are looked at in a folder.
const MANY: usize = 1000;

#[derive(Clone, Copy, Debug, PartialEq)]
struct Stamp {
    time: Option<SystemTime>,
    size: u64,
}

/// Every file that matters now, and when it was changed.
type Stamps = BTreeMap<PathBuf, Stamp>;

/// Pictures by their names, as they are drawn: in order of the folders to look in.
#[derive(Default)]
pub struct Icons {
    folders: Vec<PathBuf>,
    good: BTreeMap<PathBuf, Vec<u8>>,
}

impl Icons {
    pub fn get(&self, name: &str) -> Result<&[u8], String> {
        let mut paths = self.folders.iter().filter_map(|folder| pack::named(folder, name, ".svg").ok());
        paths.find_map(|path| self.good.get(&path)).map(|svg| &svg[..]).ok_or_else(|| "missing".into())
    }
}

pub struct Files {
    data: PathBuf,
    settings: PathBuf,
    every: Duration,
    looked: Option<Instant>,
    stamps: Stamps,
    /// Files with a mistake, as they were then, and whether that was told.
    wrong: BTreeMap<PathBuf, (Stamp, bool)>,

    /// The skin and the layout that were chosen, and those that are in use: the last ones that could be read.
    chosen: [Name; 2],
    used: [Name; 2],
    skin: Option<Arc<Skin>>,
    places: Option<Arc<Places>>,
    /// All that there are.
    names: [Arc<[Name]>; 2],
    pub icons: Icons,
    pub fonts: FontdbResolver,
    /// The families of the fonts.
    families: Vec<String>,
    pictures: u32,
    /// The pictures and the fonts that were read, as they were then.
    seen: Stamps,

    me: Name,
    own: Settings,
    shared: Settings,
    /// The version and the number of resets of the last `Keep`.
    kept: [u32; 2],
    /// The player's last change that is not written yet.
    changed: Option<Instant>,
    /// Texts that cannot be written were told once.
    cannot_write: bool,
    out: VecDeque<Done>,
}

impl Files {
    pub fn new(data: PathBuf, settings: PathBuf) -> Self {
        Self {
            data,
            settings,
            every: EVERY,
            looked: None,
            stamps: Stamps::new(),
            wrong: BTreeMap::new(),
            chosen: Default::default(),
            used: Default::default(),
            skin: None,
            places: None,
            names: Default::default(),
            icons: Icons::default(),
            fonts: FontdbResolver::default(),
            families: Vec::new(),
            pictures: 0,
            seen: Stamps::new(),
            me: Name::default(),
            own: Settings::default(),
            shared: Settings::default(),
            kept: [0; 2],
            changed: None,
            cannot_write: false,
            out: VecDeque::new(),
        }
    }

    /// For tests, which have no time.
    pub fn look_every(&mut self, every: Duration) {
        self.every = every;
    }

    /// What is new in the files or was changed by the player.
    pub fn step(&mut self, wanted: &Wanted) -> Option<Done> {
        if self.looked.is_none() {
            let shared = self.look();
            self.tell(shared, false);
        }
        self.take(wanted);
        if self.looked.is_none_or(|t| t.elapsed() >= self.every) {
            let [shared, own, look] = self.look_again();
            if shared || own || look {
                self.tell(shared, own);
            }
        }
        if self.changed.is_some_and(|t| t.elapsed() >= self.every) {
            self.save();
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

    fn say(&mut self, line: String) {
        self.out.push_back(Done::Say(line));
    }

    fn tell(&mut self, shared: bool, own: bool) {
        let (Some(skin), Some(places)) = (self.skin.clone(), self.places.clone()) else { return };
        let [skins, layouts] = self.names.clone();
        self.out.push_back(Done::Files(Box::new(Loaded {
            skin,
            places,
            pictures: self.pictures,
            skins,
            layouts,
            names: self.used,
            shared: shared.then(|| self.shared.clone()),
            own: own.then(|| (self.me, self.own.clone())),
        })));
    }

    // ---- What the player does ----

    fn take(&mut self, wanted: &Wanted) {
        let keep = &wanted.keep;
        if keep.version != self.kept[0] {
            let mine = keep.who == self.me;
            if keep.resets != self.kept[1] {
                // The file as it was, with the last changes.
                self.save();
                self.put_aside(mine.then(|| self.path_of(self.me)).flatten());
                if keep.shared != self.shared {
                    self.put_aside(Some(self.shared_path()));
                }
            }
            self.kept = [keep.version, keep.resets];
            self.shared = keep.shared.clone();
            if mine {
                self.own = keep.own.clone();
            } else if let Some(path) = self.path_of(keep.who) {
                // Somebody else plays by now.
                self.write(&path, &keep.own);
            }
            self.changed = Some(Instant::now());
            self.choose();
        }
        if wanted.me != self.me && !wanted.me.is_empty() {
            self.save();
            (self.me, self.own) = (wanted.me, Settings::default());
            if let Some(path) = self.path_of(self.me) {
                self.own = self.read_settings(&path, None);
                self.stamps.extend(stamp(&path).map(|s| (path, s)));
            }
            self.choose();
            self.tell(false, true);
        }
    }

    /// Loads the skin and the layout that the settings say, if they are others.
    fn choose(&mut self) {
        let all = self.own.over(&self.shared);
        let names = [all.skin.unwrap_or(Name::new(settings::SKIN)), all.layout.unwrap_or(Name::new(settings::LAYOUT))];
        if names != self.chosen {
            let before = std::mem::replace(&mut self.chosen, names);
            let now = self.list();
            self.load([names[0] != before[0], names[1] != before[1]], &now);
            // A file that was changed meanwhile is still found by the next look.
            self.stamps.retain(|path, _| now.contains_key(path));
            now.into_iter().for_each(|(path, stamp)| _ = self.stamps.entry(path).or_insert(stamp));
            self.tell(false, false);
        }
    }

    // ---- What is in the folders ----

    fn folder(&self, name: Name) -> PathBuf {
        self.data.join("skins").join(name.as_str())
    }

    fn layout(&self, name: Name) -> PathBuf {
        self.data.join("layouts").join(format!("{}.toml", name.as_str()))
    }

    fn shared_path(&self) -> PathBuf {
        self.settings.join("default.toml")
    }

    /// Only for a name that can be one of a file. One that is ours or that Windows keeps for itself gets a _ behind it.
    fn path_of(&self, who: Name) -> Option<PathBuf> {
        let name = settings::folder(who.as_str())?;
        let taken = ["default", "con", "prn", "aux", "nul"].iter().any(|t| name.as_str().eq_ignore_ascii_case(t));
        Some(self.settings.join(format!("{}{}.toml", name.as_str(), if taken { "_" } else { "" })))
    }

    /// The folders of the skin and of the one that has what it leaves out.
    fn folders(&self) -> Vec<PathBuf> {
        let mut names = vec![self.chosen[0], Name::new(settings::SKIN)];
        names.dedup();
        names.into_iter().map(|name| self.folder(name)).collect()
    }

    fn list(&self) -> Stamps {
        let mut all = Stamps::new();
        for folder in self.folders() {
            all.extend(stamp(&folder.join("skin.toml")).map(|s| (folder.join("skin.toml"), s)));
            all.extend(files(&folder.join("icons"), &["svg"]));
            all.extend(files(&folder.join("fonts"), &["ttf", "otf", "ttc"]));
        }
        let skins = entries(&self.data.join("skins")).map(|folder| folder.join("skin.toml"));
        all.extend(skins.filter_map(|path| Some((path.clone(), stamp(&path)?))));
        all.extend(files(&self.data.join("layouts"), &["toml"]));
        let settings = [Some(self.shared_path()), self.path_of(self.me)];
        all.extend(settings.into_iter().flatten().filter_map(|path| Some((path.clone(), stamp(&path)?))));
        all
    }

    /// The names of all skins and layouts. One that cannot be used is told once.
    fn list_names(&mut self) -> [Arc<[Name]>; 2] {
        let skins = entries(&self.data.join("skins")).filter(|p| p.join("skin.toml").is_file());
        let layouts = entries(&self.data.join("layouts")).filter(|p| p.extension().is_some_and(|e| e == "toml"));
        let (skins, layouts): (Vec<_>, Vec<_>) = (skins.collect(), layouts.collect());
        [(skins, "folder"), (layouts, "file")].map(|(paths, what)| {
            let mut names = Vec::new();
            for path in paths {
                let name = if what == "file" { path.file_stem() } else { path.file_name() };
                let name = name.map(|n| n.to_string_lossy().into_owned()).unwrap_or_default();
                match settings::folder(&name) {
                    Some(name) => names.push(name),
                    None if !self.wrong.contains_key(&path) => {
                        self.wrong.insert(path, (Stamp { time: None, size: 0 }, true));
                        self.say(format!(
                            "The {what} \"{name}\" needs another name, with at most 24 of these: a-z, A-Z, 0-9, - and _."
                        ));
                    }
                    None => {}
                }
            }
            names.sort_by_key(|n| n.text().to_ascii_lowercase());
            names.into()
        })
    }

    // ---- Reading ----

    /// The first look: everything. Says whether there are settings of all characters.
    fn look(&mut self) -> bool {
        self.looked = Some(Instant::now());
        self.names = self.list_names();
        self.shared = self.read_settings(&self.shared_path(), None);
        let all = &self.shared;
        self.chosen =
            [all.skin.unwrap_or(Name::new(settings::SKIN)), all.layout.unwrap_or(Name::new(settings::LAYOUT))];
        let now = self.list();
        self.load([true; 2], &now);
        self.stamps = now;
        true
    }

    /// Reads what changed since the last look, and what had a mistake then. Says whether the settings of all characters, those of
    /// this one, or anything of the look is new.
    fn look_again(&mut self) -> [bool; 3] {
        self.looked = Some(Instant::now());
        let now = self.list();
        let doubt = self.wrong.values().any(|(_, told)| !told);
        if now == self.stamps && !doubt {
            return [false; 3];
        }
        let before = std::mem::replace(&mut self.stamps, now.clone());
        let other =
            |path: &Path| now.get(path) != before.get(path) || self.wrong.get(path).is_some_and(|(_, told)| !told);
        let (shared_path, own_path) = (self.shared_path(), self.path_of(self.me));
        let [shared, own] = [other(&shared_path), own_path.as_deref().is_some_and(&other)];
        let names = now.keys().ne(before.keys());
        let folders = self.folders();
        let skin = other(&folders[0].join("skin.toml"));
        let layout = other(&self.layout(self.chosen[1]));
        let of_skin = |path: &&PathBuf| folders.iter().any(|f| path.starts_with(f)) && !path.ends_with("skin.toml");
        let pictures = now.keys().chain(before.keys()).filter(of_skin).any(|path| other(path));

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
            self.changed.take_if(|_| new[1]);
        }
        if names {
            let all = self.list_names();
            new[2] = all != self.names;
            self.names = all;
        }
        if new[0] || new[1] {
            self.choose();
        }
        if skin || layout || pictures {
            new[2] |= self.load([skin || pictures, layout], &now);
        }
        new
    }

    /// Reads the skin and the layout that were chosen. Says whether anything changed.
    fn load(&mut self, [skin, layout]: [bool; 2], now: &Stamps) -> bool {
        let mut new = false;
        if skin {
            new |= self.load_pictures(now);
            new |= self.load_skin(now);
        }
        if layout {
            new |= self.load_layout(now);
        }
        new
    }

    /// Whether what was read of a file counts, and tells what is wrong with it. `first`: there is nothing to go on with.
    fn judge(&mut self, path: &Path, now: &Stamps, mistakes: &[Mistake], first: bool) -> bool {
        let shown = self.shown(path);
        let Some(mistake) = mistakes.first() else {
            if let Some((_, true)) = self.wrong.remove(path) {
                self.say(format!("{shown} is right again."));
            }
            return true;
        };
        let stamp = now.get(path).copied().or_else(|| stamp(path)).unwrap_or(Stamp { time: None, size: 0 });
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

    /// As somebody finds it: the path inside our folder.
    fn shown(&self, path: &Path) -> String {
        let settings = || {
            let (folder, file) = (self.settings.file_name()?, path.strip_prefix(&self.settings).ok()?);
            Some(Path::new(folder).join(file))
        };
        let inside = path.strip_prefix(&self.data).ok().map(Into::into).or_else(settings);
        inside.unwrap_or(path.into()).to_string_lossy().replace('\\', "/")
    }

    fn load_skin(&mut self, now: &Stamps) -> bool {
        let name = self.chosen[0];
        let path = self.folder(name).join("skin.toml");
        // With another one there is no last good one of it.
        let first = self.skin.is_none() || self.used[0] != name;
        let mut skin = Skin::paper();
        let mistakes = match text(&path) {
            Ok(text) => {
                let (mut mistakes, _) = skin.read(&text);
                let fonts = [("text", &mut skin.text.font, false), ("names", &mut skin.names.font, true)];
                for (section, font, may_be_empty) in fonts {
                    if !(self.families.iter().any(|f| f.eq_ignore_ascii_case(font)) || may_be_empty && font.is_empty())
                    {
                        let says = format!(
                            "\"font\" needs the name of a font whose file is in the folder fonts: {}. Now it is \"{font}\".",
                            self.families.join(", ")
                        );
                        mistakes.push(Mistake { line: line_of(&text, section, "font"), says });
                        *font = if may_be_empty { String::new() } else { Skin::paper().text.font };
                    }
                }
                mistakes
            }
            Err(_) if name.is(&Name::new(settings::SKIN)) => vec![], // as it was when this was built
            Err(_) => return self.not_there(0, first),
        };
        if !self.judge(&path, now, &mistakes, first) {
            return false;
        }
        self.used[0] = name;
        let new = self.skin.as_deref() != Some(&skin);
        if new {
            self.skin = Some(Arc::new(skin));
        }
        new || first
    }

    fn load_layout(&mut self, now: &Stamps) -> bool {
        let name = self.chosen[1];
        let (path, first) = (self.layout(name), self.places.is_none() || self.used[1] != name);
        let mut places = Places::standard();
        let mistakes = match text(&path) {
            Ok(text) => places.read(&text).0,
            Err(_) if name.is(&Name::new(settings::LAYOUT)) => vec![],
            Err(_) => return self.not_there(1, first),
        };
        if !self.judge(&path, now, &mistakes, first) {
            return false;
        }
        self.used[1] = name;
        let new = self.places.as_deref() != Some(&places);
        if new {
            self.places = Some(Arc::new(places));
        }
        new || first
    }

    /// A skin or a layout that was chosen but cannot be read: what was there stays, or else what we ship.
    fn not_there(&mut self, which: usize, first: bool) -> bool {
        if first {
            let (what, folder) = [("skin", "skins"), ("layout", "layouts")][which];
            let all: Vec<_> = self.names[which].iter().map(Name::text).collect();
            let name = self.chosen[which].text();
            self.say(format!(
                "There is no {what} \"{name}\" in the folder {folder}. There can be: {}.",
                all.join(", ")
            ));
        }
        let (skin, places) = (self.skin.is_none(), self.places.is_none());
        if which == 0 && skin {
            (self.skin, self.used[0]) = (Some(Arc::new(Skin::paper())), Name::new(settings::SKIN));
        }
        if which == 1 && places {
            (self.places, self.used[1]) = (Some(Arc::new(Places::standard())), Name::new(settings::LAYOUT));
        }
        [skin, places][which]
    }

    /// Whether to read this one again: it changed, or it had a mistake when it was read only once.
    fn is_new(&self, path: &Path, now: &Stamps) -> bool {
        self.seen.get(path) != now.get(path) || self.wrong.get(path).is_some_and(|(_, told)| !told)
    }

    /// The pictures and the fonts that are new.
    fn load_pictures(&mut self, now: &Stamps) -> bool {
        let (folders, start) = (self.folders(), self.skin.is_none());
        let inside = |what: &str| {
            let folders: Vec<_> = folders.iter().map(|f| f.join(what)).collect();
            let files = now.keys().filter(|path| folders.iter().any(|f| path.starts_with(f))).cloned();
            (files.collect::<Vec<_>>(), folders)
        };
        let ((icons, icon_folders), (fonts, font_folders)) = (inside("icons"), inside("fonts"));
        let mut new = self.icons.folders != icon_folders;
        let gone = |path: &PathBuf| font_folders.iter().any(|f| path.starts_with(f)) && !now.contains_key(path);
        if new || self.seen.keys().any(gone) || fonts.iter().any(|path| self.is_new(path, now)) {
            self.load_fonts(&fonts, now, start);
            new = true;
        }
        self.icons.folders = icon_folders;

        let before = self.icons.good.len();
        // Those of a skin that is not used any more go away, and those whose file is gone.
        self.icons.good.retain(|path, _| now.contains_key(path));
        new |= before != self.icons.good.len();
        self.seen.retain(|path, _| now.contains_key(path));
        let css = self.skin.as_ref().map_or_else(|| Skin::paper().css(), |s| s.css());
        let colours: Vec<_> = Tint::ALL.iter().map(|(name, _)| *name).chain(["white"]).collect();
        for path in icons {
            if !self.is_new(&path, now) {
                continue;
            }
            let Ok(bytes) = pack::read(&path) else { continue }; // still being written: again at the next look
            self.seen.insert(path.clone(), now[&path]);
            let cannot = || Some(Mistake { line: 1, says: "The map cannot read this picture.".into() });
            let mistake =
                guarded(|| Ok(svg::mistake(&bytes, &css, &self.fonts, &colours))).unwrap_or_else(|_| cannot());
            let mistakes: Vec<_> = mistake.into_iter().collect();
            self.judge(&path, now, &mistakes, start);
            // One with a mistake is not drawn, not even at the start: that of the skin that we ship stands in for it.
            if mistakes.is_empty() && self.icons.good.get(&path) != Some(&bytes) {
                self.icons.good.insert(path, bytes);
                new = true;
            }
        }
        self.pictures += u32::from(new);
        new
    }

    fn load_fonts(&mut self, files: &[PathBuf], now: &Stamps, start: bool) {
        let mut fonts = Database::new();
        for path in files {
            self.seen.insert(path.clone(), now[path]);
            let before = fonts.len();
            pack::read(path).into_iter().for_each(|data| fonts.load_font_data(data));
            let bad = || Mistake { line: 1, says: "This is no font that the map can read.".into() };
            let mistakes: Vec<_> = (fonts.len() == before).then(bad).into_iter().collect();
            self.judge(path, now, &mistakes, start);
        }
        let mut families: Vec<_> =
            fonts.faces().flat_map(|f| f.families.iter().map(|(name, _)| name.clone())).collect();
        families.sort();
        families.dedup();
        self.families = families;
        self.fonts = svg::fonts(fonts);
    }

    // ---- The settings ----

    /// `before`: what counts while there is a mistake in the file. `None`: it is read for the first time.
    fn read_settings(&mut self, path: &Path, before: Option<Settings>) -> Settings {
        let text = match text(path) {
            Ok(text) => text,
            // Without the file all is as in the layout.
            Err(e) if e.kind() == io::ErrorKind::NotFound => {
                self.wrong.remove(path);
                return Settings::default();
            }
            Err(_) => return before.unwrap_or_default(),
        };
        let mut read = Settings::default();
        let mistakes = read.read(&text);
        if self.judge(path, &Stamps::new(), &mistakes, before.is_none()) { read } else { before.unwrap_or_default() }
    }

    /// Writes what the player changed, if that is not in the files yet.
    fn save(&mut self) {
        if self.changed.take().is_none() {
            return;
        }
        if let Some(path) = self.path_of(self.me) {
            self.write(&path, &self.own.clone());
        }
        self.write(&self.shared_path(), &self.shared.clone());
    }

    fn write(&mut self, path: &Path, settings: &Settings) {
        if self.settings.as_os_str().is_empty() {
            return; // the preview has none
        }
        let old = text(path).ok();
        // One that says the same may have comments in it that somebody wrote.
        let same = |old: &String| {
            let mut there = Settings::default();
            there.read(old).is_empty() && there == *settings
        };
        if old.as_ref().is_some_and(same) || old.is_none() && *settings == Settings::default() {
            return;
        }
        let write = || -> io::Result<()> {
            if self.wrong.contains_key(path) {
                fs::copy(path, beside(path, " with mistakes"))?;
            }
            let Some(text) = settings.write() else { return fs::remove_file(path) };
            fs::create_dir_all(&self.settings)?;
            // Another file first, so that there is always a whole one, whatever happens to the game.
            let new = path.with_extension("new");
            fs::write(&new, text)?;
            fs::rename(&new, path)
        };
        let result = write();
        if let Err(e) = result {
            if !std::mem::replace(&mut self.cannot_write, true) {
                self.say(format!(
                    "The map cannot write {}: {e}. What you change is lost when the game ends.",
                    self.shown(path)
                ));
            }
            return;
        }
        if self.wrong.remove(path).is_some() {
            let copy = self.shown(&beside(path, " with mistakes"));
            self.say(format!("{} is written new. The one with the mistakes is now {copy}.", self.shown(path)));
        }
        self.stamps.remove(path);
        self.stamps.extend(stamp(path).map(|s| (path.into(), s)));
    }

    /// Before a reset: somebody may want it back.
    fn put_aside(&mut self, path: Option<PathBuf>) {
        let Some(path) = path.filter(|p| p.is_file()) else { return };
        let to = beside(&path, " before reset");
        if fs::rename(&path, &to).is_ok() {
            self.wrong.remove(&path);
            self.stamps.remove(&path);
            let [from, to] = [&path, &to].map(|p| self.shown(p));
            self.say(format!(
                "All is as at the start. What you had is now {to}; to get it back, name it {from} again."
            ));
        }
    }
}

/// The same file with something after its name.
fn beside(path: &Path, more: &str) -> PathBuf {
    let name = path.file_stem().unwrap_or_default().to_string_lossy();
    path.with_file_name(format!("{name}{more}.toml"))
}

fn text(path: &Path) -> io::Result<String> {
    let size = fs::metadata(path)?.len();
    if size > pack::FILE_LIMIT as u64 {
        return Err(io::Error::other("too large"));
    }
    Ok(String::from_utf8_lossy(&fs::read(path)?).into_owned())
}

fn stamp(path: &Path) -> Option<Stamp> {
    let about = fs::metadata(path).ok().filter(|m| m.is_file())?;
    Some(Stamp { time: about.modified().ok(), size: about.len() })
}

fn entries(folder: &Path) -> impl Iterator<Item = PathBuf> + use<> {
    fs::read_dir(folder).into_iter().flatten().flatten().take(MANY).map(|e| e.path())
}

/// The files of a folder with one of these endings. Windows tells their times with their names.
fn files(folder: &Path, endings: &[&str]) -> Stamps {
    let all = fs::read_dir(folder).into_iter().flatten().flatten().take(MANY);
    let wanted = |path: &Path| path.extension().is_some_and(|e| endings.iter().any(|w| e.eq_ignore_ascii_case(w)));
    all.filter_map(|entry| {
        let (path, about) = (entry.path(), entry.metadata().ok()?);
        (wanted(&path) && !about.is_dir()).then(|| (path, Stamp { time: about.modified().ok(), size: about.len() }))
    })
    .collect()
}

/// The line of a value, or of its section, from 1.
fn line_of(text: &str, section: &str, key: &str) -> usize {
    let lines = || text.lines().map(str::trim).enumerate();
    let head = lines().find(|(_, l)| l.starts_with(&format!("[{section}]"))).map_or(0, |(n, _)| n);
    let rest = lines().skip(head + 1).take_while(|(_, l)| !l.starts_with('['));
    let found = rest.into_iter().find(|(_, l)| l.strip_prefix(key).is_some_and(|l| l.trim_start().starts_with('=')));
    1 + found.map_or(head, |(n, _)| n)
}
