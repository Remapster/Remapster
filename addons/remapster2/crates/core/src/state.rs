//! What a launcher tells the core. Each launcher part turns its own conventions into these.

use crate::work::MapId;

/// A position in the world, in yalms. The launcher parts know which of the game's axes is which; nobody else does.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct World {
    pub east: f32,
    pub north: f32,
    /// Larger is higher.
    pub height: f32,
}

/// The newest state of the game; an older one is worth nothing. Party, nearby characters, time and weather join it in the
/// step that draws them.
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
    /// One of the game's own menus or dialogs is open.
    pub menu_open: bool,
    /// The mouse, in back-buffer pixels.
    pub mouse: Option<[f32; 2]>,
}

/// What can be held with the left button and dragged.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Hold {
    /// The map itself: it moves with the mouse.
    Map,
    /// The knob of the full map's zoom.
    Zoom,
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
    /// Turn the map with the player, or keep north up.
    ToggleRotate,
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
    /// Back to the player: their map, and following them again.
    Centre,
    /// The map that was shown before this one.
    Back,
    /// Shows this map in the full map: an exit or a floor was clicked.
    Go(MapId),
    /// An exit to a zone was clicked, but nobody knows to which of its maps.
    GoZone(u16),
    /// The left button went down on something that can be held, here. While it is held, the core follows `Snapshot::mouse`.
    Hold(Hold, [f32; 2]),
    /// And came up again, here.
    Drop([f32; 2]),
}
