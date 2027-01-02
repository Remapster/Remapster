//! What a launcher tells the core. Each launcher part turns its own conventions into these.

use crate::{
    behaviour::{ConeFrom, Turning},
    pack::UNITS,
    parts::{Edge, Part},
    pins::{PinColour, Symbol},
    widget::Widget,
    work::MapId,
};
use serde::Deserialize;
use std::fmt;

/// A position in the world, in yalms. The launcher parts know which of the game's axes is which; nobody else does.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct World {
    pub east: f32,
    pub north: f32,
    /// Larger is higher.
    pub height: f32,
}

/// The game's camera, seen from above.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Eye {
    pub at: World,
    /// From the middle of the picture to its left or right edge, in radians: less than a quarter of a circle.
    pub half: f32,
}

/// The newest state of the game; an older one is worth nothing.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Snapshot {
    /// Another number for every snapshot. The same one is often drawn twice, and a player standing still gives equal ones, but
    /// a new map number counts only when two snapshots say it.
    pub number: u32,
    /// False while zoning, in a cutscene and when logged out: everything hides.
    pub visible: bool,
    pub zone: u16,
    /// The game's own number of the map the player is on, `None` when the game has none there.
    pub map: Option<u8>,
    pub at: World,
    /// Where the player looks: radians, 0 is north, growing clockwise (east is pi/2).
    pub heading: f32,
    /// Where the camera looks, in the same way. `None` while nobody knows.
    pub camera: Option<f32>,
    /// What it sees, while it drew the world for this very picture. `None` in a frame without one.
    pub eye: Option<Eye>,
    /// One of the game's own menus or dialogs is open.
    pub menu_open: bool,
    /// The player's character has no HP left. The game has a menu open until they are raised or go home.
    pub fallen: bool,
    /// The mouse, in back-buffer pixels.
    pub mouse: Option<[f32; 2]>,
    /// The index of the player's target, while the game shows that it is one.
    pub target: Option<u16>,
    /// The player's character, whose settings count. Empty while the launcher does not know.
    pub me: Name,
    /// `None`: not known.
    pub time: Option<Time>,
    pub weather: Option<Weather>,
    /// The game would open its own widescan here.
    pub can_scan: bool,
    /// Which of the eight looks the game's own windows have, from 1. 0 while nobody knows.
    pub game_window: u8,
}

/// The game's own time.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Time {
    /// Of the day, up to 1439.
    pub minute: u16,
    /// 0 is Firesday, in the order of the days.
    pub day: u8,
    /// 0 is the new moon, 4 the full moon.
    pub moon: u8,
}

/// By the game's own numbers, from 0, which is clear, to 19, which is darkness.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Weather(u8);

impl Time {
    pub const DAYS: usize = 8;
    pub const MOONS: usize = 8;

    /// `age`: the days since the new moon, of 84. `None` when one of them makes no sense.
    pub fn new(minute: u16, day: u8, age: u8) -> Option<Self> {
        // The game has twelve names for the phases, for a week each. "New Moon" begins four days before the moon is new.
        const MOON: [u8; 12] = [0, 1, 1, 2, 3, 3, 4, 5, 5, 6, 7, 7];
        let moon = MOON[usize::from(age.checked_add(4)? / 7 % 12)];
        (minute < 1440 && usize::from(day) < Self::DAYS && age < 84).then_some(Self { minute, day, moon })
    }

    /// From the game's clock, which counts the seconds of ours. A day of the game has 3456 of them.
    pub fn from_clock(seconds: u32) -> Option<Self> {
        let (day, second) = (seconds / 3456, seconds % 3456);
        Self::new((second * 5 / 12) as u16, (day % 8) as u8, (day % 84) as u8)
    }

    /// The days since the new moon, from how much of it is lit, in percent, the day of the week, and Windower's number of the phase.
    /// That number counts the weeks since the new moon, while the game changes the name of the phase four days earlier. Should
    /// Windower ever do so too, two days come out wrong: 90 percent before the full moon is taken for the 90 after it, and 10 percent
    /// before the new moon for the 10 after it.
    pub fn age(lit: u8, day: u8, phase: u8) -> Option<u8> {
        let days = (f32::from(lit) * 0.42).round() as u8;
        // Both count the same days, and 4 divides both 8 and 84. So an odd day of the moon says by itself which half it is in.
        let waxes = if days % 2 == 1 { days % 4 == day % 4 } else { phase < 6 };
        (lit <= 100 && phase < 12).then(|| if waxes { days } else { (84 - days) % 84 })
    }
}

