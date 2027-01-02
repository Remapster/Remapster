//! What both launchers share: the running session, its two sides, and when it draws.
//!
//! The launcher's thread owns `LAUNCHER`, the drawing thread owns `DRAWING`, and the tile thread owns its worker. A session is
//! one start of the map, with a core, a tile thread and slots between the threads of its own. Unloading, an error and a new
//! start all end it the same way: its number is not `LIVE` any more. The tile thread sees that at its next step, the drawing
//! thread at the next Present, where it frees the textures and the session.
use crate::{
    chat::{self, Line},
    client, clipboard,
    command::{self, Command},
    crowd::Table,
    cursor::Quad,
    d3d8::Device,
    guard,
    hide_compass::{Game, Hider, WRITES},
    hooks, keys,
    movers::{self, Movers},
    parts::{Core, Folders},
    people::{self, Game as _, Watcher},
    present::{Fail, Part, Renderer},
    report, stats, tiles, win,
};
use rm_core::{
    draw::{DrawList, Rect},
    input::{Answer, Full, Hits, KeyEvent, Keyboard, Mouse, MouseEvent, MouseKind, Source, Turn},
    packets::{self, Order, Packet},
    scan::{Heard, Job},
    state::{Action, Chord, Crowd, Key, Moving, Snapshot, ViewKind, World},
    swap::{Latest, Receiver, Sender, queue},
    work::{Done, Wanted},
};
use std::{
    collections::VecDeque,
    ffi::c_void,
    ptr::null_mut,
    sync::{
        Arc, Mutex, MutexGuard, TryLockError,
        atomic::{AtomicPtr, AtomicU8, AtomicU32, AtomicU64, AtomicUsize, Ordering::Relaxed, Ordering::SeqCst},
    },
    time::{Duration, Instant},
};

/// The number of the running session, 0 for none.
static LIVE: AtomicU32 = AtomicU32::new(0);
/// Width and height of the back buffer in 16 bits each, for the mouse.
static SCREEN: AtomicU32 = AtomicU32::new(0);
/// The game's window, null until we have drawn. Its size can differ from the picture's, and change.
static WINDOW: AtomicPtr<c_void> = AtomicPtr::new(null_mut());
/// Where the player is, for the log.
static ZONE: AtomicU32 = AtomicU32::new(0);
/// Where the mouse was last, as two f32: parts of the picture's width and height. The drawing thread looks here right before it
/// draws, so a map that is dragged is no older than the mouse's last event.
static MOUSE: AtomicU64 = AtomicU64::new(NOWHERE);
/// Not a number, twice.
const NOWHERE: u64 = u64::MAX;
/// Which button of a DirectInput gamepad is its back button, counted from 1 as Windows does. 0: this launcher tells nothing
/// about gamepads.
static PAD_BACK: AtomicU8 = AtomicU8::new(0);
/// Somebody asked for the list of characters, from this one on; 0 for nobody.
static WHO: AtomicUsize = AtomicUsize::new(0);
/// The same for the doors.
static DOORS: AtomicUsize = AtomicUsize::new(0);
/// Goes up when the launcher's side was here.
static HEARD: AtomicU32 = AtomicU32::new(0);
/// If it does not come for so long and in so many frames, the addon was stopped without a word. It comes with every frame, also while
/// the game loads. The game itself can stand still for longer, such as while somebody drags its window.
const SILENT: (Duration, u32) = (Duration::from_secs(3), 30);
/// Goes up with each Present that comes through our hook.
static PRESENTED: AtomicU32 = AtomicU32::new(0);
/// The launcher's side was here for so long and in so many frames with the player in the world, and no Present came: another addon has
/// put back the function that it found at its own start, and ours is out for good.
const REMOVED: (Duration, u32) = (Duration::from_secs(5), 100);
static LAUNCHER: Mutex<Option<Launcher>> = Mutex::new(None);
static DRAWING: Mutex<Option<Drawing>> = Mutex::new(None);

/// The state of the calling thread. `None` when it is in use, which means that our own call came back in through a hook,
/// or, for the keys, that another thread has it for a moment. Nobody ever waits: that thread may be waiting for us. After a panic it is still good enough to be cleaned up.
pub fn own<T>(state: &Mutex<T>) -> Option<MutexGuard<'_, T>> {
    match state.try_lock() {
        Ok(guard) => Some(guard),
        Err(TryLockError::Poisoned(e)) => Some(e.into_inner()),
        Err(TryLockError::WouldBlock) => None,
    }
}

/// The number of the running session, 0 for none.
pub fn live() -> u32 {
    LIVE.load(Relaxed)
}

pub fn is_live(session: u32) -> bool {
    live() == session
}

