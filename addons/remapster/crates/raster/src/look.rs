//! The theme of a widget, put together from the files of a pack, of the one it goes on from, and of ours.
use crate::{
    files::Stamp,
    font, guarded, marker,
    package::{Kind, Open, Wrong, kind},
    paper, svg, zip,
};
use resvg::usvg::{
    FontdbResolver,
    fontdb::{Database, Source},
};
use rm_core::{
    map_look::{Looks, MapLook, Sheet, Tone},
    read::Mistake,
    theme::{MORE_COLOURS, Theme, Tint},
    widget::Widget,
};
use std::{
    collections::{BTreeMap, BTreeSet},
    path::{Path, PathBuf},
    sync::{Arc, LazyLock},
};

/// The package `paper` as it is inside the program.
static ZIP: &[u8] = include_bytes!("../../../themes/paper.zip");
/// Our packages by their names. The addon writes them into the folder `themes`, for players to choose and to change.
pub static SHIPPED: [(&str, &[u8]); 5] = [
    ("paper", ZIP),
    ("midnight", include_bytes!("../../../themes/midnight.zip")),
    ("blueprint", include_bytes!("../../../themes/blueprint.zip")),
    ("dark-clean", include_bytes!("../../../themes/dark-clean.zip")),
    ("game", include_bytes!("../../../themes/game.zip")),
];
/// The files of its pack, by their names in small letters. Whatever a theme leaves out comes from here, and no file on the
/// player's computer can break it.
static OURS: LazyLock<BTreeMap<String, Vec<u8>>> = LazyLock::new(|| {
    let stamp = Stamp { time: None, size: 0 };
    let open =
        Open::in_memory(Path::new("paper.zip"), ZIP.to_vec(), stamp).unwrap_or_else(|why| panic!("{}", why.says));
    let read = |key: &String| open.read(key, zip::FILE).unwrap_or_else(|why| panic!("{key}: {}", why.says));
    open.files.keys().filter(|key| kind(key).is_some()).map(|key| (key.clone(), read(key))).collect()
});
/// Our fonts, for text without a theme.
pub static PLAIN: LazyLock<FontdbResolver> = LazyLock::new(|| compose(Widget::Fullmap, None).look.fonts);
/// Its only pack.
const PACK: &str = "paper";
/// What the pictures of one theme weigh together at most, as `svg::check` counts.
const WEIGHT: usize = 16 << 20;
/// The same for the one under the markers, which is drawn again for each of them, up to 90 times: 500 points, or 8 large shapes.
const PLATE: usize = 256 << 10;

