//! The files that people write: the skins, the layouts and the players' settings. Reads them again when they change, says in plain
//! words what is wrong in one, and writes the settings.
//!
//! Each file has its own last good contents. While the map runs, one with a mistake changes nothing; at the start there is nothing
//! to go on with, so what is right in it counts. A mistake is told when two looks in a row find the same file, as a program may
//! still be writing it at the first.
use crate::{guarded, marker, pack, svg};
use resvg::usvg::{
    FontdbResolver,
    fontdb::{Database, Source},
};
use rm_core::{
    places::Places,
    read::Mistake,
    settings::{self, Settings},
    skin::{MORE_COLOURS, Skin, Tint},
    state::Name,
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
/// The longest text file. Ours are a tenth of it.
const TEXT_LIMIT: u64 = 256 << 10;
/// The longest line for chat, in bytes.
const LINE: usize = 900;
/// So many files are looked at in a folder.
const MANY: usize = 1000;

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Stamp {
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
    /// Those with a mistake that was told or will be.
    wrong: BTreeSet<PathBuf>,
}

impl Icons {
    pub fn get(&self, name: &str) -> Result<&[u8], String> {
        self.find(name, &[".svg"])
    }

    /// The picture of a marker, an SVG or a PNG. Of two in one folder the SVG counts.
    pub fn marker(&self, name: &str) -> Result<&[u8], String> {
        self.find(name, &[".svg", ".png"])
    }

    /// The mistake is empty when somebody heard of the file's own one.
    fn find(&self, name: &str, endings: &[&str]) -> Result<&[u8], String> {
        let paths = || self.folders.iter().flat_map(|f| endings.iter().filter_map(|e| pack::named(f, name, e).ok()));
        let found = paths().find_map(|path| self.good.get(&path)).map(|b| &b[..]);
        // Of the last folder, which is what counts when no other has it.
        let of_last = |path: &PathBuf| self.folders.last().is_some_and(|f| path.starts_with(f));
        let known = || paths().any(|path| of_last(&path) && self.wrong.contains(&path));
        found.ok_or_else(|| if known() { String::new() } else { "missing".into() })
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
    /// Files that are there but could not be read, such as one that another program holds: each look tries again, and none of them
    /// is written over.
    unread: BTreeSet<PathBuf>,

    /// The skin and the layout that were chosen, and those that are in use: the last ones that could be read.
    chosen: [Name; 2],
    used: [Name; 2],
    /// Those that are not there, when that was told.
    missing: [Option<Name>; 2],
    skin: Option<Arc<Skin>>,
    places: Option<Arc<Places>>,
    /// All that there are.
    names: [Arc<[Name]>; 2],
    pub icons: Icons,
    pub fonts: FontdbResolver,
    /// The last good contents of each font.
    good_fonts: BTreeMap<PathBuf, Arc<Vec<u8>>>,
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
    /// How often `shared` and `own` came from their files.
    read: [u32; 2],
    /// The player's last change that is not written yet.
    changed: Option<Instant>,
    /// It is one of the settings of all characters, and maybe of both.
    shares: bool,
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
            unread: BTreeSet::new(),
            chosen: Default::default(),
            used: Default::default(),
            missing: Default::default(),
            skin: None,
            places: None,
            names: Default::default(),
            icons: Icons::default(),
            fonts: FontdbResolver::default(),
            good_fonts: BTreeMap::new(),
            families: Vec::new(),
            pictures: 0,
            seen: Stamps::new(),
            me: Name::default(),
            own: Settings::default(),
            shared: Settings::default(),
            kept: [0; 2],
            read: [0; 2],
            changed: None,
            shares: false,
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

    /// A line for chat, cut when a file has something endless in it.
    fn say(&mut self, mut line: String) {
        if line.len() > LINE {
            let end = (0..=LINE).rev().find(|n| line.is_char_boundary(*n)).unwrap_or(0);
            line.truncate(end);
            line.push_str("...");
        }
        self.out.push_back(Done::Say(line));
    }

    fn tell(&mut self, shared: bool, own: bool) {
        let (Some(skin), Some(places)) = (self.skin.clone(), self.places.clone()) else { return };
        let [skins, layouts] = self.names.clone();
        self.read[0] += u32::from(shared);
        self.read[1] += u32::from(own);
        self.out.push_back(Done::Files(Box::new(Loaded {
            skin,
            places,
            pictures: self.pictures,
            skins,
            layouts,
            names: self.used,
            shared: shared.then(|| self.shared.clone()),
            own: own.then(|| (self.me, self.own.clone())),
            read: self.read,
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
        let name = who.as_str();
        let ours = ["default", "pins"].iter().any(|own| name.eq_ignore_ascii_case(own));
        let taken = ours || settings::is_device(name);
        let file = if taken { format!("{name}_") } else { settings::folder(name)?.text() };
        Some(self.settings.join(format!("{file}.toml")))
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
            all.extend(files(&folder.join("icons"), &["svg", "png"]));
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
        if names {
            let all = self.list_names();
            new[2] = all != self.names;
            self.names = all;
        }
        let mut now = now;
        if new[0] || new[1] {
            self.choose();
            now = self.list(); // another skin has other files
        }
        if skin || layout || pictures {
            new[2] |= self.load([skin || pictures, layout], &now);
        }
        // Nobody needs these any more: they are gone, or of another skin.
        for (path, stamp) in doubts {
            if self.wrong.get(&path) == Some(&(stamp, false)) {
                self.wrong.remove(&path);
            }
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
            // A PNG has no lines.
            let line = if mistake.line > 0 { format!(", line {}", mistake.line) } else { String::new() };
            self.say(format!("{shown}{line}: {}{more}", mistake.says));
        }
        first
    }

    /// One that is there but cannot be read. `judge` says whether that is told and what counts.
    fn unreadable(&mut self, path: &Path, now: &Stamps, why: &io::Error, first: bool) -> bool {
        // One that is too large stays so until it changes.
        if why.kind() != io::ErrorKind::FileTooLarge {
            self.unread.insert(path.into());
        }
        let says = format!("The map cannot read this file: {why}.");
        let line = usize::from(!is_png(path));
        self.judge(path, now, &[Mistake { line, says }], first)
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
            Err(e) if e.kind() != io::ErrorKind::NotFound => {
                return self.unreadable(&path, now, &e, first) && self.stand_in(0);
            }
            Err(_) if name.is(&Name::new(settings::SKIN)) => vec![], // as it was when this was built
            Err(_) => return self.not_there(0, first),
        };
        if !self.judge(&path, now, &mistakes, first) {
            return false;
        }
        (self.used[0], self.missing[0]) = (name, None);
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
            Err(e) if e.kind() != io::ErrorKind::NotFound => {
                return self.unreadable(&path, now, &e, first) && self.stand_in(1);
            }
            Err(_) if name.is(&Name::new(settings::LAYOUT)) => vec![],
            Err(_) => return self.not_there(1, first),
        };
        if !self.judge(&path, now, &mistakes, first) {
            return false;
        }
        (self.used[1], self.missing[1]) = (name, None);
        let new = self.places.as_deref() != Some(&places);
        if new {
            self.places = Some(Arc::new(places));
        }
        new || first
    }

    /// A skin or a layout that was chosen but cannot be read: what was there stays, or else what we ship.
    fn not_there(&mut self, which: usize, first: bool) -> bool {
        if first && self.missing[which].replace(self.chosen[which]) != Some(self.chosen[which]) {
            let (what, folder) = [("skin", "skins"), ("layout", "layouts")][which];
            let all: Vec<_> = self.names[which].iter().map(Name::text).collect();
            let name = self.chosen[which].text();
            self.say(format!(
                "There is no {what} \"{name}\" in the folder {folder}. There can be: {}.",
                all.join(", ")
            ));
        }
        self.stand_in(which)
    }

    /// What we ship, when there is nothing yet.
    fn stand_in(&mut self, which: usize) -> bool {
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
        let gone = new || self.seen.keys().any(gone);
        if gone || fonts.iter().any(|path| self.is_new(path, now)) {
            new |= self.load_fonts(&fonts, now, gone);
        }
        self.icons.folders = icon_folders;

        let before = self.icons.good.len();
        // Those of a skin that is not used any more go away, and those whose file is gone.
        self.icons.good.retain(|path, _| now.contains_key(path));
        new |= before != self.icons.good.len();
        self.seen.retain(|path, _| now.contains_key(path));
        let css = self.skin.as_ref().map_or_else(|| Skin::paper().css(), |s| s.css());
        let colours: Vec<_> = Tint::ALL.iter().map(|(name, _)| *name).chain(MORE_COLOURS).collect();
        for path in icons {
            if !self.is_new(&path, now) {
                continue;
            }
            let png = is_png(&path);
            let bytes = match bytes(&path, if png { marker::LIMIT } else { pack::FILE_LIMIT as u64 }) {
                Ok(bytes) => bytes,
                Err(e) => {
                    self.unreadable(&path, now, &e, start);
                    continue;
                }
            };
            self.seen.insert(path.clone(), now[&path]);
            let cannot = || Some(Mistake { line: 1, says: "The map cannot read this picture.".into() });
            // The dots, which nobody may hide: the ring around a watched name belongs to a dot that shows.
            let dot = path.file_name().is_some_and(|n| n.to_string_lossy().to_ascii_lowercase().starts_with("dot-"));
            let hidden = || {
                let says = "Nobody can see this dot. Draw a larger shape, with colours that are not see-through.";
                Some(Mistake { line: 1, says: says.into() })
            };
            // Each picture that is not one of a marker is an SVG in the skin that we ship.
            let of_marker = || {
                let svg = path.file_name().map(|n| Path::new(n).with_extension("svg"));
                !svg.is_some_and(|svg| self.icons.folders.last().is_some_and(|f| now.contains_key(&f.join(svg))))
            };
            let mistake = guarded(|| {
                if png {
                    let says = if of_marker() {
                        marker::read(&bytes).err()
                    } else {
                        Some("This picture has to be an SVG. Only those of the markers can be a PNG.".into())
                    };
                    return Ok(says.map(|says| Mistake { line: 0, says }));
                }
                let mistake = svg::mistake(&bytes, &css, &self.fonts, &colours);
                Ok(if mistake.is_none() && dot && !svg::shows(&bytes, &css, &self.fonts)? { hidden() } else { mistake })
            })
            .unwrap_or_else(|_| cannot());
            let mistakes: Vec<_> = mistake.into_iter().collect();
            self.judge(&path, now, &mistakes, start);
            // One with a mistake is not drawn, not even at the start: that of the skin that we ship stands in for it.
            if mistakes.is_empty() && self.icons.good.get(&path) != Some(&bytes) {
                self.icons.good.insert(path, bytes);
                new = true;
            }
        }
        let icons = |path: &&PathBuf| self.icons.folders.iter().any(|f| path.starts_with(f));
        self.icons.wrong = self.wrong.keys().filter(icons).cloned().collect();
        self.pictures += u32::from(new);
        new
    }

    /// `gone`: a font is not there any more. Says whether there are other fonts now.
    fn load_fonts(&mut self, files: &[PathBuf], now: &Stamps, gone: bool) -> bool {
        let (mut new, start) = (gone, self.skin.is_none());
        self.good_fonts.retain(|path, _| files.contains(path));
        for path in files {
            if !self.is_new(path, now) {
                continue;
            }
            let data = match read(path) {
                Ok(data) => Arc::new(data),
                Err(e) => {
                    self.unreadable(path, now, &e, start);
                    continue;
                }
            };
            self.seen.insert(path.clone(), now[path]);
            let good = !Database::new().load_font_source(Source::Binary(data.clone())).is_empty();
            let bad = || Mistake { line: 1, says: "This is no font that the map can read.".into() };
            let mistakes: Vec<_> = (!good).then(bad).into_iter().collect();
            self.judge(path, now, &mistakes, start);
            // Until it is right again, the font is as it was.
            if good {
                self.good_fonts.insert(path.clone(), data);
                new = true;
            }
        }
        if !new {
            return false;
        }
        let mut fonts = Database::new();
        for data in self.good_fonts.values() {
            fonts.load_font_source(Source::Binary(data.clone()));
        }
        let mut families: Vec<_> =
            fonts.faces().flat_map(|f| f.families.iter().map(|(name, _)| name.clone())).collect();
        families.sort();
        families.dedup();
        self.families = families;
        self.fonts = svg::fonts(fonts);
        true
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
            Err(e) => {
                self.unreadable(path, &Stamps::new(), &e, before.is_none());
                return before.unwrap_or_default();
            }
        };
        self.cannot_write = false; // whatever comes now is to be told
        let mut read = Settings::default();
        let mistakes = read.read(&text);
        if self.judge(path, &Stamps::new(), &mistakes, before.is_none()) { read } else { before.unwrap_or_default() }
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
            there.read(old).is_empty() && there == *settings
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

fn is_png(path: &Path) -> bool {
    path.extension().is_some_and(|e| e.eq_ignore_ascii_case("png"))
}

fn read(path: &Path) -> io::Result<Vec<u8>> {
    bytes(path, pack::FILE_LIMIT as u64)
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
