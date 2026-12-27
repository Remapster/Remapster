//! The sheet of small pictures that each widget has: what is on it, and how to draw from it. Nothing on it changes with the map.
//! What does is in `names`.
//!
//! A picture has the same number on all sheets. What a widget has no use for is not drawn for it, and its place is empty.
use crate::{
    draw::{Argb, DrawList, Rect, Tex, WHITE},
    minimap::even,
    paint::{Paint, quad, shaded},
    state::{Cell, Layer, Time, Weather},
    theme::{Markers, Theme, Tint},
    view::View,
    widget::Widget,
    words::{Word, Words},
    work::{Art, OnSheet},
};
use std::{f32::consts::TAU, ops::RangeInclusive};

/// The pictures of the sheet, in the order of the request. The texts come after them.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Icon {
    ZoomIn,
    ZoomOut,
    Lock,
    Unlocked,
    /// Opens the full map.
    Expand,
    Settings,
    Layers,
    Arrow,
    North,
    /// Turns around the north marker and points outward.
    NorthPoint,
    /// Lies under the position, the clock and the day.
    Pill,
    /// The edit mode: around the map, stretched, and at its corners.
    Outline,
    Handle,
    /// The window of the full map with its border. `Pictures::stretch` makes it larger: only the corners keep their size.
    Panel,
    /// Lies on the map along its edges, stretched.
    Shade,
    /// Lies under a note, stretched.
    Tip,
    /// Lies under the zoom, stretched.
    Bar,
    /// Lies under the button that goes back to the player.
    Disc,
    /// Around it while the mouse is on it.
    Ring,
    /// Around a button that is on, and fainter around the one under the mouse.
    Chosen,
    /// Around any other floor.
    Floor,
    Back,
    Pin,
    Close,
    Centre,
    Minus,
    Plus,
    Knob,
    /// The player's floor.
    Here,
    /// Four pixels wide and high, the two in the middle white.
    Dot,
    /// The switches of the layers, in the order of `Layer`.
    Travel,
    Shops,
    Npcs,
    Monsters,
    Players,
    Party,
    Pins,
    /// Who is there.
    Npc,
    Monster,
    Player,
    /// Of the alliance.
    Ally,
    /// Of the party.
    Member,
    /// The player's own.
    Pet,
    /// Beside a dot: higher up than the player, or farther down.
    Above,
    Below,
    /// Around the dot of the target.
    Target,
    /// Around the dots of those whose name is watched.
    Watched,
    /// On the rim, pointing outward: a member of the party who is farther away, and the target.
    Edge,
    EdgeTarget,
    /// Whom a widescan has found, and the marks of the one that is tracked: around it, and on the rim.
    FoundNpc,
    FoundMonster,
    Tracked,
    EdgeTracked,
    /// The button for a widescan.
    Scan,
    /// Lies under the menu, stretched, and under the entry with the mouse on it.
    Menu,
    MenuRow,
    /// Beside a switch that is on.
    Check,
    /// In the menu and on the panel: what an entry is.
    RowCentre,
    RowCopy,
    RowOpen,
    RowDetails,
    RowHide,
    RowWatch,
    /// In the order of `Layer`.
    RowTravel,
    RowShops,
    RowNpcs,
    RowMonsters,
    RowPlayers,
    RowParty,
    RowPins,
    RowRotate,
    /// In a menu: which way is up on the minimap.
    RowNorth,
    RowTurnYou,
    RowTurnCamera,
    /// The view cone, and where it begins.
    RowCone,
    RowConeFrom,
    RowLock,
    RowSettings,
    RowClose,
    RowTheme,
    RowMinimap,
    RowFullmap,
    RowShape,
    RowSize,
    RowOver,
    RowFade,
    RowPaper,
    RowTracked,
    RowEdit,
    RowShare,
    RowReset,
    RowAddPin,
    RowEditPin,
    RowDeletePin,
    Left,
    Right,
    SwitchOn,
    SwitchOff,
    RowCompass,
    RowWide,
    RowHigh,
    RowByHeight,
    RowByDistance,
    RowHideCompass,
    /// The compass itself, stretched, and the mark where the camera looks.
    Compass,
    CompassNotch,
    /// At an end, pointing outward: the tracked one is farther to that side.
    CompassEnd,
    /// Who is there, each as large as it gets and then smaller, see `Pictures::small`.
    CompassMonster,
    CompassMonsterSmall,
    CompassNpc,
    CompassNpcSmall,
    CompassMember,
    CompassMemberSmall,
    CompassPet,
    CompassPetSmall,
    CompassFoundMonster,
    CompassFoundMonsterSmall,
    CompassFoundNpc,
    CompassFoundNpcSmall,
    /// Around them.
    CompassTarget,
    CompassWatched,
    CompassTracked,
}

/// On a screen 1080 high.
type Size = fn(&Theme) -> f32;

/// Who has a use for a picture.
const M: &[Widget] = &[Widget::Minimap];
const F: &[Widget] = &[Widget::Fullmap];
const C: &[Widget] = &[Widget::Compass];
const MAPS: &[Widget] = &Widget::MAPS;
const ALL: &[Widget] = &Widget::ALL;

/// How large the smaller picture of a dot on the compass is, by the larger one.
const SMALL: f32 = 0.62;

/// A dot of the compass at its largest, and what is around one.
fn near(s: &Theme) -> f32 {
    s.sizes.dots * s.bar.near
}

fn around(s: &Theme) -> f32 {
    (near(s) * s.sizes.around).max(s.bar.least)
}