/// The contents of a file. They are in memory once, however many themes have them.
#[derive(Clone, Debug)]
pub enum Bytes {
    Ours(&'static [u8]),
    Read(Arc<Vec<u8>>),
}

impl AsRef<[u8]> for Bytes {
    fn as_ref(&self) -> &[u8] {
        match self {
            Self::Ours(bytes) => bytes,
            Self::Read(bytes) => bytes,
        }
    }
}

impl PartialEq for Bytes {
    fn eq(&self, other: &Self) -> bool {
        let (a, b): (&[u8], &[u8]) = (self.as_ref(), other.as_ref());
        std::ptr::eq(a, b) || a == b
    }
}

/// A file of a package that was read.
#[derive(Clone)]
pub struct Content {
    /// Where somebody finds it, for chat.
    pub shown: PathBuf,
    /// What it had when nothing was wrong with it: maybe older than the file is now.
    pub good: Option<Bytes>,
    /// Of a text such as `theme.toml`: what is in it now, which can have a mistake.
    pub now: Option<Bytes>,
    pub mistake: Option<Mistake>,
    weight: usize,
    /// Of a font: what the look at it cost, and that it is one too many for its package.
    cost: f32,
    pub is_too_many: bool,
}

/// The files of a package, by their names in small letters.
pub type Contents = BTreeMap<String, Content>;

impl Content {
    /// Looks at what a file has. `before`: what was read of it the last time. `others`: what the other fonts of the package cost.
    pub fn new(key: &str, shown: PathBuf, read: Result<Vec<u8>, String>, before: Option<&Self>, others: f32) -> Self {
        let good = before.and_then(|before| before.good.clone());
        let weight = before.map_or(0, |b| b.weight);
        let mut content = Self { shown, good, now: None, mistake: None, weight, cost: 0.0, is_too_many: false };
        let same = |bytes: &Vec<u8>| ours(key).filter(|ours| *ours == bytes);
        let bytes = match read {
            // One of ours that nobody changed, in our package or in a copy: it is in memory already, and nothing is wrong with it.
            Ok(bytes) if let Some(ours) = same(&bytes) => {
                (content.good, content.weight) = (Some(Bytes::Ours(ours)), 0);
                content.now = is_text(key).then_some(Bytes::Ours(ours));
                return content;
            }
            Ok(bytes) if kind(key) == Some(Kind::Font) => match guarded(|| Ok(font::tamed(bytes))) {
                Ok(bytes) => Bytes::Read(Arc::new(bytes)),
                Err(says) => return Self { mistake: Some(Mistake { line: 0, says }), ..content },
            },
            Ok(bytes) => Bytes::Read(Arc::new(bytes)),
            Err(says) => return Self { mistake: Some(Mistake { line: 0, says }), ..content },
        };
        if let Some(says) = strange_zones(key) {
            return Self { mistake: Some(Mistake { line: 0, says }), ..content };
        }
        if is_text(key) {
            content.now = Some(bytes); // whether that is good depends on what is below it
            return content;
        }
        match check(key, &bytes).and_then(|weight| content.letters(key, &bytes, others).map(|()| weight)) {
            Ok(weight) => (content.good, content.weight) = (Some(bytes), weight),
            Err(mistake) => content.mistake = Some(mistake),
        }
        content
    }

    /// Whether the letters of a font are good, and what the look at them costs. Of a picture: nothing.
    fn letters(&mut self, key: &str, bytes: &Bytes, others: f32) -> Result<(), Mistake> {
        let Bytes::Read(bytes) = bytes else { return Ok(()) };
        if kind(key) != Some(Kind::Font) {
            return Ok(());
        }
        let looked = guarded(|| Ok(font::letters(bytes, &PLAIN, font::ALL - others)));
        let looked = looked.unwrap_or_else(|says| font::Looked { mistake: Some(says), ..Default::default() });
        (self.cost, self.is_too_many) = (looked.cost, looked.is_too_many);
        looked.mistake.map_or(Ok(()), |says| Err(Mistake { line: 0, says }))
    }
}

/// What the fonts of a package cost, but for this one and those that are not in it any more.
pub fn fonts_cost(contents: &Contents, but: &str, open: &Open) -> f32 {
    let others = contents.iter().filter(|(key, _)| *key != but && open.files.contains_key(*key));
    others.map(|(_, content)| content.cost).sum()
}

fn is_text(key: &str) -> bool {
    matches!(kind(key), Some(Kind::Theme | Kind::Map))
}

/// The file with the colours of the maps of a tone.
fn map_file(tone: Tone) -> String {
    if tone == Tone::Normal { "map.toml".into() } else { format!("map-{}.toml", tone.name()) }
}

/// The folder of the pictures that go over the others in the zones of a tone.
fn icons_folder(tone: Tone) -> String {
    if tone == Tone::Normal { "icons".into() } else { format!("icons-{}", tone.name()) }
}

/// The folder that a file is in.
fn folder_of(key: &str) -> &str {
    key.rsplit('/').nth(1).unwrap_or_default()
}

/// What is wrong with the name of a file such as map-dynamics.toml, or of its folder.
fn strange_zones(key: &str) -> Option<String> {
    let name = key.rsplit('/').next().unwrap_or(key);
    if matches!(kind(key), Some(Kind::Svg | Kind::Png)) {
        let all: Vec<_> = Tone::ALL.iter().map(|(_, tone)| icons_folder(*tone)).collect();
        let is_strange = !all.iter().any(|folder| folder == folder_of(key));
        return is_strange.then(|| {
            format!("The map knows no zones for this folder. Its name can be one of these: {}.", all.join(", "))
        });
    }
    let strange = kind(key) == Some(Kind::Map) && !Tone::ALL.iter().any(|(_, tone)| map_file(*tone) == name);
    let all: Vec<_> = Tone::ALL.iter().map(|(_, tone)| map_file(*tone)).collect();
    strange.then(|| format!("The map knows no zones for this file. Its name can be one of these: {}.", all.join(", ")))
}

/// What we have at the same place of our pack.
fn ours(key: &str) -> Option<&'static Vec<u8>> {
    OURS.get(&format!("{PACK}/{}", key.split_once('/')?.1))
}

