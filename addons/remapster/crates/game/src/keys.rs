//! Keeps the keyboard from the game, the launcher and other addons while a name is typed, and reads the text.
//!
//! Neither launcher does that for us: Windower keeps only single keys, those that are bound, and Ashita asks our callback after
//! it has looked for its own binds. So a hook on the messages of the game's window takes each key there, and two functions in the
//! method table of DirectInput's keyboard empty what everybody else reads. The hook is only there around the time when somebody
//! types. The other two stay until the game closes, as another addon may have hooked the same place after us, and do nothing.
//!
//! Whatever goes wrong here, the game gets its keys back: `typing` is only true while the drawing thread says so again and again,
//! for a session that runs.
use crate::{
    addon, clipboard,
    guard::{Entry, run},
    win,
};
use rm_core::input::{Capture, Teller, Turn, Typed};
use std::{
    ffi::c_void,
    mem::transmute,
    ptr::null_mut,
    sync::{
        Mutex, OnceLock,
        atomic::{AtomicBool, AtomicU32, AtomicUsize, Ordering::Relaxed, Ordering::SeqCst},
    },
};
use windows_sys::{
    Win32::{
        Foundation::HWND,
        System::LibraryLoader::GetModuleHandleW,
        UI::{Input::KeyboardAndMouse::*, WindowsAndMessaging::*},
    },
    core::GUID,
};

type P = *mut c_void;

/// The session in which a name is typed, 0 for none, and when the drawing thread last said so.
static SESSION: AtomicU32 = AtomicU32::new(0);
static SAID: AtomicU32 = AtomicU32::new(0);
/// The hook is set: a name is typed, or was a moment ago.
static ACTIVE: AtomicBool = AtomicBool::new(false);
static KEYS: Mutex<Keys> = Mutex::new(Keys {
    capture: None,
    devices: [0; 7],
    hook: 0,
    turn: 0,
    typed: Vec::new(),
    pasted: None,
    known: false,
    modifiers: [[false; 2]; 3],
    locks: [false; 2],
});

struct Keys {
    /// Only while the hook is there.
    capture: Option<Capture>,
    /// Those that have read the keyboard meanwhile, by their addresses. Usually the game has one and the launcher another.
    devices: [usize; 7],
    /// 0 for none.
    hook: usize,
    /// Counts the times that somebody began to type.
    turn: u32,
    typed: Vec<Typed>,
    /// A text of the clipboard, and the turn that it was asked for in.
    pasted: Option<(u32, String)>,
    /// The next two are true. Another window may have got some of the keys.
    known: bool,
    /// Ctrl, Alt and Shift, left and right. Counted here: Windows only knows how they are now, and somebody who types fast has let
    /// go of Shift by the time that the game looks at its messages.
    modifiers: [[bool; 2]; 3],
    /// Caps Lock and Num Lock are on.
    locks: [bool; 2],
}

/// So long after the last frame a name is still typed. Longer than the game usually stands still, for example to load something, as
/// it reads the keys of that time afterwards.
const STILL: u32 = 3000;

/// Every key is ours now.
fn typing() -> bool {
    let session = SESSION.load(Relaxed);
    session != 0 && addon::is_live(session) && win::milliseconds().wrapping_sub(SAID.load(Relaxed)) < STILL
}

/// Once per frame of the drawing thread: whether a name is typed in this session. An error means that the keys would also reach the
/// game.
pub fn focus(types: bool, session: u32, window: HWND) -> Result<(), &'static str> {
    if !types {
        SESSION.store(0, Relaxed);
        return Ok(());
    }
    let begins = !typing();
    SAID.store(win::milliseconds(), Relaxed);
    SESSION.store(session, Relaxed);
    let Some(mut keys) = addon::own(&KEYS) else { return Ok(()) };
    // SAFETY: takes nothing.
    keys.known &= !begins && unsafe { GetForegroundWindow() } == window;
    let result = if begins { keys.begin(window) } else { Ok(()) };
    if result.is_err() {
        SESSION.store(0, Relaxed);
    }
    result
}