/// Width and height of the game's picture.
pub fn screen() -> [u32; 2] {
    let screen = SCREEN.load(Relaxed);
    [screen >> 16, screen & 0xFFFF]
}

/// Width and height of what the game's window shows, for launchers that do not name the window. The picture is stretched to it.
pub fn window_size() -> [f32; 2] {
    win::client_size(WINDOW.load(Relaxed)).unwrap_or(screen().map(|n| n as f32))
}

pub fn zone() -> u32 {
    ZONE.load(Relaxed)
}

/// Ends the session if it is still the running one, and says whether it was.
pub fn end(session: u32) -> bool {
    LIVE.compare_exchange(session, 0, SeqCst, Relaxed).is_ok()
}

/// Ends whatever runs. All it takes is one number, so this also works from inside an error.
pub fn turn_off() {
    LIVE.store(0, SeqCst);
}

/// The slots of a session in which only the newest value counts.
#[derive(Default)]
pub struct Shared {
    snapshot: Latest<Snapshot>,
    hits: Latest<Hits>,
    pub wanted: Latest<Wanted>,
}

/// The drawing thread's side of a session.
struct Session {
    number: u32,
    core: Core,
    started: Instant,
    shared: Arc<Shared>,
    snapshot: Snapshot,
    /// Where the camera looked when it was asked for last.
    camera: Option<f32>,
    seen: u64,
    actions: Receiver<Action>,
    packets: Receiver<Heard>,
    orders: Sender<Order>,
    /// One that could not be handed over yet.
    order: Option<Order>,
    /// Whether the game's list of maps has this one, by zone and map.
    listed: ((u16, Option<u8>), bool),
    done: Receiver<Done>,
    spare: Sender<Vec<u8>>,
    /// Memory that found `spare` full.
    used: Vec<Vec<u8>>,
    /// What could not be handed over yet.
    wanted: Option<Wanted>,
    hits: Hits,
    hits_wait: bool,
    list: DrawList,
    watcher: Watcher,
    /// The newest list of characters. It stays here, as whoever reads them and the core are on the same thread.
    crowd: Crowd,
    movers: Movers,
    /// How the doors stand, as the core got it last.
    moving: Moving,
    /// A bad list is in the log.
    reported: bool,
    /// Memory for the places of the game's windows.
    windows: Vec<Rect>,
}

// ---- The launcher's thread ----

struct Launcher {
    folders: Folders,
    sessions: u32,
    new: Sender<Box<Session>>,
    /// A session that could not be handed over yet.
    waiting: Option<Box<Session>>,
    link: Option<Link>,
    snapshots: u32,
    /// The player's zone and place in the last snapshot that had them, and whether that was the last one.
    place: (u16, World),
    visible: bool,
    /// The last widescan, whoever made it. It counts for the next session too.
    scanned: Option<Instant>,
    /// What `PRESENTED` was when it last went up, when that was, and the frames since then.
    presented: (u32, Instant, u32),
    /// Chat has said that our hook is out.
    told_removed: bool,
}

/// The launcher's side of a session.
struct Link {
    shared: Arc<Shared>,
    actions: Sender<Action>,
    /// Actions wait here when the queue is full, so that none is lost.
    outbox: VecDeque<Action>,
    packets: Sender<Heard>,
    /// The same for packets.
    heard: VecDeque<Heard>,
    orders: Receiver<Order>,
    mouse: Mouse,
    keyboard: Keyboard,
    /// The keys that a file can name for the full map, and Escape, with their scan codes.
    keys: Vec<(u8, Key)>,
    hits: Hits,
    seen: u64,
}

/// Once per load of the DLL; loading again finds everything as it was.
pub fn load(folders: Folders, launcher: report::Launcher) {
    win::pin();
    report::open(launcher, folders.settings.clone());
    guard::keep_reasons();
    chat::open();
    if let (Some(mut launcher), Some(mut drawing)) = (own(&LAUNCHER), own(&DRAWING))
        && launcher.is_none()
    {
        let (new, sessions) = queue(2);
        *drawing = Some(Drawing { sessions, ..Default::default() });
        *launcher = Some(Launcher {
            folders,
            sessions: 0,
            new,
            waiting: None,
            link: None,
            snapshots: 0,
            place: Default::default(),
            visible: false,
            scanned: None,
            presented: (0, Instant::now(), 0),
            told_removed: false,
        });
    }
}

pub fn start() {
    if let Some(l) = own(&LAUNCHER).as_deref_mut().and_then(Option::as_mut) {
        l.start();
    }
}

