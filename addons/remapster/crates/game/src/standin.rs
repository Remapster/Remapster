//! Test hooks for the stand-in game of `tests/standin`, only with the feature `standin`: panics where the game comes in, damaged
//! draw lists, and counters.
use crate::guard::Entry;
use rm_core::{
    draw::{DrawList, Pixels, Tex, Upload},
    packets::Order,
    scan::Heard,
    state::{Action, Crowd, Moving, Name, Snapshot, World},
    widget::Widget,
};
use std::{
    alloc::{GlobalAlloc, Layout, System},
    cell::Cell,
    collections::VecDeque,
    ffi::{CStr, c_char},
    hint::black_box,
    sync::{
        Mutex,
        atomic::{AtomicU32, Ordering::SeqCst},
    },
};

const NONE: u32 = u32::MAX;
static PANIC: AtomicU32 = AtomicU32::new(NONE);
static KIND: AtomicU32 = AtomicU32::new(0);
static DAMAGE: AtomicU32 = AtomicU32::new(0);
static THREADS: AtomicU32 = AtomicU32::new(0);

/// The next time the game comes in at `entry`, the DLL panics: 0 plainly, 1 by an index, 2 by an overflow.
#[unsafe(no_mangle)]
pub extern "system" fn standin_panic(entry: u32, kind: u32) {
    KIND.store(kind, SeqCst);
    PANIC.store(entry, SeqCst);
}

/// Whether the panic that was asked for has happened.
#[unsafe(no_mangle)]
pub extern "system" fn standin_panicked() -> bool {
    PANIC.load(SeqCst) == NONE
}

pub fn panic_if_asked(entry: Entry) {
    if PANIC.compare_exchange(entry as u32, NONE, SeqCst, SeqCst).is_ok() {
        match KIND.load(SeqCst) {
            1 => {
                black_box([0u8; 4][black_box(4)]);
            }
            2 => {
                black_box(black_box(1u32) - black_box(2));
            }
            _ => panic!("asked for by the stand-in game"),
        }
    }
}

/// Damages the next draw list in one of `DAMAGES` ways; 0 is none.
#[unsafe(no_mangle)]
pub extern "system" fn standin_damage(way: u32) -> u32 {
    DAMAGE.store(way, SeqCst);
    DAMAGES
}
const DAMAGES: u32 = 10;

pub fn damage(list: &mut DrawList) {
    let Some(b) = list.batches.last_mut() else { return };
    let v = list.vertices.last_mut();
    match (DAMAGE.swap(0, SeqCst), v) {
        (1, _) => b.first = 1 << 20,
        (2, _) => (b.first, b.count) = (u32::MAX - 2, u32::MAX),
        (3, _) => b.count -= 1,
        (4, _) => b.count = 0,
        (5, _) => b.tex = Tex::Tile(u16::MAX),
        (6, Some(v)) => v.x = f32::NAN,
        (7, Some(v)) => v.y = 1.0e30,
        (8, _) => list
            .uploads
            .push(Upload { to: Tex::Sheet(Widget::Minimap), pixels: Pixels { w: 64, h: 64, data: vec![0; 100] } }),
        (10, _) => list.over = 1..usize::MAX,
        (9, _) => {
            list.uploads.push(Upload { to: Tex::Sheet(Widget::Minimap), pixels: Pixels { w: 60, h: 0, data: vec![] } })
        }
        _ => {}
    }
}

/// What the drawing thread got from the launcher last: visible, zone, map or -1, east, north, height, heading, menu open, the
/// mouse or -1, the target's index or -1, then the minute, the day and the picture of the moon, or -1, the weather or -1,
/// whether the game allows a widescan, the camera or -9, and what it sees: east, north, height and half its angle, or -9.
#[unsafe(no_mangle)]
pub extern "system" fn standin_snapshot(to: &mut [f32; 21]) {
    *to = std::array::from_fn(|i| f32::from_bits(SNAPSHOT[i].load(SeqCst)));
}
static SNAPSHOT: [AtomicU32; 21] = [const { AtomicU32::new(0) }; 21];
static ME: Mutex<Name> = Mutex::new(Name([0; 24]));

