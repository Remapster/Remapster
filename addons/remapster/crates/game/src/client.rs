//! What the game itself has to tell us: its Direct3D device (for Windower), the map at a position, and where its characters and
//! the player's target are. All are found by signatures in its code, the same ones for both launchers. Each must lead to exactly
//! one place: after an update of the game a guess could be anything.
use crate::{
    d3d8::Raw,
    hide_compass::find_compass,
    people::PLACES,
    search::{find, number, target},
    win, windows,
};
use rm_core::{
    draw::Rect,
    state::{Time, Weather},
};
use std::{ffi::c_void, mem::transmute, sync::OnceLock};

/// The game's code: where it starts, and a copy to search. `None` while the game is not loaded.
fn code() -> Option<(usize, Vec<u8>)> {
    win::code(c"FFXiMain.dll")
}

// ---- The device. The signatures are those of bootleg (MIT, Akaden). ----

/// The function that presents a frame.
const PRESENT: &str = "56 57 8B F9 BE 64 00 00 00 8B 47 08 6A 00 6A 00 6A 00 8B 08 6A 00 50 4E FF 51 3C";
/// Loads the game's Direct3D object from a global and jumps on; one of these jumps to `PRESENT`.
const LOAD_AND_JUMP: &str = "8B 0D ?? ?? ?? ?? E9";
/// Where the game's Direct3D object keeps the device.
const DEVICE: usize = 8;

/// The address of the global that holds the game's Direct3D object.
fn find_direct3d(code: &[u8]) -> Option<usize> {
    let [present] = find(code, PRESENT)[..] else { return None };
    let mut jumps = find(code, LOAD_AND_JUMP);
    jumps.retain(|at| target(code, at + 7) == Some(present));
    let [jump] = jumps[..] else { return None };
    number(code, jump + 2)
}

/// The device, `None` while the game has not made it yet.
pub fn device() -> Result<Option<Raw>, &'static str> {
    static GLOBAL: OnceLock<Option<usize>> = OnceLock::new();
    if GLOBAL.get().is_none() {
        let Some((_, code)) = code() else { return Ok(None) };
        GLOBAL.get_or_init(|| find_direct3d(&code));
    }
    let global = GLOBAL
        .get()
        .and_then(|g| *g)
        .ok_or("The map stays off: it does not know this version of the game. It needs an update.")?;
    let object = win::read(global).filter(|p| *p != 0);
    Ok(object.and_then(|o| win::read(o + DEVICE)).filter(|p| *p != 0).map(|p| p as Raw))
}

// ---- What the game knows about places and characters ----

struct Found {
    maps: Option<Maps>,
    people: Option<People>,
    sky: Option<Sky>,
    /// The address of a byte.
    event: Option<usize>,
    /// The address of the list of maps, and of the global that `in_mog_house` reads.
    widescan: Option<(usize, usize)>,
    names: Option<Names>,
    /// See `hide_compass`.
    compass: Option<usize>,
    /// The address of the global with the object that has the settings.
    settings: Option<usize>,
    /// See `windows`.
    windows: Option<usize>,
    /// The addresses that a lift and a ship begin with.
    lift: Option<usize>,
    ship: Option<usize>,
}
static FOUND: OnceLock<Found> = OnceLock::new();

/// Looks for all of it, once. The game is loaded by now, or it will be looked for again.
fn found() -> Option<&'static Found> {
    if FOUND.get().is_none()
        && let Some((start, code)) = code()
    {
        FOUND.get_or_init(|| Found {
            maps: find_maps(start, &code),
            people: find_people(&code),
            sky: find_sky(start, &code),
            event: find_event(&code),
            widescan: find_listed(&code).zip(find_mog_house(&code)),
            names: find_names(&code),
            compass: find_compass(&code),
            settings: find_settings(&code),
            windows: windows::find_windows(&code),
            lift: find_class(&code, MAKES_LIFT, 11, LIFT_HEIGHTS),
            ship: find_class(&code, MAKES_SHIP, 27, SHIP_PLACES),
        });
    }
    FOUND.get()
}

/// False when this version of the game does not have the function as we know it; `current_map` then always gives `None`. Searches
/// at its first call, so not on the drawing thread.
pub fn knows_maps() -> bool {
    found().is_some_and(|f| f.maps.is_some())
}

/// False when this version of the game does not have its characters where we know them; `people` then always gives `None`.
/// Searches at its first call, so not on the drawing thread.
pub fn knows_people() -> bool {
    found().is_some_and(|f| f.people.is_some())
}

/// The same for its time and weather.
pub fn knows_sky() -> bool {
    found().is_some_and(|f| f.sky.is_some())
}

