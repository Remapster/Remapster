//! A theme package as it lies in the folder `themes`: a zip, or a folder with the same in it.
//!
//! Only files that a theme can have are looked at. Whatever else is there is not there for us.
use crate::{
    files::{Stamp, stamp},
    zip::{self, FILES, Zip, room},
};
use rm_core::{
    package::{self, About},
    read::Mistake,
    settings::{folder, is_device},
    state::Name,
    widget::{FOLDERS, PerWidget, Widget},
};
use std::{
    collections::BTreeMap,
    fs,
    hash::{DefaultHasher, Hash, Hasher},
    io::{self, Read},
    path::{Path, PathBuf},
};

/// The packs of a package.
const PACKS: usize = 16;
/// The pictures over the maps in all of them. Each is unpacked once before a theme is worn, which can take a moment.
const PICTURES: usize = 24;
const ABOUT: usize = 4 << 10;
/// Any other text. Our longest one has 6 KB. In a text made to do harm two bytes can take 600 in memory, and it is read for each widget.
pub const TEXT: usize = 16 << 10;
/// From an outer folder to a picture of a widget.
const DEEP: usize = 5;

/// What the file of a theme is, by its place and its ending.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Kind {
    Theme,
    /// The colours of the maps, `map.toml`, or of those of some zones, such as `map-dynamis.toml`.
    Map,
    Svg,
    Png,
    /// A picture that lies over the maps.
    Picture,
    Font,
}

/// The kind of a file that belongs to a pack. `key`: its name in small letters, such as moon/minimap/icons/gear.svg.
pub fn kind(key: &str) -> Option<Kind> {
    let mut parts: Vec<_> = key.split('/').skip(1).collect();
    let has_maps = parts.first() != Some(&Widget::Compass.name());
    if parts.first().is_some_and(|part| FOLDERS.contains(part)) {
        parts.remove(0);
    }
    let ending = key.rsplit('.').next().unwrap_or_default();
    match parts[..] {
        ["theme.toml"] => Some(Kind::Theme),
        [name] if has_maps && (name == "map.toml" || name.starts_with("map-") && ending == "toml") => Some(Kind::Map),
        [folder, _] if folder == "icons" || has_maps && folder.starts_with("icons-") => match ending {
            "svg" => Some(Kind::Svg),
            "png" => Some(Kind::Png),
            _ => None,
        },
        ["pictures", _] if has_maps && ["jpg", "jpeg"].contains(&ending) => Some(Kind::Picture),
        ["fonts", _] if ["ttf", "otf", "ttc"].contains(&ending) => Some(Kind::Font),
        _ => None,
    }
}

/// Why something cannot be used. `later`: maybe it can in a moment, as another program holds it now.
#[derive(Clone, Debug, PartialEq)]
pub struct Trouble {
    pub says: String,
    pub later: bool,
}

impl From<String> for Trouble {
    fn from(says: String) -> Self {
        Self { says, later: false }
    }
}

impl From<io::Error> for Trouble {
    fn from(e: io::Error) -> Self {
        Self { says: format!("The map cannot read this file: {e}."), later: true }
    }
}

pub struct Item {
    /// As it is written, with an outer folder.
    pub name: String,
    pub stamp: Stamp,
    /// Its place in the list of the zip.
    n: usize,
}

/// A package whose files can be read.
pub struct Open {
    pub path: PathBuf,
    zip: Option<Zip>,
    /// The length of the name of an outer folder, with its slash.
    outer: usize,
    /// By their names in small letters, without an outer folder.
    pub files: BTreeMap<String, Item>,
}