/// The name of the player's character, as the drawing thread got it.
#[unsafe(no_mangle)]
pub extern "system" fn standin_me(to: &mut [u8; 24]) {
    *to = ME.lock().map(|me| me.0).unwrap_or_default();
}
static FRAMES: AtomicU32 = AtomicU32::new(0);

/// How often the core was asked for a frame.
#[unsafe(no_mangle)]
pub extern "system" fn standin_frames() -> u32 {
    FRAMES.load(SeqCst)
}

/// The last thing that the core was asked to do, as text, cut to what fits.
#[unsafe(no_mangle)]
pub extern "system" fn standin_action(to: &mut [u8; 100]) {
    *to = [0; 100];
    let action = ACTION.lock().map(|a| a.map_or(String::new(), |a| format!("{a:?}"))).unwrap_or_default();
    let length = action.len().min(to.len() - 1);
    to[..length].copy_from_slice(&action.as_bytes()[..length]);
}
static ACTION: Mutex<Option<Action>> = Mutex::new(None);

pub fn note_action(action: Action) {
    if let Ok(mut last) = ACTION.lock() {
        *last = Some(action);
    }
}

/// Everything that was typed since the last call, as text, cut to what fits.
#[unsafe(no_mangle)]
pub extern "system" fn standin_typed(to: &mut [u8; 300]) {
    *to = [0; 300];
    let typed = TYPED.lock().map(|mut t| std::mem::take(&mut *t)).unwrap_or_default();
    let length = typed.len().min(to.len() - 1);
    to[..length].copy_from_slice(&typed.as_bytes()[..length]);
}
static TYPED: Mutex<String> = Mutex::new(String::new());

pub fn note_typed(text: &str) {
    if let Ok(mut typed) = TYPED.lock() {
        *typed += text;
    }
}

/// The last packet that the core heard of, as text, cut to what fits, and how many there were.
#[unsafe(no_mangle)]
pub extern "system" fn standin_heard(to: &mut [u8; 300]) -> u32 {
    *to = [0; 300];
    let Ok(heard) = HEARD.lock() else { return 0 };
    let text = heard.1.map_or(String::new(), |h| format!("{h:?}"));
    let length = text.len().min(to.len() - 1);
    to[..length].copy_from_slice(&text.as_bytes()[..length]);
    heard.0
}
static HEARD: Mutex<(u32, Option<Heard>)> = Mutex::new((0, None));

pub fn note_heard(heard: &Heard) {
    if let Ok(mut last) = HEARD.lock() {
        *last = (last.0 + 1, Some(*heard));
    }
}

/// Whether the core knows that the game's compass can be hidden.
#[unsafe(no_mangle)]
pub extern "system" fn standin_can_hide() -> u32 {
    CAN_HIDE.load(SeqCst)
}
static CAN_HIDE: AtomicU32 = AtomicU32::new(0);

pub fn note_can_hide(can: bool) {
    CAN_HIDE.store(can.into(), SeqCst);
}

/// Which look the game's own windows have, as the core got it.
#[unsafe(no_mangle)]
pub extern "system" fn standin_window() -> u32 {
    WINDOW.load(SeqCst)
}
static WINDOW: AtomicU32 = AtomicU32::new(0);

/// Reads a file of the game, of at most `most` bytes. Says how long it is, or -1.
///
/// # Safety
/// `name` ends with a zero, and `to` has room for `most` bytes.
#[unsafe(no_mangle)]
pub unsafe extern "system" fn standin_game_file(name: *const c_char, to: *mut u8, most: u32) -> i32 {
    // SAFETY: as above.
    let name = unsafe { CStr::from_ptr(name) }.to_string_lossy();
    let Some(file) = crate::win::game_file(&name, most as usize) else { return -1 };
    // SAFETY: no file is longer than `most`.
    unsafe { to.copy_from_nonoverlapping(file.as_ptr(), file.len()) };
    file.len() as i32
}

