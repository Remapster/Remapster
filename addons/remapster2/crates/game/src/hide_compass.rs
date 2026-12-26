//! Hides the game's own compass, and gives it back. **This is the only code of the addon that writes into the memory of the game**, and
//! all of that is in this file: one number of 16 bits, how far from the left edge of the screen the compass is. At `AWAY` nothing of
//! it is on any screen. The code of the game stays as it is, and none of it is called.
//!
//! The compass is an object of the game with the number at `X`. The game sets it only in state 0, right before it shows the compass:
//! after a zone, an event and so on. What follows from that is in `Hider::look`.
//!
//! To take it out: this file, `client::compass`, and where the compiler then complains.
use crate::search::{find, number};

/// Loads the object from its global, twice, and calls what moves and draws it.
const DRAW: &str = "8B 0D ?? ?? ?? ?? 85 C9 74 1E E8 ?? ?? ?? ?? B9 ?? ?? ?? ?? E8 ?? ?? ?? ?? 3C 01 74 0B 8B 0D ?? ?? ?? ?? E9 \
                    ?? ?? ?? ?? C3";
/// Loads it from there and sets the number at `X`.
const SET_X: &str = "A1 ?? ?? ?? ?? 85 C0 74 09 66 8B 4C 24 04 66 89 48 28 C3";
/// What the object has when it is new: state 0, a strength of 0 twice, then the numbers from `X` on.
const NEW: &str = "88 50 0D 89 50 20 89 50 24 66 C7 40 28 58 00 66 89 50 2A 66 C7 40 2C 2A 00 C6 40 2E 01 C7 40 30 00 00 80 3F \
                   C7 40 34 00 00 00 42 C7 40 38 00 00 80 41";

const SIZE: usize = 0x3C;
const X: usize = 0x28;
/// Where we put the compass.
pub const AWAY: i16 = -2000;

/// The address of the global with the pointer to the object. `None` when this version of the game is not as we know it.
pub fn find_compass(code: &[u8]) -> Option<usize> {
    let ([draw], [set_x], [_]) = (&find(code, DRAW)[..], &find(code, SET_X)[..], &find(code, NEW)[..]) else {
        return None;
    };
    let global = number(code, draw + 2)?;
    (number(code, draw + 31)? == global && number(code, set_x + 1)? == global).then_some(global)
}

/// What the object says, once every value in it that we know can be true.
#[derive(Clone, Copy)]
struct Compass {
    /// 0 hidden, 1 about to appear, 2 appearing, 3 there, 4 disappearing.
    state: u8,
    x: i16,
}

impl Compass {
    fn from(o: &[u8; SIZE]) -> Option<Self> {
        let short = |at: usize| i16::from_le_bytes([o[at], o[at + 1]]);
        let long = |at: usize| i32::from_le_bytes([o[at], o[at + 1], o[at + 2], o[at + 3]]);
        let real = |at: usize| f32::from_bits(long(at) as u32);
        let place = -10_000..=10_000;
        let size = 0.01..=1000.0;
        let right = o[0x0D] <= 4
            && (0..=0x80).contains(&long(0x20))
            && (0.0..=1.0).contains(&real(0x24))
            && place.contains(&short(X))
            && place.contains(&short(0x2A))
            && short(0x2C) == 0x2A
            && o[0x2E] <= 1
            && [0x30, 0x34, 0x38].iter().all(|at| size.contains(&real(*at)));
        right.then_some(Self { state: o[0x0D], x: short(X) })
    }
}

/// The memory of the game, or that of a test. Neither may fail in another way than by saying so.
pub trait Memory {
    fn read(&self, at: usize, to: &mut [u8]) -> bool;
    /// Writes only where all `SIZE` bytes from `object` on can be read and written.
    fn write_x(&mut self, object: usize, x: i16) -> bool;
}

/// Why the compass is not hidden although somebody wants that.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Why {
    /// It is not where we know it.
    Unknown,
    /// It is not what we know.
    Wrong,
    /// Somebody else moves it.
    Another,
}