impl Icon {
    /// The file, the size and who needs it.
    const ALL: [(Self, &str, Size, &[Widget]); 122] = [
        (Self::ZoomIn, "zoom-in", |s| s.sizes.buttons, M),
        (Self::ZoomOut, "zoom-out", |s| s.sizes.buttons, M),
        (Self::Lock, "lock", |s| s.sizes.buttons, M),
        (Self::Unlocked, "unlocked", |s| s.sizes.buttons, M),
        (Self::Expand, "expand", |s| s.sizes.buttons, M),
        (Self::Settings, "settings", |s| s.sizes.buttons, M),
        (Self::Layers, "layers", |s| s.sizes.buttons, M),
        (Self::Arrow, "arrow", |s| s.sizes.arrow, MAPS),
        (Self::North, "north", |s| s.sizes.north, M),
        (Self::NorthPoint, "north-point", |s| s.sizes.north, M),
        (Self::Pill, "pill", |s| s.text.size.position * s.sizes.pill, M),
        (Self::Outline, "outline", |_| 32.0, F),
        (Self::Handle, "handle", |s| s.sizes.handles, F),
        (Self::Panel, "panel", |s| s.window.panel, F),
        (Self::Shade, "shade", |s| s.window.shade, F),
        (Self::Tip, "tip", |s| s.window.tip, ALL),
        (Self::Bar, "disc", |s| s.window.bar, F),
        (Self::Disc, "disc", |s| s.window.disc, F),
        (Self::Ring, "ring", |s| s.window.disc, F),
        (Self::Chosen, "chosen", |s| s.window.tool, F),
        (Self::Floor, "floor", |s| s.window.tool, F),
        (Self::Back, "back", |s| s.window.icons, F),
        (Self::Pin, "pin", |s| s.window.icons, F),
        (Self::Close, "close", |s| s.window.icons, F),
        (Self::Centre, "centre", |s| s.window.centre, F),
        (Self::Minus, "minus", |s| s.window.steps, F),
        (Self::Plus, "plus", |s| s.window.steps, F),
        (Self::Knob, "knob", |s| s.window.knob, F),
        (Self::Here, "arrow", |s| s.window.here, F),
        (Self::Dot, "dot", |_| 0.0, ALL),
        (Self::Travel, "layer-travel", |s| s.window.icons, F),
        (Self::Shops, "layer-shops", |s| s.window.icons, F),
        (Self::Npcs, "layer-npcs", |s| s.window.icons, F),
        (Self::Monsters, "layer-monsters", |s| s.window.icons, F),
        (Self::Players, "layer-players", |s| s.window.icons, F),
        (Self::Party, "layer-party", |s| s.window.icons, F),
        (Self::Pins, "layer-pins", |s| s.window.icons, F),
        (Self::Npc, "dot-npc", |s| s.sizes.dots, MAPS),
        (Self::Monster, "dot-monster", |s| s.sizes.dots, MAPS),
        (Self::Player, "dot-player", |s| s.sizes.dots, MAPS),
        (Self::Ally, "dot-alliance", |s| s.sizes.dots * s.sizes.party, MAPS),
        (Self::Member, "dot-party", |s| s.sizes.dots * s.sizes.party, MAPS),
        (Self::Pet, "dot-pet", |s| s.sizes.dots, MAPS),
        (Self::Above, "above", |s| s.sizes.dots * s.sizes.floors, MAPS),
        (Self::Below, "below", |s| s.sizes.dots * s.sizes.floors, MAPS),
        (Self::Target, "target", |s| s.sizes.dots * s.sizes.around, MAPS),
        (Self::Watched, "watched", |s| s.sizes.dots * s.sizes.around, MAPS),
        (Self::Edge, "edge", |s| s.sizes.dots * s.sizes.edge, M),
        (Self::EdgeTarget, "edge-target", |s| s.sizes.dots * s.sizes.edge, M),
        (Self::FoundNpc, "found-npc", |s| s.sizes.dots, MAPS),
        (Self::FoundMonster, "found-monster", |s| s.sizes.dots, MAPS),
        (Self::Tracked, "tracked", |s| s.sizes.dots * s.sizes.around, MAPS),
        (Self::EdgeTracked, "edge-tracked", |s| s.sizes.dots * s.sizes.edge, M),
        (Self::Scan, "scan", |s| s.window.centre, F),
        (Self::Menu, "menu", |s| s.menu.corners, MAPS),
        (Self::MenuRow, "menu-row", |s| s.menu.row_corners, MAPS),
        (Self::Check, "check", |s| s.menu.icons, MAPS),
        (Self::RowCentre, "centre-here", |s| s.menu.icons, F),
        (Self::RowCopy, "copy", |s| s.menu.icons, F),
        (Self::RowOpen, "open-map", |s| s.menu.icons, F),
        (Self::RowDetails, "details", |s| s.menu.icons, F),
        (Self::RowHide, "eye-closed", |s| s.menu.icons, F),
        (Self::RowWatch, "eye", |s| s.menu.icons, F),
        (Self::RowTravel, "layer-travel", |s| s.menu.icons, MAPS),
        (Self::RowShops, "layer-shops", |s| s.menu.icons, MAPS),
        (Self::RowNpcs, "layer-npcs", |s| s.menu.icons, MAPS),
        (Self::RowMonsters, "layer-monsters", |s| s.menu.icons, MAPS),
        (Self::RowPlayers, "layer-players", |s| s.menu.icons, MAPS),
        (Self::RowParty, "layer-party", |s| s.menu.icons, MAPS),
        (Self::RowPins, "layer-pins", |s| s.menu.icons, MAPS),
        (Self::RowRotate, "rotate", |s| s.menu.icons, F),
        (Self::RowNorth, "turn-north", |s| s.menu.icons, MAPS),
        (Self::RowTurnYou, "turn-you", |s| s.menu.icons, MAPS),
        (Self::RowTurnCamera, "turn-camera", |s| s.menu.icons, MAPS),
        (Self::RowCone, "cone", |s| s.menu.icons, F),
        (Self::RowConeFrom, "cone-from", |s| s.menu.icons, F),
        (Self::RowLock, "padlock", |s| s.menu.icons, F),
        (Self::RowSettings, "gear", |s| s.menu.icons, F),
        (Self::RowClose, "close", |s| s.menu.icons, F),
        (Self::RowTheme, "theme", |s| s.menu.icons, F),
        (Self::RowMinimap, "minimap", |s| s.menu.icons, F),
        (Self::RowFullmap, "fullmap", |s| s.menu.icons, F),
        (Self::RowShape, "shape", |s| s.menu.icons, F),
        (Self::RowSize, "size", |s| s.menu.icons, F),
        (Self::RowOver, "over", |s| s.menu.icons, F),
        (Self::RowFade, "fade", |s| s.menu.icons, F),
        (Self::RowPaper, "paper", |s| s.menu.icons, F),
        (Self::RowTracked, "track", |s| s.menu.icons, F),
        (Self::RowEdit, "edit", |s| s.menu.icons, F),
        (Self::RowShare, "save-all", |s| s.menu.icons, F),
        (Self::RowReset, "reset", |s| s.menu.icons, F),
        (Self::RowAddPin, "add-pin", |s| s.menu.icons, F),
        (Self::RowEditPin, "edit-pin", |s| s.menu.icons, F),
        (Self::RowDeletePin, "delete-pin", |s| s.menu.icons, F),
        (Self::Left, "left", |s| s.menu.icons, F),
        (Self::Right, "right", |s| s.menu.icons, F),
        (Self::SwitchOn, "switch-on", |s| s.menu.icons, F),
        (Self::SwitchOff, "switch-off", |s| s.menu.icons, F),
        (Self::RowCompass, "row-compass", |s| s.menu.icons, F),
        (Self::RowWide, "width", |s| s.menu.icons, F),
        (Self::RowHigh, "height", |s| s.menu.icons, F),
        (Self::RowByHeight, "by-height", |s| s.menu.icons, F),
        (Self::RowByDistance, "by-distance", |s| s.menu.icons, F),
        (Self::RowHideCompass, "row-hide-compass", |s| s.menu.icons, F),
        (Self::Compass, "compass", |s| s.place.height, C),
        (Self::CompassNotch, "compass-notch", |s| s.bar.notch, C),
        (Self::CompassEnd, "compass-end", |s| s.bar.arrow, C),
        (Self::CompassMonster, "dot-monster", near, C),
        (Self::CompassMonsterSmall, "dot-monster", |s| near(s) * SMALL, C),
        (Self::CompassNpc, "dot-npc", near, C),
        (Self::CompassNpcSmall, "dot-npc", |s| near(s) * SMALL, C),
        (Self::CompassMember, "dot-party", |s| near(s) * s.sizes.party, C),
        (Self::CompassMemberSmall, "dot-party", |s| near(s) * s.sizes.party * SMALL, C),
        (Self::CompassPet, "dot-pet", near, C),
        (Self::CompassPetSmall, "dot-pet", |s| near(s) * SMALL, C),
        (Self::CompassFoundMonster, "found-monster", near, C),
        (Self::CompassFoundMonsterSmall, "found-monster", |s| near(s) * SMALL, C),
        (Self::CompassFoundNpc, "found-npc", near, C),
        (Self::CompassFoundNpcSmall, "found-npc", |s| near(s) * SMALL, C),
        (Self::CompassTarget, "target", around, C),
        (Self::CompassWatched, "watched", around, C),
        (Self::CompassTracked, "tracked", around, C),
    ];
}

