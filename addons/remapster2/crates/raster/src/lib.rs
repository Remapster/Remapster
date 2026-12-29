//! The tile thread's work: reads the map pack and draws tiles, icons and text.
#![forbid(unsafe_code)]
use art::Lacks;
use files::Files;
use look::Look;
use map_look::Maps;
use pins::PinFile;
use rm_core::{
    map_look::MapLook,
    pack::Index,
    sheet::GAME,
    widget::{PerWidget, Widget},
    work::{ArtRequest, Done, LEVELS, MapId, PAPER_PARTS, PaperRequest, TileKey, Wanted},
};
use std::{
    collections::{BTreeMap, BTreeSet, VecDeque},
    panic::{AssertUnwindSafe, catch_unwind},
    path::PathBuf,
    sync::Arc,
    time::Duration,
};

mod art;
mod files;
mod font;
mod look;
mod map_look;
mod marker;
mod pack;
mod package;
mod paper;
mod pins;
mod readable;
mod route;
mod ship;
pub mod skin;
mod svg;
mod themes;
mod whole;
pub mod zip;

/// Free memory that must be there before a piece of work, in one block. Rust ends the program when memory runs out, so this
/// has to be asked before. Drawing a tile takes a few MB.
const SPARE_MEMORY: usize = 32 << 20;

#[derive(Clone)]
pub struct Folders {
    /// The map pack.
    pub maps: PathBuf,
    /// The theme packages of the players. An update never touches this one, nor the next.
    pub themes: PathBuf,
    /// The players' settings.
    pub settings: PathBuf,
}

pub struct Worker {
    folders: Folders,
    files: Files,
    pins: PinFile,
    /// Pictures and papers that somebody was told about: there are none.
    missing: BTreeSet<String>,
    /// Chat has said that files of the maps are damaged.
    told_damaged: bool,
    out: VecDeque<Done>,
    index: Option<Arc<Index>>,
    /// The version of the art that was drawn last.
    art: PerWidget<u32>,
    maps: Maps,
    /// The same for the names.
    labels: u32,
    /// And for the pins and for what moves.
    pin_art: u32,
    moving_art: u32,
    /// The map whose data was sent last, while it is still wanted.
    data: Option<MapId>,
    /// Maps that were read once: whether they can be drawn.
    good: BTreeMap<MapId, bool>,
    /// The version of the paper that was sent last, and which part of it comes next.
    papered: (u32, u8),
    /// How many tiles were handed out, and those the core had not received yet, oldest first.
    sent: u64,
    on_the_way: VecDeque<TileKey>,
}

impl Worker {
    pub fn new(folders: Folders) -> Self {
        Self {
            files: Files::new(folders.themes.clone(), folders.settings.clone()),
            pins: PinFile::new(folders.settings.clone()),
            folders,
            missing: BTreeSet::new(),
            told_damaged: false,
            out: VecDeque::new(),
            index: None,
            art: PerWidget::default(),
            maps: Maps::new(look::compose(Widget::Fullmap, None).look.fonts),
            labels: 0,
            pin_art: 0,
            moving_art: 0,
            data: None,
            good: BTreeMap::new(),
            papered: (0, PAPER_PARTS),
            sent: 0,
            on_the_way: VecDeque::new(),
        }
    }