impl Why {
    pub fn text(self) -> &'static str {
        match self {
            Why::Unknown => "The map cannot hide the game's compass: it does not know this version of the game.",
            Why::Wrong => {
                "The map does not hide the game's compass: something about it is not as expected. \"rmap hidecompass\" twice tries \
                 it again."
            }
            Why::Another => {
                "Another addon moves the game's compass, so the map leaves it alone. \"rmap hidecompass\" twice tries it again."
            }
        }
    }
}

/// Our number is in this object.
struct Moved {
    object: usize,
    /// What was there before.
    before: i16,
    /// The state when we looked last.
    state: u8,
}

/// Belongs to the thread on which the game moves and draws its compass, and makes and frees it: nothing changes between a look and a
/// write. It outlives the sessions of the map.
#[derive(Default)]
pub struct Hider {
    moved: Option<Moved>,
    stopped: Option<Why>,
}

impl Hider {
    /// Once in every frame, also without a session, before the game draws its interface. `global`: from `find_compass`. When it gives
    /// up it says why, once.
    pub fn look(&mut self, want: bool, global: Option<usize>, memory: &mut impl Memory) -> Option<Why> {
        if !want {
            self.stopped = None;
        }
        // Whoever does not want it has nothing written, and nothing read.
        if self.stopped.is_some() || !want && self.moved.is_none() {
            return None;
        }
        let result = self.look_at(want, global, memory);
        if let Err(why) = result {
            // From here on nothing is written until somebody switches it off. Then it is given back, if all is right again.
            self.stopped = want.then_some(why);
        }
        self.stopped
    }

    fn look_at(&mut self, want: bool, global: Option<usize>, memory: &mut impl Memory) -> Result<(), Why> {
        let mut pointer = [0; 4];
        if !memory.read(global.ok_or(Why::Unknown)?, &mut pointer) {
            return Err(Why::Wrong);
        }
        let object = u32::from_le_bytes(pointer) as usize;
        if object == 0 {
            // There is none, as on the login screen. The next one is another one.
            self.moved = None;
            return Ok(());
        }
        let mut bytes = [0; SIZE];
        if !object.is_multiple_of(4) || !memory.read(object, &mut bytes) {
            return Err(Why::Wrong);
        }
        let now = Compass::from(&bytes).ok_or(Why::Wrong)?;
        let mut put = |x: i16| if memory.write_x(object, x) { Ok(()) } else { Err(Why::Wrong) };

        match self.moved.as_mut().filter(|m| m.object == object) {
            Some(moved) if now.x == AWAY && want => moved.state = now.state,
            Some(moved) if now.x == AWAY => {
                put(moved.before)?;
                self.moved = None;
            }
            // Somebody has set it since. Then what was there before us does not count any more.
            _ if !want => self.moved = None,
            // Somebody else has put it there.
            None if now.x == AWAY => self.moved = None,
            // The game sets it only when it shows the compass anew, and then the states begin again.
            Some(moved) if moved.state != 0 && now.state >= moved.state => {
                self.moved = None;
                return Err(Why::Another);
            }
            Some(moved) if now.state == 0 => moved.state = 0,
            // It is hidden anyway, and the game will set the number before it shows it.
            None if now.state == 0 => self.moved = None,
            _ => {
                put(AWAY)?;
                self.moved = Some(Moved { object, before: now.x, state: now.state });
            }
        }
        Ok(())
    }

    /// Whether there is a switch that does something.
    pub fn available(&self, global: Option<usize>) -> bool {
        global.is_some() && self.stopped != Some(Why::Wrong)
    }
}

#[cfg(windows)]
pub use game::{Game, WRITES};
#[cfg(windows)]
mod game {
    use super::{Memory, SIZE, X};
    use crate::win;
    use std::sync::atomic::{AtomicU32, Ordering::Relaxed};
    use windows_sys::Win32::System::{Diagnostics::Debug::WriteProcessMemory, Memory::*, Threading::GetCurrentProcess};

    /// The memory of this process.
    pub struct Game;

    /// How often it was written, for `rmap stats`.
    pub static WRITES: AtomicU32 = AtomicU32::new(0);

    impl Memory for Game {
        fn read(&self, at: usize, to: &mut [u8]) -> bool {
            win::read_into(at, to).is_some()
        }

