//! Ashita v4, interface 4.30, without a C++ part. An object is one pointer to its method table, methods are `thiscall`, and the
//! table follows the order of Ashita.h. The stand-in game checks every number and signature here against that header.
use crate::{
    addon,
    chat::{self, Line},
    client,
    d3d8::Raw,
    guard::{Entry, run},
    hooks,
    parts::{Folders, MouseKind},
    win,
};
use rm_core::state::{Snapshot, World};
use std::{
    ffi::{CStr, CString, c_char, c_void},
    mem::transmute,
    ptr::{null, null_mut},
    sync::atomic::{AtomicPtr, AtomicU32, Ordering::Relaxed},
};

type This = *mut c_void;
type P = *const c_void;

/// Ashita asks for exactly the interface it has.
const INTERFACE: f64 = 4.30;
const NAME: &CStr = c"remapster2";

// ---- Ashita's objects ----

/// An object of Ashita's, never null.
#[derive(Clone, Copy)]
struct Object(This);

/// Calls a method by its place in the class. `$slot` and the signature are those of Ashita.h.
macro_rules! call {
    ($object:expr, $slot:expr, fn($($t:ty),*) -> $r:ty $(, $a:expr)*) => {{
        let Object(this) = $object;
        // SAFETY: `Object` is only made from what Ashita gave us or from what its methods returned, and those objects live as
        // long as Ashita does. The place and the signature are checked against Ashita.h by the stand-in game.
        unsafe {
            let f: unsafe extern "thiscall" fn(This $(, $t)*) -> $r = transmute(*(*this.cast::<*const P>()).add($slot));
            f(this $(, $a)*)
        }
    }};
}

static CORE: AtomicPtr<c_void> = AtomicPtr::new(null_mut());

impl Object {
    fn new(this: This) -> Option<Object> {
        (!this.is_null()).then_some(Object(this))
    }

    /// Ashita itself, while the plugin is loaded.
    fn core() -> Option<Object> {
        Object::new(CORE.load(Relaxed))
    }

    /// The object that a method without arguments returns.
    fn get(self, slot: usize) -> Option<Object> {
        Object::new(call!(self, slot, fn() -> This))
    }
}

/// Places in IAshitaCore.
mod core {
    pub const PROPERTIES: usize = 3;
    pub const CHAT: usize = 4;
    pub const INPUT: usize = 8;
    pub const MEMORY: usize = 9;
}
/// Places in IMemoryManager.
mod memory {
    pub const ENTITY: usize = 2;
    pub const PARTY: usize = 4;
    pub const PLAYER: usize = 5;
}

fn state() -> Option<Snapshot> {
    let memory = Object::core()?.get(core::MEMORY)?;
    let (entity, party, player) =
        (memory.get(memory::ENTITY)?, memory.get(memory::PARTY)?, memory.get(memory::PLAYER)?);
    let me = call!(party, 17, fn(u32) -> u32, 0); // GetMemberTargetIndex
    let logged_in = call!(player, 81, fn() -> u8) == 2; // GetLoginStatus
    let zoning = call!(player, 52, fn() -> u32) != 0; // GetIsZoning
    // GetActorPointer: whether the player is in the world.
    if me == 0 || !logged_in || zoning || call!(entity, 32, fn(u32) -> usize, me) == 0 {
        return None;
    }
    let number = |slot| call!(entity, slot, fn(u32) -> f32, me);
    // GetLocalPositionX, Y, Z: Ashita's y is north, and its z is the height and grows downward. GetLocalPositionYaw: 0 is east
    // and grows clockwise.
    let (east, down, north) = (number(2), number(3), number(4));
    let at = World { east, north, height: -down };
    let heading = number(7) + std::f32::consts::FRAC_PI_2;
    let known = [at.east, at.north, at.height, heading].iter().all(|n| n.is_finite());
    const CUTSCENE: u32 = 4;
    Some(Snapshot {
        visible: known && call!(entity, 87, fn(u32) -> u32, me) != CUTSCENE, // GetStatus
        zone: call!(party, 24, fn(u32) -> u16, 0),                           // GetMemberZone
        // SAFETY: this is Present, on the game's own thread, and the player is in the world.
        map: unsafe { client::current_map(east, down, north) },
        at,
        heading,
        ..Default::default()
    })
}