// ---- The map at a position ----

/// Loads the game's map object from a global and asks it for the map at a position.
const ASK_FOR_MAP: &str = "8B 74 24 14 8B 44 24 10 8B 7C 24 0C 8B 0D ?? ?? ?? ?? 56 50 57 E8 ?? ?? ?? ??";
/// How the function it calls begins.
const MAP_AT: [u8; 11] = [0x8B, 0x54, 0x24, 0x08, 0x56, 0x8D, 0x44, 0x24, 0x10, 0x8B, 0xF1];

#[derive(Clone, Copy)]
struct Maps {
    /// The address of the global that holds the map object.
    object: usize,
    /// The address of the function.
    map_at: usize,
}

fn find_maps(start: usize, code: &[u8]) -> Option<Maps> {
    let [ask] = find(code, ASK_FOR_MAP)[..] else { return None };
    let map_at = target(code, ask + 22)?;
    code.get(map_at..)?.starts_with(&MAP_AT).then_some(Maps { object: number(code, ask + 14)?, map_at: start + map_at })
}

/// The number of the map at a position. 0 is a map's number, and also what the game says when there is no floor in reach. `down` is
/// the height as the game keeps it, growing downward.
///
/// The function looks for the floor, keeps it in the map object, and reads the number from there. The game keeps every floor that it
/// looks for in that place, so on any other thread the number can be that of somebody else's floor.
///
/// # Safety
/// Only on the game's own thread, while the player is in a zone.
pub unsafe fn current_map(east: f32, down: f32, north: f32) -> Option<u8> {
    let maps = FOUND.get()?.maps?;
    // SAFETY: the game's own code reads its map object from this address, and the game stays loaded.
    let object = unsafe { (maps.object as *const *mut c_void).read_volatile() };
    if object.is_null() {
        return None;
    }
    // SAFETY: `map_at` begins like the function we know and is called where the game calls it, so it is that function, with this
    // signature. The object is the one the game calls it with, on the same thread.
    let map = unsafe {
        let map_at: unsafe extern "thiscall" fn(*mut c_void, f32, f32, f32) -> i32 = transmute(maps.map_at);
        map_at(object, east, down, north)
    };
    u8::try_from(map).ok()
}

// ---- Time and weather ----

/// The function that gives the game's time: calls its clock and adds how far the server is ahead of that. Behind it the next one.
const NOW: &str = "E8 ?? ?? ?? ?? 03 05 ?? ?? ?? ?? C3 90 90 90 90 83 EC 08 E8";
/// Loads the weather's number and looks whether there is a picture for it, which is from 4 to 19.
const WEATHER: &str = "66 A1 ?? ?? ?? ?? 66 3D 04 00 72 ?? 66 3D 14 00 73";

#[derive(Clone, Copy)]
struct Sky {
    /// The address of the function.
    now: usize,
    /// The address of 16 bits.
    weather: usize,
}

fn find_sky(start: usize, code: &[u8]) -> Option<Sky> {
    let ([now], [weather]) = (&find(code, NOW)[..], &find(code, WEATHER)[..]) else { return None };
    Some(Sky { now: start + now, weather: number(code, weather + 2)? })
}

/// The game's time and weather, for a launcher that does not tell them.
///
/// # Safety
/// Only on the game's own thread, while the player is in a zone.
pub unsafe fn sky() -> (Option<Time>, Option<Weather>) {
    let Some(sky) = FOUND.get().and_then(|f| f.sky) else { return (None, None) };
    // SAFETY: `now` has the code that we know, so it is that function: without arguments, called here on the thread where the
    // game calls it. The game's own code reads the weather from its address, and the game stays loaded.
    let (seconds, weather) = unsafe {
        let now: unsafe extern "C" fn() -> u32 = transmute(sky.now);
        (now(), (sky.weather as *const u16).read_volatile())
    };
    (Time::from_clock(seconds), u8::try_from(weather).ok().and_then(Weather::new))
}

// ---- Events ----

/// The game's function that asks whether an event of the character's own runs. It begins with the flag that is set as long as any
/// event runs, and that is all we take from it: for an event that comes with the arrival in a zone the rest of it says no.
const IN_EVENT: &str = "A0 ?? ?? ?? ?? 84 C0 74 1A A1 ?? ?? ?? ?? 85 C0 74 11 66 A1 ?? ?? ?? ?? 66 3B 05 ?? ?? ?? ?? 0F 94 C0 \
                        C3 32 C0 C3";