/// Where the name of a file begins, and its name without the ending.
pub fn stem(key: &str) -> &str {
    let file = key.rsplit('/').next().unwrap_or(key);
    file.rsplit_once('.').map_or(file, |(stem, _)| stem)
}

/// What is wrong with a picture or a font, but for its letters, or how much a picture weighs.
fn check(key: &str, bytes: &Bytes) -> Result<usize, Mistake> {
    let whole = |says: String| Err(Mistake { line: 0, says });
    let checked = guarded(|| {
        Ok(match kind(key) {
            Some(Kind::Svg) => {
                let colours: Vec<_> = Tint::ALL.iter().map(|(name, _)| *name).chain(MORE_COLOURS).collect();
                svg::check(bytes.as_ref(), &Theme::ours(Widget::Minimap).css(), &FontdbResolver::default(), &colours)
            }
            // Each picture that is not one of a marker is an SVG in the theme that we ship.
            Some(Kind::Png) if OURS.keys().any(|ours| ours.ends_with(&format!("/icons/{}.svg", stem(key)))) => {
                whole("This picture has to be an SVG. Only those of the markers can be a PNG.".into())
            }
            Some(Kind::Png) => marker::read(bytes.as_ref()).map(|_| 0).or_else(whole),
            Some(Kind::Font) => font::mistake(bytes.as_ref()).map_or(Ok(0), whole),
            Some(Kind::Picture) => paper::check(bytes.as_ref()).map(|_| 0).or_else(whole),
            _ => Ok(0),
        })
    });
    checked.unwrap_or_else(|_| whole("The map cannot read this file.".into()))
}

/// Pictures that the map had once. Themes with their own ones are not wrong.
const ONCE: [&str; 4] = ["ring", "floor", "minus", "plus"];

/// Whether the map has a picture with the name of this one, so that it can take its place, or had one.
pub fn replaces(key: &str) -> bool {
    let ours = OURS.keys().filter(|ours| ours.contains("/icons/")).map(|ours| stem(ours));
    ours.chain(ONCE).any(|name| name.eq_ignore_ascii_case(stem(key)))
}

/// Pictures by their names, each from the nearest folder that has it: the SVG, and the PNG that a marker can have.
#[derive(Clone, Default, PartialEq)]
pub struct Icons {
    svg: BTreeMap<String, (usize, Bytes)>,
    png: BTreeMap<String, (usize, Bytes)>,
    /// Those with a mistake, which was told or will be.
    wrong: BTreeSet<String>,
    /// The game's own windows, if the theme wants them and they can be read.
    pub game: Option<Arc<crate::skin::Skin>>,
}

impl Icons {
    pub fn get(&self, name: &str) -> Result<&[u8], String> {
        self.found(name, self.svg.get(&name.to_lowercase()))
    }

    /// The picture of a marker. Of two in one folder the SVG counts.
    pub fn marker(&self, name: &str) -> Result<&[u8], String> {
        let key = name.to_lowercase();
        let both = [self.svg.get(&key), self.png.get(&key)];
        self.found(name, both.into_iter().flatten().min_by_key(|(far, _)| *far))
    }