/// Pictures with a number: the day's element, the moon, and the weather by the game's own numbers.
const DAYS: [&str; Time::DAYS] =
    ["day-fire", "day-earth", "day-water", "day-wind", "day-ice", "day-lightning", "day-light", "day-dark"];
const MOONS: [&str; Time::MOONS] = ["moon-0", "moon-1", "moon-2", "moon-3", "moon-4", "moon-5", "moon-6", "moon-7"];
#[rustfmt::skip]
const WEATHERS: [(&str, Word); Weather::COUNT] = [
    ("weather-clear", Word::Clear), ("weather-sunny", Word::Sunny), ("weather-clouds", Word::Clouds), ("weather-fog", Word::Fog),
    ("weather-heat", Word::Heat), ("weather-heat-strong", Word::Heat), ("weather-rain", Word::Rain), ("weather-rain-strong", Word::Rain),
    ("weather-dust", Word::Dust), ("weather-dust-strong", Word::Dust), ("weather-wind", Word::Gust), ("weather-wind-strong", Word::Gust),
    ("weather-snow", Word::Snow), ("weather-snow-strong", Word::Snow), ("weather-thunder", Word::Thunder),
    ("weather-thunder-strong", Word::Thunder), ("weather-aurora", Word::Aurora), ("weather-aurora-strong", Word::Aurora),
    ("weather-gloom", Word::Gloom), ("weather-gloom-strong", Word::Gloom),
];
const DAY: usize = Icon::ALL.len();
const MOON: usize = DAY + DAYS.len();
const WEATHER: usize = MOON + MOONS.len();

/// "(A-" and so on, then "1)" and so on: two of them make a position.
pub const COLUMNS: usize = WEATHER + WEATHERS.len();
pub const ROWS: usize = COLUMNS + Cell::GRID;
/// "A" and so on, then "1" and so on: beside the columns and the rows of the full map.
const HEADINGS: usize = ROWS + Cell::GRID;
/// "0" to "9" and ":", for the clock.
const CLOCK: usize = HEADINGS + 2 * Cell::GRID;
/// "0" to "9", for the floors.
const DIGITS: usize = CLOCK + 11;
/// All words, for the notes and then for the menu.
const NOTES: usize = DIGITS + 10;
const ENTRIES: usize = NOTES + Word::ALL.len();
/// One letter each, for what nobody knows before the game runs, such as a name: everything of ASCII that can be seen, from the
/// space on, and then the letters that the name of a pin can have besides.
const LETTERS: usize = ENTRIES + Word::ALL.len();
const ASCII: RangeInclusive<char> = ' '..='~';
const LATIN: RangeInclusive<char> = '\u{a1}'..='\u{17e}';
const LATIN_AT: usize = *ASCII.end() as usize - *ASCII.start() as usize + 1;
/// The eight directions of the compass, clockwise from north.
const DIRECTIONS: usize = LETTERS + LATIN_AT + (*LATIN.end() as usize - *LATIN.start() as usize) + 1;
/// The pictures of the exits without one of their own, and then those of the kinds of markers, come last.
pub const MARKS: usize = DIRECTIONS + 8;

