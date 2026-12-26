//! The sheet of small pictures that every map view uses: what is on it, and how to draw from it. Nothing on it changes with the
//! map. What does is in `names`.
use crate::{
    draw::{Argb, DrawList, Rect, Tex, WHITE},
    layout::even,
    paint::{Paint, quad},
    skin::{Skin, Tint, Word},
    state::{Cell, Layer, Time, Weather},
    view::View,
    work::{Art, Place},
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
    RowLock,
    RowSettings,
    RowClose,
    RowSkin,
    RowLayout,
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
}

/// On a screen 1080 high.
type Size = fn(&Skin) -> f32;

impl Icon {
    /// The file and the size.
    const ALL: [(Self, &str, Size); 91] = [
        (Self::ZoomIn, "zoom-in", |s| s.sizes.buttons),
        (Self::ZoomOut, "zoom-out", |s| s.sizes.buttons),
        (Self::Lock, "lock", |s| s.sizes.buttons),
        (Self::Unlocked, "unlocked", |s| s.sizes.buttons),
        (Self::Expand, "expand", |s| s.sizes.buttons),
        (Self::Settings, "settings", |s| s.sizes.buttons),
        (Self::Layers, "layers", |s| s.sizes.buttons),
        (Self::Arrow, "arrow", |s| s.sizes.arrow),
        (Self::North, "north", |s| s.sizes.north),
        (Self::NorthPoint, "north-point", |s| s.sizes.north),
        (Self::Pill, "pill", |s| s.text.size.position * s.sizes.pill),
        (Self::Outline, "outline", |_| 32.0),
        (Self::Handle, "handle", |s| s.sizes.handles),
        (Self::Panel, "panel", |s| s.window.panel),
        (Self::Shade, "shade", |s| s.window.shade),
        (Self::Tip, "tip", |s| s.window.tip),
        (Self::Bar, "disc", |s| s.window.bar),
        (Self::Disc, "disc", |s| s.window.disc),
        (Self::Ring, "ring", |s| s.window.disc),
        (Self::Chosen, "chosen", |s| s.window.tool),
        (Self::Floor, "floor", |s| s.window.tool),
        (Self::Back, "back", |s| s.window.icons),
        (Self::Pin, "pin", |s| s.window.icons),
        (Self::Close, "close", |s| s.window.icons),
        (Self::Centre, "centre", |s| s.window.centre),
        (Self::Minus, "minus", |s| s.window.steps),
        (Self::Plus, "plus", |s| s.window.steps),
        (Self::Knob, "knob", |s| s.window.knob),
        (Self::Here, "arrow", |s| s.window.here),
        (Self::Dot, "dot", |_| 0.0),
        (Self::Travel, "layer-travel", |s| s.window.icons),
        (Self::Shops, "layer-shops", |s| s.window.icons),
        (Self::Npcs, "layer-npcs", |s| s.window.icons),
        (Self::Monsters, "layer-monsters", |s| s.window.icons),
        (Self::Players, "layer-players", |s| s.window.icons),
        (Self::Party, "layer-party", |s| s.window.icons),
        (Self::Pins, "layer-pins", |s| s.window.icons),
        (Self::Npc, "dot-npc", |s| s.sizes.dots),
        (Self::Monster, "dot-monster", |s| s.sizes.dots),
        (Self::Player, "dot-player", |s| s.sizes.dots),
        (Self::Ally, "dot-alliance", |s| s.sizes.dots * s.sizes.party),
        (Self::Member, "dot-party", |s| s.sizes.dots * s.sizes.party),
        (Self::Above, "above", |s| s.sizes.dots * s.sizes.floors),
        (Self::Below, "below", |s| s.sizes.dots * s.sizes.floors),
        (Self::Target, "target", |s| s.sizes.dots * s.sizes.around),
        (Self::Watched, "watched", |s| s.sizes.dots * s.sizes.around),
        (Self::Edge, "edge", |s| s.sizes.dots * s.sizes.edge),
        (Self::EdgeTarget, "edge-target", |s| s.sizes.dots * s.sizes.edge),
        (Self::FoundNpc, "found-npc", |s| s.sizes.dots),
        (Self::FoundMonster, "found-monster", |s| s.sizes.dots),
        (Self::Tracked, "tracked", |s| s.sizes.dots * s.sizes.around),
        (Self::EdgeTracked, "edge-tracked", |s| s.sizes.dots * s.sizes.edge),
        (Self::Scan, "scan", |s| s.window.centre),
        (Self::Menu, "menu", |s| s.menu.corners),
        (Self::MenuRow, "menu-row", |s| s.menu.row_corners),
        (Self::Check, "check", |s| s.menu.icons),
        (Self::RowCentre, "centre-here", |s| s.menu.icons),
        (Self::RowCopy, "copy", |s| s.menu.icons),
        (Self::RowOpen, "open-map", |s| s.menu.icons),
        (Self::RowDetails, "details", |s| s.menu.icons),
        (Self::RowHide, "eye-closed", |s| s.menu.icons),
        (Self::RowWatch, "eye", |s| s.menu.icons),
        (Self::RowTravel, "layer-travel", |s| s.menu.icons),
        (Self::RowShops, "layer-shops", |s| s.menu.icons),
        (Self::RowNpcs, "layer-npcs", |s| s.menu.icons),
        (Self::RowMonsters, "layer-monsters", |s| s.menu.icons),
        (Self::RowPlayers, "layer-players", |s| s.menu.icons),
        (Self::RowParty, "layer-party", |s| s.menu.icons),
        (Self::RowPins, "layer-pins", |s| s.menu.icons),
        (Self::RowRotate, "rotate", |s| s.menu.icons),
        (Self::RowLock, "padlock", |s| s.menu.icons),
        (Self::RowSettings, "gear", |s| s.menu.icons),
        (Self::RowClose, "close", |s| s.menu.icons),
        (Self::RowSkin, "skin", |s| s.menu.icons),
        (Self::RowLayout, "layout", |s| s.menu.icons),
        (Self::RowShape, "shape", |s| s.menu.icons),
        (Self::RowSize, "size", |s| s.menu.icons),
        (Self::RowOver, "over", |s| s.menu.icons),
        (Self::RowFade, "fade", |s| s.menu.icons),
        (Self::RowPaper, "paper", |s| s.menu.icons),
        (Self::RowTracked, "track", |s| s.menu.icons),
        (Self::RowEdit, "edit", |s| s.menu.icons),
        (Self::RowShare, "save-all", |s| s.menu.icons),
        (Self::RowReset, "reset", |s| s.menu.icons),
        (Self::RowAddPin, "add-pin", |s| s.menu.icons),
        (Self::RowEditPin, "edit-pin", |s| s.menu.icons),
        (Self::RowDeletePin, "delete-pin", |s| s.menu.icons),
        (Self::Left, "left", |s| s.menu.icons),
        (Self::Right, "right", |s| s.menu.icons),
        (Self::SwitchOn, "switch-on", |s| s.menu.icons),
        (Self::SwitchOff, "switch-off", |s| s.menu.icons),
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
/// The pictures of the exits without one of their own, and then those of the kinds of markers, come last.
pub const MARKS: usize = LETTERS + LATIN_AT + (*LATIN.end() as usize - *LATIN.start() as usize) + 1;

pub const EXITS: [&str; 2] = ["exit", "portal"];
/// From so many pixels per pixel of a screen 1080 high on, a large picture of a marker has its own size, and not half of it.
const WHOLE: f32 = 1.5;

/// The picture of a marker. `size`: of one that can have any, on a screen 1080 high.
pub fn marker(name: &str, size: f32, scale: f32) -> Art {
    Art::Marker { name: name.into(), size: (size * scale).round().max(1.0) as u32, whole: scale >= WHOLE }
}

/// The left upper corner of a marker's picture, in whole pixels from the marker's place. `anchor`: see `pack::Kind`.
pub fn corner(p: &Place, anchor: [f32; 2]) -> [f32; 2] {
    [p.w as f32 * anchor[0], p.h as f32 * anchor[1]].map(|v| -(v - 0.5).ceil())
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

/// Everything on the sheet. `scale`: pixels per pixel of a screen 1080 high. `marks`: the names of the pictures of the kinds.
pub fn items(skin: &Skin, scale: f32, marks: &[String]) -> Vec<Art> {
    let px = |size: f32| (even(size * scale) as u32).max(1);
    let icon = |name: &str, size: u32| Art::Icon { name: name.into(), size };
    let icons =
        Icon::ALL.iter().map(|(one, name, size)| icon(name, if *one == Icon::Dot { 4 } else { px(size(skin)) }));
    let sizes = &skin.text.size;
    let in_pill = px(sizes.position * skin.sizes.in_pill);
    let numbered = DAYS.iter().chain(&MOONS).map(|name| icon(name, in_pill));
    let weathers = WEATHERS.iter().map(|(name, _)| icon(name, px(skin.sizes.weather)));

    let (normal, strong) = (skin.style(sizes.weight, Tint::Text), skin.style(sizes.strong, Tint::OnInk));
    let text = |text: String, size: f32, style: &String| Art::Text {
        text,
        size: (size * scale).max(1.0),
        style: style.clone(),
    };
    let position = |t: String| text(t, sizes.position, &strong);
    let columns = (0..Cell::GRID).map(|n| position(format!("({}-", Cell::letter(n as u8))));
    let rows = (0..Cell::GRID).map(|n| position(format!("{})", Cell::number(n as u8))));
    // White, and coloured when they are drawn: their colour goes with the zone, and the sheet stays.
    let beside = skin.written(sizes.weight, "white");
    let wide = format!(r#"{beside} transform="scale({} 1)""#, skin.ruler.wide);
    let heading = |t: String, style: &String| text(t, skin.ruler.letters, style);
    let headings = (0..Cell::GRID as u8).map(|n| heading(Cell::letter(n).into(), &wide));
    let headings = headings.chain((0..Cell::GRID as u8).map(|n| heading(Cell::number(n).to_string(), &beside)));
    let clock = "0123456789:".chars().map(|c| position(c.into()));
    let digits = (0..10).map(|n| text(n.to_string(), sizes.numbers, &normal));
    let words = |size: f32| {
        let text = &text;
        let normal = &normal;
        Word::ALL.into_iter().map(move |(_, word)| text(skin.word(word).into(), size, normal))
    };
    let letters = ASCII.chain(LATIN).map(|c| text(c.to_string(), sizes.menu, &normal));
    let exits = EXITS.map(|name| icon(name, px(skin.sizes.markers)));
    let marks = marks.iter().map(|name| marker(name, skin.sizes.markers, scale));
    icons
        .chain(numbered)
        .chain(weathers)
        .chain(columns)
        .chain(rows)
        .chain(headings)
        .chain(clock)
        .chain(digits)
        .chain(words(sizes.tips))
        .chain(words(sizes.menu))
        .chain(letters)
        .chain(exits)
        .chain(marks)
        .collect()
}

/// A texture with small pictures, and where each is on it.
pub struct Sheet {
    pub tex: Tex,
    pub size: [f32; 2],
    pub places: Vec<Place>,
}

impl Sheet {
    /// The font of a skin may not have it.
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
        self.turned(self.sheet.places[icon as usize], middle, turn, color);
    }

    /// How wide it is.
    pub fn size(&self, icon: Icon) -> f32 {
        self.sheet.places[icon as usize].w as f32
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
    pub fn mark(&mut self, n: usize, at: [f32; 2], anchor: [f32; 2], holds: impl Fn([f32; 2], f32) -> bool) {
        let place = |n: usize| self.sheet.places.get(MARKS + n).copied().filter(|p| p.w > 0);
        // One whose picture is missing has that of an exit, as on the full map.
        let own = place(n).map(|p| (p, anchor, n < EXITS.len()));
        let Some((p, anchor, exit)) = own.or(place(0).map(|p| (p, [0.5; 2], true))) else { return };
        let (w, h, by) = (p.w as f32, p.h as f32, corner(&p, anchor));
        let to = Rect { x: at[0].round() + by[0], y: at[1].round() + by[1], w, h };
        // An exit fills no corner of its picture.
        let whole = if exit { holds(at, w / 2.0) } else { to.corners().iter().all(|c| holds(*c, 0.0)) };
        if whole {
            self.put(p, [0.0, 0.0, w, h], to.corners(), WHITE);
        }
    }

    fn turned(&mut self, p: Place, middle: [f32; 2], turn: f32, color: Argb) {
        let (w, h) = (p.w as f32, p.h as f32);
        let view = View::new([w / 2.0, h / 2.0], middle, 1.0, turn);
        self.put(p, [0.0, 0.0, w, h], Rect { x: 0.0, y: 0.0, w, h }.corners().map(|c| view.place(c)), color);
    }

    /// Fills `to` with a picture in nine pieces: its corners keep their size, and the row and the column in its middle are
    /// stretched. `hollow` leaves out the piece in the middle.
    pub fn stretch(&mut self, icon: Icon, to: Rect, hollow: bool, color: Argb) {
        let p = self.sheet.places[icon as usize];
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
        self.put(self.sheet.places[Icon::Dot as usize], [2.0; 4], to.corners(), color);
    }

    /// A straight line with its middle at `at`, as smooth as one in a tile. `upright`: at that x, from one y to the other.
    pub fn line(&mut self, at: f32, width: f32, [from, to]: [f32; 2], upright: bool, color: Argb) {
        let p = self.sheet.places[Icon::Dot as usize];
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
            self.masked(self.sheet.places[Icon::Dot as usize], [0.5, 2.0, 3.5, 2.0], corners, color, mask);
        }
    }

    /// All that is inside a circle.
    pub fn circle(&mut self, middle: [f32; 2], radius: f32, color: Argb, mask: Option<Rect>) {
        let count = sides(radius);
        let corner = |n: u16| on_circle(middle, radius, TAU * f32::from(n) / count);
        for n in (0..count as u16).step_by(2) {
            let corners = [middle, corner(n), corner(n + 1), corner(n + 2)];
            self.masked(self.sheet.places[Icon::Dot as usize], [2.0; 4], corners, color, mask);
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
        let [this, first] = [n, 0].map(|n| self.sheet.places[heading(column, n)]);
        [this.advance / 2.0, -first.dy / 2.0]
    }

    pub fn number(&mut self, n: u8, middle: [f32; 2], size: f32) {
        let digits = [n / 100, n / 10 % 10, n % 10].map(|d| DIGITS + usize::from(d));
        let first = if n > 99 { 0 } else { 1 + usize::from(n < 10) };
        self.texts(&digits[first..], middle, size, WHITE);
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
            let p = self.sheet.places[picture];
            let x = (middle[0] + side * p.w as f32).round();
            self.turned(p, [x, middle[1]], 0.0, WHITE);
        }
    }

    pub fn weather(&mut self, weather: Weather, middle: [f32; 2]) {
        self.turned(self.sheet.places[WEATHER + weather.number()], middle, 0.0, WHITE);
    }

    /// For a note.
    pub fn word(&mut self, word: Word, middle: [f32; 2], size: f32, color: Argb) {
        self.texts(&[NOTES + word as usize], middle, size, color);
    }

    pub fn width(&self, word: Word) -> f32 {
        self.sheet.places[NOTES + word as usize].advance
    }

    /// In a menu, with the start of its base line at `start`. Returns where it ends.
    pub fn entry(&mut self, word: Word, start: [f32; 2], color: Argb) -> f32 {
        self.text(ENTRIES + word as usize, start, color)
    }

    pub fn entry_width(&self, word: Word) -> f32 {
        self.sheet.places[ENTRIES + word as usize].advance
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
            start[0] += self.sheet.places[n].advance;
        }
    }

    pub fn written(&self, text: &str) -> f32 {
        text.chars().map(|c| self.sheet.places[self.sheet.letter(c)].advance).sum()
    }

    /// Texts one after another, their middle at `middle`.
    fn texts(&mut self, texts: &[usize], middle: [f32; 2], size: f32, color: Argb) {
        let width: f32 = texts.iter().map(|t| self.sheet.places[*t].advance).sum();
        // Capitals are about 0.7 of the size high.
        let mut start = [middle[0] - width / 2.0, middle[1] + size * 0.35];
        for t in texts {
            start[0] = self.text(*t, start, color);
        }
    }

    /// A text on whole pixels, with the start of its base line at `start`. Returns the x where the next one goes on.
    pub fn text(&mut self, text: usize, start: [f32; 2], color: Argb) -> f32 {
        let p = self.sheet.places[text];
        let ([x, base], w, h) = (start.map(f32::round), p.w as f32, p.h as f32);
        let at = Rect { x: x + p.dx.round(), y: base + p.dy.round(), w, h };
        self.put(p, [0.0, 0.0, w, h], at.corners(), color);
        x + p.advance.round()
    }

    /// `part`: left, top, right and bottom in pixels of the picture.
    fn put(&mut self, p: Place, part: [f32; 4], corners: [[f32; 2]; 4], color: Argb) {
        self.masked(p, part, corners, color, None);
    }

    fn masked(
        &mut self,
        p: Place,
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
        let place = |w, h| Place { w, h, ..Default::default() };
        // The home point and a sign of the old addon, with its numbers. A share has four digits in the pack.
        assert_eq!(corner(&place(24, 43), [0.5, 0.7907]), [-12.0, -34.0]);
        assert_eq!(corner(&place(39, 39), [0.5; 2]), [-19.0, -19.0]);
        for size in 1..=96_u8 {
            for at in 0..=size {
                let share = (f32::from(at) / f32::from(size) * 1e4).round() / 1e4;
                assert_eq!(corner(&place(size.into(), size.into()), [share; 2]), [-f32::from(at); 2], "{at} of {size}");
            }
        }

        let sheet = |places: Vec<Place>| Sheet { tex: Tex::Sheet, size: [64.0; 2], places };
        let mut places = vec![place(0, 0); MARKS];
        places.extend([place(20, 20), place(20, 20), place(33, 43), place(0, 0)]);
        let sheet = sheet(places);
        let mut list = DrawList::default();
        let clip = Rect { x: 0.0, y: 0.0, w: 200.0, h: 200.0 };
        let mut p = Pictures { list: &mut list, clip, sheet: &sheet };
        let in_view = |at: [f32; 2], half: f32| at.iter().all(|v| *v >= half && *v <= 100.0 - half);
        p.mark(2, [50.4, 60.6], [12.0 / 33.0, 34.0 / 43.0], in_view);
        let corners = |list: &DrawList| (list.vertices[0].x, list.vertices[0].y, list.vertices.len());
        assert_eq!(corners(&list), (38.0, 27.0, 6));
        let mut p = Pictures { list: &mut list, clip, sheet: &sheet };
        // Its number, on the right, would be cut.
        p.mark(2, [80.0, 60.0], [12.0 / 33.0, 34.0 / 43.0], in_view);
        assert_eq!(p.list.vertices.len(), 6);
        // One without a picture has that of an exit.
        p.list.vertices.clear();
        p.mark(3, [50.0, 50.0], [0.5, 1.0], in_view);
        assert_eq!(corners(&list), (40.0, 40.0, 6));
    }

    #[test]
    fn the_request_has_the_order_of_the_numbers() {
        for (n, (icon, ..)) in Icon::ALL.iter().enumerate() {
            assert_eq!(*icon as usize, n);
        }
        let skin = Skin::paper();
        let items = items(&skin, 1.0, &[]);
        let text = |n: usize| match &items[n] {
            Art::Text { text, .. } | Art::Icon { name: text, .. } | Art::Marker { name: text, .. } => text.as_str(),
            Art::Pin { .. } => unreachable!(),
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
        assert_eq!(items.len(), MARKS + EXITS.len());
        assert_eq!([0, 1].map(|n| text(MARKS + n)), EXITS);
        for (_, word) in Word::ALL {
            assert_eq!(text(ENTRIES + word as usize), skin.word(word));
        }
        for layer in Layer::ALL {
            for icon in Icon::of_layer(layer) {
                assert_eq!(Icon::ALL[icon as usize].1, format!("layer-{}", layer.name()));
            }
        }
    }
}