impl Weather {
    pub const COUNT: usize = 20;

    pub fn new(number: u8) -> Option<Self> {
        (usize::from(number) < Self::COUNT).then_some(Self(number))
    }

    pub fn number(self) -> usize {
        self.0.into()
    }
}

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Kind {
    Player,
    #[default]
    Npc,
    Monster,
}

/// How somebody belongs to the player.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub enum Group {
    #[default]
    None,
    Party,
    Alliance,
    /// The player's own pet.
    Pet,
}

/// A character that the game shows near the player. The launcher part leaves out everybody else, so nothing in the core can
/// tell the player about somebody whom the game does not show. The player is not among them.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Someone {
    /// The game's number of the character within the zone.
    pub index: u16,
    pub kind: Kind,
    pub group: Group,
    pub at: World,
    /// The game's number of the map they are on, `None` when it has none there or while there is any doubt: it counts at once.
    pub map: Option<u8>,
    pub name: Name,
}

/// As the game has it, filled up with zeros. In place, so that a crowd is one block of memory.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct Name(pub [u8; 24]);

/// Everybody near the player, five times a second. Another list than `Snapshot`, as it is large and changes less often.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Crowd {
    /// Another number for every new list.
    pub number: u32,
    /// The zone they are in. In any other one the list is worth nothing.
    pub zone: u16,
    pub who: Vec<Someone>,
    /// The monsters that lie there dead and are about to fade. No dot is for them.
    pub fallen: Vec<Someone>,
}

/// The name of a door or a lift in the game's files. No two in a zone have the same.
#[derive(Clone, Copy, Debug, Default, Deserialize, PartialEq, Eq, PartialOrd, Ord)]
#[serde(try_from = "String")]
pub struct Door(pub [u8; 4]);

impl TryFrom<String> for Door {
    type Error = &'static str;

    fn try_from(name: String) -> Result<Self, Self::Error> {
        name.as_bytes().try_into().map(Self).map_err(|_| "not four letters")
    }
}

/// A ship as the game draws it now.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Ship {
    pub at: World,
    /// As that of `Snapshot`.
    pub heading: f32,
}

/// A lift, by its platform.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Lift {
    pub door: Door,
    pub height: f32,
    /// Whether it is on its way up. `None`: it is at its end.
    pub rises: Option<bool>,
}

/// How the doors near the player stand and where the zone's lifts and ships are, in every frame. Only what the game knows now.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Moving {
    /// The zone they are in.
    pub zone: u16,
    /// Each with whether the way is free there: a gate that is open, or a bridge that is down.
    pub doors: Vec<(Door, bool)>,
    pub lifts: Vec<Lift>,
    pub ships: Vec<Ship>,
}

/// What can be switched on and off in each view, in the order of the switches.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Layer {
    Travel,
    Shops,
    Npcs,
    Monsters,
    /// Players who are neither in the party nor in the alliance.
    Players,
    /// The party, the alliance and the player's own pet.
    Party,
    /// What the players put there themselves.
    Pins,
    /// A hand-drawn way that is hard to find, or notes, on the few maps that have such a picture: `pack::Map::route`.
    /// Only the full map has this layer.
    Route,
}

/// The layers that one view shows.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Layers(u8);

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ViewKind {
    Minimap,
    Full,
}

/// What can be held with the left button and dragged.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Hold {
    /// The map itself: it moves with the mouse.
    Map,
    /// The knob of the full map's zoom.
    Zoom,
    /// The bar of the list that is open under the title.
    List,
    /// The pin whose window is open.
    Pin,
    /// The window of the full map while it is not maximized: these sides of it, or 0 and 0 for all of it.
    Frame(Edge),
    // In the edit mode.
    /// A whole widget.
    Move(Widget),
    /// Its corner: whether it is the right one, and the lower one.
    Corner(Widget, bool, bool),
    /// What sits on the minimap.
    Part(Part),
}