pub const EXITS: [&str; 2] = ["exit", "portal"];
/// From so many pixels per pixel of a screen 1080 high on, a large picture of a marker has its own size, and not half of it.
const WHOLE: f32 = 1.5;

/// The picture of a marker. `size`: of one that can have any, on a screen 1080 high.
pub fn marker(name: &str, size: f32, scale: f32, Markers { size: by, plate }: &Markers) -> Art {
    Art::Marker {
        name: name.into(),
        size: (size * by.scale * scale).round().max(1.0) as u32,
        whole: scale >= WHOLE,
        scale: by.scale,
        plate: (!plate.is_empty()).then(|| (plate.clone(), by.plate)),
    }
}

/// The left upper corner of a marker's picture, in whole pixels from the marker's place. `anchor`: see `pack::Kind`.
/// A plate goes beyond the picture on each side.
pub fn corner(p: &OnSheet, anchor: [f32; 2]) -> [f32; 2] {
    let of = |side: u32, plate: f32, share: f32| -((side as f32 - 2.0 * plate) * share - 0.5).ceil() - plate;
    [of(p.w, p.dx, anchor[0]), of(p.h, p.dy, anchor[1])]
}

impl Icon {
    /// The switch of a layer on the full map, and the same in a menu.
    pub fn of_layer(layer: Layer) -> [Self; 2] {
        match layer {
            Layer::Travel => [Self::Travel, Self::RowTravel],
            Layer::Shops => [Self::Shops, Self::RowShops],
            Layer::Npcs => [Self::Npcs, Self::RowNpcs],
            Layer::Monsters => [Self::Monsters, Self::RowMonsters],
            Layer::Players => [Self::Players, Self::RowPlayers],
            Layer::Party => [Self::Party, Self::RowParty],
            Layer::Pins => [Self::Pins, Self::RowPins],
        }
    }
}

pub fn weather_name(weather: Weather) -> Word {
    WEATHERS[weather.number()].1
}

/// Whether a widget says this in a note, and in a menu or a window.
fn says(widget: Widget, word: Word) -> [bool; 2] {
    let is = |from: Word, to: Word| (from as usize..=to as usize).contains(&(word as usize));
    let layer = is(Word::Travel, Word::Pins);
    let turning = is(Word::RotateNorth, Word::RotateCamera);
    // Of the clock's day and the weather, which only the minimap has.
    let sky = is(Word::Clear, Word::Gloom) || is(Word::Firesday, Word::Darksday);
    match widget {
        Widget::Minimap => {
            [sky || is(Word::ZoomIn, Word::Weather) || word == Word::Settings, layer || turning || word == Word::Level]
        }
        Widget::Fullmap => {
            [layer || is(Word::Back, Word::NoMap) || is(Word::Scan, Word::NoScan), !sky && !is(Word::N, Word::NW)]
        }
        Widget::Compass => [false, word == Word::Level],
    }
}

/// Everything on the sheet of a widget. `scale`: pixels per pixel of a screen 1080 high. `marks`: the names of the pictures of the
/// kinds.
pub fn items(widget: Widget, theme: &Theme, words: &Words, scale: f32, marks: &[String]) -> Vec<Art> {
    let [on_minimap, on_fullmap, on_compass] = Widget::ALL.map(|w| w == widget);
    let only = |needed: bool, art: Art| if needed { art } else { Art::None };
    let px = |size: f32| (even(size * scale) as u32).max(1);
    let icon = |name: &str, size: u32| Art::Icon { name: name.into(), size };
    let icons = Icon::ALL.iter().map(|(one, name, size, needs)| {
        only(needs.contains(&widget), icon(name, if *one == Icon::Dot { 4 } else { px(size(theme)) }))
    });
    let sizes = &theme.text.size;
    let in_pill = px(sizes.position * theme.sizes.in_pill);
    let numbered = DAYS.iter().chain(&MOONS).map(|name| icon(name, in_pill));
    let weathers = WEATHERS.iter().map(|(name, _)| icon(name, px(theme.sizes.weather)));

    let (normal, strong) = (theme.style(sizes.weight, Tint::Text), theme.style(sizes.strong, Tint::OnInk));
    let text = |text: String, size: f32, style: &String| Art::Text {
        text,
        size: (size * scale).max(1.0),
        style: style.clone(),
    };
    let position = |t: String| only(on_minimap, text(t, sizes.position, &strong));
    let columns = (0..Cell::GRID).map(|n| position(format!("({}-", Cell::letter(n as u8))));
    let rows = (0..Cell::GRID).map(|n| position(format!("{})", Cell::number(n as u8))));
    // White, and coloured when they are drawn: their colour goes with the zone, and the sheet stays.
    let beside = theme.written(sizes.weight, "white");
    let wide = format!(r#"{beside} transform="scale({} 1)""#, theme.ruler.wide);
    let heading = |t: String, style: &String| only(on_fullmap, text(t, theme.ruler.letters, style));
    let headings = (0..Cell::GRID as u8).map(|n| heading(Cell::letter(n).into(), &wide));
    let headings = headings.chain((0..Cell::GRID as u8).map(|n| heading(Cell::number(n).to_string(), &beside)));
    let clock = "0123456789:".chars().map(|c| position(c.into()));
    let digits = (0..10).map(|n| only(on_fullmap, text(n.to_string(), sizes.numbers, &beside)));
    let all_words = words;
    let words = |size: f32, menu: bool| {
        // "Name" is the only one that lies on ink: in the empty field of a pin.
        let (text, normal, on_ink) = (&text, &normal, theme.style(sizes.weight, Tint::OnInk));
        Word::ALL.into_iter().map(move |(_, word)| {
            let written = if menu { words.get(word).into() } else { words.note(word) };
            let style = if word == Word::Name { &on_ink } else { normal };
            only(says(widget, word)[usize::from(menu)], text(written, size, style))
        })
    };
    // The names of characters have nothing beyond ASCII.
    let letters =
        ASCII.chain(LATIN).map(|c| only(on_fullmap || c.is_ascii(), text(c.to_string(), sizes.menu, &beside)));
    let directions = Word::ALL[Word::N as usize..=Word::NW as usize].iter().enumerate().map(|(n, (_, word))| {
        let size = if n % 2 == 0 { theme.bar.letters } else { theme.bar.between };
        let style = theme.style(sizes.strong, if n == 0 { Tint::Arrow } else { Tint::Text });
        only(on_compass, text(all_words.get(*word).into(), size, &style))
    });
    let exits = EXITS.map(|name| icon(name, px(theme.sizes.markers * theme.markers.size.scale)));
    let marks = marks.iter().map(|name| marker(name, theme.sizes.markers, scale, &theme.markers));
    icons
        .chain(numbered.chain(weathers).map(|art| only(on_minimap, art)))
        .chain(columns)
        .chain(rows)
        .chain(headings)
        .chain(clock)
        .chain(digits)
        .chain(words(sizes.tips, false))
        .chain(words(sizes.menu, true))
        .chain(letters)
        .chain(directions)
        .chain(exits.into_iter().chain(marks).map(|art| only(on_minimap, art)))
        .collect()
}

/// A texture with small pictures, and where each is on it.
pub struct Sheet {
    pub tex: Tex,
    pub size: [f32; 2],
    pub places: Vec<OnSheet>,
}

impl Sheet {
    /// `items`: what was asked for.
    pub fn new(tex: Tex, size: [f32; 2], mut places: Vec<OnSheet>, items: &[Art]) -> Self {
        for (place, _) in places.iter_mut().zip(items).filter(|(_, art)| **art == Art::None) {
            place.dx = f32::NAN;
        }
        Self { tex, size, places }
    }

    /// Every test that draws finds out here whether `Icon::ALL` and `says` leave out something that is needed.
    fn place(&self, n: usize) -> OnSheet {
        let place = self.places[n];
        debug_assert!(!place.dx.is_nan(), "the sheet {:?} has no picture {n}", self.tex);
        place
    }

    /// The font of a theme may not have it.
    fn letter(&self, c: char) -> usize {
        Some(letter(c)).filter(|n| self.places[*n].advance > 0.0).unwrap_or(letter('?'))
    }
}

/// A colour with less of it: 0 is nothing, 1 all of it.
pub fn faint(color: Argb, share: f32) -> Argb {
    Argb::from_be_bytes(color.to_be_bytes().map(|c| (f32::from(c) * share.clamp(0.0, 1.0)).round() as u8))
}

/// Draws from a sheet, inside `clip`.
pub struct Pictures<'a> {
    pub list: &'a mut DrawList,
    pub clip: Rect,
    pub sheet: &'a Sheet,
}