/// Finds out where the game keeps its characters, so that the drawing thread knows. Chat says it once when nobody knows.
pub fn look_for_people() {
    // A dot also needs to know its map.
    if !(client::knows_people() && client::knows_maps()) {
        Line::Launcher.say("The map shows no dots of characters: it does not know this version of the game.");
    }
    if !client::knows_widescan() {
        Line::Launcher.say("The map has no widescan: it does not know this version of the game.");
    }
    if !client::knows_windows() {
        Line::Launcher.say(
            "While a menu of the game is open, the map under it takes no clicks: it does not know this version of the game.",
        );
    }
    for (what, class) in [("lifts", client::lift()), ("ships", client::ship())] {
        if class.is_none() {
            Line::Launcher.say(format!("The map shows no {what}: it does not know this version of the game."));
        }
    }
}

/// The game's state, once per frame of the launcher.
pub fn state(snapshot: Snapshot) {
    HEARD.fetch_add(1, Relaxed);
    ZONE.store(snapshot.zone.into(), Relaxed);
    let mut launcher = own(&LAUNCHER);
    let Some(l) = launcher.as_deref_mut().and_then(Option::as_mut) else { return };
    if let Some(session) = l.waiting.take() {
        l.waiting = l.new.send(session).err();
    }
    l.visible = snapshot.visible;
    if l.visible {
        l.place = (snapshot.zone, snapshot.at);
    }
    l.look_for_hook();
    l.snapshots = l.snapshots.wrapping_add(1);
    if let Some(link) = &mut l.link {
        let game_window = client::window_type();
        link.shared.snapshot.put(&mut Snapshot { number: l.snapshots, game_window, ..snapshot });
        link.flush();
    }
}

/// A packet of the game, all of it with its header. `sent`: it goes to the server, whoever sends it. `jobs`: the main and the sub
/// job, which are only asked for when they count.
pub fn packet(sent: bool, id: u16, data: &[u8], jobs: impl FnOnce() -> [Job; 2]) {
    let Some(packet) = packets::read(sent, id, data) else { return };
    let scan = packet == Packet::Sent(Order::Scan);
    let jobs = if scan { jobs() } else { Default::default() };
    let mut launcher = own(&LAUNCHER);
    let Some(l) = launcher.as_deref_mut().and_then(Option::as_mut) else { return };
    if scan {
        l.scanned = Some(Instant::now());
    }
    let (zone, at) = l.place;
    if let Some(link) = l.link.as_mut().filter(|_| !is_live(0)) {
        link.heard.push_back(Heard { packet, zone, at, jobs });
        link.flush();
    }
}

/// What the launcher has to send to the server now, if anything. Nothing goes out while the player is not in the world.
pub fn order() -> Option<Order> {
    let mut launcher = own(&LAUNCHER);
    let l = launcher.as_deref_mut()?.as_mut()?;
    let order = l.link.as_mut()?.orders.receive()?;
    (l.visible && !is_live(0)).then_some(order)
}

/// Runs `f` with the launcher's side of the session, if there is one.
fn with_link<T>(f: impl FnOnce(&mut Link) -> T) -> Option<T> {
    own(&LAUNCHER).as_deref_mut()?.as_mut()?.link.as_mut().map(f)
}

/// Back-buffer pixels from parts of the picture's width and height.
fn pixels(at: [f32; 2], screen: [u32; 2]) -> [f32; 2] {
    [at[0] * screen[0] as f32, at[1] * screen[1] as f32]
}

/// A mouse event; `at` is where, as parts of the picture's width and height. True when the game must not get it.
pub fn mouse(at: [f32; 2], kind: MouseKind) -> bool {
    MOUSE.store(u64::from(at[0].to_bits()) << 32 | u64::from(at[1].to_bits()), Relaxed);
    let at = pixels(at, screen());
    with_link(|link| {
        link.look();
        let answer = link.mouse.event(&link.hits, MouseEvent { kind, at });
        link.act(answer)
    })
    .unwrap_or(false)
}

/// The mouse's last place on this screen.
fn mouse_place(screen: [u32; 2]) -> Option<[f32; 2]> {
    let at = MOUSE.load(Relaxed);
    let at = pixels([f32::from_bits((at >> 32) as u32), f32::from_bits(at as u32)], screen);
    at.iter().all(|n| n.is_finite()).then_some(at)
}

/// What a press depends on. It is only asked for when a key goes down that can mean something here.
pub struct KeyNow {
    /// Somebody else gets the press, such as the game's chat line.
    pub taken: bool,
    /// Whether Ctrl, Alt and Shift are down.
    pub modifiers: [bool; 3],
}