fn find_event(code: &[u8]) -> Option<usize> {
    let [at] = find(code, IN_EVENT)[..] else { return None };
    number(code, at + 1)
}

/// Whether an event of the game runs: a cutscene, a talk, or a question such as the one about a story at the arrival in a city.
/// The character's status does not tell all of them. False when this version of the game has the flag elsewhere.
pub fn in_event() -> bool {
    let Some(flag) = FOUND.get().and_then(|f| f.event) else { return false };
    // SAFETY: the game's own code reads this byte from this address, which lies in the game itself, and that stays loaded.
    unsafe { (flag as *const u8).read_volatile() != 0 }
}

// ---- Where the game allows a widescan ----

/// The game opens its own widescan only from its map window, and that only where its list of maps has one: this function looks
/// there for a zone and a map in it. It begins with the first entry's `USED`, and has the list's address at `LIST`.
const FIND_LISTED: &str = "8A 0D ?? ?? ?? ?? 53 33 C0 56 84 C9 57 74 ?? 8A 54 24 18 8B 74 24 14 8B 7C 24 10 B9 ?? ?? ?? ?? \
                           84 D2 74 ?? 8A 59 03 84 DB 74 ?? 0F BF 19 3B DF 75 ?? 84 D2 75 ?? 0F BE 59 02 3B DE 74 ?? \
                           8A 59 13 83 C1 0E";
const LIST: usize = 28;
/// An entry: the zone in 16 bits, the map in 8, and further on whether there is an entry at all, which ends the list.
const ENTRY: usize = 14;
const MAP: usize = 2;
const USED: usize = 5;
/// Asks an actor whether it stands on something that moves. The map window does not open there either.
const MOVED: &str = "8A 81 E2 05 00 00 C3";

fn find_listed(code: &[u8]) -> Option<usize> {
    let ([find_listed], [_]) = (&find(code, FIND_LISTED)[..], &find(code, MOVED)[..]) else { return None };
    let list = number(code, find_listed + LIST)?;
    (number(code, find_listed + 2)? == list + USED).then_some(list)
}

/// Gives what goes on: a number whose bits the game sets when it arrives in a zone, among them one for a Mog House. There its menu
/// has no maps, and so no widescan.
const WHAT_GOES_ON: &str = "A1 ?? ?? ?? ?? 85 C0 75 01 C3 8B 80 0C C4 03 00 C3";
const BITS: usize = 0x3_C40C;
const MOG_HOUSE: u32 = 0x100;

/// The address of the global with a pointer to the object that has these bits.
fn find_mog_house(code: &[u8]) -> Option<usize> {
    let [at] = find(code, WHAT_GOES_ON)[..] else { return None };
    number(code, at + 1)
}

/// Whether the player is in a Mog House. The launchers and the number of the zone say that they are in the town around it.
pub fn in_mog_house() -> bool {
    let Some((_, global)) = FOUND.get().and_then(|f| f.widescan) else { return false };
    // SAFETY: the game's own code reads this global, and these bits of the object that it points to, with the same check.
    unsafe {
        let object = (global as *const usize).read_volatile();
        object != 0 && ((object + BITS) as *const u32).read_volatile() & MOG_HOUSE != 0
    }
}

/// False when this version of the game has that elsewhere; `lists` then always says no.
pub fn knows_widescan() -> bool {
    found().is_some_and(|f| f.widescan.is_some())
}

/// Whether the game's list of maps has this one, or at least the first of the zone, which it takes when it does not.
pub fn lists(zone: u16, map: Option<u8>) -> bool {
    const LONGEST: usize = 4096;
    let Some((list, _)) = FOUND.get().and_then(|f| f.widescan) else { return false };
    // SAFETY: the game's own code goes through this list up to the first entry that is not used, as we do. It lies in the game
    // itself, which stays loaded, and its zones are aligned as the first one is.
    let entry = |n: usize| unsafe {
        let at = list + n * ENTRY;
        let used = ((at + USED) as *const u8).read_volatile() != 0;
        used.then(|| ((at as *const u16).read_volatile(), ((at + MAP) as *const u8).read_volatile()))
    };
    (0..LONGEST).map_while(entry).any(|(z, m)| z == zone && (m == 0 || Some(m) == map))
}

// ---- The names of a zone ----

/// Addresses of the game's globals for its list of all in the zone that are not players, near or far. `crowd` reads them.
#[derive(Clone, Copy)]
pub struct Names {
    /// 32 bits: how many there are.
    pub count: usize,
    /// A pointer to them: 28 bytes for each name, then the character's number, whose lowest bits are its index.
    pub list: usize,
}