    /// The mistake is empty when somebody heard of the file's own one.
    fn found<'a>(&self, name: &str, found: Option<&'a (usize, Bytes)>) -> Result<&'a [u8], String> {
        let known = || if self.wrong.contains(&name.to_lowercase()) { String::new() } else { "missing".into() };
        found.map(|(_, bytes)| bytes.as_ref()).ok_or_else(known)
    }
}

/// What the pictures of a widget are drawn with.
pub struct Look {
    icons: Icons,
    /// For the kinds of zones that have pictures of their own: all pictures as they are there.
    tones: BTreeMap<Tone, Icons>,
    pub fonts: FontdbResolver,
    /// The files that the fonts are from.
    sources: Vec<Bytes>,
}

impl Look {
    pub fn icons(&self, tone: Tone) -> &Icons {
        self.tones.get(&tone).unwrap_or(&self.icons)
    }

    /// See `Worn::tones`.
    pub fn tones(&self) -> [bool; Tone::ALL.len()] {
        Tone::ALL.map(|(_, tone)| self.tones.contains_key(&tone))
    }
}

impl PartialEq for Look {
    fn eq(&self, other: &Self) -> bool {
        self.icons == other.icons && self.tones == other.tones && self.sources == other.sources
    }
}

/// A pack of a package whose files were read.
#[derive(Clone, Copy)]
pub struct Of<'a> {
    pub files: &'a Contents,
    /// The names of its folder and of that of its base, in small letters.
    pub pack: &'a str,
    pub base: Option<&'a str>,
}

/// The theme of a widget.
pub struct Composed {
    /// With the colours of the maps in the normal one of `looks`.
    pub theme: Theme,
    pub looks: Looks,
    pub look: Look,
    /// The files with a mistake.
    pub wrong: Vec<Wrong>,
    /// The texts that have none.
    pub good: Vec<String>,
}

/// Reads a text over what is below it. `None`: there is no such file. What is there with a mistake counts only when there is nothing
/// better.
fn over<T>(
    files: &Contents,
    key: String,
    read: impl Fn(&str) -> (T, Vec<Mistake>),
    (wrong, good): (&mut Vec<Wrong>, &mut Vec<String>),
) -> Option<T> {
    let content = files.get(&key)?;
    let read = |bytes: &Bytes| {
        let (next, mut mistakes) = read(&String::from_utf8_lossy(bytes.as_ref()));
        mistakes.sort_by_key(|m| m.line);
        (next, mistakes)
    };
    let now = content.now.as_ref().map(read);
    let mistakes = match (&now, &content.mistake) {
        (Some((_, mistakes)), _) => mistakes.clone(),
        (None, mistake) => mistake.iter().cloned().collect(),
    };
    if mistakes.is_empty() {
        good.push(key);
    }
    let next = match &content.good {
        Some(before) if !mistakes.is_empty() => Some(read(before).0),
        _ => now.map(|(next, _)| next),
    };
    if let Some(mut first) = mistakes.first().cloned() {
        first.says += &match mistakes.len() - 1 {
            0 => String::new(),
            1 => " There is one more mistake below it.".into(),
            n => format!(" There are {n} more mistakes below it."),
        };
        wrong.push((content.shown.clone(), first));
    }
    next
}

