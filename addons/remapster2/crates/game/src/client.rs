//! What the game itself has to tell us and no launcher does: its Direct3D device (for Windower) and the player's map (for
//! Ashita). Both are found by signatures in its code. Each must lead to exactly one place: after an update of the game a guess
//! could be anything.
use crate::{d3d8::Raw, win};
use std::{ffi::c_void, mem::transmute, sync::OnceLock};

/// The game's code: where it starts, and a copy to search. `None` while the game is not loaded.
fn code() -> Option<(usize, Vec<u8>)> {
    win::code(c"FFXiMain.dll")
}

/// Every place where the code matches; `??` is any byte.
fn find(code: &[u8], signature: &str) -> Vec<usize> {
    let signature: Vec<Option<u8>> = signature.split(' ').map(|b| u8::from_str_radix(b, 16).ok()).collect();
    let same = |w: &[u8]| w.iter().zip(&signature).all(|(b, s)| s.is_none_or(|s| s == *b));
    code.windows(signature.len()).enumerate().filter(|(_, w)| same(w)).map(|(i, _)| i).collect()
}

fn number(code: &[u8], at: usize) -> Option<usize> {
    Some(u32::from_le_bytes(code.get(at..at + 4)?.try_into().ok()?) as usize)
}

/// Where the jump or call goes whose distance is at `at`.
fn target(code: &[u8], at: usize) -> Option<usize> {
    Some((at + 4).wrapping_add(number(code, at)?))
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

// ---- The player's map ----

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

/// Looks for the game's function, once. False when this version of the game does not have it as we know it; `current_map` then
/// always gives `None`.
pub fn find_map_function() -> bool {
    if MAPS.get().is_none()
        && let Some((start, code)) = code()
    {
        MAPS.get_or_init(|| find_maps(start, &code));
    }
    matches!(MAPS.get(), Some(Some(_)))
}
static MAPS: OnceLock<Option<Maps>> = OnceLock::new();

/// The number of the map at a position, the same that Windower's `get_map_data` gives. 0 is a map's number, and also what the
/// game says when there is no floor in reach. `down` is the height as the game keeps it, growing downward.
///
/// # Safety
/// Only on the game's own thread, while the player is in a zone.
pub unsafe fn current_map(east: f32, down: f32, north: f32) -> Option<u8> {
    let maps = (*MAPS.get()?)?;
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