/// A key of the keyboard, by its scan code. True when the game must not get it. `time` is of `win::milliseconds`.
pub fn key(code: u8, turn: Turn, source: Source, time: u32, now: impl Fn() -> KeyNow) -> bool {
    with_link(|link| {
        let key = link.keys.iter().find(|(c, _)| *c == code)?.1;
        Some(link.key(key, turn, source, time, now))
    })
    .flatten()
    .unwrap_or(false)
}

/// The keyboard as the game reads it: a byte for each scan code, with the highest bit set while the key is down. Lifts what the
/// game must not get.
pub fn keyboard(keys: &mut [u8; 256], typing: impl Fn() -> bool) {
    let down = |code: u8| keys[usize::from(code)] & 0x80 != 0;
    let modifiers = MODIFIERS.map(|[left, right]| down(left) || down(right));
    let time = win::milliseconds();
    with_link(|link| {
        for n in 0..link.keys.len() {
            let (code, key) = link.keys[n];
            let state = &mut keys[usize::from(code)];
            let turn = if *state & 0x80 != 0 { Turn::Down } else { Turn::Up };
            if link.key(key, turn, Source::Keyboard, time, || KeyNow { taken: typing(), modifiers }) {
                *state = 0;
            }
        }
    });
}

/// The scan codes of Ctrl, Alt and Shift, on the left and on the right.
pub const MODIFIERS: [[u8; 2]; 3] = [[0x1D, 0x9D], [0x38, 0xB8], [0x2A, 0x36]];

/// For a launcher that wants to know the keys before they are pressed: what opens and closes the full map now, and whether
/// Escape closes it or its menu.
pub fn keys() -> (Option<Chord>, bool) {
    with_link(|link| {
        link.look();
        (link.hits.opens.filter(|_| link.hits.toggles), link.hits.escapes())
    })
    .unwrap_or_default()
}

/// The back button of a gamepad. True when the game must not get it. `taken`: somebody else gets this press.
pub fn pad_back(source: Source, down: bool, taken: bool) -> bool {
    // A pad reports each change once. The release is lost when the game's window loses the pad meanwhile.
    let turn = if down { Turn::Pressed } else { Turn::Up };
    let now = || KeyNow { taken, modifiers: [false; 3] };
    with_link(|link| link.key(Key::PadBack, turn, source, win::milliseconds(), now)).unwrap_or(false)
}

/// This launcher tells about gamepads.
pub fn has_pads() {
    const USUAL: u8 = 9;
    let _ = PAD_BACK.compare_exchange(0, USUAL, Relaxed, Relaxed);
}

/// Whether this button of a DirectInput gamepad, counted from 0, is its back button.
pub fn is_pad_back(button: u32) -> bool {
    button + 1 == u32::from(PAD_BACK.load(Relaxed))
}

pub fn command(line: &str) {
    match command::parse(line) {
        Command::Act(action) => act(action),
        Command::Layer(layer) => {
            let full = with_link(|link| {
                link.look();
                link.hits.full != Full::Hidden
            });
            let view = if full == Some(true) { ViewKind::Full } else { ViewKind::Minimap };
            act(Action::ToggleLayer(view, layer));
        }
        Command::Who(from) => WHO.store(from.max(1), Relaxed),
        Command::Doors(from) => DOORS.store(from.max(1), Relaxed),
        Command::Version => Line::Launcher.say(report::version()),
        Command::Stats => {
            stats::report().into_iter().for_each(|line| Line::Launcher.say(line));
            Line::Launcher.say(format!("Resets are seen on {} device(s).", hooks::watched()));
            Line::Launcher
                .say(format!("This addon has set the place of the game's compass {} time(s).", WRITES.load(Relaxed)));
            let win::Memory { used, largest_free, handles } = win::memory();
            let [used, free] = [used, largest_free].map(|n| n >> 20);
            Line::Launcher.say(format!(
                "The game uses {used} MB, the largest free piece has {free} MB, and it has {handles} handles."
            ));
        }
        Command::Pad(n @ 1..=128) if PAD_BACK.load(Relaxed) != 0 => {
            PAD_BACK.store(n, Relaxed);
            Line::Launcher.say(format!("Button {n} of a gamepad without XInput closes the full map."));
        }
        Command::Pad(_) | Command::Help => {
            // The chat shows the last lines, so what most people look for comes at the end.
            if PAD_BACK.load(Relaxed) != 0 {
                Line::Launcher.say(command::PAD_HELP);
            }
            command::HELP.into_iter().for_each(|line| Line::Launcher.say(line));
        }
        Command::Unknown => {
            // Not longer than chat has room for.
            let line: String = line.trim().chars().take(60).collect();
            Line::Launcher.say(format!("There is no command \"{line}\". {} lists all of them.", report::command()));
        }
    }
}