fn print_lines() {
    let Some(chat) = Object::core().and_then(|c| c.get(core::CHAT)) else { return };
    while let Some(line) = chat::next() {
        if let Ok(line) = CString::new(format!("[Remapster] {line}")) {
            call!(chat, 2, fn(i32, bool, *const c_char) -> (), 1, false, line.as_ptr()); // Write
        }
    }
}

// ---- Mouse ----

fn mouse_input() -> Option<Object> {
    Object::core()?.get(core::INPUT)?.get(2) // GetMouse
}

/// The last place of the mouse, x in the low half, both signed. Wheel events carry their place on the desktop, not in the window.
static MOUSE_AT: AtomicU32 = AtomicU32::new(0);

/// The game window's own mouse messages. 1 keeps one from the game.
unsafe extern "system" fn mouse(message: u32, w: usize, l: isize, blocked: bool) -> i32 {
    let used = run(Entry::Mouse, false, || {
        const WHEEL: u32 = 0x20A;
        let kind = match message {
            0x200 => MouseKind::Move,
            0x201 | 0x203 => MouseKind::LeftDown, // the second is a double click's second press
            0x202 => MouseKind::LeftUp,
            WHEEL => MouseKind::Wheel(i32::from((w >> 16) as i16)),
            _ => MouseKind::Other,
        };
        if message != WHEEL {
            MOUSE_AT.store(l as u32, Relaxed);
        }
        // Somebody else keeps this press or turn, so it is not for us either. A release has to reach whoever got the press.
        if blocked && matches!(kind, MouseKind::LeftDown | MouseKind::Wheel(_)) {
            return false;
        }
        let window = Object::core().and_then(|c| c.get(core::PROPERTIES)).map(|p| call!(p, 16, fn() -> This)); // GetFinalFantasyHwnd
        let Some([width, height]) = window.and_then(win::client_size) else { return false };
        let at = MOUSE_AT.load(Relaxed);
        let (x, y) = (f32::from(at as i16), f32::from((at >> 16) as i16));
        addon::mouse([x / width, y / height], kind)
    });
    used.into()
}

// ---- The plugin, in the order of IPluginBase ----

/// The game's device, from Ashita.
static DEVICE: AtomicPtr<c_void> = AtomicPtr::new(null_mut());

macro_rules! method {
    ($name:ident($($a:ident: $t:ty),*) $(-> $r:ty)? $body:block) => {
        unsafe extern "thiscall" fn $name(_: This $(, $a: $t)*) $(-> $r)? $body
    };
}