/// The function that the game's own list of a widescan asks for a name by its index.
const NAME_OF: &str = "53 56 8B 35 ?? ?? ?? ?? 33 C0 85 F6 57 7E 27 8B 3D ?? ?? ?? ?? 8B 54 24 10 81 E2 FF 03 00 00 8D 4F 1C \
                       8B 19 81 E3 FF 03 00 00 3B DA 74 0E 40 83 C1 20 3B C6 7C EC";

fn find_names(code: &[u8]) -> Option<Names> {
    let [at] = find(code, NAME_OF)[..] else { return None };
    Some(Names { count: number(code, at + 4)?, list: number(code, at + 17)? })
}

/// Where the names are, if this version of the game has them where we know them.
pub fn names() -> Option<Names> {
    FOUND.get()?.names
}

// ---- Lifts and ships ----

/// Makes what is drawn for a lift: the object begins with the address of the functions of its class.
const MAKES_LIFT: &str = "33 C0 68 00 00 80 3F 8B CE C7 06 ?? ?? ?? ?? 89 86 C4 05 00 00 88 86 CC 05 00 00 89 86 C8 05 00 00 \
                          89 86 F0 05 00 00";
/// Two of these functions, one behind the other: they give one of its two ends and its height, from the places where `crowd` reads them.
const LIFT_HEIGHTS: &str = "8B 44 24 04 D9 84 81 D0 05 00 00 C2 04 00 90 90 D9 81 EC 05 00 00 C3";
/// The same for a ship.
const MAKES_SHIP: &str = "8B F1 E8 ?? ?? ?? ?? 8D 8E 7C 07 00 00 E8 ?? ?? ?? ?? 8B 44 24 08 8B CE 50 C7 06 ?? ?? ?? ?? \
                          C7 86 C4 05 00 00 00 00 00 00";
/// They give the places in it where `crowd` finds where it is and its direction.
const SHIP_PLACES: &str = "8D 81 34 07 00 00 C3 90 90 90 90 90 90 90 90 90 8D 81 44 07 00 00 C3";

/// What the objects of a class begin with, which stands so far into what makes them.
fn find_class(code: &[u8], makes: &str, at: usize, places: &str) -> Option<usize> {
    let ([makes], [_]) = (&find(code, makes)[..], &find(code, places)[..]) else { return None };
    number(code, makes + at)
}

/// What the object that is drawn for a lift begins with, if this version of the game has lifts as we know them.
pub fn lift() -> Option<usize> {
    FOUND.get()?.lift
}

/// The same for a ship.
pub fn ship() -> Option<usize> {
    FOUND.get()?.ship
}

// ---- The windows ----

/// False when this version of the game has its windows elsewhere; `windows` then never knows.
pub fn knows_windows() -> bool {
    found().is_some_and(|f| f.windows.is_some())
}

/// Puts the places of the game's windows into `to`, in pixels of a picture of this size. False when they are not known. On the drawing
/// thread, where the game opens, moves and closes them.
pub fn windows(picture: [u32; 2], to: &mut Vec<Rect>) -> bool {
    let list = FOUND.get().and_then(|f| f.windows);
    list.and_then(|list| windows::read(list, picture, win::read_into, to)).is_some()
}

// ---- The look of the windows ----

/// The functions that give a setting by its number: they load the object with all of them from a global, and give -1 without one.
const SETTING: &str = "8B 0D ?? ?? ?? ?? 85 C9 74 ?? 8B 44 24 04 50 E8 ?? ?? ?? ?? C3 83 C8 FF C3";
/// Gives the entry of a number: 44 bytes for each, in a list whose address is at 4 of the object.
const ITS_ENTRY: &str = "8B 49 04 85 C9 74 10 8B 44 24 04 8D 14 80 8D 04 50 8D 04 81 C2 04 00 33 C0 C2 04 00";
const ENTRY_SIZE: usize = 44;
/// Config, Windows, Shared, Window Type: from 0 to 7.
const WINDOW_TYPE: usize = 18;

fn find_settings(code: &[u8]) -> Option<usize> {
    let ([_], [first, others @ ..]) = (&find(code, ITS_ENTRY)[..], &find(code, SETTING)[..]) else { return None };
    let global = number(code, first + 2)?;
    others.iter().all(|at| number(code, at + 2) == Some(global)).then_some(global)
}