impl Open {
    pub fn new(path: &Path, is_zip: bool) -> Result<Self, Trouble> {
        if is_zip {
            let before = stamp(path).ok_or_else(|| io::Error::from(io::ErrorKind::NotFound))?;
            if before.size > zip::ZIP as u64 {
                return Err(format!("This zip has more than {} MB.", zip::ZIP >> 20).into());
            }
            let mut data = room(before.size as usize)?;
            fs::File::open(path)?.take(before.size).read_to_end(&mut data)?;
            if stamp(path) != Some(before) {
                return Err(Trouble { says: "Another program is writing this file.".into(), later: true });
            }
            return Self::in_memory(path, data, before);
        }
        let (mut all, mut seen) = (Vec::new(), 0);
        walk(path, "", 1, &mut seen, &mut all);
        if seen > 4 * FILES || all.len() > FILES {
            return Err(format!("There are more than {FILES} files in this folder.").into());
        }
        if all.iter().map(|(_, stamp, _)| stamp.size).sum::<u64>() > zip::ALL as u64 {
            return Err(format!("There are more than {} MB in this folder.", zip::ALL >> 20).into());
        }
        Self::with(path, None, all)
    }

    /// A zip whose contents somebody has already.
    pub fn in_memory(path: &Path, data: Vec<u8>, stamp: Stamp) -> Result<Self, Trouble> {
        let zip = Zip::open(data).map_err(|why| format!("The map cannot use this zip: {why}."))?;
        let all = zip.files.iter().enumerate().map(|(n, file)| (file.name.clone(), stamp, n)).collect();
        Self::with(path, Some(zip), all)
    }

    fn with(path: &Path, zip: Option<Zip>, mut all: Vec<(String, Stamp, usize)>) -> Result<Self, Trouble> {
        all.retain(|(name, ..)| counts(name));
        // Windows puts everything into one more folder when it unpacks, and some programs when they pack.
        let is_top = |name: &str| name.eq_ignore_ascii_case("package.toml");
        if !all.iter().any(|(name, ..)| is_top(name)) {
            let outer: Vec<_> =
                all.iter().filter_map(|(name, ..)| name.split_once('/').filter(|(_, rest)| is_top(rest))).collect();
            let [(outer, _)] = outer[..] else {
                return Err("There is no package.toml in it, so it is no theme package.".to_string().into());
            };
            let outer = format!("{outer}/");
            all.retain(|(name, ..)| name.starts_with(&outer));
            let files =
                all.into_iter().map(|(name, stamp, n)| (name[outer.len()..].to_lowercase(), Item { name, stamp, n }));
            return Ok(Self { path: path.into(), zip, outer: outer.len(), files: files.collect() });
        }
        let files = all.into_iter().map(|(name, stamp, n)| (name.to_lowercase(), Item { name, stamp, n }));
        Ok(Self { path: path.into(), zip, outer: 0, files: files.collect() })
    }

    /// How a file is called in the package, as it is written.
    pub fn name<'a>(&self, item: &'a Item) -> &'a str {
        &item.name[self.outer..]
    }

    /// Where somebody finds a file, for chat. In a zip that is no path for a program.
    pub fn shown(&self, key: &str) -> PathBuf {
        self.files.get(key).map_or_else(|| self.path.join(key), |item| self.path.join(&item.name))
    }

    pub fn read(&self, key: &str, most: usize) -> Result<Vec<u8>, Trouble> {
        let item = self.files.get(key).ok_or_else(|| io::Error::from(io::ErrorKind::NotFound))?;
        let large = || Trouble::from(format!("This file has more than {} KB.", most >> 10));
        let Some(zip) = &self.zip else {
            let path = self.path.join(&item.name);
            let mut data = room(fs::metadata(&path)?.len().min(most as u64 + 1) as usize)?;
            fs::File::open(&path)?.take(most as u64 + 1).read_to_end(&mut data)?;
            return if data.len() > most { Err(large()) } else { Ok(data) };
        };
        let file = &zip.files[item.n];
        if file.size > most {
            return Err(large());
        }
        Ok(zip.read(file).map_err(|why| format!("The map cannot unpack this file: {why}."))?)
    }

    /// Whether this is that zip.
    pub fn is(&self, zip: &[u8]) -> bool {
        self.zip.as_ref().is_some_and(|own| own.data == zip)
    }

    /// Another number when any file of it changed.
    pub fn mark(&self) -> u64 {
        let mut hash = DefaultHasher::new();
        self.files.iter().for_each(|(key, item)| (key, item.stamp).hash(&mut hash));
        hash.finish()
    }
}