fn act(action: Action) {
    let mut launcher = own(&LAUNCHER);
    let Some(l) = launcher.as_deref_mut().and_then(Option::as_mut) else { return };
    if is_live(0) {
        if action != Action::Show(true) {
            return Line::Launcher.say("The map is off. \"rmap show\" turns it on.");
        }
        l.start();
    }
    if let Some(link) = &mut l.link {
        link.outbox.push_back(action);
        link.flush();
    }
}

impl Launcher {
    /// Nobody hears anything from our hooks when they are out, and no command helps then.
    fn look_for_hook(&mut self) {
        let (last, since, frames) = self.presented;
        let now = PRESENTED.load(Relaxed);
        // The first one ever may be long in coming, and the game draws nothing while its window is away.
        if now != last || now == 0 || !self.visible || win::is_minimized(WINDOW.load(Relaxed)) {
            self.presented = (now, Instant::now(), 0);
            return;
        }
        self.presented.2 = frames.saturating_add(1);
        if frames > REMOVED.1 && since.elapsed() > REMOVED.0 && !std::mem::replace(&mut self.told_removed, true) {
            Line::Launcher
                .say("Another addon has removed the map from the game's drawing. Restart the game to get it back.");
            report::log(
                "the hook of Present is out: nothing came through it, and the launcher's side still runs".into(),
            );
        }
    }

    fn start(&mut self) {
        if let Err(why) = self.new_session() {
            turn_off();
            Line::Launcher.say(why);
        }
    }

    fn new_session(&mut self) -> Result<(), String> {
        hooks::installed()?;
        self.sessions += 1;
        let number = self.sessions;
        let shared = Arc::new(Shared::default());
        let (actions, their_actions) = queue(32);
        let (packets, their_packets) = queue(256); // a whole scan
        let (their_orders, orders) = queue(8);
        let (done, their_done) = queue(4);
        let (their_spare, spare) = queue(8);
        LIVE.store(number, SeqCst);
        let ends = tiles::Ends { shared: shared.clone(), done, spare };
        tiles::start(number, self.folders.clone(), ends)?;
        self.link = Some(Link {
            shared: shared.clone(),
            actions,
            outbox: VecDeque::new(),
            packets,
            heard: VecDeque::new(),
            orders,
            mouse: Mouse::default(),
            keyboard: Keyboard::default(),
            keys: (0..=255).filter_map(|code| Some((code, Key::from_scan_code(code)?))).collect(),
            hits: Hits::default(),
            seen: 0,
        });
        let mut core = Core::new();
        core.command = report::command();
        if let Some(then) = self.scanned {
            core.scanned(then.elapsed().as_secs_f64());
        }
        let session = Box::new(Session {
            number,
            core,
            started: Instant::now(),
            shared,
            snapshot: Snapshot::default(),
            camera: None,
            seen: 0,
            actions: their_actions,
            packets: their_packets,
            orders: their_orders,
            order: None,
            listed: Default::default(),
            done: their_done,
            spare: their_spare,
            used: Vec::new(),
            wanted: None,
            hits: Hits::default(),
            hits_wait: false,
            list: DrawList::default(),
            watcher: Watcher::default(),
            crowd: Crowd { who: Vec::with_capacity(1024), ..Default::default() }, // as many as the core has room for
            movers: Movers::default(),
            moving: Moving::default(),
            reported: false,
            windows: Vec::new(),
        });
        self.waiting = self.new.send(session).err();
        Ok(())
    }
}

impl Link {
    /// Finds out what can be clicked now. When the map is off, nothing; but the end of an earlier press is still ours.
    fn look(&mut self) {
        if is_live(0) {
            self.hits.clear();
        } else {
            self.shared.hits.take(&mut self.seen, &mut self.hits);
        }
    }

    fn key(&mut self, key: Key, turn: Turn, source: Source, time: u32, now: impl Fn() -> KeyNow) -> bool {
        // A key that is up needs neither, and that is what almost every read of the keyboard says. Nor does one that means nothing
        // here, such as those that somebody walks with.
        let mut known = KeyNow { taken: false, modifiers: [false; 3] };
        if turn != Turn::Up {
            self.look();
            if !self.keyboard.cares(&self.hits, key) {
                return false;
            }
            known = now();
        }
        let [ctrl, alt, shift] = known.modifiers;
        let event = KeyEvent { chord: Chord { ctrl, alt, shift, key }, turn, source, time };
        let answer = self.keyboard.event(&self.hits, known.taken, event);
        // When Alt goes up and the window saw no other key with it, Windows opens the window's own menu, and the game stands still.
        // So the window gets to see this key. The game takes its keys from DirectInput.
        let seen = source == Source::Messages && self.hits.opens.is_some_and(|o| o.alt && o.key == key);
        self.act(answer) && !seen
    }