/// A cell of a map's grid, as the game writes it: column 7 and row 7 are "(H-8)".
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Cell {
    pub column: u8,
    pub row: u8,
}

/// A key with the modifiers that must be down with it; the others must not be.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Chord {
    pub ctrl: bool,
    pub alt: bool,
    pub shift: bool,
    pub key: Key,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Key {
    /// 'A' to 'Z' and '0' to '9', by what is printed on an American keyboard.
    Letter(u8),
    /// F1 to F12.
    F(u8),
    Escape,
    /// The back button of a gamepad: Back, View, Create, Select or minus.
    PadBack,
}

impl Cell {
    /// Cells across a map.
    pub const GRID: usize = 15;
    /// The first one's edge and the width of all of them, in map units.
    pub const START: f32 = 16.0;
    pub const SIDE: f32 = 32.0;

    /// How the game writes a column, and a row, counted from 0.
    pub fn letter(column: u8) -> char {
        char::from(b'A' + column)
    }

    pub fn number(row: u8) -> u8 {
        row + 1
    }

    /// Of a place on a map, in map units; `None` outside the grid.
    pub fn of(at: [f32; 2]) -> Option<Self> {
        debug_assert!(Self::START * 2.0 + Self::SIDE * Self::GRID as f32 == UNITS);
        let [column, row] = at.map(|v| (v - Self::START) / Self::SIDE);
        let inside = |v: f32| (0.0..Self::GRID as f32).contains(&v);
        (inside(column) && inside(row)).then_some(Self { column: column as u8, row: row as u8 })
    }
}

impl fmt::Display for Cell {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "({}-{})", Self::letter(self.column), Self::number(self.row))
    }
}

impl Chord {
    /// As people write it: Alt+M.
    pub fn shown(self) -> String {
        let large = |key: &str| key[..1].to_ascii_uppercase() + &key[1..];
        self.to_string().split('+').map(large).collect::<Vec<_>>().join("+")
    }
}

/// As a file or a command writes it: "alt+m".
impl fmt::Display for Chord {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        for (_, name) in [(self.ctrl, "ctrl+"), (self.alt, "alt+"), (self.shift, "shift+")].iter().filter(|(on, _)| *on)
        {
            f.write_str(name)?;
        }
        match self.key {
            Key::Letter(c) => write!(f, "{}", char::from(c).to_ascii_lowercase()),
            Key::F(n) => write!(f, "f{n}"),
            Key::Escape | Key::PadBack => f.write_str("escape"),
        }
    }
}

impl Name {
    pub fn new(text: &str) -> Self {
        let mut name = Self::default();
        let mut length = text.len().min(name.0.len());
        // Never half a letter.
        while !text.is_char_boundary(length) {
            length -= 1;
        }
        name.0[..length].copy_from_slice(&text.as_bytes()[..length]);
        name
    }

    /// Whether it is this one, however it is written.
    pub fn is(&self, other: &Name) -> bool {
        self.0.eq_ignore_ascii_case(&other.0)
    }

    pub fn is_empty(&self) -> bool {
        self.0[0] == 0
    }

    pub fn text(&self) -> String {
        String::from_utf8_lossy(self.bytes()).into_owned()
    }

    /// The same, but empty when it is no text.
    pub fn as_str(&self) -> &str {
        std::str::from_utf8(self.bytes()).unwrap_or_default()
    }

    fn bytes(&self) -> &[u8] {
        self.0.split(|b| *b == 0).next().unwrap_or_default()
    }
}

impl Layer {
    pub const ALL: [Layer; 8] =
        [Self::Travel, Self::Shops, Self::Npcs, Self::Monsters, Self::Players, Self::Party, Self::Pins, Self::Route];

