//! Reads the characters near the player, and the player's target, from the game's own memory. Only reads. `people` decides who
//! of them shows, and asks for the floors. The doors, lifts and ships of the zone are in the same table, see `movers`.
//!
//! All of it runs inside our hooks on Direct3D: the list at Present, the target where the map is drawn. The game calls both on its
//! own thread, in both launchers: the function that runs one frame of the game moves the characters, then draws, then calls
//! Present. (Windower's Lua has a thread of its own, so nothing there may read this.) So no character changes or goes away while
//! we read.
use crate::{
    client::{self, People},
    d3d8::Device,
    movers::{Thing, Things},
    people::{Character, Game, Me, PLACES, known_name},
    win,
};
use rm_core::state::{Door, Name, Time, World};

/// Places in the game's character, `entity_t` in Ashita's entity.h. The game's code uses each of them in the same way.
mod character {
    /// East, down, north.
    pub const AT: usize = 0x04;
    pub const ID: usize = 0x78;
    pub const NAME: usize = 0x7C;
    pub const ACTOR: usize = 0xA0;
    pub const DISTANCE: usize = 0xD8;
    pub const MADE: usize = 0xEE;
    /// The name of a door in the game's files.
    pub const DOOR: usize = 0xF8;
    pub const MODEL: usize = 0xFC;
    pub const FLAGS: usize = 0x120;
    pub const STATUS: usize = 0x170;
    pub const SPAWN: usize = 0x1D0;
    pub const PET: usize = 0x1FA;
    pub const MONSTROSITY: usize = 0x210;
    pub const SIZE: usize = 0x2AC;
}
/// Two bytes of what is drawn for a character, with bits that hide it.
const ACTOR_HIDDEN: usize = 0xB2;
/// A byte of what is drawn for the player: whether it stands on something that moves, such as a lift.
const ACTOR_MOVED: usize = 0x5E2;
/// Of what is drawn for a lift: its height, and the first of its two ends. `client::LIFT_HEIGHTS` has the same.
const LIFT_HEIGHT: usize = 0x5EC;
const LIFT_ENDS: usize = 0x5D0;
/// Of what is drawn for a ship: east, down and north, and how it is turned. `client::SHIP_PLACES` has the same.
const SHIP_AT: usize = 0x734;
const SHIP_TURN: usize = 0x748;
/// Places in the game's target, `target_t` in Ashita's target.h: two entries, and what holds for both.
mod target {
    pub const INDEX: usize = 0x00;
    pub const IS_ACTIVE: usize = 0x20;
    /// While the player chooses a sub target, it has the first entry, and the target itself this one.
    pub const SECOND: usize = 0x28;
    pub const HAS_SUB: usize = 0x52;
}

/// The game's table, while the player is in the world.
pub struct Table {
    people: People,
    me: Me,
}

/// Reads a value of the game.
///
/// # Safety
/// `address` lies in memory of the game that is there, aligned for `T`, and any bytes make a `T`.
unsafe fn read<T: Copy>(address: usize) -> T {
    // SAFETY: the caller's promise. Volatile, as the game writes there when we are not looking.
    unsafe { (address as *const T).read_volatile() }
}

impl Table {
    /// `None` when this version of the game has no table that we know, or the player is not in the world. Only the drawing thread
    /// ever has a `Device`, so nobody else gets here.
    pub fn new(_: Device) -> Option<Table> {
        let people = client::people()?;
        // SAFETY: a global of the game, which its own code reads as 16 bits.
        let index: u16 = unsafe { read(people.me) };
        let mut table = Table { people, me: Me { index, pet: 0 } };
        let me = table.place(index).filter(|_| index != 0)?;
        // SAFETY: both lie within the character, see `place`.
        let (actor, pet): (usize, u16) = unsafe { (read(me + character::ACTOR), read(me + character::PET)) };
        table.me.pet = pet;
        (actor != 0).then_some(table)
    }

    /// Where a character is. The next `character::SIZE` bytes from there are its own.
    fn place(&self, index: u16) -> Option<usize> {
        if usize::from(index) >= PLACES {
            return None;
        }
        // SAFETY: the table is part of the game's image and has `PLACES` pointers; the search has compared that number with the one
        // in the game's code. The game puts null where nobody is, and frees a character only on this thread, which is in our hook.
        let at: usize = unsafe { read(self.people.table + 4 * usize::from(index)) };
        (at != 0).then_some(at)
    }

    /// What the game calls the one with this index, near or far.
    pub fn name(&self, index: u16) -> Option<Name> {
        let of_character = || {
            let c = self.place(index)?;
            // SAFETY: `place` gave a character, and its name lies within it.
            known_name(&unsafe { read(c + character::NAME) })
        };
        // The live one first: the server may have given it another name, and its dot has that one.
        of_character().or_else(|| name_in_zone(index))
    }

    /// The game's own time.
    pub fn time(&self) -> Option<Time> {
        // SAFETY: a `Table` is only there on the game's own thread and while the player is in the world.
        unsafe { client::sky() }.0
    }