/// Which of its eight looks the game's windows have, from 1. 0 when that is not known. It is read and never called or changed, and
/// counts only if the entry is as we know it: its number, and the smallest and the largest value.
pub fn window_type() -> u8 {
    let look = || {
        let object = win::read(FOUND.get()?.settings?).filter(|p| *p != 0)?;
        let entry = win::read(object.checked_add(4)?).filter(|p| *p != 0)?.checked_add(WINDOW_TYPE * ENTRY_SIZE)?;
        let mut all = [0; ENTRY_SIZE];
        win::read_into(entry, &mut all)?;
        let [key, value, least, most] = [4, 8, 24, 28].map(|at| number(&all, at));
        (key == Some(WINDOW_TYPE) && least == Some(0) && most == Some(7))
            .then_some(value.filter(|n| *n <= 7)? as u8 + 1)
    };
    look().unwrap_or(0)
}

// ---- The characters ----

/// Addresses of the game's globals. `crowd` reads them.
#[derive(Clone, Copy)]
pub struct People {
    /// 16 bits: the player's own index.
    pub me: usize,
    /// `PLACES` pointers to characters, null where nobody is.
    pub table: usize,
    /// A pointer to the object with the player's target.
    pub target: usize,
}

/// The game's compass goes through all characters and leaves out those that it does not show: the player, null, whom its rule
/// refuses, who has a hidden model or no type yet. It then loads the position.
const COMPASS: &str = "0F BF 0D ?? ?? ?? ?? 3B C1 0F 84 ?? ?? ?? ?? 8B 2C 85 ?? ?? ?? ?? 85 ED 89 6C 24 2C 0F 84 ?? ?? ?? ?? \
                       6A 00 8B CD E8 ?? ?? ?? ?? 84 C0 0F 84 ?? ?? ?? ?? 8B 85 A0 00 00 00 85 C0 74 1F 8A 88 B2 00 00 00 84 C9 \
                       0F 88 ?? ?? ?? ?? 85 C0 74 0D F6 80 B3 00 00 00 01 0F 85 ?? ?? ?? ?? 8B 9D D0 01 00 00 85 DB 0F 84 ?? ?? \
                       ?? ?? D9 45 04 D9 45 08 D9 45 0C";
/// Where the loop goes on: the next index, compared with `PLACES`.
const NEXT: [u8; 6] = [0x40, 0x3D, 0x00, 0x09, 0x00, 0x00];
/// How the compass's rule begins: with the character's type.
const RULE: [u8; 12] = [0x8A, 0x81, 0xEE, 0x00, 0x00, 0x00, 0x53, 0x84, 0xC0, 0x56, 0x74, 0x1B];
const _: () = assert!(u32::from_le_bytes([NEXT[2], NEXT[3], NEXT[4], NEXT[5]]) as usize == PLACES);

/// Asks the target object for the character that is the target, and looks at its flags.
const TARGET: &str =
    "8B 0D ?? ?? ?? ?? E8 ?? ?? ?? ?? 8B F8 85 FF 0F 84 ?? ?? ?? ?? 8B 97 28 01 00 00 C1 EA 03 80 E2 01";
/// The function that it calls: gives the pointer at 8.
const ITS_CHARACTER: [u8; 4] = [0x8B, 0x41, 0x08, 0xC3];
/// Whether a sub target is being chosen, at 0x52, and the second entry, at 0x28.
const SUB_TARGET: &str = "56 8B F1 80 7E 52 01 75 ?? 57 8D 7E 28 8B CF E8 ?? ?? ?? ??";
/// The function that it calls: whether an entry is active, at 0x20.
const IS_ACTIVE: [u8; 6] = [0x8A, 0x41, 0x20, 0x84, 0xC0, 0x75];

fn find_people(code: &[u8]) -> Option<People> {
    let goes_to = |distance: usize, start: &[u8]| {
        target(code, distance).and_then(|at| code.get(at..)).is_some_and(|code| code.starts_with(start))
    };
    let [compass] = find(code, COMPASS)[..] else { return None };
    let [with_target] = find(code, TARGET)[..] else { return None };
    let [sub_target] = find(code, SUB_TARGET)[..] else { return None };
    let as_we_know_them = goes_to(compass + 11, &NEXT)
        && goes_to(compass + 39, &RULE)
        && goes_to(with_target + 7, &ITS_CHARACTER)
        && goes_to(sub_target + 16, &IS_ACTIVE);
    as_we_know_them.then_some(People {
        me: number(code, compass + 3)?,
        table: number(code, compass + 18)?,
        target: number(code, with_target + 2)?,
    })
}

/// Where the characters are, once `knows_people` has said that it knows.
pub fn people() -> Option<People> {
    FOUND.get()?.people
}

/// The address of the global with a pointer to the game's compass, if this version of the game has it where we know it.
pub fn compass() -> Option<usize> {
    FOUND.get()?.compass
}