    /// Passes on what the player asked for. True when the game must not get the event.
    fn act(&mut self, answer: Answer) -> bool {
        if let Some(action) = answer.action {
            if let Action::Copy(cell) = action {
                clipboard::copy(cell.to_string());
            }
            // The core also gets that one, as every action closes the menu.
            self.outbox.push_back(action);
            self.flush();
        }
        answer.used
    }

    fn flush(&mut self) {
        while let Some(action) = self.outbox.pop_front() {
            if let Err(back) = self.actions.send(action) {
                self.outbox.push_front(back);
                break;
            }
        }
        while let Some(heard) = self.heard.pop_front() {
            if let Err(back) = self.packets.send(heard) {
                return self.heard.push_front(back);
            }
        }
    }
}

// ---- The drawing thread ----

struct Drawing {
    sessions: Receiver<Box<Session>>,
    session: Option<Box<Session>>,
    renderer: Option<Renderer>,
    /// The device was lost or reset: nothing works on it until it says that it is ready.
    lost: bool,
    /// The session has the snapshot of this frame.
    looked: bool,
    /// The map had its turn in this frame.
    drawn: bool,
    /// But for what belongs over everything the game draws.
    rest: bool,
    /// `hider` had its turn in this frame.
    hid: bool,
    hider: Hider,
    /// What `HEARD` was when it last went up, when that was, and the frames since then.
    heard: (u32, Instant, u32),
    time: Duration,
    uploads: bool,
}

impl Default for Drawing {
    fn default() -> Self {
        Self {
            sessions: queue(1).1,
            session: None,
            renderer: None,
            lost: false,
            looked: false,
            drawn: false,
            rest: false,
            hid: false,
            hider: Hider::default(),
            heard: (0, Instant::now(), 0),
            time: Duration::ZERO,
            uploads: false,
        }
    }
}

#[derive(Clone, Copy, PartialEq)]
pub enum Place {
    /// Over the world, right before the game draws its interface.
    UnderMenus,
    /// Over everything the game draws.
    EndOfScene,
}

/// The game is at this place of its frame. Draws the map if this is where it belongs, at most once per frame.
pub fn draw(d: Device, place: Place) {
    if let Some(s) = own(&DRAWING).as_deref_mut().and_then(Option::as_mut) {
        draw_map(s, d, place);
        if place == Place::EndOfScene && !s.lost {
            let start = Instant::now();
            let result = s.renderer.as_mut().map_or(Ok(()), |renderer| renderer.draw_cursor(d));
            s.went(d, live(), result);
            s.time += start.elapsed();
        }
    }
}

/// The game is about to draw its mouse cursor. True: the game must not, as something of ours comes at the end of the scene, and the
/// cursor after that. All else that the game draws stays where it is.
pub fn keep_cursor(d: Device, cursor: &Quad) -> bool {
    let mut drawing = own(&DRAWING);
    let Some(s) = drawing.as_deref_mut().and_then(Option::as_mut) else { return false };
    let more = s.session.as_ref().is_some_and(|x| is_live(x.number)) && (!s.drawn || s.rest) && !s.lost;
    more && s.renderer.as_mut().is_some_and(|renderer| renderer.keep_cursor(d, cursor))
}

fn draw_map(s: &mut Drawing, d: Device, place: Place) {
    s.hide_compass();
    let Some(session) = s.session.as_deref_mut().filter(|x| is_live(x.number)) else { return };
    if s.drawn {
        if place == Place::EndOfScene && std::mem::take(&mut s.rest) && !s.lost {
            let start = Instant::now();
            let number = session.number;
            let result = s.renderer.as_mut().map_or(Ok(()), |renderer| renderer.draw(d, &session.list, Part::Over));
            s.went(d, number, result);
            s.time += start.elapsed();
        }
        return;
    }
    // One snapshot for all of a frame: where the map belongs and what it draws have to agree, and a newer one between the two
    // places could say otherwise.
    if !std::mem::replace(&mut s.looked, true) {
        session.shared.snapshot.take(&mut session.seen, &mut session.snapshot);
        // The launchers only know the character's status, which some events do not change.
        session.snapshot.visible &= !client::in_event();
        session.snapshot.eye = None;
        if session.core.needs_camera()
            && let Some((to, eye)) = d.camera()
        {
            (session.camera, session.snapshot.eye) = (Some(to), eye);
        }
        // For a frame without one the last direction is right, or nearly.
        session.snapshot.camera = session.camera;
    }
    if place == Place::UnderMenus && session.core.on_top(&session.snapshot) {
        return;
    }
    s.drawn = true;
    if s.lost && !d.ready() {
        return;
    }
    s.lost = false;
    let start = Instant::now();
    let number = session.number; // the launcher may start the next one meanwhile, which must not end
    let part = if place == Place::UnderMenus { Part::Under } else { Part::All };
    let result = session.frame(d, &mut s.renderer, part).map(|uploads| {
        s.uploads = uploads;
        s.rest = part == Part::Under && !session.list.over.is_empty();
    });
    s.went(d, number, result);
    s.time += start.elapsed();
}