/// What was typed since the last frame, for `core`.
pub fn read(mut typed: impl FnMut(Typed), pasted: impl FnOnce(&str)) {
    if !ACTIVE.load(Relaxed) {
        return;
    }
    let Some(mut keys) = addon::own(&KEYS) else { return };
    let turn = keys.turn;
    for key in std::mem::take(&mut keys.typed) {
        if key == Typed::Paste {
            clipboard::paste(move |text| {
                // Never held for long, and never by a thread that waits for this one.
                KEYS.lock().unwrap_or_else(|e| e.into_inner()).pasted = Some((turn, text));
            });
        } else {
            typed(key);
        }
    }
    if let Some((_, text)) = keys.pasted.take().filter(|(of, _)| *of == turn) {
        pasted(&text);
    }
}

/// At the end of each of the game's frames, also when the map is off: takes the hook away once nobody needs it.
pub fn tidy() {
    // The game may read a short press later than the window hears of it.
    const LATE: u32 = 500;
    if !ACTIVE.load(Relaxed) || typing() || win::milliseconds().wrapping_sub(SAID.load(Relaxed)) < LATE {
        return;
    }
    let Some(mut keys) = addon::own(&KEYS) else { return };
    if keys.capture.as_mut().is_some_and(|c| c.holds(is_down)) {
        return;
    }
    ACTIVE.store(false, SeqCst);
    keys.typed.clear();
    (keys.capture, keys.devices) = (None, [0; 7]);
    let hook = std::mem::take(&mut keys.hook);
    if hook != 0 {
        // SAFETY: our own hook, which nobody else takes away.
        unsafe { UnhookWindowsHookEx(hook as HHOOK) };
    }
}

impl Keys {
    fn begin(&mut self, window: HWND) -> Result<(), &'static str> {
        const FAILED: &str = "A pin's name cannot be typed: the map could not keep the keys from the game.";
        patch().map_err(|()| FAILED)?;
        self.turn += 1;
        self.typed.clear();
        let capture = self.capture.get_or_insert_default();
        let time = win::milliseconds();
        (0..=255).filter(|code| is_down(*code)).for_each(|code| capture.held(code, time));
        if self.hook == 0 {
            // SAFETY: the function stays, as the DLL does. A window that is gone has no thread, and then this is not done, or
            // every program on the computer would be meant.
            let hook = unsafe {
                match GetWindowThreadProcessId(window, null_mut()) {
                    0 => null_mut(),
                    thread => SetWindowsHookExW(WH_KEYBOARD, Some(message), null_mut(), thread),
                }
            };
            if hook.is_null() {
                return Err(FAILED);
            }
            self.hook = hook as usize;
        }
        ACTIVE.store(true, SeqCst);
        Ok(())
    }

    /// A key message of the game's window. True when nobody else must get it.
    fn message(&mut self, key: VIRTUAL_KEY, l: u32) -> bool {
        let turn = match (l >> 31, l >> 30 & 1) {
            (1, _) => Turn::Up,
            (_, 0) => Turn::Pressed,
            _ => Turn::Down,
        };
        let code = (l >> 16 & 0x7F) as u8 | ((l >> 24 & 1) as u8) << 7;
        if !std::mem::replace(&mut self.known, true) {
            // SAFETY: both take any key code.
            unsafe {
                self.modifiers = addon::MODIFIERS.map(|codes| codes.map(is_down));
                self.locks = [VK_CAPITAL, VK_NUMLOCK].map(|key| GetKeyState(key.into()) & 1 != 0);
            }
        }
        for (down, codes) in self.modifiers.iter_mut().zip(addon::MODIFIERS) {
            if let Some(n) = codes.iter().position(|c| *c == code) {
                down[n] = turn != Turn::Up;
            }
        }
        for (on, lock) in self.locks.iter_mut().zip([VK_CAPITAL, VK_NUMLOCK]) {
            *on ^= key == lock && turn == Turn::Pressed;
        }
        let [ctrl, alt, _] = self.modifiers.map(|[left, right]| left || right);
        // What is Windows' own: its menu, a picture of the screen, the keys for sound, and Alt with F4 or Enter.
        if matches!(key, VK_LWIN | VK_RWIN | VK_SNAPSHOT | VK_BROWSER_BACK..=VK_LAUNCH_APP2)
            || (alt && !ctrl && matches!(key, VK_F4 | VK_RETURN))
        {
            return false;
        }
        let types = typing();
        let used =
            self.capture.as_mut().is_some_and(|c| c.event(types, code, turn, Teller::WINDOW, win::milliseconds()));
        if used && types && turn != Turn::Up {
            self.text(key, l >> 16 & 0x1FF);
        }
        used
    }

    /// Whether nobody else must get this, which a device tells about.
    fn device(&mut self, device: usize, code: u8, down: bool, time: u32) -> bool {
        let known = self.devices.iter().position(|d| *d == device || *d == 0).unwrap_or(self.devices.len() - 1);
        self.devices[known] = device;
        let (types, turn) = (typing(), if down { Turn::Down } else { Turn::Up });
        self.capture.as_mut().is_some_and(|c| c.event(types, code, turn, Teller(known as u8 + 1), time))
    }

    /// A key that goes to the text.
    fn text(&mut self, key: VIRTUAL_KEY, code: u32) {
        let [ctrl, alt, shift] = self.modifiers.map(|[left, right]| left || right);
        const V: VIRTUAL_KEY = b'V' as VIRTUAL_KEY;
        let typed = match key {
            VK_LEFT => Typed::Left,
            VK_RIGHT => Typed::Right,
            VK_HOME => Typed::Home,
            VK_END => Typed::End,
            VK_BACK => Typed::Back,
            VK_DELETE => Typed::Delete,
            VK_RETURN => Typed::Enter,
            VK_ESCAPE => Typed::Escape,
            VK_INSERT if shift => Typed::Paste,
            V if ctrl && !alt => Typed::Paste,
            // Both together are AltGr, which writes letters.
            _ if ctrl != alt => return,
            _ => {
                let mut state = [0u8; 256];
                let sides = [[VK_LCONTROL, VK_RCONTROL], [VK_LMENU, VK_RMENU], [VK_LSHIFT, VK_RSHIFT]];
                for ((down, sides), either) in self.modifiers.iter().zip(sides).zip([VK_CONTROL, VK_MENU, VK_SHIFT]) {
                    for (down, side) in down.iter().zip(sides).filter(|(down, _)| **down) {
                        state[usize::from(side)] = u8::from(*down) << 7;
                        state[usize::from(either)] = 0x80;
                    }
                }
                state[usize::from(VK_CAPITAL)] = self.locks[0].into();
                state[usize::from(VK_NUMLOCK)] = self.locks[1].into();
                state[usize::from(key)] |= 0x80;
                let mut to = [0u16; 8];
                // SAFETY: the sizes go with both. 0 is this thread, the window's own, so it is the layout that the player uses.
                // Windows keeps a dead key, such as an accent, until the letter after it.
                let count = unsafe {
                    let layout = GetKeyboardLayout(0);
                    ToUnicodeEx(key.into(), code, state.as_ptr(), to.as_mut_ptr(), to.len() as i32, 0, layout)
                };
                let count = usize::try_from(count).unwrap_or(0).min(to.len());
                let letters = char::decode_utf16(to[..count].iter().copied()).flatten().filter(|c| !c.is_control());
                return self.typed.extend(letters.map(Typed::Letter));
            }
        };
        self.typed.push(typed);
    }
}

