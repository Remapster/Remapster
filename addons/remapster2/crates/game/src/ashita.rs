//! Ashita v4, interface 4.30, without a C++ part. An object is one pointer to its method table, methods are `thiscall`, and the
//! table follows the order of Ashita.h. The stand-in game checks every number and signature here against that header.
use crate::{
    addon,
    chat::{self, Line},
    client,
    d3d8::Raw,
    guard::{Entry, run},
    hooks,
    parts::Folders,
    report::{self, Launcher},
    win,
};
use rm_core::{
    input::{MouseKind, Source, Turn},
    scan::Job,
    state::{Name, Snapshot, World},
};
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
const LAUNCHER: Launcher = Launcher { name: "Ashita v4", command: "/rmap", folder: "config/remapster2" };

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
/// ILogManager, which writes Ashita's own log. That is what Ashita has for a console.
static LOG: AtomicPtr<c_void> = AtomicPtr::new(null_mut());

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
    pub const PACKETS: usize = 11;
}
/// Places in IMemoryManager.
mod memory {
    pub const ENTITY: usize = 2;
    pub const PARTY: usize = 4;
    pub const PLAYER: usize = 5;
    pub const TARGET: usize = 7;
}
/// Places in IInputManager.
mod input {
    pub const CONTROLLER: usize = 0;
    pub const KEYBOARD: usize = 1;
    pub const MOUSE: usize = 2;
    pub const XINPUT: usize = 3;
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
    // SAFETY: as for the map below.
    let (time, weather) = unsafe { client::sky() };
    let name = call!(party, 15, fn(u32) -> *const c_char, 0); // GetMemberName
    // SAFETY: a name of the game's, which ends with a zero and lives longer than this call.
    let name = if name.is_null() { c"" } else { unsafe { CStr::from_ptr(name) } };
    const CUTSCENE: u32 = 4;
    let status = call!(entity, 87, fn(u32) -> u32, me); // GetStatus
    Some(Snapshot {
        visible: known && status != CUTSCENE,
        fallen: matches!(status, 2 | 3), // the second one while somebody fights them
        zone: call!(party, 24, fn(u32) -> u16, 0), // GetMemberZone
        // SAFETY: this is Present, on the game's own thread, and the player is in the world.
        map: unsafe { client::current_map(east, down, north) },
        at,
        heading,
        menu_open: memory.get(memory::TARGET).is_some_and(|t| call!(t, 29, fn() -> u8) != 0), // GetIsMenuOpen
        me: Name::new(name.to_str().unwrap_or_default()),
        time,
        weather,
        ..Default::default()
    })
}

/// The player's main and sub job, with their levels as they are now.
fn jobs() -> [Job; 2] {
    let player = Object::core().and_then(|c| c.get(core::MEMORY)).and_then(|m| m.get(memory::PLAYER));
    let Some(player) = player else { return Default::default() };
    let number = |slot| call!(player, slot, fn() -> u8);
    // GetMainJob, GetMainJobLevel, GetSubJob, GetSubJobLevel
    [Job { number: number(3), level: number(4) }, Job { number: number(5), level: number(6) }]
}

/// Sends what the player asked for to the server.
fn send_orders() {
    let Some(packets) = Object::core().and_then(|c| c.get(core::PACKETS)) else { return };
    while let Some(order) = addon::order() {
        let mut bytes = order.bytes();
        let (id, length) = (order.id(), bytes.len() as u32);
        call!(packets, 1, fn(u16, u32, *mut u8) -> (), id, length, bytes.as_mut_ptr()); // AddOutgoingPacket
    }
}

fn print_lines() {
    let Some(chat) = Object::core().and_then(|c| c.get(core::CHAT)) else { return };
    while let Some(line) = chat::next() {
        if let Ok(line) = CString::new(format!("[Remapster] {line}")) {
            call!(chat, 2, fn(i32, bool, *const c_char) -> (), 1, false, line.as_ptr()); // Write
        }
    }
    let Some(log) = Object::new(LOG.load(Relaxed)) else { return };
    while let Some(line) = chat::next_of_console() {
        if let Ok(line) = CString::new(line) {
            const ERROR: u32 = 2;
            call!(log, 0, fn(u32, P, P) -> bool, ERROR, NAME.as_ptr().cast(), line.as_ptr().cast()); // Log
        }
    }
}

// ---- Mouse ----