impl Pictures<'_> {
    /// At the size it has on the sheet. `turn`: clockwise, about its middle.
    pub fn icon(&mut self, icon: Icon, middle: [f32; 2], turn: f32, color: Argb) {
        self.turned(self.sheet.place(icon as usize), middle, turn, color);
    }

    /// The same in another size.
    pub fn sized(&mut self, icon: Icon, middle: [f32; 2], size: f32, turn: f32, color: Argb) {
        let p = self.sheet.place(icon as usize);
        let (w, h) = (p.w as f32, p.h as f32);
        if w > 0.0 {
            let view = View::new([w / 2.0, h / 2.0], middle, size / w, turn);
            self.put(p, [0.0, 0.0, w, h], Rect { x: 0.0, y: 0.0, w, h }.corners().map(|c| view.place(c)), color);
        }
    }

    /// A dot of the compass in any size up to its own, from the picture that has to shrink less.
    pub fn small(&mut self, icon: Icon, middle: [f32; 2], size: f32, color: Argb) {
        let party =
            if icon == Icon::CompassMember { self.size(icon) / self.size(Icon::CompassMonster).max(1.0) } else { 1.0 };
        let (size, second) = (size * party, Icon::ALL[icon as usize + 1].0);
        self.sized(if size <= self.size(second) { second } else { icon }, middle, size, 0.0, color);
    }

    /// How wide it is.
    pub fn size(&self, icon: Icon) -> f32 {
        self.sheet.place(icon as usize).w as f32
    }

    /// Beside something this large: whoever is there is higher up than the player, or farther down.
    pub fn floor(&mut self, up: f32, size: f32, at: [f32; 2]) {
        let icon = if up > 0.0 { Icon::Above } else { Icon::Below };
        self.icon(icon, [at[0] + (size + self.size(icon)) / 2.0, at[1] - up.signum() * size / 4.0], 0.0, WHITE);
    }

    /// The one with this number on the sheet, upright.
    pub fn picture(&mut self, n: usize, middle: [f32; 2]) {
        if let Some(place) = self.sheet.places.get(n) {
            self.turned(*place, middle, 0.0, WHITE);
        }
    }

    /// The picture of an exit or a marker by its number among them, on whole pixels, if it is whole where `holds` is true.
    /// Its plate does not have to be: `mask` cuts that.
    pub fn mark(
        &mut self,
        n: usize,
        at: [f32; 2],
        anchor: [f32; 2],
        mask: Rect,
        holds: impl Fn([f32; 2], f32) -> bool,
    ) {
        let place = |n: usize| self.sheet.places.get(MARKS + n).copied().filter(|p| p.w > 0);
        // One whose picture is missing has that of an exit, as on the full map.
        let own = place(n).map(|p| (p, anchor, n < EXITS.len()));
        let Some((p, anchor, exit)) = own.or(place(0).map(|p| (p, [0.5; 2], true))) else { return };
        let (w, h, by) = (p.w as f32, p.h as f32, corner(&p, anchor));
        let to = Rect { x: at[0].round() + by[0], y: at[1].round() + by[1], w, h };
        let whole = |r: Rect| r.corners().iter().all(|c| holds(*c, 0.0));
        let bare = Rect { x: to.x + p.dx, y: to.y + p.dy, w: w - 2.0 * p.dx, h: h - 2.0 * p.dy };
        // An exit fills no corner of its picture.
        let shows = if exit { holds(at, bare.w / 2.0) } else { whole(bare) };
        if shows {
            let mask = (p.dx + p.dy > 0.0 && !whole(to)).then_some(mask);
            self.masked(p, [0.0, 0.0, w, h], to.corners(), WHITE, mask);
        }
    }

    fn turned(&mut self, p: OnSheet, middle: [f32; 2], turn: f32, color: Argb) {
        let (w, h) = (p.w as f32, p.h as f32);
        let view = View::new([w / 2.0, h / 2.0], middle, 1.0, turn);
        self.put(p, [0.0, 0.0, w, h], Rect { x: 0.0, y: 0.0, w, h }.corners().map(|c| view.place(c)), color);
    }

    /// Fills `to` with a picture in nine pieces: its corners keep their size, and the row and the column in its middle are
    /// stretched. `hollow` leaves out the piece in the middle.
    pub fn stretch(&mut self, icon: Icon, to: Rect, hollow: bool, color: Argb) {
        let p = self.sheet.place(icon as usize);
        let half = p.w as f32 / 2.0;
        let (corner_w, corner_h) = (half.min(to.w / 2.0), half.min(to.h / 2.0));
        let xs = [to.x, to.x + corner_w, to.x + to.w - corner_w, to.x + to.w];
        let ys = [to.y, to.y + corner_h, to.y + to.h - corner_h, to.y + to.h];
        let from = [0.0, half, half, 2.0 * half];
        for n in 0..9 {
            let (i, j) = (n % 3, n / 3);
            let at = Rect { x: xs[i], y: ys[j], w: xs[i + 1] - xs[i], h: ys[j + 1] - ys[j] };
            if at.w > 0.0 && at.h > 0.0 && !(hollow && n == 4) {
                self.put(p, [from[i], from[j], from[i + 1], from[j + 1]], at.corners(), color);
            }
        }
    }

    pub fn fill(&mut self, to: Rect, color: Argb) {
        self.put(self.sheet.place(Icon::Dot as usize), [2.0; 4], to.corners(), color);
    }

    /// A straight line with its middle at `at`, as smooth as one in a tile. `upright`: at that x, from one y to the other.
    pub fn line(&mut self, at: f32, width: f32, [from, to]: [f32; 2], upright: bool, color: Argb) {
        let p = self.sheet.place(Icon::Dot as usize);
        // The picture goes from nothing to white between the middles of its first two pixels. A line thinner than a pixel is
        // a paler one of a pixel.
        let (half, color) = (width.max(1.0) / 2.0, faint(color, width));
        for (a, b, part) in [
            (at - half - 0.5, at - half + 0.5, [0.5, 1.5]),
            (at - half + 0.5, at + half - 0.5, [2.0, 2.0]),
            (at + half - 0.5, at + half + 0.5, [2.5, 3.5]),
        ] {
            if a < b {
                let (to, part) = if upright {
                    (Rect { x: a, y: from, w: b - a, h: to - from }, [part[0], 2.0, part[1], 2.0])
                } else {
                    (Rect { x: from, y: a, w: to - from, h: b - a }, [2.0, part[0], 2.0, part[1]])
                };
                self.put(p, part, to.corners(), color);
            }
        }
    }

    /// A part of a circle's line, clockwise between two angles from the top, with smooth edges. `mask`: what cuts it, besides `clip`.
    pub fn arc(
        &mut self,
        middle: [f32; 2],
        radius: f32,
        width: f32,
        [from, to]: [f32; 2],
        color: Argb,
        mask: Option<Rect>,
    ) {
        // Across the line the picture goes from nothing to white and back.
        let (half, color) = (width.max(1.0) / 2.0 + 0.5, faint(color, width));
        let count = (sides(radius) * (to - from) / TAU).ceil().max(1.0);
        let corner = |n: f32, far: f32| on_circle(middle, far, from + (to - from) * n / count);
        for n in 0..count as u16 {
            let (a, b, [near, far]) = (n.into(), f32::from(n) + 1.0, [radius - half, radius + half]);
            let corners = [corner(a, near), corner(a, far), corner(b, far), corner(b, near)];
            self.masked(self.sheet.place(Icon::Dot as usize), [0.5, 2.0, 3.5, 2.0], corners, color, mask);
        }
    }

    /// All that is inside a circle.
    pub fn circle(&mut self, middle: [f32; 2], radius: f32, color: Argb, mask: Option<Rect>) {
        let count = sides(radius);
        let corner = |n: u16| on_circle(middle, radius, TAU * f32::from(n) / count);
        for n in (0..count as u16).step_by(2) {
            let corners = [middle, corner(n), corner(n + 1), corner(n + 2)];
            self.masked(self.sheet.place(Icon::Dot as usize), [2.0; 4], corners, color, mask);
        }
    }

    /// A plain colour that is so strong at each corner, from 0 to 1.
    pub fn shaded(&mut self, corners: [[f32; 2]; 4], strong: [f32; 4], color: Argb, mask: Option<Rect>) {
        let p = self.sheet.place(Icon::Dot as usize);
        let part = Rect {
            x: (p.x as f32 + 2.0) / self.sheet.size[0],
            y: (p.y as f32 + 2.0) / self.sheet.size[1],
            ..Default::default()
        };
        if p.w > 0 {
            shaded(self.list, self.clip, corners, strong, Paint { tex: self.sheet.tex, part, color, mask });
        }
    }

    /// The cell on the map.
    pub fn position(&mut self, middle: [f32; 2], size: f32, cell: Cell) {
        let [column, row] = [cell.column, cell.row].map(usize::from);
        self.texts(&[COLUMNS + column, ROWS + row], middle, size, WHITE);
    }

    /// The letter of a column of the map, or the number of a row, counted from 0.
    pub fn heading(&mut self, column: bool, n: usize, middle: [f32; 2], color: Argb) {
        let half = self.heading_half(column, n);
        self.text(heading(column, n), [middle[0] - half[0], middle[1] + half[1]], color);
    }

    /// Half its width and height. All have the height of the first one, an "A" or a "1", as the "J" may go below the line.
    pub fn heading_half(&self, column: bool, n: usize) -> [f32; 2] {
        let [this, first] = [n, 0].map(|n| self.sheet.place(heading(column, n)));
        [this.advance / 2.0, -first.dy / 2.0]
    }

    /// One of the eight directions, clockwise from north.
    pub fn direction(&mut self, n: usize, middle: [f32; 2], size: f32, color: Argb) {
        self.texts(&[DIRECTIONS + n], middle, size, color);
    }

    pub fn number(&mut self, n: u8, middle: [f32; 2], size: f32, color: Argb) {
        let digits = [n / 100, n / 10 % 10, n % 10].map(|d| DIGITS + usize::from(d));
        let first = if n > 99 { 0 } else { 1 + usize::from(n < 10) };
        self.texts(&digits[first..], middle, size, color);
    }

    /// The time of day, such as "7:05".
    pub fn clock(&mut self, time: Time, middle: [f32; 2], size: f32) {
        let [hour, minute] = [time.minute / 60, time.minute % 60].map(usize::from);
        let all = [hour / 10, hour % 10, 10, minute / 10, minute % 10].map(|n| CLOCK + n);
        self.texts(&all[usize::from(hour < 10)..], middle, size, WHITE);
    }

    /// The day's element and the moon, beside each other.
    pub fn day(&mut self, time: Time, middle: [f32; 2]) {
        for (picture, side) in [(DAY + usize::from(time.day), -0.6), (MOON + usize::from(time.moon), 0.6)] {
            let p = self.sheet.place(picture);
            let x = (middle[0] + side * p.w as f32).round();
            self.turned(p, [x, middle[1]], 0.0, WHITE);
        }
    }

    pub fn weather(&mut self, weather: Weather, middle: [f32; 2]) {
        self.turned(self.sheet.place(WEATHER + weather.number()), middle, 0.0, WHITE);
    }

    /// For a note.
    pub fn word(&mut self, word: Word, middle: [f32; 2], size: f32, color: Argb) {
        self.texts(&[NOTES + word as usize], middle, size, color);
    }

    pub fn width(&self, word: Word) -> f32 {
        self.sheet.place(NOTES + word as usize).advance
    }

    /// In a menu, with the start of its base line at `start`. Returns where it ends.
    pub fn entry(&mut self, word: Word, start: [f32; 2], color: Argb) -> f32 {
        self.text(ENTRIES + word as usize, start, color)
    }

    pub fn entry_width(&self, word: Word) -> f32 {
        self.sheet.place(ENTRIES + word as usize).advance
    }

    /// Writes letter by letter, in the size of the menu's text, with the start of the base line at `start`. A letter that is not
    /// there is a question mark.
    pub fn write(&mut self, text: &str, start: [f32; 2], color: Argb) {
        let sheet = self.sheet;
        self.spell(text, start, color, |c| Some(sheet.letter(c)));
    }

    /// The same from another sheet, on which `find` knows the letters. One that it does not know is left out.
    pub fn spell(&mut self, text: &str, mut start: [f32; 2], color: Argb, find: impl Fn(char) -> Option<usize>) {
        for n in text.chars().filter_map(find) {
            self.text(n, start, color);
            // Each letter is on whole pixels, but what that takes away does not add up.
            start[0] += self.sheet.place(n).advance;
        }
    }

    pub fn written(&self, text: &str) -> f32 {
        text.chars().map(|c| self.sheet.place(self.sheet.letter(c)).advance).sum()
    }

    /// Texts one after another, their middle at `middle`.
    fn texts(&mut self, texts: &[usize], middle: [f32; 2], size: f32, color: Argb) {
        let width: f32 = texts.iter().map(|t| self.sheet.place(*t).advance).sum();
        // Capitals are about 0.7 of the size high.
        let mut start = [middle[0] - width / 2.0, middle[1] + size * 0.35];
        for t in texts {
            start[0] = self.text(*t, start, color);
        }
    }

    /// A text on whole pixels, with the start of its base line at `start`. Returns the x where the next one goes on.
    pub fn text(&mut self, text: usize, start: [f32; 2], color: Argb) -> f32 {
        let p = self.sheet.place(text);
        let ([x, base], w, h) = (start.map(f32::round), p.w as f32, p.h as f32);
        let at = Rect { x: x + p.dx.round(), y: base + p.dy.round(), w, h };
        self.put(p, [0.0, 0.0, w, h], at.corners(), color);
        x + p.advance.round()
    }

    /// `part`: left, top, right and bottom in pixels of the picture.
    fn put(&mut self, p: OnSheet, part: [f32; 4], corners: [[f32; 2]; 4], color: Argb) {
        self.masked(p, part, corners, color, None);
    }

    fn masked(
        &mut self,
        p: OnSheet,
        [left, top, right, bottom]: [f32; 4],
        corners: [[f32; 2]; 4],
        color: Argb,
        mask: Option<Rect>,
    ) {
        if p.w == 0 {
            return; // could not be drawn
        }
        let ([w, h], x, y) = (self.sheet.size, p.x as f32, p.y as f32);
        let part = Rect { x: (x + left) / w, y: (y + top) / h, w: (right - left) / w, h: (bottom - top) / h };
        quad(self.list, self.clip, corners, Paint { tex: self.sheet.tex, part, color, mask });
    }
}