/// How many seconds before the last start somebody scanned, or -1.
#[unsafe(no_mangle)]
pub extern "system" fn standin_scanned() -> f32 {
    f32::from_bits(SCANNED.load(SeqCst))
}
static SCANNED: AtomicU32 = AtomicU32::new((-1.0f32).to_bits());

pub fn note_scanned(ago: f64) {
    SCANNED.store((ago as f32).to_bits(), SeqCst);
}

/// What the game calls the characters 1, 21 and 24, whether they show or not.
#[unsafe(no_mangle)]
pub extern "system" fn standin_names(to: &mut [[u8; 24]; 3]) {
    *to = NAMES.lock().map(|names| names.map(|n| n.0)).unwrap_or_default();
}
static NAMES: Mutex<[Name; 3]> = Mutex::new([Name([0; 24]); 3]);

pub fn note_names(names: [Option<Name>; 3]) {
    if let Ok(mut last) = NAMES.lock() {
        *last = names.map(Option::unwrap_or_default);
    }
}

/// The core wants to send this: 1 a scan, 2 tracking of `index`, 3 its end. It does so as many times as this is called.
#[unsafe(no_mangle)]
pub extern "system" fn standin_order(kind: u32, index: u32) {
    if let Ok(mut orders) = ORDERS.lock() {
        orders.push_back(match kind {
            1 => Order::Scan,
            2 => Order::Track(index as u16),
            _ => Order::Stop,
        });
    }
}
static ORDERS: Mutex<VecDeque<Order>> = Mutex::new(VecDeque::new());

pub fn order() -> Option<Order> {
    ORDERS.lock().ok()?.pop_front()
}

pub fn note(s: &Snapshot) {
    FRAMES.fetch_add(1, SeqCst);
    WINDOW.store(s.game_window.into(), SeqCst);
    let map = s.map.map_or(-1.0, f32::from);
    let yes = |b: bool| f32::from(u8::from(b));
    let [x, y] = s.mouse.unwrap_or([-1.0; 2]);
    let target = s.target.map_or(-1.0, f32::from);
    let World { east, north, height } = s.at;
    let [minute, day, moon] = s.time.map_or([-1.0; 3], |t| [t.minute.into(), t.day.into(), t.moon.into()]);
    let weather = s.weather.map_or(-1.0, |w| w.number() as f32);
    let place = [yes(s.visible), s.zone.into(), map, east, north, height, s.heading, yes(s.menu_open)];
    let sees = s.eye.map_or([-9.0; 4], |e| [e.at.east, e.at.north, e.at.height, e.half]);
    let rest = [x, y, target, minute, day, moon, weather, yes(s.can_scan), s.camera.unwrap_or(-9.0)];
    let all = place.into_iter().chain(rest).chain(sees);
    if let Ok(mut me) = ME.lock() {
        *me = s.me;
    }
    for (to, value) in SNAPSHOT.iter().zip(all) {
        to.store(value.to_bits(), SeqCst);
    }
}

/// Somebody in the list, as the core got it.
#[repr(C)]
pub struct Row {
    index: u32,
    /// By their place in `Kind` and `Group`.
    kind: u32,
    group: u32,
    /// Or -1.
    map: i32,
    /// East, north, height.
    at: [f32; 3],
    name: [u8; 24],
}

/// The last list that the core got: its number, its zone and how many are in it.
#[unsafe(no_mangle)]
pub extern "system" fn standin_crowd(to: &mut [Row; 300], list: &mut [u32; 3]) {
    let Ok(crowd) = CROWD.lock() else { return };
    for (to, s) in to.iter_mut().zip(&crowd.who) {
        *to = Row {
            index: s.index.into(),
            kind: s.kind as u32,
            group: s.group as u32,
            map: s.map.map_or(-1, i32::from),
            at: [s.at.east, s.at.north, s.at.height],
            name: s.name.0,
        };
    }
    *list = [crowd.number, crowd.zone.into(), crowd.who.len() as u32];
}
static CROWD: Mutex<Crowd> = Mutex::new(Crowd { number: 0, zone: 0, who: Vec::new(), fallen: Vec::new() });