method!(name() -> *const c_char { NAME.as_ptr() });
method!(author() -> *const c_char { c"Akaden".as_ptr() });
method!(description() -> *const c_char { c"Maps, drawn from vectors.".as_ptr() });
method!(link() -> *const c_char { c"https://github.com/AkadenTK/Remapster".as_ptr() });
method!(version() -> f64 {
    // Ashita shows a number: 0.1.2 is 0.1.
    const TEXT: &str = concat!(env!("CARGO_PKG_VERSION_MAJOR"), ".", env!("CARGO_PKG_VERSION_MINOR"));
    TEXT.parse().unwrap_or(0.0)
});
method!(interface_version() -> f64 { INTERFACE });
method!(priority() -> i32 { 0 });
method!(flags() -> u32 { 1 << 0 | 1 << 3 }); // UseCommands, UseDirect3D
method!(initialize(ashita: This, _log: P, _id: u32) -> bool {
    CORE.store(ashita, Relaxed);
    true
});
// The unload. Switches off and nothing more; our hook on Present, which stays, frees the textures.
method!(release() {
    run(Entry::Stop, (), addon::turn_off);
    run(Entry::Mouse, (), || {
        if let Some(mouse) = mouse_input() {
            call!(mouse, 1, fn(*const c_char) -> (), NAME.as_ptr()); // RemoveCallback
        }
    });
    CORE.store(null_mut(), Relaxed);
});
method!(event(_name: P, _data: P, _size: u32) {});
method!(command(_mode: i32, line: *const c_char, _injected: bool) -> bool {
    run(Entry::Command, false, || {
        if line.is_null() {
            return false;
        }
        // SAFETY: Ashita gives a C string that lives during this call.
        let line = unsafe { CStr::from_ptr(line) }.to_string_lossy();
        let (name, rest) = line.split_once(' ').unwrap_or((&line, ""));
        let ours = name.eq_ignore_ascii_case("/rmap");
        if ours {
            addon::command(rest);
        }
        ours
    })
});
method!(text_in(_a: i32, _b: bool, _c: P, _d: P, _e: P, _f: P, _g: bool, _h: bool) -> bool { false });
method!(text_out(_a: i32, _b: P, _c: P, _d: P, _e: bool, _f: bool) -> bool { false });
method!(packet(_a: u16, _b: u32, _c: P, _d: P, _e: u32, _f: P, _g: bool, _h: bool) -> bool { false });
method!(direct3d_initialize(d: Raw) -> bool {
    run(Entry::Start, (), || {
        if d.is_null() {
            return;
        }
        DEVICE.store(d, Relaxed);
        // SAFETY: Ashita gives the game's device, which lives until the game closes.
        match unsafe { hooks::install(d, hooks::Set::WhatAshitaLacks) } {
            Ok(()) => addon::start(),
            Err(why) => Line::Launcher.say(why),
        }
        if !client::find_map_function() {
            Line::Launcher.say("The map cannot tell which map you are on: it does not know this version of the game.");
        }
    });
    run(Entry::Mouse, (), || {
        if let Some(input) = mouse_input() {
            type Callback = unsafe extern "system" fn(u32, usize, isize, bool) -> i32;
            call!(input, 0, fn(*const c_char, Callback) -> (), NAME.as_ptr(), mouse); // AddCallback
        }
    });
    true // also when the map is off, so that chat can say why
});
method!(begin_scene(_back_buffer: bool) {});
method!(end_scene(back_buffer: bool) {
    if back_buffer {
        hooks::end_of_scene(DEVICE.load(Relaxed));
    }
});
method!(present(_a: P, _b: P, _c: P, _d: P) {
    run(Entry::State, (), || addon::state(state().unwrap_or_default()));
    run(Entry::Chat, (), print_lines);
});
method!(render_state(_state: u32, _value: P) -> bool { false });
method!(draw_primitive(_a: u32, _b: u32, _c: u32) -> bool { before_draw() });
method!(draw_indexed(_a: u32, _b: u32, _c: u32, _d: u32, _e: u32) -> bool { before_draw() });
method!(draw_up(_a: u32, _b: u32, _c: P, _d: u32) -> bool { before_draw() });
method!(draw_indexed_up(_a: u32, _b: u32, _c: u32, _d: u32, _e: P, _f: u32, _g: P, _h: u32) -> bool { before_draw() });

/// False: the game's own call goes on.
fn before_draw() -> bool {
    hooks::before_draw(DEVICE.load(Relaxed));
    false
}

// The object is a static: nothing to free.
method!(destructor(_flags: u32) -> This { null_mut() });

struct Table(#[expect(dead_code, reason = "Ashita reads it")] [P; 26]);
// SAFETY: pointers to functions, which never change.
unsafe impl Sync for Table {}
static TABLE: Table = Table([
    name as P,
    author as P,
    description as P,
    link as P,
    version as P,
    interface_version as P,
    priority as P,
    flags as P,
    initialize as P,
    release as P,
    event as P,
    command as P,
    text_in as P,
    text_out as P,
    packet as P,
    packet as P,
    direct3d_initialize as P,
    begin_scene as P,
    end_scene as P,
    present as P,
    render_state as P,
    draw_primitive as P,
    draw_indexed as P,
    draw_up as P,
    draw_indexed_up as P,
    destructor as P,
]);
/// The plugin object: one pointer to its table.
static PLUGIN: &Table = &TABLE;

/// Loads the plugin, and once more after every unload: the DLL stays.
#[unsafe(no_mangle)]
extern "system" fn expCreatePlugin(_arguments: *const c_char) -> P {
    let ready = run(Entry::Load, false, || {
        // The DLL is in Ashita's `plugins`, everything else in `resources/remapster2`.
        let folder = win::own_folder().unwrap_or_default().join("../resources/remapster2");
        addon::load(Folders { maps: folder.join("maps"), data: folder.join("data") });
        true
    });
    if ready { (&raw const PLUGIN).cast() } else { null() }
}
#[unsafe(no_mangle)]
extern "system" fn expDestroyPlugin(_plugin: This) {}
#[unsafe(no_mangle)]
extern "system" fn expGetInterfaceVersion() -> f64 {
    INTERFACE
}