    /// As in files and in commands.
    pub fn name(self) -> &'static str {
        ["travel", "shops", "npcs", "monsters", "players", "party", "pins", "route"][self as usize]
    }

    /// Those that a map has. `route`: whether it has a hand-drawn way.
    pub fn on_map(route: bool) -> impl Iterator<Item = Layer> {
        Self::ALL.into_iter().filter(move |layer| *layer != Self::Route || route)
    }

    pub fn from_name(name: &str) -> Option<Layer> {
        Self::ALL.into_iter().find(|l| l.name().eq_ignore_ascii_case(name))
    }
}

impl Layers {
    pub fn has(self, layer: Layer) -> bool {
        self.0 & 1 << layer as u8 != 0
    }

    pub fn toggle(&mut self, layer: Layer) {
        self.0 ^= 1 << layer as u8;
    }
}

impl FromIterator<Layer> for Layers {
    fn from_iter<I: IntoIterator<Item = Layer>>(all: I) -> Self {
        Self(all.into_iter().fold(0, |bits, layer| bits | 1 << layer as u8))
    }
}

impl Key {
    /// From the code of DirectInput, which goes by the key's place on the keyboard, whatever is printed there. Only what a
    /// `Chord` can name.
    pub fn from_scan_code(code: u8) -> Option<Key> {
        const ROWS: [(u8, &[u8]); 4] =
            [(0x02, b"1234567890"), (0x10, b"QWERTYUIOP"), (0x1E, b"ASDFGHJKL"), (0x2C, b"ZXCVBNM")];
        match code {
            0x01 => Some(Key::Escape),
            0x3B..=0x44 => Some(Key::F(code - 0x3A)),
            0x57 | 0x58 => Some(Key::F(code - 0x4C)),
            _ => ROWS
                .iter()
                .find_map(|(first, row)| row.get(usize::from(code.checked_sub(*first)?)))
                .map(|k| Key::Letter(*k)),
        }
    }
}

/// The parts of the panel of the settings.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub enum Tab {
    #[default]
    General,
    Full,
    Minimap,
    Compass,
}

impl Tab {
    /// The one that it is for. While it is open that shows and the others do not, whatever the player has.
    pub fn widget(self) -> Option<Widget> {
        match self {
            Self::General => None,
            Self::Full => Some(Widget::Fullmap),
            Self::Minimap => Some(Widget::Minimap),
            Self::Compass => Some(Widget::Compass),
        }
    }
}

/// What a list under the title of the full map has to choose from.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Choose {
    Region,
    /// A zone of this region, by its number in the pack's index.
    Zone(u16),
    Map,
}