/// Whether a file is one of those that a package can have.
fn counts(name: &str) -> bool {
    let ending = name.rsplit('/').next().and_then(|file| file.rsplit_once('.')).map_or("", |(_, ending)| ending);
    let known = ["toml", "txt", "md", "svg", "png", "jpg", "jpeg", "ttf", "otf", "ttc"]
        .iter()
        .any(|e| ending.eq_ignore_ascii_case(e));
    known && !name.split('/').any(is_hidden)
}

/// What programs leave behind, above all those of macOS.
fn is_hidden(part: &str) -> bool {
    part.starts_with('.') || part == "__MACOSX"
}

/// The files of a folder and of those in it. A link leads elsewhere, so it is none.
fn walk(folder: &Path, inside: &str, deep: usize, seen: &mut usize, to: &mut Vec<(String, Stamp, usize)>) {
    for entry in fs::read_dir(folder).into_iter().flatten().flatten() {
        *seen += 1;
        if *seen > 4 * FILES {
            return;
        }
        let (Ok(about), Ok(name)) = (entry.metadata(), entry.file_name().into_string()) else { continue };
        let whole = format!("{inside}{name}");
        if is_hidden(&name) || about.is_symlink() || is_device(name.split('.').next().unwrap_or_default().trim_end()) {
        } else if about.is_dir() && deep < DEEP {
            walk(&entry.path(), &format!("{whole}/"), deep + 1, seen, to);
        } else if about.is_file() && counts(&name) {
            to.push((whole, Stamp { time: about.modified().ok(), size: about.len() }, 0));
        }
    }
}

/// What a package has, without the contents of its themes.
#[derive(Clone, Debug, PartialEq)]
pub struct Package {
    pub about: About,
    /// Those that can be chosen, in the order of their names.
    pub packs: Vec<Pack>,
    /// The folders, in small letters, of those that cannot, as something in them is wrong: of a pack, or of a widget in one, such as
    /// moon/minimap.
    pub broken: Vec<String>,
}

#[derive(Clone, Debug, PartialEq)]
pub struct Pack {
    pub name: Name,
    /// The names of its folder and of that of its base, in small letters.
    pub key: String,
    pub base: Option<String>,
    /// The widgets that it has, itself or through its base.
    pub has: PerWidget<bool>,
}

/// What is wrong with a file or a folder: where somebody finds it.
pub type Wrong = (PathBuf, Mistake);

