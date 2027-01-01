//! Our functions in the method table of the game's device. Once in, they stay until the game closes: another addon may have
//! hooked the same place after us and still call ours. Each does its part behind the guard, and the game's own call always
//! goes through, also when the map is off. Only the call that draws the game's cursor may wait, see `before_draw_up`.
use crate::{
    addon,
    cursor::{Corner, Quad, is_cursor},
    d3d8::{Device, Raw, STRIP, Staging, slot},
    guard::{Entry, run},
    win,
};
use std::{
    ffi::c_void,
    mem::transmute,
    ptr::null_mut,
    sync::{
        Mutex, OnceLock,
        atomic::{AtomicPtr, AtomicU32, AtomicUsize, Ordering::Relaxed, Ordering::SeqCst},
    },
};

/// The game's device: a launcher's own, with Direct3D's behind it.
static DEVICE: AtomicPtr<c_void> = AtomicPtr::new(null_mut());
/// The device behind it.
static BEHIND: AtomicPtr<c_void> = AtomicPtr::new(null_mut());

type P = *const c_void;

/// Runs our part, if this is the game's device. Other devices of the same kind share its method table.
fn ours(entry: Entry, d: Raw, f: impl FnOnce(Device)) {
    if !d.is_null() && d == DEVICE.load(Relaxed) {
        // SAFETY: the game is calling a method of this device, or of the one behind it, right now, on the thread that draws.
        run(entry, (), || f(unsafe { Device::from_raw(d) }));
    }
}

/// Draw calls since the game switched to the back buffer; `NO_SWITCH` when it has not in this frame, or when the map has had
/// its turn.
static DRAWS: AtomicU32 = AtomicU32::new(NO_SWITCH);
const NO_SWITCH: u32 = u32::MAX;

/// The game's interface starts at the second draw call after the switch: the first one copies the world to the back buffer.
/// Drawing right before it puts the map over the world and under the menus. This runs for every draw call of the game.
pub fn before_draw(d: Raw) {
    match DRAWS.load(Relaxed) {
        NO_SWITCH => {}
        0 => DRAWS.store(1, Relaxed),
        _ => {
            DRAWS.store(NO_SWITCH, Relaxed);
            ours(Entry::Draw, d, |d| addon::draw(d, addon::Place::UnderMenus));
        }
    }
}

/// Windower's interface scale draws the interface to a picture of its own. So the game leaves the back buffer right after the
/// world came there, and this is the last moment under the menus.
fn before_switch(d: Raw) {
    if DRAWS.swap(NO_SWITCH, Relaxed) == 1 {
        ours(Entry::Draw, d, |d| addon::draw(d, addon::Place::UnderMenus));
    }
}

/// `before_draw` for a call of `DrawPrimitiveUP`. True: the call must not go on. It would draw the game's mouse cursor, which comes
/// after ours. In a frame without a cursor, as with "hardware mouse" or while the camera turns, nothing waits.
///
/// # Safety
/// The arguments are those that the game gave.
pub unsafe fn before_draw_up(d: Raw, kind: u32, count: u32, vertices: P, stride: u32) -> bool {
    before_draw(d);
    if (kind, count, stride as usize) != (STRIP, 2, size_of::<Corner>()) || vertices.is_null() {
        return false;
    }
    // SAFETY: a strip of two triangles has four vertices of `stride` bytes, and the game may have them at any address.
    let quad = unsafe { vertices.cast::<Quad>().read_unaligned() };
    let mut kept = false;
    if is_cursor(&quad) {
        ours(Entry::Draw, d, |d| kept = addon::keep_cursor(d, &quad));
    }
    kept
}

/// The end of a scene on the back buffer: the map's turn if it is on top, or if the place under the menus did not come up.
pub fn end_of_scene(d: Raw) {
    ours(Entry::EndScene, d, |d| addon::draw(d, addon::Place::EndOfScene));
}

macro_rules! hook {
    ($name:ident, $slot:expr, |$d:ident $(, $a:ident: $t:ty)*| $before:expr $(, then $after:expr)?) => {
        mod $name {
            use super::*;
            pub const SLOT: usize = $slot;
            pub static GAMES: AtomicUsize = AtomicUsize::new(0);
            pub unsafe extern "system" fn hook($d: Raw $(, $a: $t)*) -> i32 {
                $before;
                // SAFETY: `GAMES` was set before this function went into the table: the method that was in this place, with
                // the signature of d3d8.h. It gets the arguments that the game gave.
                let hr = unsafe {
                    let f: unsafe extern "system" fn(Raw $(, $t)*) -> i32 = transmute(GAMES.load(Relaxed));
                    f($d $(, $a)*)
                };
                $(if hr >= 0 { $after })?
                hr
            }
        }
    };
}

hook!(reset, slot::RESET, |d, p: Raw| ours(Entry::Reset, d, addon::before_reset));
// Ashita resets the device behind its own directly. Windower goes through both tables, and the second time finds nothing to do.
hook!(reset_behind, slot::RESET, |d, p: Raw| if d == BEHIND.load(Relaxed) {
    ours(Entry::Reset, DEVICE.load(Relaxed), addon::before_reset)
});
hook!(present, slot::PRESENT, |d, a: P, b: P, w: P, r: P| {
    DRAWS.store(NO_SWITCH, Relaxed);
    ours(Entry::Present, d, addon::present)
});
hook!(set_render_target, slot::SET_RENDER_TARGET, |d, s: Raw, z: Raw| before_switch(d), then
    ours(Entry::SetRenderTarget, d, |d| DRAWS.store(if d.on_back_buffer() { 0 } else { NO_SWITCH }, Relaxed)));