pub fn note_crowd(crowd: &Crowd) {
    if let Ok(mut last) = CROWD.lock() {
        (last.number, last.zone) = (crowd.number, crowd.zone);
        last.who.clone_from(&crowd.who); // keeps the memory it has
    }
}

/// How the doors stand, as the core got it in the last frame: the name of each and whether its way is free. Returns how many.
#[unsafe(no_mangle)]
pub extern "system" fn standin_moving(to: &mut [([u8; 4], u32); 8], zone: &mut u32) -> u32 {
    let Ok(now) = MOVING.lock() else { return 0 };
    for (to, (door, free)) in to.iter_mut().zip(&now.doors) {
        *to = (door.0, (*free).into());
    }
    *zone = now.zone.into();
    now.doors.len() as u32
}
static MOVING: Mutex<Moving> = Mutex::new(Moving { zone: 0, doors: Vec::new(), lifts: Vec::new(), ships: Vec::new() });

/// The same of the lifts: the name of each, its height, and 1 on its way up, -1 on its way down or 0.
#[unsafe(no_mangle)]
pub extern "system" fn standin_lifts(to: &mut [([u8; 4], f32, i32); 8]) -> u32 {
    let Ok(now) = MOVING.lock() else { return 0 };
    for (to, lift) in to.iter_mut().zip(&now.lifts) {
        *to = (lift.door.0, lift.height, lift.rises.map_or(0, |up| if up { 1 } else { -1 }));
    }
    now.lifts.len() as u32
}

/// The same of the ships: east, north, up and the heading of each.
#[unsafe(no_mangle)]
pub extern "system" fn standin_ships(to: &mut [[f32; 4]; 8]) -> u32 {
    let Ok(now) = MOVING.lock() else { return 0 };
    for (to, ship) in to.iter_mut().zip(&now.ships) {
        *to = [ship.at.east, ship.at.north, ship.at.height, ship.heading];
    }
    now.ships.len() as u32
}

pub fn note_moving(now: &Moving) {
    if let Ok(mut last) = MOVING.lock() {
        last.zone = now.zone;
        last.doors.clone_from(&now.doors); // keeps the memory it has
        last.lifts.clone_from(&now.lifts);
        last.ships.clone_from(&now.ships);
    }
}

/// How many tile threads run.
#[unsafe(no_mangle)]
pub extern "system" fn standin_threads() -> u32 {
    THREADS.load(SeqCst)
}

pub struct CountThread;
impl CountThread {
    pub fn new() -> Self {
        THREADS.fetch_add(1, SeqCst);
        CountThread
    }
}
impl Drop for CountThread {
    fn drop(&mut self) {
        THREADS.fetch_sub(1, SeqCst);
    }
}

struct Counting;
#[global_allocator]
static ALLOCATOR: Counting = Counting;
thread_local!(static CALLS: Cell<u32> = const { Cell::new(0) });

/// How often our code has allocated or freed memory on the calling thread.
#[unsafe(no_mangle)]
pub extern "system" fn standin_allocations() -> u32 {
    CALLS.get()
}

// SAFETY: hands everything on to the system's allocator unchanged.
unsafe impl GlobalAlloc for Counting {
    unsafe fn alloc(&self, layout: Layout) -> *mut u8 {
        CALLS.set(CALLS.get().wrapping_add(1));
        // SAFETY: the caller's promises are those of `System`.
        unsafe { System.alloc(layout) }
    }
    unsafe fn dealloc(&self, p: *mut u8, layout: Layout) {
        CALLS.set(CALLS.get().wrapping_add(1));
        // SAFETY: as above.
        unsafe { System.dealloc(p, layout) }
    }
}