impl Package {
    /// Also what is wrong with packs that cannot be chosen for that.
    pub fn new(open: &Open) -> Result<(Self, Vec<Wrong>), Vec<Wrong>> {
        let one = |key: &str, mistake: Mistake| vec![(open.shown(key), mistake)];
        let at = |key: &str, says: String| one(key, Mistake { line: 0, says });
        let text = |key: &str, most: usize| -> Result<String, Vec<Wrong>> {
            let bytes = open.read(key, most).map_err(|trouble| at(key, trouble.says))?;
            Ok(String::from_utf8_lossy(&bytes).into_owned())
        };
        let about = package::about(&text("package.toml", ABOUT)?).map_err(|mistake| one("package.toml", mistake))?;

        // The folders in which a theme could be, by their names in small letters.
        let mut folders: BTreeMap<&str, &str> = BTreeMap::new();
        for (key, item) in open.files.iter().filter(|(key, _)| kind(key).is_some()) {
            let (key, inside) = (key.split('/').next().unwrap_or_default(), item.name.split('/'));
            let written = inside.into_iter().find(|part| part.to_lowercase() == key).unwrap_or(key);
            folders.insert(key, written);
        }
        let (mut wrong, mut broken) = (Vec::new(), Vec::new());
        if folders.len() > PACKS {
            return Err(at("", format!("There are more than {PACKS} theme packs in it.")));
        }
        if open.files.keys().filter(|key| kind(key) == Some(Kind::Picture)).count() > PICTURES {
            return Err(at("", format!("There are more than {PICTURES} files in its folders pictures.")));
        }
        if open.files.contains_key("theme.toml") {
            wrong.extend(at(
                "theme.toml",
                "This file belongs into the folder of a pack, one folder further down.".into(),
            ));
        }
        let own = |key: &str| -> [bool; FOLDERS.len()] {
            FOLDERS.map(|widget| {
                let start = format!("{key}/{widget}/");
                open.files.keys().any(|file| file.starts_with(&start) && kind(file).is_some())
            })
        };
        let mut found = Vec::new();
        for (key, written) in &folders {
            if FOLDERS.contains(key) {
                let says = format!(
                    "A folder with the name \"{key}\" belongs into the folder of a pack. No pack can have that name."
                );
                wrong.extend(at(key, says));
                continue;
            }
            let Some(name) = folder(written) else {
                let says = "This pack needs another name, with at most 24 of these: a-z, A-Z, 0-9, - and _.";
                wrong.extend(at(key, says.into()));
                continue;
            };
            let theme = format!("{key}/theme.toml");
            let base = if open.files.contains_key(&theme) {
                match text(&theme, TEXT).and_then(|text| package::base(&text).map_err(|m| one(&theme, m))) {
                    Ok(base) => base,
                    Err(mistakes) => {
                        wrong.extend(mistakes);
                        broken.push(key.to_string());
                        continue;
                    }
                }
            } else {
                None
            };
            found.push((name, key.to_string(), base.map(|b| b.text().to_lowercase()), theme));
        }
        for (key, widget) in found.iter().flat_map(|(_, key, ..)| FOLDERS.map(|widget| (key, widget))) {
            let folder = format!("{key}/{widget}");
            let theme = format!("{folder}/theme.toml");
            // One that is too large or cannot be read now has its mistake when somebody uses it.
            let text = open.files.contains_key(&theme).then(|| text(&theme, TEXT).ok()).flatten();
            if let Some(mistake) = text.and_then(|text| package::unreadable(&text)) {
                wrong.extend(one(&theme, mistake));
                broken.push(folder);
            }
        }
        let mut packs = Vec::new();
        for (name, key, base, theme) in &found {
            if base.as_ref().is_some_and(|base| broken.contains(base)) {
                broken.push(key.clone()); // and chat hears what is wrong with that one
                continue;
            }
            let below = base.as_ref().map(|base| found.iter().find(|one| one.1 == *base));
            let says = match below {
                Some(None) => Some(format!(
                    "\"base\" is \"{}\", and this package has no such pack. So nobody can choose this one.",
                    base.as_deref().unwrap_or_default()
                )),
                Some(Some((other, _, Some(_), _))) => Some(format!(
                    "\"base\" is \"{}\", which has a base itself. A pack can only go on from one that has none.",
                    other.text()
                )),
                _ => None,
            };
            if let Some(says) = says {
                let line = open.read(theme, TEXT).map_or(1, |text| {
                    let text = String::from_utf8_lossy(&text).into_owned();
                    1 + text.lines().position(|l| l.trim_start().starts_with("base")).unwrap_or(0)
                });
                wrong.extend(one(theme, Mistake { line, says }));
                broken.push(key.clone());
                continue;
            }
            let (mine, theirs) = (own(key), base.as_deref().map_or([false; FOLDERS.len()], own));
            let all: [bool; FOLDERS.len()] = std::array::from_fn(|n| mine[n] || theirs[n]);
            if all == [false; FOLDERS.len()] {
                let says = "This pack has no folder minimap, fullmap or compass with a theme.toml, a map.toml or pictures in it, so nobody can choose it.";
                wrong.extend(at(key, says.into()));
            }
            let mut has =
                PerWidget::new(|w: Widget| FOLDERS.iter().zip(all).any(|(name, has)| *name == w.name() && has));
            for (widget, of) in
                [Some(key), base.as_ref()].into_iter().flatten().flat_map(|of| Widget::ALL.map(|w| (w, of)))
            {
                has[widget] &= !broken.contains(&format!("{of}/{}", widget.name()));
            }
            if has.iter().any(|(_, has)| *has) {
                packs.push(Pack { name: *name, key: key.clone(), base: base.clone(), has });
            }
        }
        if found.is_empty() && wrong.is_empty() {
            return Err(at("", "There is no theme pack in it: a folder with a theme.toml.".into()));
        }
        Ok((Self { about, packs, broken }, wrong))
    }
}
