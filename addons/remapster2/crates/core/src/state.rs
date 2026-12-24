//! What a launcher tells the core. Each launcher part turns its own conventions into these.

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
}

/// What the player asked for, by mouse or command. Kept in order and never dropped, unlike a snapshot.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Action {
    ZoomIn,
    ZoomOut,
    /// Turn the map with the player, or keep north up.
    ToggleRotate,
    /// Locked: clicks on the map go to the game. Buttons still work.
    ToggleLock,
    /// Show or hide the map; also brings it back after a caught error.
    Show(bool),
    /// Draw under the game's menus, or on top of them.
    OnTop(bool),
}