        fn write_x(&mut self, object: usize, x: i16) -> bool {
            let mut about = MEMORY_BASIC_INFORMATION::default();
            // SAFETY: only writes what it is given, with its size.
            if unsafe { VirtualQuery(object as *const _, &mut about, size_of_val(&about)) } == 0 {
                return false;
            }
            let end = (about.BaseAddress as usize).saturating_add(about.RegionSize);
            // The heap of the game: memory of its own, for data, without a guard or anything else.
            let plain = about.State == MEM_COMMIT && about.Type == MEM_PRIVATE && about.Protect == PAGE_READWRITE;
            if !plain || object.saturating_add(SIZE) > end {
                return false;
            }
            let (bytes, mut done) = (x.to_le_bytes(), 0);
            // SAFETY: writes these two bytes. A bad address makes the call fail; it does not fault. The object is the compass:
            // the game's own code has its address in the global that we read in this frame, on the thread that would free it, and
            // `Compass::from` knows all of its values. Any number is good at `X`, as the game takes any from its own function.
            let ok = unsafe {
                let at = (object + X) as *const _;
                WriteProcessMemory(GetCurrentProcess(), at, bytes.as_ptr().cast(), bytes.len(), &mut done)
            };
            let written = ok != 0 && done == bytes.len();
            WRITES.fetch_add(written.into(), Relaxed);
            written
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const GLOBAL: usize = 0x38_6803C;
    const OBJECT: usize = 0x1234_5678;

    /// A game with a compass. Counts what is read, and keeps what is written.
    #[derive(Clone)]
    struct Fake {
        pointer: Option<u32>,
        object: [u8; SIZE],
        at: usize,
        readable: bool,
        writable: bool,
        reads: std::cell::Cell<u32>,
        writes: Vec<i16>,
    }

    impl Memory for Fake {
        fn read(&self, at: usize, to: &mut [u8]) -> bool {
            self.reads.set(self.reads.get() + 1);
            match (at, self.pointer) {
                (GLOBAL, Some(pointer)) => to.copy_from_slice(&pointer.to_le_bytes()),
                (at, _) if at == self.at && self.readable => to.copy_from_slice(&self.object),
                _ => return false,
            }
            true
        }

        fn write_x(&mut self, object: usize, x: i16) -> bool {
            assert_eq!(object, self.at, "a wrong place");
            if self.writable {
                self.set_x(x);
                self.writes.push(x);
            }
            self.writable
        }
    }

    impl Fake {
        fn new() -> Self {
            let mut object = [0xCD; SIZE]; // what the game does not set stays as it was
            object[0x0D] = 3;
            object[0x20..0x24].copy_from_slice(&0x80i32.to_le_bytes());
            object[0x24..0x28].copy_from_slice(&1.0f32.to_le_bytes());
            object[0x28..0x2F].copy_from_slice(&[0x58, 0, 0x1A, 0x02, 0x2A, 0, 1]);
            for (at, n) in [(0x30, 1.0f32), (0x34, 32.0), (0x38, 16.0)] {
                object[at..at + 4].copy_from_slice(&n.to_le_bytes());
            }
            let (pointer, reads) = (Some(OBJECT as u32), Default::default());
            Self { pointer, object, at: OBJECT, readable: true, writable: true, reads, writes: vec![] }
        }

        fn set_x(&mut self, x: i16) {
            self.object[X..X + 2].copy_from_slice(&x.to_le_bytes());
        }

        fn x(&self) -> i16 {
            i16::from_le_bytes([self.object[X], self.object[X + 1]])
        }

        fn state(&mut self, state: u8) {
            self.object[0x0D] = state;
        }

        /// The game shows its compass anew.
        fn show(&mut self) {
            self.set_x(88);
            self.state(1);
        }
    }

    fn hidden() -> (Hider, Fake) {
        let (mut hider, mut game) = (Hider::default(), Fake::new());
        assert_eq!(hider.look(true, Some(GLOBAL), &mut game), None);
        assert_eq!((game.x(), &game.writes[..]), (AWAY, &[AWAY][..]));
        (hider, game)
    }

    #[track_caller]
    fn looks(hider: &mut Hider, game: &mut Fake, want: bool, says: Option<Why>, x: i16, writes: usize) {
        assert_eq!(hider.look(want, Some(GLOBAL), game), says);
        assert_eq!((game.x(), game.writes.len()), (x, writes));
    }

    #[test]
    fn off_means_that_nothing_is_written_or_read() {
        let (mut hider, mut game) = (Hider::default(), Fake::new());
        for state in [0, 1, 2, 3, 4, 0, 1] {
            game.state(state);
            looks(&mut hider, &mut game, false, None, 88, 0);
        }
        game.set_x(AWAY);
        looks(&mut hider, &mut game, false, None, AWAY, 0);
        assert_eq!(game.reads.get(), 0);
    }

    #[test]
    fn only_the_one_number_changes_and_only_once() {
        let (mut hider, mut game) = hidden();
        let mut as_before = Fake::new();
        as_before.set_x(AWAY);
        assert_eq!(game.object, as_before.object);
        (0..1000).for_each(|_| looks(&mut hider, &mut game, true, None, AWAY, 1));
    }

    #[test]
    fn it_is_written_again_only_after_the_game_has_set_it() {
        let (mut hider, mut game) = hidden();
        let mut writes = 1;
        // Through all states, or with some that nobody saw between two frames.
        for states in [&[3, 4, 0][..], &[4], &[3], &[2, 4], &[0]] {
            for state in states {
                game.state(*state);
                looks(&mut hider, &mut game, true, None, AWAY, writes);
            }
            game.show();
            writes += 1;
            looks(&mut hider, &mut game, true, None, AWAY, writes);
            for state in [2, 3] {
                game.state(state);
                looks(&mut hider, &mut game, true, None, AWAY, writes);
            }
        }
    }

    #[test]
    fn a_hidden_compass_is_left_alone_until_it_shows() {
        let (mut hider, mut game) = (Hider::default(), Fake::new());
        game.state(0);
        looks(&mut hider, &mut game, true, None, 88, 0);
        game.show();
        looks(&mut hider, &mut game, true, None, AWAY, 1);
    }

    #[test]
    fn switched_off_it_is_back_where_it_was() {
        for before in [88, 130, 500, -3000] {
            let (mut hider, mut game) = (Hider::default(), Fake::new());
            game.set_x(before);
            looks(&mut hider, &mut game, true, None, AWAY, 1);
            looks(&mut hider, &mut game, false, None, before, 2);
            looks(&mut hider, &mut game, false, None, before, 2);
        }
        // Of what the game has set last.
        let (mut hider, mut game) = hidden();
        game.state(0);
        looks(&mut hider, &mut game, true, None, AWAY, 1);
        game.show();
        game.set_x(120);
        looks(&mut hider, &mut game, true, None, AWAY, 2);
        looks(&mut hider, &mut game, false, None, 120, 3);
    }

    #[test]
    fn given_back_only_if_our_number_is_still_there() {
        let (mut hider, mut game) = hidden();
        game.set_x(300);
        looks(&mut hider, &mut game, false, None, 300, 1);
        // Nor what somebody else has put away like we do.
        let (mut hider, mut game) = (Hider::default(), Fake::new());
        game.set_x(AWAY);
        looks(&mut hider, &mut game, true, None, AWAY, 0);
        looks(&mut hider, &mut game, false, None, AWAY, 0);
        // Nor into another object, even with that number.
        let (mut hider, mut game) = hidden();
        (game.at, game.pointer) = (OBJECT + 64, Some(OBJECT as u32 + 64));
        looks(&mut hider, &mut game, false, None, AWAY, 1);
        // Nor when there is none any more.
        let (mut hider, mut game) = hidden();
        game.pointer = Some(0);
        looks(&mut hider, &mut game, false, None, AWAY, 1);
        game.pointer = Some(OBJECT as u32);
        looks(&mut hider, &mut game, false, None, AWAY, 1);
    }

    #[test]
    fn another_addon_that_moves_it_wins() {
        // Also with the number that the game itself would set.
        for theirs in [500, 88] {
            let (mut hider, mut game) = hidden();
            game.set_x(theirs);
            looks(&mut hider, &mut game, true, Some(Why::Another), theirs, 1);
            assert!(hider.available(Some(GLOBAL)));
            for _ in 0..100 {
                game.show();
                game.set_x(theirs);
                looks(&mut hider, &mut game, true, None, theirs, 1); // and says it once
            }
            looks(&mut hider, &mut game, false, None, theirs, 1);
            looks(&mut hider, &mut game, true, None, AWAY, 2);
        }
        // One that does so in every frame, whatever the game does.
        let (mut hider, mut game) = (Hider::default(), Fake::new());
        for state in [0, 0, 1, 1, 2, 3, 4, 0, 1, 2, 3] {
            game.state(state);
            game.set_x(500);
            hider.look(true, Some(GLOBAL), &mut game);
        }
        assert_eq!(game.writes, [AWAY]);
    }

    #[test]
    fn a_new_compass_after_the_login_screen() {
        let (mut hider, mut game) = hidden();
        game.pointer = Some(0);
        looks(&mut hider, &mut game, true, None, AWAY, 1);
        // At the same place as the old one, or elsewhere.
        for at in [OBJECT, OBJECT + 256] {
            let writes = game.writes.len();
            (game.at, game.pointer) = (at, Some(at as u32));
            game.show();
            looks(&mut hider, &mut game, true, None, AWAY, writes + 1);
        }
        // Freed and made between two frames, at the same place.
        game.state(3);
        looks(&mut hider, &mut game, true, None, AWAY, 3);
        game.state(0);
        game.set_x(88);
        looks(&mut hider, &mut game, true, None, 88, 3);
        game.show();
        looks(&mut hider, &mut game, true, None, AWAY, 4);
    }

    /// Everything that can be wrong around the object.
    fn broken() -> Vec<Fake> {
        let with = |f: &dyn Fn(&mut Fake)| {
            let mut game = Fake::new();
            f(&mut game);
            game
        };
        let mut all = vec![
            with(&|g| g.pointer = None),
            with(&|g| g.pointer = Some(OBJECT as u32 + 2)),
            with(&|g| g.pointer = Some(4)),
            with(&|g| g.pointer = Some(u32::MAX - 3)),
            with(&|g| g.readable = false),
            with(&|g| g.object = [0; SIZE]),
            with(&|g| g.object = [0xFF; SIZE]),
            with(&|g| g.object = [0xDD; SIZE]), // as some heaps leave what was freed
            with(&|g| g.object = [0xCC; SIZE]),
        ];
        let bad: [(usize, &[u8]); 15] = [
            (0x0D, &[5]),
            (0x0D, &[0xFF]),
            (0x20, &(-1i32).to_le_bytes()),
            (0x20, &0x81i32.to_le_bytes()),
            (0x24, &f32::NAN.to_le_bytes()),
            (0x24, &1.5f32.to_le_bytes()),
            (0x28, &20_000i16.to_le_bytes()),
            (0x2A, &(-20_000i16).to_le_bytes()),
            (0x2C, &[0x2B, 0]),
            (0x2C, &[0x2A, 1]),
            (0x2E, &[2]),
            (0x30, &0.0f32.to_le_bytes()),
            (0x34, &f32::INFINITY.to_le_bytes()),
            (0x38, &(-16.0f32).to_le_bytes()),
            (0x38, &f32::NAN.to_le_bytes()),
        ];
        all.extend(bad.map(|(at, bytes)| with(&|g| g.object[at..at + bytes.len()].copy_from_slice(bytes))));
        all
    }

    #[test]
    fn nothing_is_written_where_something_is_wrong() {
        for (n, wrong) in broken().into_iter().enumerate() {
            let (mut hider, mut game) = (Hider::default(), wrong.clone());
            assert_eq!(hider.look(true, Some(GLOBAL), &mut game), Some(Why::Wrong), "{n}");
            assert!(!hider.available(Some(GLOBAL)) && game.writes.is_empty(), "{n}");
            // It is not looked at again, also when it is right later.
            let mut good = Fake::new();
            hider.look(true, Some(GLOBAL), &mut good);
            assert_eq!((good.reads.get(), good.writes.len()), (0, 0), "{n}");
            // The next start or character tries it again.
            looks(&mut hider, &mut good, false, None, 88, 0);
            looks(&mut hider, &mut good, true, None, AWAY, 1);

            // The same while ours is in it, both when it stays and when it should be given back.
            for want in [true, false] {
                let (mut hider, _) = hidden();
                let mut game = wrong.clone();
                assert_eq!(hider.look(want, Some(GLOBAL), &mut game), want.then_some(Why::Wrong), "{n}");
                assert!(game.writes.is_empty(), "{n}");
            }
        }
    }

    #[test]
    fn memory_that_cannot_be_written() {
        let (mut hider, mut game) = (Hider::default(), Fake { writable: false, ..Fake::new() });
        assert_eq!(hider.look(true, Some(GLOBAL), &mut game), Some(Why::Wrong));
        assert_eq!((game.x(), game.writes.len()), (88, 0));
        looks(&mut hider, &mut game, false, None, 88, 0);
    }

    #[test]
    fn given_back_when_what_was_wrong_is_right_again() {
        for wrong in broken() {
            let (mut hider, good) = hidden();
            let mut game = wrong;
            assert_eq!(hider.look(true, Some(GLOBAL), &mut game), Some(Why::Wrong));
            let mut game = good.clone();
            looks(&mut hider, &mut game, true, None, AWAY, 1); // not while it is wanted
            looks(&mut hider, &mut game, false, None, 88, 2);
            looks(&mut hider, &mut game, false, None, 88, 2);
        }
        // The page could not be written for a while.
        let (mut hider, mut game) = hidden();
        game.writable = false;
        looks(&mut hider, &mut game, false, None, AWAY, 1);
        game.writable = true;
        looks(&mut hider, &mut game, false, None, 88, 2);
    }

    /// Ours has a number of bytes that a compass can have, whatever is there: nothing random passes for one.
    #[test]
    fn random_memory_is_no_compass() {
        let mut seed = 7u64;
        for _ in 0..200_000 {
            let object = std::array::from_fn(|_| {
                seed = seed.wrapping_mul(6_364_136_223_846_793_005).wrapping_add(1_442_695_040_888_963_407);
                (seed >> 40) as u8
            });
            assert!(Compass::from(&object).is_none());
        }
    }

    fn code() -> Vec<u8> {
        let bytes =
            |text: &str| -> Vec<u8> { text.split(' ').map(|b| u8::from_str_radix(b, 16).unwrap_or(0x11)).collect() };
        let global = (GLOBAL as u32).to_le_bytes();
        let (mut draw, mut set_x) = (bytes(DRAW), bytes(SET_X));
        draw[2..6].copy_from_slice(&global);
        draw[31..35].copy_from_slice(&global);
        set_x[1..5].copy_from_slice(&global);
        [&[0x90; 9][..], &draw, &[0x90; 7], &set_x, &[0x90; 5], &bytes(NEW), &[0x90; 3]].concat()
    }

    #[test]
    fn found_only_when_all_of_the_code_agrees() {
        assert_eq!(find_compass(&code()), Some(GLOBAL));
        assert_eq!(find_compass(&[]), None);
        // Any other byte that a signature has, or another address.
        let (draw, set_x) = (9, 9 + 41 + 7);
        for at in [draw, draw + 2, draw + 9, draw + 28, draw + 31, draw + 40, set_x, set_x + 3, set_x + 17, set_x + 30]
        {
            let mut other = code();
            other[at] ^= 1;
            assert_eq!(find_compass(&other), None, "{at}");
        }
        // Twice.
        assert_eq!(find_compass(&[code(), code()].concat()), None);
        for part in [draw..draw + 41, set_x..set_x + 19, set_x + 24..code().len()] {
            assert_eq!(find_compass(&[code(), code()[part].to_vec()].concat()), None);
        }

        let mut hider = Hider::default();
        let mut game = Fake::new();
        assert_eq!(hider.look(true, None, &mut game), Some(Why::Unknown));
        assert!(!hider.available(None) && game.reads.get() == 0 && game.writes.is_empty());
    }
}