/// How many straight lines make a circle that looks round. Always even.
fn sides(radius: f32) -> f32 {
    2.0 * (2.5 * radius.sqrt()).ceil().clamp(12.0, 150.0)
}

/// `angle` goes clockwise from the top.
fn on_circle([x, y]: [f32; 2], radius: f32, angle: f32) -> [f32; 2] {
    [x + radius * angle.sin(), y - radius * angle.cos()]
}

fn heading(column: bool, n: usize) -> usize {
    HEADINGS + if column { n } else { Cell::GRID + n }
}

fn letter(c: char) -> usize {
    LETTERS
        + match c {
            _ if ASCII.contains(&c) => c as usize - *ASCII.start() as usize,
            _ if LATIN.contains(&c) => LATIN_AT + c as usize - *LATIN.start() as usize,
            _ => '?' as usize - *ASCII.start() as usize,
        }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_marker_stands_on_its_anchor_on_whole_pixels() {
        let place = |w, h| OnSheet { w, h, ..Default::default() };
        // The home point and a sign of the old addon, with its numbers. A share has four digits in the pack.
        assert_eq!(corner(&place(24, 43), [0.5, 0.7907]), [-12.0, -34.0]);
        assert_eq!(corner(&place(39, 39), [0.5; 2]), [-19.0, -19.0]);
        // A plate goes beyond it, and the marker under it stays where it was.
        let plated = OnSheet { dx: 5.0, dy: 3.0, ..place(34, 49) };
        assert_eq!(corner(&plated, [0.5, 0.7907]), [-17.0, -37.0]);
        for size in 1..=96_u8 {
            for at in 0..=size {
                let share = (f32::from(at) / f32::from(size) * 1e4).round() / 1e4;
                assert_eq!(corner(&place(size.into(), size.into()), [share; 2]), [-f32::from(at); 2], "{at} of {size}");
            }
        }

        let sheet = |places: Vec<OnSheet>| Sheet { tex: Tex::Sheet(Widget::Minimap), size: [64.0; 2], places };
        let mut places = vec![place(0, 0); MARKS];
        places.extend([place(20, 20), place(20, 20), place(33, 43), place(0, 0)]);
        places.push(OnSheet { dx: 10.0, dy: 10.0, ..place(40, 40) });
        let sheet = sheet(places);
        let mut list = DrawList::default();
        let clip = Rect { x: 0.0, y: 0.0, w: 200.0, h: 200.0 };
        let mut p = Pictures { list: &mut list, clip, sheet: &sheet };
        let in_view = |at: [f32; 2], half: f32| at.iter().all(|v| *v >= half && *v <= 100.0 - half);
        let mask = Rect { x: 0.0, y: 0.0, w: 100.0, h: 100.0 };
        p.mark(2, [50.4, 60.6], [12.0 / 33.0, 34.0 / 43.0], mask, in_view);
        let corners = |list: &DrawList| (list.vertices[0].x, list.vertices[0].y, list.vertices.len());
        assert_eq!(corners(&list), (38.0, 27.0, 6));
        let mut p = Pictures { list: &mut list, clip, sheet: &sheet };
        // Its number, on the right, would be cut.
        p.mark(2, [80.0, 60.0], [12.0 / 33.0, 34.0 / 43.0], mask, in_view);
        assert_eq!(p.list.vertices.len(), 6);
        // One without a picture has that of an exit.
        p.list.vertices.clear();
        p.mark(3, [50.0, 50.0], [0.5, 1.0], mask, in_view);
        assert_eq!(corners(&list), (40.0, 40.0, 6));
        assert_eq!(list.batches.last().map(|b| b.mask), Some(None));

        // A plate may reach beyond the view, where the mask cuts it, but the marker on it may not.
        let mut p = Pictures { list: &mut list, clip, sheet: &sheet };
        for (x, shows, cut) in [(50.0, true, None), (85.0, true, Some(mask)), (95.0, false, None)] {
            p.list.clear();
            p.mark(4, [x, 50.0], [0.5; 2], mask, in_view);
            assert_eq!(p.list.vertices.len(), if shows { 6 } else { 0 }, "{x}");
            assert_eq!(p.list.batches.last().and_then(|b| b.mask), cut, "{x}");
        }
    }

    #[test]
    fn the_request_has_the_order_of_the_numbers() {
        for (n, (icon, ..)) in Icon::ALL.iter().enumerate() {
            assert_eq!(*icon as usize, n);
        }
        let words = Words::ours();
        let [minimap, fullmap, compass] = Widget::ALL.map(|w| items(w, &Theme::ours(w), &words, 1.0, &[]));
        // Of the minimap, and what that has no use for of the full map.
        let text = |n: usize| match [&minimap[n], &fullmap[n], &compass[n]].into_iter().find(|art| **art != Art::None) {
            Some(Art::Text { text, .. } | Art::Icon { name: text, .. } | Art::Marker { name: text, .. }) => {
                text.as_str()
            }
            other => panic!("{n}: {other:?}"),
        };
        assert_eq!([text(DAY), text(MOON), text(WEATHER + 19)], ["day-fire", "moon-0", "weather-gloom-strong"]);
        assert_eq!([text(COLUMNS), text(ROWS + 14), text(CLOCK + 10), text(DIGITS + 7)], ["(A-", "15)", ":", "7"]);
        for n in 0..Cell::GRID as u8 {
            let [column, row] = [true, false].map(|column| text(heading(column, n.into())));
            assert_eq!(format!("({column}-{row})"), Cell { column: n, row: n }.to_string());
        }
        assert_eq!([NOTES, ENTRIES].map(|n| text(n + Word::NoMap as usize)), ["No map yet"; 2]);
        assert_eq!(
            ['A', '~', '\u{e4}', '\u{17e}', '\u{3042}'].map(|c| text(letter(c))),
            ["A", "~", "\u{e4}", "\u{17e}", "?"]
        );
        assert_eq!([&minimap, &fullmap, &compass].map(|all| all.len()), [MARKS + EXITS.len(); 3]);
        assert_eq!([0, 1, 7].map(|n| text(DIRECTIONS + n)), ["N", "NE", "NW"]);
        assert_eq!([0, 1].map(|n| text(MARKS + n)), EXITS);
        for (_, word) in Word::ALL.into_iter().filter(|(_, w)| says(Widget::Fullmap, *w)[1]) {
            assert_eq!(text(ENTRIES + word as usize), words.get(word));
        }
        // Neither is drawn for nothing.
        for items in [&minimap, &fullmap, &compass] {
            assert!(items.iter().filter(|art| **art == Art::None).count() > 100);
        }
        for layer in Layer::ALL {
            for icon in Icon::of_layer(layer) {
                assert_eq!(Icon::ALL[icon as usize].1, format!("layer-{}", layer.name()));
            }
        }
    }
}