/// The end of the game's frame, also when the map is off.
pub fn present(d: Device) {
    PRESENTED.fetch_add(1, Relaxed);
    keys::tidy();
    let mut drawing = own(&DRAWING);
    let Some(s) = drawing.as_deref_mut().and_then(Option::as_mut) else { return };
    s.hide_compass();
    let start = Instant::now();
    if s.session.as_ref().is_some_and(|x| !is_live(x.number)) {
        s.free_textures(d);
        s.session = None;
    }
    while let Some(new) = s.sessions.receive() {
        s.free_textures(d);
        s.session = Some(new);
    }
    if let Some(session) = &mut s.session {
        while let Some(heard) = session.packets.receive() {
            session.core.hear(&heard);
        }
        while let Some(action) = session.actions.receive() {
            session.core.act(action);
            session.say();
        }
        session.say(); // what the last frame has
        session.pass_orders();
        session.look_around(d);
        if s.drawn {
            stats::frame(s.time + start.elapsed(), s.uploads);
        }
    }
    (s.looked, s.drawn, s.rest, s.hid, s.uploads, s.time) = (false, false, false, false, false, Duration::ZERO);
}

/// The game is about to reset the device, which fails while anything of ours is left on it.
pub fn before_reset(d: Device) {
    if let Some(s) = own(&DRAWING).as_deref_mut().and_then(Option::as_mut) {
        s.lost = true;
        s.free_textures(d);
    }
}

impl Drawing {
    /// Before the game draws its interface: a compass that it has just set there would show for a frame. If the frame has no such place
    /// it is at the end of it. Whatever ends a session also ends what somebody wants of it, so the compass comes back.
    fn hide_compass(&mut self) {
        if std::mem::replace(&mut self.hid, true) {
            return;
        }
        let start = Instant::now();
        let session = self.session.as_mut().filter(|x| is_live(x.number));
        let (last, since, frames) = self.heard;
        let heard = HEARD.load(Relaxed);
        self.heard = if heard == last { (last, since, frames.saturating_add(1)) } else { (heard, start, 0) };
        let silent = self.heard.2 > SILENT.1 && self.heard.1.elapsed() > SILENT.0;
        let want = !silent && session.as_ref().is_some_and(|x| x.core.hides_compass());
        let global = client::compass();
        if let Some(why) = self.hider.look(want, global, &mut Game) {
            Line::Drawing.say(why.text());
        }
        if let Some(session) = session {
            session.core.can_hide_compass(self.hider.available(global));
        }
        self.time += start.elapsed();
    }

    /// What drawing for the session with this number came to.
    fn went(&mut self, d: Device, number: u32, result: Result<(), Fail>) {
        match result {
            Ok(()) => {}
            Err(Fail::List(mistake)) => {
                if self.session.as_mut().is_some_and(|session| !std::mem::replace(&mut session.reported, true)) {
                    report::log(format!("skipped a frame because of {mistake}"));
                }
            }
            Err(Fail::Hooks(why)) => {
                if end(number) {
                    report::cannot(Line::Drawing, why);
                }
            }
            Err(Fail::Device(_)) if !d.ready() => {
                self.free_textures(d);
                self.lost = true;
            }
            Err(Fail::Device(hr)) => {
                if end(number) {
                    report::off(Line::Drawing, format!("Direct3D gave error {:08X}", hr.0));
                }
            }
        }
    }

    /// The textures go first: if the core then fails, they are gone all the same.
    fn free_textures(&mut self, d: Device) {
        if let Some(renderer) = self.renderer.take() {
            renderer.release(d);
            #[cfg(feature = "standin")]
            crate::standin::panic_if_asked(guard::Entry::Reset);
            if let Some(session) = &mut self.session {
                session.core.device_lost();
            }
        }
    }
}

impl Session {
    fn say(&mut self) {
        if let Some(line) = self.core.chat() {
            Line::Drawing.say(line);
        }
    }