/// Whether the key with this scan code is down now. One of the number pad also is when the arrow or the like with the same meaning is,
/// as Windows does not tell them apart while Num Lock is off.
fn is_down(code: u8) -> bool {
    /// What the keys from 0x47 to 0x53 are with Num Lock.
    const PAD: [VIRTUAL_KEY; 13] = [
        VK_NUMPAD7,
        VK_NUMPAD8,
        VK_NUMPAD9,
        VK_SUBTRACT,
        VK_NUMPAD4,
        VK_NUMPAD5,
        VK_NUMPAD6,
        VK_ADD,
        VK_NUMPAD1,
        VK_NUMPAD2,
        VK_NUMPAD3,
        VK_NUMPAD0,
        VK_DECIMAL,
    ];
    let pad = code.checked_sub(0x47).and_then(|n| PAD.get(usize::from(n)));
    let code = u32::from(code & 0x7F) | if code & 0x80 == 0 { 0 } else { 0xE000 };
    // SAFETY: both take any number. A code without a key gives key 0, which is never down.
    unsafe {
        GetAsyncKeyState(MapVirtualKeyW(code, MAPVK_VSC_TO_VK_EX) as i32) < 0
            || pad.is_some_and(|key| GetAsyncKeyState((*key).into()) < 0)
    }
}

