//! Windower 4: a Lua 5.1 module for `windower/remapster.lua`. Windower tells an addon nothing about Direct3D, so the module
//! hooks the game's device itself.
//!
//! Lua reports an error by a jump that skips our code. So only functions of its API are used that raise none for any argument.
//! Those that make a table or a string can still fail when memory is out; they are called where a jump skips nothing: outside
//! the guard, with nothing left to drop.
use crate::{
    addon,
    chat::{self, Line},
    client,
    guard::{Entry, run},
    hooks,
    parts::Folders,
    report::{self, Launcher, VERSION},
    win,
};
use rm_core::{
    input::MouseKind,
    scan::Job,
    state::{Chord, Key, Name, Snapshot, Time, Weather, World},
};
use std::{
    ffi::{CStr, c_char, c_int, c_void},
    io::Write,
    mem::transmute,
    sync::{
        OnceLock,
        atomic::{AtomicBool, Ordering::Relaxed},
    },
};

const LAUNCHER: Launcher = Launcher { name: "Windower 4", command: "//rmap", folder: "addons/remapster/settings" };

type State = *mut c_void;
type Function = unsafe extern "C" fn(State) -> c_int;

/// The functions of Lua 5.1's C API that we use, with the signatures of its lua.h, from Windower's LuaCore.dll.
macro_rules! lua_functions {
    ($($name:ident: $t:ty,)*) => {
        struct Lua { $($name: $t),* }
        #[allow(clippy::missing_transmute_annotations, reason = "every type is in the list below")]
        fn find_lua() -> Option<Lua> {
            let get = |name: &str| win::export(c"LuaCore.dll", CStr::from_bytes_with_nul(name.as_bytes()).ok()?);
            Some(Lua {
                // SAFETY: LuaCore.dll exports the functions of Lua 5.1 under their own names.
                $($name: unsafe { transmute::<_, $t>(get(concat!("lua_", stringify!($name), "\0"))?) }),*
            })
        }
    };
}
lua_functions! {
    createtable: unsafe extern "C" fn(State, c_int, c_int),
    pushcclosure: unsafe extern "C" fn(State, Function, c_int),
    setfield: unsafe extern "C" fn(State, c_int, *const c_char),
    pushlstring: unsafe extern "C" fn(State, *const u8, usize),
    pushboolean: unsafe extern "C" fn(State, c_int),
    toboolean: unsafe extern "C" fn(State, c_int) -> c_int,
    isnumber: unsafe extern "C" fn(State, c_int) -> c_int,
    tonumber: unsafe extern "C" fn(State, c_int) -> f64,
    tolstring: unsafe extern "C" fn(State, c_int, *mut usize) -> *const c_char,
}

static LUA: OnceLock<Option<Lua>> = OnceLock::new();