    /// Gives the core a new list of characters when it is time for one, and in every frame how the doors stand. See `crowd` for
    /// why this belongs at the end of the frame.
    fn look_around(&mut self, d: Device) {
        let (start, seconds, zone) = (Instant::now(), self.started.elapsed().as_secs_f64(), self.snapshot.zone);
        let mut table = self.snapshot.visible.then(|| Table::new(d)).flatten();
        if self.watcher.look(seconds, table.as_mut().map(|t| (zone, t)), &mut self.crowd) {
            self.core.crowd(&self.crowd);
        }
        self.movers.look(seconds, table.as_ref().map(|t| (zone, t)), &mut self.moving);
        self.core.moving(&self.moving);
        if let Some(table) = &table {
            self.core.name(|index| table.name(index));
        }
        stats::crowd(start.elapsed());
        match WHO.swap(0, Relaxed) {
            0 => {}
            from => {
                let on = |map, at| self.core.map_at(self.crowd.zone, map, at);
                people::report(&self.crowd, &self.snapshot, from, on).for_each(|line| Line::Drawing.say(line));
            }
        }
        // Without a table nobody hears anything, as in the menu before the game.
        if let Some(table) = &table
            && let from @ 1.. = DOORS.swap(0, Relaxed)
        {
            movers::report(table, self.snapshot.at, from).into_iter().for_each(|line| Line::Drawing.say(line));
        }
    }

    /// Hands what the core has for the server to the launcher.
    fn pass_orders(&mut self) {
        while let Some(order) = self.order.take().or_else(|| self.core.order()) {
            if let Err(back) = self.orders.send(order) {
                self.order = Some(back);
                break;
            }
        }
    }

    /// Runs the core and draws this part of what it wants. Says whether there were uploads.
    fn frame(&mut self, d: Device, renderer: &mut Option<Renderer>, part: Part) -> Result<bool, Fail> {
        let renderer = match renderer {
            Some(r) => r,
            none => {
                WINDOW.store(d.window().unwrap_or(null_mut()), Relaxed);
                none.insert(Renderer::new(d)?)
            }
        };
        let [w, h] = renderer.screen;
        SCREEN.store(w << 16 | h, Relaxed);
        self.snapshot.mouse = mouse_place(renderer.screen);
        let mut table = self.snapshot.visible.then(|| Table::new(d)).flatten();
        self.snapshot.target = table.as_ref().and_then(Table::target);
        // On Windower nobody has asked yet. Once for each snapshot.
        if let Some(table) = &mut table {
            self.snapshot.map = self.snapshot.map.or_else(|| table.map_at(self.snapshot.at));
            self.snapshot.time = self.snapshot.time.or_else(|| table.time());
        }
        let place = (self.snapshot.zone, self.snapshot.map);
        if self.listed.0 != place {
            self.listed = (place, client::lists(place.0, place.1));
        }
        self.snapshot.can_scan = self.listed.1 && !client::in_mog_house() && table.is_some_and(|t| !t.is_moved());
        if self.snapshot.menu_open {
            let known = client::windows(renderer.screen, &mut self.windows);
            self.core.games_windows(known.then_some(&self.windows));
        }
        #[cfg(feature = "standin")]
        crate::standin::note(&self.snapshot);
        while let Some(done) = self.done.receive() {
            self.core.done(done);
        }
        let core = std::cell::RefCell::new(&mut self.core);
        keys::read(|key| core.borrow_mut().typed(key), |text| core.borrow_mut().paste(text));
        self.core.frame(self.started.elapsed().as_secs_f64(), renderer.screen, &self.snapshot, &mut self.list);

        if let Err(why) = keys::focus(self.core.types(), self.number, WINDOW.load(Relaxed)) {
            self.core.cannot_type();
            Line::Drawing.say(why);
        }

        self.wanted = self.core.wanted().or(self.wanted.take());
        if self.wanted.as_mut().is_some_and(|w| self.shared.wanted.put(w)) {
            self.wanted = None;
        }
        self.hits_wait |= self.core.hits(&mut self.hits);
        self.hits_wait = self.hits_wait && !self.shared.hits.put(&mut self.hits);

        #[cfg(feature = "standin")]
        crate::standin::damage(&mut self.list);
        let uploads = !self.list.uploads.is_empty();
        while let Some(upload) = self.list.uploads.first() {
            let result = renderer.upload(d, upload);
            if let Err(Fail::Device(_)) = result {
                return result.map(|()| true); // it stays in the list, for when the device is back
            }
            self.used.push(self.list.uploads.remove(0).pixels.data);
            result?;
        }
        while let Some(memory) = self.used.pop() {
            if let Err(back) = self.spare.send(memory) {
                self.used.push(back);
                break;
            }
        }
        renderer.draw(d, &self.list, part)?;
        Ok(uploads)
    }
}