/// The last place of the mouse, x in the low half, both signed. Wheel events carry their place on the desktop, not in the window.
static MOUSE_AT: AtomicU32 = AtomicU32::new(0);

/// The game window's own mouse messages. 1 keeps one from the game.
unsafe extern "system" fn mouse(message: u32, w: usize, l: isize, blocked: bool) -> i32 {
    let used = run(Entry::Mouse, false, || {
        const WHEEL: u32 = 0x20A;
        let kind = match message {
            0x200 => MouseKind::Move { down: w & 1 != 0 }, // MK_LBUTTON
            0x201 | 0x203 => MouseKind::LeftDown,          // the second is a double click's second press
            0x202 => MouseKind::LeftUp,
            0x204 | 0x206 => MouseKind::RightDown,
            0x205 => MouseKind::RightUp,
            WHEEL => MouseKind::Wheel(i32::from((w >> 16) as i16)),
            _ => MouseKind::Other,
        };
        if message != WHEEL {
            MOUSE_AT.store(l as u32, Relaxed);
        }
        // Somebody else keeps this press or turn, so it is not for us either. A release has to reach whoever got the press.
        if blocked && matches!(kind, MouseKind::LeftDown | MouseKind::RightDown | MouseKind::Wheel(_)) {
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

// ---- Keyboard ----
//
// The game gets keys in three ways: messages, a read of the whole keyboard, and a list of what changed since the last one.
// Ashita asks us about each, and a key that is ours has to be kept out of all of them.

/// The chat line is open.
fn typing() -> bool {
    Object::core().and_then(|c| c.get(core::CHAT)).is_some_and(|chat| call!(chat, 19, fn() -> u8) != 0) // IsInputOpen
}

/// The game window's keyboard messages, with the `lParam` of WM_KEYDOWN and WM_KEYUP. 1 keeps one from the game.
unsafe extern "system" fn key_message(_key: usize, l: isize, blocked: bool) -> i32 {
    let used = run(Entry::Keys, false, || {
        let l = l as u32;
        let turn = match (l >> 31, l >> 30 & 1) {
            (1, _) => Turn::Up,
            (_, 0) => Turn::Pressed,
            _ => Turn::Down,
        };
        // DirectInput marks what a full keyboard has twice, such as the right Ctrl, by the highest bit.
        let code = (l >> 16 & 0x7F) as u8 | ((l >> 24 & 1) as u8) << 7;
        // A press that somebody else keeps is not for us either, also when DirectInput tells about it.
        let now = || addon::KeyNow { taken: blocked || typing(), modifiers: win::modifiers_of_message() };
        addon::key(code, turn, Source::Messages, win::milliseconds(), now)
    });
    used.into()
}

/// The game has read the whole keyboard and gets what we leave in it. Ashita has emptied it when somebody else has the keyboard.
unsafe extern "system" fn key_state(_device: P, size: u32, keys: *mut [u8; 256]) -> i32 {
    run(Entry::Keys, (), || {
        if size as usize == size_of::<[u8; 256]>() {
            // SAFETY: the game's own memory for `size` bytes, which Ashita lends us during this call.
            if let Some(keys) = unsafe { keys.as_mut() } {
                addon::keyboard(keys, typing);
            }
        }
    });
    0 // Ashita does not look at it
}

/// DIDEVICEOBJECTDATA of dinput.h: one change of a key or button.
#[repr(C)]
#[derive(Clone, Copy)]
struct Change {
    /// The key's scan code.
    code: u32,
    data: u32,
    /// In milliseconds, as Windows counts them.
    time: u32,
    _rest: [u32; 2],
}

/// The game has read what changed on the keyboard since its last read: `count` changes, of which it gets those we leave.
unsafe extern "system" fn key_changes(
    _: P,
    size: u32,
    list: *mut Change,
    count: *mut u32,
    flags: u32,
    _room: u32,
) -> i32 {
    run(Entry::Keys, (), || {
        const PEEK: u32 = 1; // DIGDD_PEEK: the same changes come again
        if size as usize != size_of::<Change>() || list.is_null() || count.is_null() || flags & PEEK != 0 {
            return;
        }
        // SAFETY: the game's own memory, which Ashita lends us during this call, with that many changes in it.
        let (list, count) = unsafe { (std::slice::from_raw_parts_mut(list, *count as usize), &mut *count) };
        let mut left = 0;
        for n in 0..list.len() {
            let change = list[n];
            let turn = if change.data & 0x80 != 0 { Turn::Down } else { Turn::Up };
            let now = || {
                // A press from long ago has been decided elsewhere. If the game reads this list only now and then, it must not
                // act again.
                let old = win::milliseconds().wrapping_sub(change.time) > 1000;
                // The next change of a modifier says what it was before that. Without one it is as it is now.
                let mut modifiers = win::modifiers_now();
                for (down, codes) in modifiers.iter_mut().zip(addon::MODIFIERS) {
                    if let Some(next) =
                        list[n + 1..].iter().find(|c| codes.iter().any(|code| u32::from(*code) == c.code))
                    {
                        *down = next.data & 0x80 == 0;
                    }
                }
                addon::KeyNow { taken: old || typing(), modifiers }
            };
            let ours = |code| addon::key(code, turn, Source::Keyboard, change.time, now);
            if !u8::try_from(change.code).is_ok_and(ours) {
                list[left] = change;
                left += 1;
            }
        }
        *count = left as u32;
    });
    0 // Ashita does not look at it
}

// ---- Gamepad ----
//
// Ashita tells about each change once, the one that the game is about to get. What is kept from the game stays unseen for it
// until the next change of the same button.

/// A button or stick of an XInput gamepad. 1 keeps the change from the game.
unsafe extern "system" fn xinput(button: *mut u8, state: *mut i16, blocked: bool, _injected: bool) -> i32 {
    const BACK: u8 = 5; // buttons count as the bits of XINPUT_GAMEPAD's wButtons do
    // SAFETY: Ashita lends us both during this call, or gives null.
    let (Some(button), Some(state)) = (unsafe { button.as_ref() }, unsafe { state.as_ref() }) else { return 0 };
    pad(*button == BACK, *state != 0, blocked, Source::XInput)
}

/// A button or stick of any other gamepad, by its place in dinput.h's DIJOYSTATE2. 1 keeps the change from the game.
unsafe extern "system" fn direct_input(place: *mut u32, data: *mut i32, blocked: bool, _injected: bool) -> i32 {
    const BUTTONS: u32 = 48; // where they start, one byte each
    // SAFETY: Ashita lends us both during this call, or gives null.
    let (Some(place), Some(data)) = (unsafe { place.as_ref() }, unsafe { data.as_ref() }) else { return 0 };
    let back = place.checked_sub(BUTTONS).is_some_and(addon::is_pad_back);
    pad(back, *data & 0x80 != 0, blocked, Source::DirectInput)
}

fn pad(back: bool, down: bool, blocked: bool, source: Source) -> i32 {
    // Sticks tell something all the time: they go back at once.
    if !back {
        return 0;
    }
    run(Entry::Pad, false, || addon::pad_back(source, down, blocked)).into()
}

// ---- Which callbacks Ashita has ----

type Mouse = unsafe extern "system" fn(u32, usize, isize, bool) -> i32;
type KeyMessage = unsafe extern "system" fn(usize, isize, bool) -> i32;
type State = unsafe extern "system" fn(P, u32, *mut [u8; 256]) -> i32;
type Changes = unsafe extern "system" fn(P, u32, *mut Change, *mut u32, u32, u32) -> i32;
type DirectInput = unsafe extern "system" fn(*mut u32, *mut i32, bool, bool) -> i32;
type XInput = unsafe extern "system" fn(*mut u8, *mut i16, bool, bool) -> i32;

fn input(device: usize) -> Option<Object> {
    Object::core()?.get(core::INPUT)?.get(device)
}

/// Adds a callback for each device; one that Ashita does not have is left out. Besides the mouse's, they are given by reference,
/// and Ashita passes over those that are null.
fn add_callbacks() {
    let name = NAME.as_ptr();
    if let Some(mice) = input(input::MOUSE) {
        call!(mice, 0, fn(*const c_char, Mouse) -> (), name, mouse);
    }
    if let Some(keyboard) = input(input::KEYBOARD) {
        let (changes, state, message): (Changes, State, KeyMessage) = (key_changes, key_state, key_message);
        call!(keyboard, 4, fn(*const c_char, &Changes, &State, &KeyMessage) -> (), name, &changes, &state, &message);
    }
    if let Some(pads) = input(input::CONTROLLER) {
        let (none, button): (P, DirectInput) = (null(), direct_input);
        call!(pads, 0, fn(*const c_char, &P, &P, &DirectInput) -> (), name, &none, &none, &button);
    }
    if let Some(pads) = input(input::XINPUT) {
        let (none, button): (P, XInput) = (null(), xinput);
        call!(pads, 0, fn(*const c_char, &P, &XInput) -> (), name, &none, &button);
    }
}

/// Takes them out again. Ashita does nothing for a name that it does not know, so it does not matter which were added.
fn remove_callbacks() {
    for (device, remove) in [(input::MOUSE, 1), (input::KEYBOARD, 5), (input::CONTROLLER, 1), (input::XINPUT, 1)] {
        if let Some(device) = input(device) {
            call!(device, remove, fn(*const c_char) -> (), NAME.as_ptr());
        }
    }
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
method!(link() -> *const c_char { c"https://github.com/Remapster/downloads".as_ptr() });
method!(version() -> f64 {
    // Ashita shows a number: 0.1.2 is 0.1.
    const TEXT: &str = concat!(env!("CARGO_PKG_VERSION_MAJOR"), ".", env!("CARGO_PKG_VERSION_MINOR"));
    TEXT.parse().unwrap_or(0.0)
});
method!(interface_version() -> f64 { INTERFACE });
method!(priority() -> i32 { 0 });
method!(flags() -> u32 { 1 << 0 | 1 << 2 | 1 << 3 }); // UseCommands, UsePackets, UseDirect3D
method!(initialize(ashita: This, log: This, _id: u32) -> bool {
    CORE.store(ashita, Relaxed);
    LOG.store(log, Relaxed);
    true
});
// The unload. Switches off and nothing more; our hook on Present, which stays, frees the textures.
method!(release() {
    run(Entry::Stop, (), addon::turn_off);
    run(Entry::Stop, (), remove_callbacks);
    CORE.store(null_mut(), Relaxed);
    LOG.store(null_mut(), Relaxed);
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
method!(packet_in(id: u16, size: u32, data: P, _d: P, _e: u32, _f: P, _g: bool, _blocked: bool) -> bool {
    hear(false, id, size, data)
});
method!(packet_out(id: u16, size: u32, data: P, _d: P, _e: u32, _f: P, _g: bool, blocked: bool) -> bool {
    // One that somebody else keeps never gets to the server.
    !blocked && hear(true, id, size, data)
});

/// False: the packet goes on as it is.
fn hear(sent: bool, id: u16, size: u32, data: P) -> bool {
    run(Entry::Packets, (), || {
        if !data.is_null() {
            // SAFETY: Ashita lends us that many bytes during this call.
            let data = unsafe { std::slice::from_raw_parts(data.cast::<u8>(), size as usize) };
            addon::packet(sent, id, data, jobs);
        }
    });
    false
}
method!(direct3d_initialize(d: Raw) -> bool {
    run(Entry::Start, (), || {
        if d.is_null() {
            return;
        }
        DEVICE.store(d, Relaxed);
        // SAFETY: Ashita gives the game's device, which lives until the game closes.
        match unsafe { hooks::install(d, hooks::Set::WhatAshitaLacks) } {
            Ok(()) => addon::start(),
            Err(why) => report::cannot(Line::Launcher, why),
        }
        if !client::knows_maps() {
            Line::Launcher.say("The map cannot tell which map you are on: it does not know this version of the game.");
        }
        if !client::knows_sky() {
            Line::Launcher.say("The map knows neither the time nor the weather in this version of the game.");
        }
        addon::look_for_people();
    });
    run(Entry::Start, (), add_callbacks);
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
    run(Entry::Packets, (), send_orders);
    run(Entry::Chat, (), print_lines);
});
method!(render_state(_state: u32, _value: P) -> bool { false });
method!(draw_primitive(_a: u32, _b: u32, _c: u32) -> bool { before_draw() });
method!(draw_indexed(_a: u32, _b: u32, _c: u32, _d: u32, _e: u32) -> bool { before_draw() });
method!(draw_up(kind: u32, count: u32, vertices: P, stride: u32) -> bool {
    // SAFETY: Ashita passes on the game's own arguments. True: Ashita leaves the call out.
    unsafe { hooks::before_draw_up(DEVICE.load(Relaxed), kind, count, vertices, stride) }
});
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
    packet_in as P,
    packet_out as P,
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
        // What players change is where Ashita has the settings of all addons, which an update of ours does not touch.
        let settings = win::own_folder().unwrap_or_default().join("../config/remapster2");
        addon::load(Folders { maps: folder.join("maps"), themes: settings.join("themes"), settings }, LAUNCHER);
        addon::has_pads();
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