/// What the player asked for, by mouse or command. Kept in order and never dropped, unlike a snapshot.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Action {
    /// Of the view in front: the full map while it is open, else the minimap.
    ZoomIn,
    ZoomOut,
    /// The wheel over the full map: what is under the mouse stays there.
    ZoomAt {
        closer: bool,
        at: [f32; 2],
    },
    /// This way is up on the minimap from now on. `None`: the next one.
    Turn(Option<Turning>),
    /// Nyzul Isle shows only the rooms that can be reached, or all of them.
    ToggleRooms,
    /// What the camera sees shows on the maps, or not any more.
    ToggleCone,
    /// And begins here.
    ConeFrom(ConeFrom),
    /// Locked: clicks on the map go to the game. Buttons still work.
    ToggleLock,
    /// Show or hide the map; also brings it back after a caught error.
    Show(bool),
    /// Draw under the game's menus, or on top of them.
    OnTop(bool),

    /// Opens the full map, or closes it, pinned or not.
    ToggleFull,
    /// Closes the full map, also when it is pinned: its own button.
    CloseFull,
    /// Pinned: only its own button, the command and the key that opened it close the full map, and it stays while the game has a
    /// menu open.
    TogglePin,
    /// The full map is as large as the screen allows, or the player's own window.
    ToggleMaximized,
    /// That window gets the place and the size that it has at the start.
    ResetWindow,
    /// To the player: their map, and them in its middle from now on.
    Centre,
    /// The map that was shown before this one.
    Back,
    /// Shows this map in the full map: an exit or a floor was clicked.
    Go(MapId),
    /// An exit to a zone was clicked, but nobody knows to which of its maps.
    GoZone(u16),
    /// Shows a layer in a view, or hides it.
    ToggleLayer(ViewKind, Layer),
    /// Marks the dots of everybody with this name, or does not any more; an empty name is all of them. It only ever changes the
    /// look of a dot that shows anyway.
    Watch(Name, bool),
    /// The button for a widescan, on the full map.
    Scan,
    /// Somebody whom a widescan has found was clicked: they are tracked from now on, or not any more.
    Track(u16),
    /// The live dot of one of them was clicked while tracking ends in sight: it has the ring, or not any more. Nothing is sent.
    Ring(u16),
    /// The left button went down on something that can be held, here. While it is held, the core follows `Snapshot::mouse`.
    Hold(Hold, [f32; 2]),
    /// And came up again, here.
    Drop([f32; 2]),

    /// Opens a list under the title of the full map, or closes it if it is the one that is open. Every other action closes it too, but
    /// for the wheel over it and its bar.
    List(Choose),
    /// The wheel over that list.
    Scroll {
        down: bool,
    },
    /// Opens the menu for what is here on the full map. Every other action closes it.
    OpenMenu([f32; 2]),
    /// Closes it and does nothing else.
    CloseMenu,
    /// The Escape key or the gamepad's back button: closes the menu, or else the full map if it is not pinned.
    Escape,
    /// The menu shows what is known of its marker.
    Details,
    /// This place of the map that shows, in map units, comes to the middle.
    CentreOn([f32; 2]),
    /// A new pin at this place of the map that shows, in map units, and the window for it.
    AddPin([f32; 2]),
    /// The window for a pin, and away with a pin. By its number, see `Board`.
    EditPin(u32),
    DeletePin(u32),
    /// In that window: the pin has this from now on.
    PinSymbol(Symbol),
    PinColour(PinColour),
    /// 0 is none.
    PinNumber(u8),
    /// Its name can be typed.
    PinName,
    /// Closes the window.
    PinDone,
    /// Puts the cell's name on the clipboard. The launcher part does it.
    Copy(Cell),

    /// The ground of a panel was clicked, which does nothing.
    Nothing,
    /// The menu of the minimap's layers, or away with it.
    OpenLayers,
    /// The panel of the settings, or away with it.
    Settings,
    /// Shows this part of it.
    Tab(Tab),
    /// Begins the edit mode, or ends it and keeps what was changed.
    Edit,
    /// Puts everything back to where it was when the edit mode began.
    Undo,
    ToggleShape,
    /// Whether the minimap is over the game's menus.
    ToggleOver,
    ToggleFade,
    /// Whether tracking ends when the dot of the tracked one shows, and that gets the ring of name watch.
    ToggleContinuity,
    /// The minimap or the compass shows, or not any more.
    ToggleWidget(Widget),
    /// The game's own compass is away, or not any more.
    ToggleHideCompass,
    /// Whether the compass shows who is higher up, and who is closer.
    ToggleByHeight,
    ToggleByDistance,
    /// The next width or height of the compass, larger or smaller.
    Wide(bool),
    High(bool),
    /// The old paper behind the maps, or a flat colour.
    TogglePaper,
    /// The next size of the interface, larger or smaller.
    Interface(bool),
    /// This one, in percent. `None`: says how large it is.
    InterfaceTo(Option<u16>),
    /// The next size of the minimap, larger or smaller.
    Size(bool),
    TogglePart(Part),
    /// The next theme, or the one before, for a widget or for all of them.
    NextTheme(Option<Widget>, bool),
    /// A pack by its name, for a widget or for all that it has. Without a package it is the one that has such a pack.
    UseTheme(Option<Widget>, Option<Name>, Name),
    /// Says which themes there are, and which these are.
    Themes,
    /// Makes a zip of an unpacked package.
    ZipTheme(Name),
    /// All that this character changed is forgotten.
    Reset,
    /// What all characters share, too.
    ResetAll,
    /// What this character has is from now on what all of them start with.
    Share,
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn cells_have_the_names_that_the_game_writes() {
        let name = |x, y| Cell::of([x, y]).map(|c| c.to_string());
        assert_eq!(name(256.0, 256.0).as_deref(), Some("(H-8)"));
        assert_eq!([name(16.0, 16.0), name(495.9, 495.9)].map(Option::unwrap), ["(A-1)", "(O-15)"]);
        for [x, y] in [[15.9, 100.0], [100.0, 496.0], [f32::NAN, 100.0], [100.0, f32::INFINITY]] {
            assert_eq!(name(x, y), None);
        }
    }

    #[test]
    fn the_moon_is_the_one_that_the_game_names() {
        // The days since the new moon on which the game begins each of its twelve names, and our picture for it.
        let names =
            [(80, 0), (3, 1), (10, 1), (17, 2), (24, 3), (31, 3), (38, 4), (45, 5), (52, 5), (59, 6), (66, 7), (73, 7)];
        for (id, (first, picture)) in names.into_iter().enumerate() {
            for day in (first..first + 7).map(|day| day % 84) {
                assert_eq!(Time::from_clock(day * 3456).map(|t| t.moon), Some(picture), "phase {id}, day {day}");
            }
        }
        // What a player read while the moon waxed: how much of it is lit, and the number of the name. 4 and 5 have the same name, so
        // which of the two it was is a guess.
        let read: [(u8, &[u32]); 5] = [
            (2, &[38]),
            (3, &[40]),
            (4, &[60, 62, 64, 67, 69, 71]),
            (5, &[74, 79, 81, 83, 86, 88]),
            (6, &[90, 93, 95, 98]),
        ];
        for (id, all) in read {
            for lit in all {
                let day = (0..42).find(|day| lit_on(*day) == *lit).unwrap();
                assert_eq!((day + 4) / 7, u32::from(id), "{lit} percent");
                let picture = names[usize::from(id)].1;
                assert_eq!(Time::from_clock(day * 3456).map(|t| t.moon), Some(picture), "{lit} percent");
                let week = (day % 8) as u8;
                let windowers = Time::age(*lit as u8, week, (day / 7) as u8).and_then(|age| Time::new(0, week, age));
                assert_eq!(windowers.map(|t| t.moon), Some(picture), "{lit} percent, from Windower's numbers");
            }
        }
    }

    /// How much of the moon is lit so many days after the new moon, in percent.
    fn lit_on(day: u32) -> u32 {
        (day.min(84 - day) * 100 + 21) / 42
    }

    #[test]
    fn windower_s_numbers_give_the_same_time_as_the_clock() {
        // Over all days of the week and the moon. `early`: how many days before the week ends its number of the phase changes.
        let wrong = |early| {
            let differs = |day: &u32| {
                let (moon, week) = (day % 84, (day % 8) as u8);
                let age = Time::age(lit_on(moon) as u8, week, ((moon + early) / 7 % 12) as u8);
                age.and_then(|age| Time::new(0, week, age)) != Time::from_clock(day * 3456)
            };
            let mut days: Vec<_> = (0..168).filter(differs).map(|day| day % 84).collect();
            days.sort();
            days.dedup();
            days
        };
        assert!(wrong(0).is_empty(), "as Windower has it");
        assert_eq!(wrong(4), [38, 80], "if it has the game's own");
        assert_eq!([lit_on(38), lit_on(80)], [90, 10]);
        assert_eq!([Time::age(101, 0, 0), Time::age(50, 0, 12)], [None; 2]);
    }

    #[test]
    fn every_key_has_one_scan_code() {
        // The codes of dinput.h.
        for (code, key) in [
            (0x0B, Key::Letter(b'0')),
            (0x1E, Key::Letter(b'A')),
            (0x32, Key::Letter(b'M')),
            (0x44, Key::F(10)),
            (0x57, Key::F(11)),
        ] {
            assert_eq!(Key::from_scan_code(code), Some(key));
        }
        let letters = (b'A'..=b'Z').chain(b'0'..=b'9').map(Key::Letter);
        for key in letters.chain((1..=12).map(Key::F)).chain([Key::Escape]) {
            assert_eq!((0..=255).filter(|c| Key::from_scan_code(*c) == Some(key)).count(), 1, "{key:?}");
        }
        assert_eq!((0..=255).filter_map(Key::from_scan_code).count(), 26 + 10 + 12 + 1);
    }
}