/// How the maps look in a theme. `folders`: from the nearest. A theme that has a normal look of its own has that in all zones for
/// which it has no other one; ours would not go with it.
fn looks(widget: Widget, files: &Contents, folders: &[String], to: (&mut Vec<Wrong>, &mut Vec<String>)) -> Looks {
    let (wrong, good) = to;
    let has = |tone: Tone| folders.iter().any(|folder| files.contains_key(&format!("{folder}/{}", map_file(tone))));
    let mut of = |tone: Tone, below: &MapLook| {
        let mut look = below.clone();
        for folder in folders.iter().rev() {
            let read = |text: &str| {
                let mut next = look.clone();
                let mut mistakes = next.read(text);
                // The compass has the colours alone.
                if widget == Widget::Compass {
                    next.sheet = None;
                }
                if let Some(Sheet::Own(own)) = &mut next.sheet
                    && own.data.is_empty()
                {
                    let all =
                        || folders.iter().filter_map(|folder| files.get(&format!("{folder}/pictures/{}", own.name)));
                    if all().next().is_none() {
                        let says =
                            format!("There is no picture \"{}\" in the folder pictures of this theme.", own.name);
                        mistakes.push(Mistake { line: line_of(text, "background", "picture"), says });
                    }
                    // A damaged one has a mistake of its own. Without any the paper is a plain colour.
                    match all().next().and_then(|content| content.good.clone()) {
                        Some(Bytes::Read(data)) => own.data = data,
                        _ => next.sheet = None,
                    }
                }
                (next, mistakes)
            };
            look = over(files, format!("{folder}/{}", map_file(tone)), read, (&mut *wrong, &mut *good)).unwrap_or(look);
        }
        // The old paper of these zones goes with a look that is made for them or is ours, and that of all others with the rest.
        if let Some(Sheet::Old(old)) = &mut look.sheet {
            *old = if has(tone) || !has(Tone::Normal) { tone } else { Tone::Normal };
        }
        look
    };
    let normal = of(Tone::Normal, MapLook::ours(Tone::Normal));
    Tone::ALL.map(|(_, tone)| match tone {
        Tone::Normal => normal.clone(),
        _ if has(Tone::Normal) => of(tone, &normal),
        _ => of(tone, MapLook::ours(tone)),
    })
}