/// The hook on the window's thread, in front of all that were set before.
unsafe extern "system" fn message(code: i32, key: usize, l: isize) -> isize {
    let ours = code == HC_ACTION as i32
        && run(Entry::Typing, false, || addon::own(&KEYS).is_some_and(|mut k| k.message(key as VIRTUAL_KEY, l as u32)));
    // SAFETY: hands on what it was given.
    if ours { 1 } else { unsafe { CallNextHookEx(null_mut(), code, key, l) } }
}

// ---- DirectInput ----

/// The places in the table of an IDirectInputDevice8 that we use.
mod slot {
    pub const CAPABILITIES: usize = 3;
    pub const STATE: usize = 9;
    pub const DATA: usize = 10;
}

/// The functions that were in the two tables, for programs with narrow and with wide characters.
static STATE: [AtomicUsize; 2] = [const { AtomicUsize::new(0) }; 2];
static DATA: [AtomicUsize; 2] = [const { AtomicUsize::new(0) }; 2];

/// DIDEVICEOBJECTDATA of dinput.h: one change of a key.
#[repr(C)]
#[derive(Clone, Copy)]
struct Change {
    code: u32,
    data: u32,
    time: u32,
    _rest: [u32; 2],
}

/// All devices share the table: the mouse and gamepads too.
///
/// # Safety
/// `d` is an IDirectInputDevice8.
unsafe fn is_keyboard(d: P) -> bool {
    let mut about = [0u32; 11]; // DIDEVCAPS
    about[0] = size_of_val(&about) as u32;
    // SAFETY: the caller's promise, and the size goes with the memory.
    let hr = unsafe {
        let get: unsafe extern "system" fn(P, *mut u32) -> i32 =
            transmute(*(*d.cast::<*const usize>()).add(slot::CAPABILITIES));
        get(d, about.as_mut_ptr())
    };
    const KEYBOARD: u32 = 0x13;
    hr >= 0 && about[2] & 0xFF == KEYBOARD
}

/// GetDeviceState: a byte for each key. Windower also answers GetAsyncKeyState this way, and our own calls of that have to know how
/// the keys really are. We only make them while we own `KEYS`, and then nothing is changed here.
unsafe extern "system" fn state<const N: usize>(d: P, size: u32, to: *mut u8) -> i32 {
    // SAFETY: `STATE` was set before this function went into the table: the method that was in this place. It gets the arguments
    // that the caller gave.
    let hr = unsafe {
        let real: unsafe extern "system" fn(P, u32, *mut u8) -> i32 = transmute(STATE[N].load(Relaxed));
        real(d, size, to)
    };
    if hr >= 0 && size == 256 && ACTIVE.load(Relaxed) {
        run(Entry::Typing, (), || {
            // SAFETY: the call has just filled that many bytes of the caller's memory, from this device.
            let keys = unsafe {
                if !is_keyboard(d) {
                    return;
                }
                std::slice::from_raw_parts_mut(to, 256)
            };
            let Some(mut ours) = addon::own(&KEYS) else { return };
            let time = win::milliseconds();
            for (code, key) in (0..=255).zip(keys) {
                if ours.device(d as usize, code, *key & 0x80 != 0, time) {
                    *key = 0;
                }
            }
        });
    }
    hr
}

/// GetDeviceData: what changed since the last call.
unsafe extern "system" fn data<const N: usize>(d: P, size: u32, list: *mut Change, count: *mut u32, flags: u32) -> i32 {
    // SAFETY: as in `state`.
    let hr = unsafe {
        let real: unsafe extern "system" fn(P, u32, *mut Change, *mut u32, u32) -> i32 =
            transmute(DATA[N].load(Relaxed));
        real(d, size, list, count, flags)
    };
    if hr >= 0 && size as usize == size_of::<Change>() && !list.is_null() && ACTIVE.load(Relaxed) {
        run(Entry::Typing, (), || {
            // SAFETY: as in `state`, and the call has filled in how many changes there are.
            let (list, count) = unsafe {
                if *count == 0 || !is_keyboard(d) {
                    return;
                }
                (std::slice::from_raw_parts_mut(list, *count as usize), &mut *count)
            };
            let Some(mut ours) = addon::own(&KEYS) else { return };
            let mut left = 0;
            for n in 0..list.len() {
                let change = list[n];
                let down = change.data & 0x80 != 0;
                if !u8::try_from(change.code).is_ok_and(|code| ours.device(d as usize, code, down, change.time)) {
                    list[left] = change;
                    left += 1;
                }
            }
            *count = left as u32;
        });
    }
    hr
}