    /// Does the most important piece of work. `None`: nothing to do, or no memory for it now; ask again later. The caller must
    /// deliver every `Done`, as a tile counts as on its way until the core has counted it. Needs a stack of 512 KB.
    pub fn step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if Vec::<u8>::new().try_reserve_exact(SPARE_MEMORY).is_err() {
            return self.step_short(wanted);
        }
        // A file of a new theme and a tile in turn, so that the map goes on meanwhile.
        let worked = self.files.themes.step();
        self.other_step(wanted, spare).or_else(|| worked.then_some(Done::More))
    }

    fn other_step(&mut self, wanted: &Wanted, spare: &mut dyn FnMut() -> Vec<u8>) -> Option<Done> {
        if let Some(done) = self.out.pop_front().or_else(|| self.files.step(wanted)) {
            return Some(done);
        }
        let Some(index) = self.index.clone() else {
            let index = Arc::new(guarded(|| pack::index(&self.folders.maps)).unwrap_or_else(|why| {
                self.damaged("index", &why);
                Index::default()
            }));
            self.index = Some(index.clone());
            return Some(Done::Index(index));
        };
        if let Some(done) = self.pins.step(&wanted.pins, &index.names) {
            return Some(done);
        }
        let mut widgets = Widget::ALL;
        widgets.sort_by_key(|widget| *widget != wanted.front);
        for widget in widgets {
            let art = &wanted.art[widget];
            if art.version != self.art[widget] {
                self.art[widget] = art.version;
                return Some(self.drawn(art, art::draw));
            }
        }
        // Small, and somebody who chooses a symbol waits for it.
        if wanted.pin_art.version != self.pin_art {
            self.pin_art = wanted.pin_art.version;
            return Some(self.drawn(&wanted.pin_art, art::pins));
        }
        // A small file, and the names cannot be asked for without it.
        if wanted.data != self.data {
            self.data = wanted.data;
            if let Some(map) = wanted.data {
                let read = |file| guarded(|| pack::data(&self.folders.maps, file)).map_err(|why| (file, why));
                let read = file(&index, map).map(read);
                if let Some(Err((file, why))) = &read {
                    self.damaged(file, why);
                }
                return Some(Done::Data(map, Arc::new(read.and_then(Result::ok).unwrap_or_default())));
            }
        }
        while self.on_the_way.len() as u64 > self.sent.saturating_sub(wanted.received) {
            self.on_the_way.pop_front();
        }

        // So that a map that cannot be drawn is known even before one of its tiles is wanted.
        let look_of = |number: u32| wanted.looks.iter().find(|(n, _)| *n == number).map(|(_, look)| look);
        // It is read in the look of its first tile, or this would have to be done again for that.
        let first = wanted.tiles.first().and_then(|key| look_of(key.look));
        if let Some(map) = wanted.map
            && !self.good.contains_key(&map)
            && let Some(bad) = self.load(&index, map, first.unwrap_or(MapLook::ours(index.tone(map.zone))))
        {
            return Some(bad);
        }
        let mut next = wanted.tiles.iter().filter_map(|key| Some((*key, look_of(key.look)?)));
        let next = next
            .find(|(key, _)| self.good.get(&key.map) != Some(&false) && valid(key) && !self.on_the_way.contains(key));
        // The map itself comes first, however coarse, then the paper around it and its names, then what makes it sharper.
        let coarse_is_there = next.is_none_or(|(key, _)| key.level > 0);
        let PaperRequest { version, look } = wanted.paper;
        if version != self.papered.0 {
            self.papered = (version, 0);
        }
        let part = self.papered.1;
        if part < PAPER_PARTS && coarse_is_there {
            self.papered.1 += 1;
            if let Some(look) = look.and_then(look_of) {
                self.read_paper(look);
                if let Some(pixels) = self.maps.paper_part(look, part, spare()) {
                    return Some(Done::Paper { version, part, pixels });
                }
            }
        }
        if wanted.labels.version != self.labels && coarse_is_there {
            self.labels = wanted.labels.version;
            if self.labels != 0 {
                return Some(self.drawn(&wanted.labels, art::labels));
            }
        }
        // As sharp as the tiles that come next.
        if wanted.moving_art.version != self.moving_art && coarse_is_there {
            self.moving_art = wanted.moving_art.version;
            return Some(self.drawn(&wanted.moving_art, art::moving));
        }
        let (key, look) = next?;
        if let Some(bad) = self.load(&index, key.map, look) {
            return Some(bad);
        }
        self.read_paper(look);
        if key.route {
            self.read_route(key.map);
        }
        match self.maps.tile(key, look, spare()) {
            Ok(pixels) => {
                self.sent += 1;
                self.on_the_way.push_back(key);
                Some(Done::Tile { key, pixels })
            }
            Err(_) => Some(self.bad(key.map)),
        }
    }

    /// In place of `step` when the game is short of memory: the players' pins are still written, and nothing else is done.
    pub fn step_short(&mut self, wanted: &Wanted) -> Option<Done> {
        let none = BTreeMap::new();
        self.pins.step(&wanted.pins, self.index.as_ref().map_or(&none, |index| &index.names))
    }

    /// The last step of a session: writes the settings and the pins that are not written yet.
    pub fn finish(&mut self, wanted: &Wanted) {
        self.files.finish(wanted);
        let none = BTreeMap::new();
        self.pins.finish(&wanted.pins, self.index.as_ref().map_or(&none, |index| &index.names));
    }

    /// For tests: how often it looks at the files.
    pub fn look_every(&mut self, every: Duration) {
        self.files.look_every(every);
        self.pins.look_every(every);
    }

    /// Draws with the theme of the widget that it is for, and tells once about each picture that is not there.
    fn drawn(&mut self, art: &ArtRequest, draw: fn(&ArtRequest, &Look) -> (Done, Lacks)) -> Done {
        let (done, Lacks { missing, left_out }) = draw(art, self.files.look_of(art.widget));
        // Two maps that have one sheet get one each, so nothing is said yet.
        if left_out > 0 && !art.joined && self.missing.insert(format!("room of {}", art.widget.name())) {
            let of = art.widget.called();
            self.out.push_back(Done::Say(format!(
                "The pictures and texts of the {of} are too large together for this screen, so some of them are missing. A theme with \
                 smaller ones has them all."
            )));
            self.out.push_back(Done::Log(format!("{left_out} pictures of the {of} had no room")));
        }
        for name in missing {
            if !self.missing.insert(name.clone()) {
                continue;
            }
            if name == GAME[0] {
                let says = "The windows of the game cannot be read, so those of the theme are flat.";
                self.out.push_back(Done::Log(says.into()));
            } else if name != GAME[1] {
                let of = art.widget.called();
                let says = format!("The theme of the {of} needs a picture {name} in its folder icons.");
                self.out.push_back(Done::Say(files::plain(says))); // a theme can have any name in it
            }
        }
        done
    }

    /// Makes `map` the current one in this look, unless it cannot be drawn.
    fn load(&mut self, index: &Index, map: MapId, look: &MapLook) -> Option<Done> {
        let Some(file) = file(index, map) else { return Some(self.bad(map)) };
        if let Err(why) = self.maps.load(&self.folders, file, index.tone(map.zone), look) {
            self.damaged(file, &why);
            return Some(self.bad(map));
        }
        self.good.insert(map, true);
        None
    }

    /// The background of a look. When that does not go, the log says so, once.
    fn read_paper(&mut self, look: &MapLook) {
        if let Some(sheet) = &look.sheet
            && let Err(why) = self.maps.read_paper(&self.folders, sheet)
            && self.missing.insert(format!("paper of {}", sheet.name()))
        {
            // Players send us the log, and their name may be in the folder.
            let why = why.replace(&self.folders.maps.display().to_string(), "maps");
            self.out.push_back(Done::Log(format!("The paper \"{}\" of the maps is flat: {why}", sheet.name())));
        }
    }

    /// The hand-drawn way of the map that was loaded. Without it the map is as it is with the switch off, and the log says so, once.
    fn read_route(&mut self, MapId { zone, map }: MapId) {
        if let Err(why) = self.maps.read_route(&self.folders)
            && self.missing.insert(format!("route of {zone}/{map}"))
        {
            // Players send us the log, and their name may be in the folder.
            let why = why.replace(&self.folders.maps.display().to_string(), "maps");
            self.out.push_back(Done::Log(format!("The map {zone}/{map} shows no route: {why}")));
        }
    }

    /// A file of the map pack cannot be used, most often as somebody unpacked only a part of the zip or into the wrong folder. Without
    /// this it looks like a zone that has no map yet. Chat hears of it once, and the log of each file.
    fn damaged(&mut self, file: &str, why: &str) {
        if !std::mem::replace(&mut self.told_damaged, true) {
            let says = "Files of the maps are missing, damaged or of another version. Close the game and unpack the whole zip of the \
                        addon again.";
            self.out.push_back(Done::Say(says.into()));
        }
        // Players send us the log, and their name may be in the folder.
        let why = why.replace(&self.folders.maps.display().to_string(), "maps");
        self.out.push_back(Done::Log(format!("The file \"{file}\" of the maps cannot be used: {why}")));
    }

    fn bad(&mut self, map: MapId) -> Done {
        self.good.insert(map, false);
        self.maps.forget();
        Done::NoMap(map)
    }
}

fn file(index: &Index, map: MapId) -> Option<&str> {
    Some(&index.zones.get(&map.zone)?.maps.get(&map.map)?.file)
}

fn valid(key: &TileKey) -> bool {
    key.level < LEVELS && u32::from(key.x.max(key.y)) < 1 << key.level
}

/// A panic in the libraries costs one map and not the thread. What was half done is dropped by the caller.
fn guarded<T>(work: impl FnOnce() -> Result<T, String>) -> Result<T, String> {
    catch_unwind(AssertUnwindSafe(work)).unwrap_or_else(|_| Err("panic".into()))
}