/// Puts the theme of a widget together.
pub fn compose(widget: Widget, of: Option<Of>) -> Composed {
    let empty = Contents::new();
    let files = of.map_or(&empty, |of| of.files);
    // The folders, from the nearest: those of the pack and then those of its base.
    let packs = of.into_iter().flat_map(|of| [Some(of.pack), of.base]);
    let folders: Vec<[String; 2]> =
        packs.flatten().map(|pack| [format!("{pack}/{}", widget.name()), pack.to_string()]).collect();
    let (mut wrong, mut good) = (Vec::new(), Vec::new());
    let inside = |folder: &str, wanted: &[Kind]| {
        let start = format!("{folder}/");
        let all = files.range(start.clone()..).take_while(move |(key, _)| key.starts_with(&start));
        // The looks of the maps lie in it, and everything else in a folder icons or fonts.
        let of_it = |k: Kind| folder.split('/').count() + if k == Kind::Map { 1 } else { 2 };
        let all: Vec<_> = all
            .filter(|(key, _)| kind(key).is_some_and(|k| wanted.contains(&k) && key.split('/').count() == of_it(k)))
            .collect();
        all
    };

    // Fonts go by their family: that of the nearest pack leaves out those with the same name further away, or its bold letters
    // would go with our normal ones.
    let (mut fonts, mut sources, mut families) = (Database::new(), Vec::new(), BTreeSet::new());
    let ours = |what: &str| {
        let places = [format!("{PACK}/{}/{what}/", widget.name()), format!("{PACK}/{what}/")];
        places.map(|place| OURS.iter().filter(move |(key, _)| key.starts_with(&place)))
    };
    let mut levels: Vec<Vec<Bytes>> = Vec::new();
    for pack in &folders {
        let mut level = Vec::new();
        for (_, content) in pack.iter().flat_map(|folder| inside(folder, &[Kind::Font])) {
            wrong.extend(content.mistake.clone().map(|m| (content.shown.clone(), m)));
            level.extend(content.good.clone());
        }
        levels.push(level);
    }
    levels.push(ours("fonts").into_iter().flatten().map(|(_, bytes)| Bytes::Ours(bytes)).collect());
    for level in levels {
        let mut here = BTreeSet::new();
        for bytes in level {
            for id in fonts.load_font_source(Source::Binary(Arc::new(bytes.clone()))) {
                let names = || fonts.face(id).into_iter().flat_map(|f| f.families.iter());
                let names: Vec<_> = names().map(|(name, _)| name.clone()).collect();
                if names.iter().any(|name| families.contains(&name.to_lowercase())) {
                    fonts.remove_face(id);
                } else {
                    here.extend(names.iter().map(|name| name.to_lowercase()));
                }
            }
            sources.push(bytes);
        }
        families.extend(here);
    }

    let mut theme = Theme::ours(widget);
    for (n, folder) in folders.iter().flatten().enumerate().collect::<Vec<_>>().into_iter().rev() {
        let of = n.is_multiple_of(2).then_some(widget);
        let read = |text: &str| {
            let mut next = theme.clone();
            let mut mistakes = next.read(text, of).0;
            let names = |theme: &Theme| [("text", theme.text.font.clone()), ("names", theme.names.font.clone())];
            for ((section, font), (_, before)) in names(&next).into_iter().zip(names(&theme)) {
                if font == before || families.contains(&font.to_lowercase()) || section == "names" && font.is_empty() {
                    continue;
                }
                let all: BTreeSet<_> = fonts.faces().filter_map(|f| f.families.first()).map(|f| f.0.clone()).collect();
                let says = format!(
                    "\"font\" needs the name of a font whose file is in the folder fonts: {}. Now it is \"{font}\".",
                    all.into_iter().collect::<Vec<_>>().join(", ")
                );
                mistakes.push(Mistake { line: line_of(text, section, "font"), says });
                *(if section == "text" { &mut next.text.font } else { &mut next.names.font }) = before;
            }
            (next, mistakes)
        };
        theme = over(files, format!("{folder}/theme.toml"), read, (&mut wrong, &mut good)).unwrap_or(theme);
    }
    let folders = folders.concat();
    for (key, content) in folders.iter().flat_map(|folder| inside(folder, &[Kind::Map])) {
        let strange = content.mistake.clone().filter(|_| strange_zones(key).is_some());
        wrong.extend(strange.map(|mistake| (content.shown.clone(), mistake)));
    }
    let pictures: &[Kind] = if widget == Widget::Compass { &[] } else { &[Kind::Picture] };
    for (_, content) in folders.iter().flat_map(|folder| inside(folder, pictures)) {
        wrong.extend(content.mistake.clone().map(|mistake| (content.shown.clone(), mistake)));
    }
    let looks = looks(widget, files, &folders, (&mut wrong, &mut good));
    let mut theme = theme.on(&looks[0]);

    let (css, fonts) = (theme.css(), svg::fonts(fonts));
    let (mut icons, mut weight) = (Icons::default(), 0);
    // From the farthest, so that a nearer one goes over it.
    for (n, all) in ours("icons").into_iter().enumerate().collect::<Vec<_>>().into_iter().rev() {
        for (key, bytes) in all {
            let to = if key.ends_with(".png") { &mut icons.png } else { &mut icons.svg };
            to.insert(stem(key).to_ascii_lowercase(), (2 * folders.len() + n, Bytes::Ours(bytes)));
        }
    }
    icons.game = crate::skin::of(theme.game.window as u8);
    if let Some(game) = &icons.game {
        (theme.game.ground, theme.game.bar) = (game.ground, game.bar);
    }
    let mut tones = BTreeMap::<Tone, Icons>::new();
    let mut strange = BTreeSet::new();
    // Those of a kind of zone go over all others, also over those of a nearer folder, as the colours of its maps do.
    let nearest = |tone: Tone| if tone == Tone::Normal { folders.len() } else { 0 };
    let places = Tone::ALL.iter().flat_map(|(_, tone)| (0..folders.len()).rev().map(|n| (*tone, n)));
    for (tone, n) in places.filter(|(tone, _)| *tone == Tone::Normal || widget != Widget::Compass) {
        for (key, content) in inside(&folders[n], &[Kind::Svg, Kind::Png]) {
            if strange_zones(key).is_some() {
                // Once for all of them.
                if strange.insert(key.rsplit_once('/').map(|(folder, _)| folder)) {
                    wrong.extend(content.mistake.clone().map(|mistake| (content.shown.clone(), mistake)));
                }
                continue;
            }
            if folder_of(key) != icons_folder(tone) {
                continue;
            }
            let icons =
                if tone == Tone::Normal { &mut icons } else { tones.entry(tone).or_insert_with(|| icons.clone()) };
            let name = stem(key).to_string();
            let mut mistake = content.mistake.clone();
            let mut bytes = content.good.clone();
            weight += content.weight;
            if weight > WEIGHT {
                let says = "The pictures of this theme have too many shapes together. This one is left out.".into();
                (mistake, bytes) = (Some(Mistake { line: 0, says }), None);
            } else if content.weight > PLATE && theme.markers.plate.to_lowercase() == name {
                let says = "This picture lies under every marker and has too many shapes for that. Draw a simpler one.";
                (mistake, bytes) = (Some(Mistake { line: 1, says: says.into() }), None);
            }
            // The dots, which nobody may hide: the ring around a watched name belongs to a dot that shows.
            if name.starts_with("dot-")
                && replaces(key)
                && let Some(svg @ Bytes::Read(_)) = &bytes
                && !guarded(|| svg::shows(svg.as_ref(), &css, &fonts)).unwrap_or(false)
            {
                let says = "Nobody can see this dot. Draw a larger shape, with colours that are not see-through.";
                (mistake, bytes) = (Some(Mistake { line: 1, says: says.into() }), None);
            }
            if let Some(bytes) = bytes {
                let to = if kind(key) == Some(Kind::Png) { &mut icons.png } else { &mut icons.svg };
                to.insert(name.clone(), (nearest(tone) + n, bytes));
            }
            if let Some(mistake) = mistake {
                icons.wrong.insert(name);
                wrong.push((content.shown.clone(), mistake));
            }
        }
    }
    Composed { theme, looks, look: Look { icons, tones, fonts, sources }, wrong, good }
}