/// The arguments and results of a call from Lua.
struct Call(State, &'static Lua);

impl Call {
    /// # Safety
    /// `l` is the state that Lua calls us with, used only during that call.
    unsafe fn new(l: State) -> Option<Call> {
        Some(Call(l, LUA.get()?.as_ref()?))
    }

    /// 0 when it is no number.
    fn number(&self, i: c_int) -> f32 {
        // SAFETY: the state is live, see `new`; the function takes any place and any value.
        unsafe { (self.1.tonumber)(self.0, i) as f32 }
    }

    /// A whole number from 0 to 255; `None` for anything else.
    fn small(&self, i: c_int) -> Option<u8> {
        // SAFETY: as in `number`. Nothing would be read as 0.
        let is_number = unsafe { (self.1.isnumber)(self.0, i) != 0 };
        Some(self.number(i)).filter(|n| is_number && (0.0..256.0).contains(n)).map(|n| n as u8)
    }

    fn truth(&self, i: c_int) -> bool {
        // SAFETY: as in `number`.
        unsafe { (self.1.toboolean)(self.0, i) != 0 }
    }

    /// The bytes of a string; `None` for what is none.
    fn bytes(&self, i: c_int) -> Option<&[u8]> {
        let mut length = 0;
        // SAFETY: as in `number`. The bytes stay while the string is on Lua's stack, which is until we return, and nobody can keep
        // them longer than this call.
        unsafe {
            let p = (self.1.tolstring)(self.0, i, &mut length);
            (!p.is_null()).then(|| std::slice::from_raw_parts(p.cast::<u8>(), length))
        }
    }

    fn text(&self, i: c_int) -> String {
        String::from_utf8_lossy(self.bytes(i).unwrap_or_default()).into_owned()
    }

    /// Without memory of its own, as this is asked for in every frame.
    fn name(&self, i: c_int) -> Name {
        Name::new(std::str::from_utf8(self.bytes(i).unwrap_or_default()).unwrap_or_default())
    }

    /// Returns one truth value to Lua.
    fn answer(&self, value: bool) -> c_int {
        // SAFETY: the state is live, and Lua keeps at least 20 free places on the stack for a C function.
        unsafe { (self.1.pushboolean)(self.0, value.into()) };
        1
    }
}

/// `start()`: true when there is no need to call it again, false while the game has no device yet.
unsafe extern "C" fn start(l: State) -> c_int {
    let settled = run(Entry::Start, true, || {
        let d = match client::device() {
            Ok(None) => return false,
            Ok(Some(d)) => d,
            Err(why) => {
                report::cannot(Line::Launcher, why);
                return true;
            }
        };
        // Before anything can draw, which is on another thread here.
        addon::look_for_people();
        // SAFETY: the game's own pointer to its device, which it keeps until it closes.
        match unsafe { hooks::install(d, hooks::Set::All) } {
            Ok(()) => addon::start(),
            Err(why) => report::cannot(Line::Launcher, why),
        }
        true
    });
    // SAFETY: Lua's own state.
    unsafe { Call::new(l) }.map_or(0, |c| c.answer(settled))
}

/// `state(visible, zone, map or -1, x, y, z, facing, menu open, name, minute of the day, day, how much of the moon is
/// lit, its phase, weather, fallen)`, in Windower's own numbers.
unsafe extern "C" fn state(l: State) -> c_int {
    run(Entry::State, (), || {
        // SAFETY: Lua's own state.
        let Some(c) = (unsafe { Call::new(l) }) else { return };
        // Its number of the map is only for a version of the game that we do not know. The game keeps the floor that it has looked for
        // last in one place, for whoever that was. Its own thread may look for somebody else's while Windower reads the number here,
        // so it can be that of another floor. The drawing thread asks for the right one.
        let map = if client::knows_people() && client::knows_maps() { -1.0 } else { c.number(3) };
        // The time too is only for a version of the game that we do not know. The game's own clock may be asked only on its own thread,
        // which this is not.
        let windowers_time = || {
            let day = c.small(11)?;
            Time::new(c.number(10) as u16, day, Time::age(c.small(12)?, day, c.small(13)?)?)
        };
        let time = if client::knows_people() && client::knows_sky() { None } else { windowers_time() };
        // Windower's x is east, its y north, and its z grows downward. Facing 0 is east and grows clockwise.
        let at = World { east: c.number(4), north: c.number(5), height: -c.number(6) };
        let heading = c.number(7) + std::f32::consts::FRAC_PI_2;
        let known = [at.east, at.north, at.height, heading].iter().all(|n| n.is_finite());
        addon::state(Snapshot {
            visible: c.truth(1) && known,
            zone: c.number(2) as u16,
            map: (0.0..=255.0).contains(&map).then_some(map as u8),
            at,
            heading,
            menu_open: c.truth(8),
            me: c.name(9),
            time,
            weather: c.small(14).and_then(Weather::new),
            fallen: c.truth(15),
            ..Default::default()
        });
    });
    0
}

/// Windows said that the left button is down when it was pressed. If it does not, it says nothing about a drag either.
static BUTTON_KNOWN: AtomicBool = AtomicBool::new(false);

/// `mouse(kind, x, y, delta)`: Windower's event, but x and y in pixels of the window. True when the game must not get it.
unsafe extern "C" fn mouse(l: State) -> c_int {
    let used = run(Entry::Mouse, false, || {
        // SAFETY: Lua's own state.
        let Some(c) = (unsafe { Call::new(l) }) else { return false };
        // The number of the window message without WM_MOUSEFIRST, so 3 and 6 are a double click's second press.
        let kind = match c.number(1) as i32 {
            0 => MouseKind::Move { down: !BUTTON_KNOWN.load(Relaxed) || win::left_button() },
            1 | 3 => {
                BUTTON_KNOWN.store(win::left_button(), Relaxed);
                MouseKind::LeftDown
            }
            2 => MouseKind::LeftUp,
            4 | 6 => MouseKind::RightDown,
            5 => MouseKind::RightUp,
            10 => MouseKind::Wheel(c.number(4) as i32),
            _ => MouseKind::Other,
        };
        let [width, height] = addon::window_size();
        addon::mouse([c.number(2) / width, c.number(3) / height], kind)
    });
    // SAFETY: Lua's own state.
    unsafe { Call::new(l) }.map_or(0, |c| c.answer(used))
}

/// `opens()`: the key to bind for the full map, as Windower's `bind` writes it; nothing while it would do nothing.
unsafe extern "C" fn opens(l: State) -> c_int {
    let mut text = [0; 16];
    let length = run(Entry::Keys, None, || {
        let chord = addon::keys().0?;
        let room = text.len();
        let mut rest = &mut text[..];
        write_key(chord, &mut rest).ok()?;
        Some(room - rest.len())
    });
    // SAFETY: Lua's own state.
    let (Some(c), Some(length)) = (unsafe { Call::new(l) }, length) else { return 0 };
    // SAFETY: as in `line`.
    unsafe { (c.1.pushlstring)(l, text.as_ptr(), length) };
    1
}

/// `%`: only while the chat line is closed.
fn write_key(c: Chord, to: &mut impl Write) -> std::io::Result<()> {
    write!(to, "%")?;
    for (_, sign) in [(c.ctrl, '^'), (c.alt, '!'), (c.shift, '~')].iter().filter(|(down, _)| *down) {
        write!(to, "{sign}")?;
    }
    match c.key {
        Key::Letter(letter) => write!(to, "{}", char::from(letter).to_ascii_lowercase()),
        Key::F(n) => write!(to, "f{n}"),
        Key::Escape | Key::PadBack => Err(std::io::ErrorKind::Unsupported.into()), // the settings allow neither
    }
}

/// `closes()`: whether Escape closes the full map or its menu now.
unsafe extern "C" fn closes(l: State) -> c_int {
    let closes = run(Entry::Keys, false, || addon::keys().1);
    // SAFETY: Lua's own state.
    unsafe { Call::new(l) }.map_or(0, |c| c.answer(closes))
}

/// `command(line)`
unsafe extern "C" fn command(l: State) -> c_int {
    run(Entry::Command, (), || {
        // SAFETY: Lua's own state.
        if let Some(c) = unsafe { Call::new(l) } {
            addon::command(&c.text(1));
        }
    });
    0
}

/// `line()`: the next line for chat, or nothing.
unsafe extern "C" fn line(l: State) -> c_int {
    hand_over(l, chat::next)
}

/// `console()`: the same for the console of Windower.
unsafe extern "C" fn console(l: State) -> c_int {
    hand_over(l, chat::next_of_console)
}

fn hand_over(l: State, next: fn() -> Option<String>) -> c_int {
    let mut text = [0u8; 1000];
    let length = run(Entry::Chat, None, || {
        let line = next()?;
        let length = line.len().min(text.len());
        text[..length].copy_from_slice(&line.as_bytes()[..length]);
        Some(length)
    });
    // SAFETY: Lua's own state.
    let (Some(c), Some(length)) = (unsafe { Call::new(l) }, length) else { return 0 };
    // SAFETY: Lua copies `length` bytes, which are there. If it is out of memory it jumps out of here, and nothing here needs
    // a drop.
    unsafe { (c.1.pushlstring)(l, text.as_ptr(), length) };
    1
}

/// `packet(sent, id, data, main job, its level, sub job, its level)`: a packet of the game with its header. The jobs are only there
/// for one that is sent.
unsafe extern "C" fn packet(l: State) -> c_int {
    run(Entry::Packets, (), || {
        // SAFETY: Lua's own state.
        let Some(c) = (unsafe { Call::new(l) }) else { return };
        let job = |i| Job { number: c.small(i).unwrap_or(0), level: c.small(i + 1).unwrap_or(0) };
        addon::packet(c.truth(1), c.number(2) as u16, c.bytes(3).unwrap_or_default(), || [job(4), job(6)]);
    });
    0
}

/// `sends()`: the next packet for the server, or nothing.
unsafe extern "C" fn sends(l: State) -> c_int {
    let packet = run(Entry::Packets, None, || addon::order().map(|order| order.bytes()));
    // SAFETY: Lua's own state.
    let (Some(c), Some(packet)) = (unsafe { Call::new(l) }, packet) else { return 0 };
    // SAFETY: as in `line`.
    unsafe { (c.1.pushlstring)(l, packet.as_ptr(), packet.len()) };
    1
}

/// `stop()`, when the addon unloads. Switches off and nothing more: this is Windower's Lua thread, and the drawing thread may be
/// waiting for it, so waiting for the drawing thread would freeze the game.
unsafe extern "C" fn stop(_: State) -> c_int {
    run(Entry::Stop, (), addon::turn_off);
    0
}

/// Lua loads the module here, and once more after every reload of the addon: the DLL stays.
#[unsafe(no_mangle)]
extern "C" fn luaopen_remapster(l: State) -> c_int {
    let ready = run(Entry::Load, false, || {
        let folder = win::own_folder().unwrap_or_default();
        let folders =
            Folders { maps: folder.join("maps"), themes: folder.join("themes"), settings: folder.join("settings") };
        addon::load(folders, LAUNCHER);
        LUA.get_or_init(find_lua).is_some()
    });
    // SAFETY: Lua's own state.
    let (true, Some(c)) = (ready, unsafe { Call::new(l) }) else { return 0 };
    let functions: [(&CStr, Function); 11] = [
        (c"start", start),
        (c"state", state),
        (c"mouse", mouse),
        (c"opens", opens),
        (c"closes", closes),
        (c"command", command),
        (c"line", line),
        (c"console", console),
        (c"packet", packet),
        (c"sends", sends),
        (c"stop", stop),
    ];
    // SAFETY: the state is live, there is room on its stack, and each `setfield` finds the new table right below the value.
    // Running out of memory jumps out of here, and nothing here needs a drop.
    unsafe {
        (c.1.createtable)(l, 0, functions.len() as c_int + 1);
        for (name, f) in functions {
            (c.1.pushcclosure)(l, f, 0);
            (c.1.setfield)(l, -2, name.as_ptr());
        }
        (c.1.pushlstring)(l, VERSION.as_ptr(), VERSION.len());
        (c.1.setfield)(l, -2, c"version".as_ptr());
    }
    1
}