/// Puts `state` and `data` into DirectInput's tables, once. The game's own devices stand behind those of the launchers, which can
/// have tables of their own; so this makes a keyboard to find the real ones.
fn patch() -> Result<(), ()> {
    static DONE: OnceLock<Result<(), ()>> = OnceLock::new();
    // SAFETY: the name ends with a zero.
    if unsafe { GetModuleHandleW(windows_sys::w!("dinput8.dll")) }.is_null() {
        return Ok(()); // nobody reads the keyboard that way
    }
    *DONE.get_or_init(|| {
        // SAFETY: see there; `DONE` lets this happen once.
        let results = unsafe {
            [
                patch_one(0, 0xBF798030_483A_4DA2_AA99_5D64ED369700, state::<0>, data::<0>),
                patch_one(1, 0xBF798031_483A_4DA2_AA99_5D64ED369700, state::<1>, data::<1>),
            ]
        };
        if results.iter().all(Option::is_some) { Ok(()) } else { Err(()) }
    })
}

type State = unsafe extern "system" fn(P, u32, *mut u8) -> i32;
type Data = unsafe extern "system" fn(P, u32, *mut Change, *mut u32, u32) -> i32;

/// A COM object that is released at the end.
struct Object(P);

impl Object {
    /// Calls the function that makes it.
    fn made(make: impl FnOnce(*mut P) -> i32) -> Option<Object> {
        let mut object = null_mut();
        (make(&mut object) >= 0 && !object.is_null()).then_some(Object(object))
    }

    fn table(&self) -> *mut usize {
        // SAFETY: a COM object starts with the pointer to its method table.
        unsafe { *self.0.cast() }
    }
}

impl Drop for Object {
    fn drop(&mut self) {
        // SAFETY: Release, the third method of every COM object, for the one reference that we have.
        unsafe {
            let release: unsafe extern "system" fn(P) -> u32 = transmute(*self.table().add(2));
            release(self.0);
        }
    }
}

/// # Safety
/// dinput8.dll is loaded, `interface` is IID_IDirectInput8A or W, and it was not patched yet.
unsafe fn patch_one(n: usize, interface: u128, state: State, data: Data) -> Option<()> {
    const DIRECT_INPUT: GUID = GUID::from_u128(0x25E609E4_B259_11CF_BFC7_444553540000);
    const FACTORY: GUID = GUID::from_u128(0x00000001_0000_0000_C000_000000000046);
    const KEYBOARD: GUID = GUID::from_u128(0x6F1D2B61_D5A0_11CF_BFC7_444553540000);
    const VERSION: u32 = 0x800;
    // Not DirectInput8Create, which the launchers hook to put their own in front.
    let get = win::export(c"dinput8.dll", c"DllGetClassObject")?;
    // SAFETY: the signatures are those of dinput.h and unknwn.h: CreateInstance of a class factory, then Initialize and
    // CreateDevice of an IDirectInput8. The table is part of the DLL, not of the device, so it stays; whoever reads it finds the old
    // or the new function, as an aligned write is never seen half, and `STATE` and `DATA` have the old ones by then.
    unsafe {
        let get: unsafe extern "system" fn(*const GUID, *const GUID, *mut P) -> i32 = transmute(get);
        let factory = Object::made(|to| get(&DIRECT_INPUT, &FACTORY, to))?;
        let create: unsafe extern "system" fn(P, P, *const GUID, *mut P) -> i32 = transmute(*factory.table().add(3));
        let input = Object::made(|to| create(factory.0, null_mut(), &GUID::from_u128(interface), to))?;
        let initialize: unsafe extern "system" fn(P, P, u32) -> i32 = transmute(*input.table().add(7));
        if initialize(input.0, GetModuleHandleW(std::ptr::null()), VERSION) < 0 {
            return None;
        }
        let create: unsafe extern "system" fn(P, *const GUID, *mut P, P) -> i32 = transmute(*input.table().add(3));
        let device = Object::made(|to| create(input.0, &KEYBOARD, to, null_mut()))?;
        for (slot, old, new) in
            [(slot::STATE, &STATE[n], state as *const () as usize), (slot::DATA, &DATA[n], data as *const () as usize)]
        {
            let place = device.table().add(slot);
            old.store(*place, SeqCst);
            win::write_protected(place, new).ok()?;
        }
    }
    Some(())
}