/// The line of a value, or of its section, from 1.
fn line_of(text: &str, section: &str, key: &str) -> usize {
    let lines = || text.lines().map(str::trim).enumerate();
    let head = lines().find(|(_, l)| l.starts_with(&format!("[{section}]"))).map_or(0, |(n, _)| n);
    let rest = lines().skip(head + 1).take_while(|(_, l)| !l.starts_with('['));
    let found = rest.into_iter().find(|(_, l)| l.strip_prefix(key).is_some_and(|l| l.trim_start().starts_with('=')));
    1 + found.map_or(head, |(n, _)| n)
}

#[cfg(test)]
mod tests {
    use super::*;

    /// They are not looked at when the map starts.
    #[test]
    fn nothing_is_wrong_with_what_is_built_in() {
        assert!(OURS.len() > 150);
        for (key, bytes) in OURS.iter() {
            assert!(key.starts_with(&format!("{PACK}/")) && kind(key).is_some(), "{key}");
            if key.ends_with(".png") {
                assert!(marker::read(bytes).is_ok() && bytes.len() <= marker::LIMIT, "{key}");
                let svg = key.replace(".png", ".svg");
                assert!(!OURS.contains_key(&svg), "{key} is there twice");
            } else if !is_text(key) {
                let bytes = Bytes::Read(Arc::new(bytes.to_vec()));
                assert!(check(key, &bytes).is_ok(), "{key}: {:?}", check(key, &bytes));
            }
        }
        for widget in Widget::ALL {
            let Composed { theme, looks, look, wrong, .. } = compose(widget, None);
            assert_eq!((theme == Theme::ours(widget), wrong), (true, vec![]));
            assert!(Tone::ALL.iter().zip(&looks).all(|((_, tone), look)| look == MapLook::ours(*tone)));
            let css = theme.css();
            for (name, (_, svg)) in look.icons.svg.iter().filter(|(name, _)| name.starts_with("dot-")) {
                assert!(svg::shows(svg.as_ref(), &css, &look.fonts).unwrap(), "{name}");
            }
        }
    }
}