hook!(end_scene, slot::END_SCENE, |d| ours(Entry::EndScene, d, |d| {
    // The game ends other scenes on textures.
    if d.on_back_buffer() {
        addon::draw(d, addon::Place::EndOfScene)
    }
}));
hook!(draw_primitive, slot::DRAW_PRIMITIVE, |d, t: u32, s: u32, n: u32| before_draw(d));
hook!(draw_indexed, slot::DRAW_INDEXED, |d, t: u32, a: u32, b: u32, c: u32, n: u32| before_draw(d));
hook!(draw_up, slot::DRAW_UP, |d, t: u32, n: u32, v: P, s: u32| {
    // SAFETY: the game's own arguments.
    if unsafe { before_draw_up(d, t, n, v, s) } {
        return 0;
    }
});
hook!(draw_indexed_up, slot::DRAW_INDEXED_UP, |d, t: u32, a: u32, b: u32, n: u32, i: P, f: u32, v: P, s: u32| {
    before_draw(d)
});

/// Which hooks a launcher needs.
#[derive(Clone, Copy, PartialEq)]
pub enum Set {
    /// Windower tells an addon nothing about drawing.
    All,
    /// Ashita tells a plugin about draw calls, scenes and Present, but not about resets and changes of the render target. And
    /// it tells nothing more once the plugin is unloaded, when our textures still have to go: so Present is hooked too.
    WhatAshitaLacks,
}

type Hook = (usize, &'static AtomicUsize, usize);
macro_rules! hooks {
    ($($name:ident),*) => { [$(($name::SLOT, &$name::GAMES, $name::hook as *const () as usize)),*] };
}

/// Hooks a method table and gives back its address.
///
/// # Safety
/// `d` is an IDirect3DDevice8 that lives until the game closes, and none of these hooks is in a table yet.
unsafe fn hook(d: Raw, hooks: &[Hook]) -> Result<usize, &'static str> {
    // SAFETY: a COM object starts with the pointer to its method table.
    let table = unsafe { *d.cast::<usize>() };
    let place = |slot: usize| (table as *mut usize).wrapping_add(slot);
    for (slot, games, _) in hooks {
        // SAFETY: the table of an IDirect3DDevice8 has 97 places, and every slot is below that.
        games.store(unsafe { place(*slot).read_volatile() }, SeqCst);
    }
    for (slot, _, hook) in hooks {
        // SAFETY: as above, and `hook` has the signature of the method it replaces. The game may be calling through the table on
        // another thread: it finds the old or the new function, as an aligned write is never seen half.
        unsafe { win::write_protected(place(*slot), *hook) }
            .map_err(|()| "The map could not hook Direct3D. Restart the game to try again.")?;
    }
    Ok(table)
}

const OTHER_DEVICE: &str = "The map is off: the game's Direct3D device has changed. Restart the game to use it.";

/// The table that `install` hooked. The hooks go in once; later calls only check that the game still uses that table.
static TABLE: OnceLock<Result<usize, &str>> = OnceLock::new();
/// The same for `watch_behind`.
static TABLE_BEHIND: OnceLock<Result<usize, &str>> = OnceLock::new();

/// Hooks the game's device.
///
/// # Safety
/// `d` is the game's IDirect3DDevice8, and it lives until the game closes.
pub unsafe fn install(d: Raw, set: Set) -> Result<(), &'static str> {
    // SAFETY: the caller's promise.
    let result = unsafe { try_install(d, set) };
    if let Some(mut installed) = addon::own(&INSTALLED) {
        *installed = result;
    }
    result
}

/// How the last `install` went. Without the hooks a session would never draw, and say nothing.
pub fn installed() -> Result<(), &'static str> {
    addon::own(&INSTALLED).map_or(Ok(()), |i| *i)
}
static INSTALLED: Mutex<Result<(), &str>> = Mutex::new(Err("The map starts as soon as the game draws."));

/// # Safety
/// As `install`.
unsafe fn try_install(d: Raw, set: Set) -> Result<(), &'static str> {
    let all: [Hook; 8] =
        hooks!(reset, present, set_render_target, end_scene, draw_primitive, draw_indexed, draw_up, draw_indexed_up);
    let hooks = if set == Set::All { &all[..] } else { &all[..3] };
    // SAFETY: the caller's promise; `TABLE` lets this happen once.
    let table = (*TABLE.get_or_init(|| unsafe { hook(d, hooks) }))?;
    // SAFETY: a COM object starts with the pointer to its method table.
    if unsafe { *d.cast::<usize>() } != table {
        return Err(OTHER_DEVICE);
    }
    DEVICE.store(d, SeqCst);
    Ok(())
}

/// Watches for resets of the device behind the game's, which made this texture. On the drawing thread, before anything of ours
/// is left on the device.
pub fn watch_behind(texture: &Staging) -> Result<(), &'static str> {
    let d = texture.device().map_err(|_| OTHER_DEVICE)?;
    // SAFETY: a COM object starts with the pointer to its method table, and the texture keeps its device alive.
    let table = unsafe { *d.cast::<usize>() };
    if TABLE.get() != Some(&Ok(table)) {
        // SAFETY: Direct3D's device lives as long as the game's, which is in front of it; `TABLE_BEHIND` lets this happen once.
        let hooked = (*TABLE_BEHIND.get_or_init(|| unsafe { hook(d, &hooks!(reset_behind)) }))?;
        if hooked != table {
            return Err(OTHER_DEVICE);
        }
    }
    BEHIND.store(d, SeqCst);
    Ok(())
}

/// On how many devices a reset is seen: two when a launcher's own device stands in front of Direct3D's, else one.
pub fn watched() -> usize {
    let (d, behind) = (DEVICE.load(Relaxed), BEHIND.load(Relaxed));
    usize::from(!d.is_null()) + usize::from(!behind.is_null() && behind != d)
}