    /// The player stands on something that moves, where the game opens no map window.
    pub fn is_moved(&self) -> bool {
        let Some(me) = self.place(self.me.index) else { return false };
        // SAFETY: as in `new`. The game asks the player's actor for the same byte, see `client::MOVED`.
        let actor: usize = unsafe { read(me + character::ACTOR) };
        actor != 0 && unsafe { read::<u8>(actor + ACTOR_MOVED) } != 0
    }

    /// The index of the player's target, while the game shows that it is one: the main one while a sub target is chosen.
    pub fn target(&self) -> Option<u16> {
        // SAFETY: a global of the game, which its own code reads as a pointer.
        let target: usize = unsafe { read(self.people.target) };
        if target == 0 {
            return None;
        }
        // SAFETY: the game makes this object at its start and keeps it. All four places lie within its 212 bytes.
        let (index, active): (u32, u8) = unsafe {
            let entry = if read::<u8>(target + target::HAS_SUB) != 0 { target + target::SECOND } else { target };
            (read(entry + target::INDEX), read(entry + target::IS_ACTIVE))
        };
        u16::try_from(index).ok().filter(|i| (1..PLACES).contains(&usize::from(*i)) && active != 0)
    }
}

/// From the game's list for the zone, which has nobody who came later, such as pets.
fn name_in_zone(index: u16) -> Option<Name> {
    const ENTRY: usize = 32;
    const NUMBER: usize = 28;
    let names = client::names()?;
    // SAFETY: two globals of the game, which its own code reads in the same way. It makes and frees the list on this thread, and
    // empties both when it does; `Table` has said that the player is in the world.
    let (count, list): (u32, usize) = unsafe { (read(names.count), read(names.list)) };
    if list == 0 {
        return None;
    }
    let mut entries = (0..PLACES.min(count as usize)).map(|n| list + n * ENTRY);
    // SAFETY: the list has that many entries, as the game's own loop has it, each of a name and a number.
    let entry = entries.find(|at| unsafe { read::<u32>(at + NUMBER) } & 0xFFF == u32::from(index))?;
    known_name(&unsafe { read(entry) })
}

impl Things for Table {
    fn thing(&self, index: u16) -> Option<Thing> {
        use character::*;
        let c = self.place(index)?;
        // SAFETY: as in `character` below.
        unsafe {
            let [east, down, north]: [f32; 3] = read(c + AT);
            Some(Thing {
                made: read(c + MADE),
                door: Door(read(c + DOOR)),
                status: read(c + STATUS),
                flags: read(c + FLAGS),
                actor: read(c + ACTOR),
                name: read(c + NAME),
                at: World { east, north, height: -down },
            })
        }
    }

    fn lift(&self, actor: usize) -> Option<[f32; 3]> {
        drawn_for(actor, client::lift()?, [LIFT_HEIGHT, LIFT_ENDS, LIFT_ENDS + 4])
    }

    fn ship(&self, actor: usize) -> Option<[f32; 4]> {
        drawn_for(actor, client::ship()?, [SHIP_AT, SHIP_AT + 4, SHIP_AT + 8, SHIP_TURN])
    }
}

/// The numbers at these places of the object that is drawn for something. `None`: it is of another class.
fn drawn_for<const N: usize>(actor: usize, class: usize, at: [usize; N]) -> Option<[f32; N]> {
    // The game's own code does not check this one, and not everything that is drawn is a lift or a ship. So Windows reads it,
    // which says no where nothing is.
    let mut all = [0; SHIP_TURN + 4];
    let all = &mut all[..at.into_iter().max()? + 4];
    win::read_into(actor, all)?;
    let word = |at: usize| u32::from_le_bytes([0, 1, 2, 3].map(|n| all[at + n]));
    (word(0) as usize == class).then(|| at.map(|at| f32::from_bits(word(at))))
}

impl Game for Table {
    fn me(&self) -> Me {
        self.me
    }

    fn character(&self, index: u16) -> Option<Character> {
        use character::*;
        const { assert!(MONSTROSITY + 2 <= SIZE && FLAGS + 20 <= SIZE && NAME + 28 <= SIZE) };
        let c = self.place(index)?;
        // SAFETY: `place` gave a character, all of these lie within it and are aligned, and each is a number or an array of them.
        unsafe {
            let [east, down, north]: [f32; 3] = read(c + AT);
            Some(Character {
                id: read(c + ID),
                name: read(c + NAME),
                at: World { east, north, height: -down },
                distance: read(c + DISTANCE),
                made: read(c + MADE),
                model: read(c + MODEL),
                flags: read(c + FLAGS),
                actor: read(c + ACTOR),
                status: read(c + STATUS),
                spawn: read(c + SPAWN),
                monstrosity: read(c + MONSTROSITY),
            })
        }
    }

    fn drawn(&self, c: &Character) -> Option<[u8; 2]> {
        // SAFETY: `is_shown` asks only for a character that the game has in the world with a name to show. Its actor is null or
        // the object that the game made for it, and the game's compass looks at the same two bytes, with no other check.
        (c.actor != 0).then(|| unsafe { read(c.actor + ACTOR_HIDDEN) })
    }

    fn map_at(&mut self, at: World) -> Option<u8> {
        // SAFETY: a `Table` is only there on the game's own thread and while the player is in the world.
        unsafe { client::current_map(at.east, -at.height, at.north) }
    }
}
