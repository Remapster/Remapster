//! Where the game's own windows are, so that a click on one of them is the game's although our map lies under it. Nothing is written
//! and none of the game's code is called. The memory is read in a way that can fail and never faults, and what cannot be true counts
//! as not known.
use crate::search::{find, number, target};
use rm_core::draw::Rect;

/// Goes through the list of windows, whose address it loads twice, and leaves out those whose state is `HIDDEN`.
const LIST: &str = "B9 ?? ?? ?? ?? 33 FF E8 ?? ?? ?? ?? 85 C0 89 44 24 10 74 ?? BB 0E 00 00 00 8D 4C 24 10 51 B9 ?? ?? ?? ?? \
                    E8 ?? ?? ?? ?? 8B F0 85 F6 74 ?? 66 8B 46 38 66 85 C0 74 ?? 8B D0 23 D7 66 85 D2 74 ?? 39 5E 10";
/// The two functions that it calls. This one gives the first entry of the list.
const ITS_FIRST: [u8; 4] = [0x8B, 0x41, 0x04, 0xC3];
/// This one calls the next and leaves out a window that is `GONE`.
const NEXT_WINDOW: &str =
    "8B 44 24 04 50 E8 ?? ?? ?? ?? 85 C0 75 03 C2 04 00 8A 48 70 F6 D9 1B C9 F7 D1 23 C1 C2 04 00";
/// Goes on to the next entry that is not `UNUSED` and gives its window.
const NEXT: &str = "8B 4C 24 04 8B 01 85 C0 75 05 33 C0 C2 04 00 8A 50 14 84 D2 74 0E 8B 40 04 85 C0 74 ED 8A 50 14 84 D2 75 F2 \
                    8B 50 04 89 11 8B 40 10 C2 04 00";
/// Asks a window whether the mouse is on it.
const HAS: &str = "8B 54 24 04 56 0F BF 71 3C 8B 42 04 3B F0 7F 20 0F BF 71 40 3B F0 7C 18 8B 02 0F BF 51 3A 3B D0 7F 0E 0F BF 49 \
                   3E 3B C8 7C 06 B0 01 5E C2 04 00";
/// Keeps the mouse inside the width and the height that the windows have in all.
const LIMIT: &str = "0F BF 05 ?? ?? ?? ?? 39 46 04 7E 04 48 89 46 04 0F BF 05 ?? ?? ?? ?? 39 46 08 7E 04";

// In the list.
const FIRST: usize = 0x04;
const ACTIVE: usize = 0x54;
const SCREEN: usize = 0x80;
// In an entry.
const FOLLOWS: usize = 0x04;
const WINDOW: usize = 0x10;
const UNUSED: usize = 0x14;
// In a window.
const STATE: usize = 0x10;
const HIDDEN: usize = 0x0E;
/// Left, top, right and bottom in 16 bits each. The last two are still inside.
const SIDES: usize = 0x3A;
const GONE: usize = 0x70;

/// The game has about ten.
const MOST: usize = 200;

/// The address of the list. `None` when this version of the game is not as we know it.
pub fn find_windows(code: &[u8]) -> Option<usize> {
    let one = |signature| if let [at] = find(code, signature)[..] { Some(at) } else { None };
    let (loop_, limit, next, _) = (one(LIST)?, one(LIMIT)?, one(NEXT)?, one(HAS)?);
    let list = number(code, loop_ + 1)?;
    let goes_to = target(code, loop_ + 36)?;
    let as_we_know_it = number(code, loop_ + 31)? == list
        && code.get(target(code, loop_ + 8)?..)?.starts_with(&ITS_FIRST)
        && find(code.get(goes_to..goes_to + 31)?, NEXT_WINDOW) == [0]
        && target(code, goes_to + 6)? == next
        && number(code, limit + 3)? == list + SCREEN
        && number(code, limit + 19)? == list + SCREEN + 2;
    as_we_know_it.then_some(list)
}

/// Puts the places of all windows that show into `to`, in pixels of a picture of this size. The game may draw them in another size and
/// stretch them. `None`: something is not as expected. `read` says so when it cannot read.
pub fn read(
    list: usize,
    picture: [u32; 2],
    read: impl Fn(usize, &mut [u8]) -> Option<()>,
    to: &mut Vec<Rect>,
) -> Option<()> {
    to.clear();
    let mut all = [0; SCREEN + 4];
    read(list, &mut all)?;
    let size = [short(&all, SCREEN), short(&all, SCREEN + 2)];
    if !size.iter().all(|n| (100..=16_384).contains(n)) {
        return None;
    }
    let scale = [0, 1].map(|i| picture[i] as f32 / f32::from(size[i]));
    let (mut entry, active) = (number(&all, FIRST)?, number(&all, ACTIVE)?);
    let mut found = active == 0;
    for _ in 0..MOST {
        if entry == 0 {
            // The one that has the keys and the mouse is one of them.
            return found.then_some(());
        }
        let mut e = [0; UNUSED + 1];
        read(entry, &mut e)?;
        let window = number(&e, WINDOW)?;
        if e[UNUSED] == 0 && window != 0 {
            let mut w = [0; GONE + 1];
            read(window, &mut w)?;
            found |= window == active;
            if number(&w, STATE)? != HIDDEN && w[GONE] == 0 {
                let sides = [0, 2, 4, 6].map(|n| short(&w, SIDES + n));
                if !sides.iter().all(|n| (-20_000..=20_000).contains(n)) {
                    return None;
                }
                let [left, top, right, bottom] = sides.map(f32::from);
                if left <= right && top <= bottom {
                    let ([x, y], [w, h]) = ([left, top], [right + 1.0 - left, bottom + 1.0 - top]);
                    to.push(Rect { x: x * scale[0], y: y * scale[1], w: w * scale[0], h: h * scale[1] });
                }
            }
        }
        entry = number(&e, FOLLOWS)?;
    }
    None
}

fn short(bytes: &[u8], at: usize) -> i16 {
    i16::from_le_bytes([bytes[at], bytes[at + 1]])
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeMap;

    const LIST_AT: usize = 0x38_229F0;
    const MAIN: [i16; 4] = [1792, 48, 1904, 250];
    const LOG: [i16; 4] = [16, 930, 1790, 1064];

    /// The memory of a game with these windows. The first one has the keys.
    struct Fake(BTreeMap<usize, Vec<u8>>);

    impl Fake {
        fn new(windows: &[[i16; 4]]) -> Self {
            let mut all = Self(BTreeMap::from([(LIST_AT, vec![0; 0x100])]));
            all.put(LIST_AT + SCREEN, &[1920i16, 1080].map(i16::to_le_bytes).concat());
            all.long(LIST_AT + FIRST, if windows.is_empty() { 0 } else { Self::entry(0) });
            all.long(LIST_AT + ACTIVE, if windows.is_empty() { 0 } else { Self::window(0) });
            for (n, sides) in windows.iter().enumerate() {
                all.0.insert(Self::entry(n), vec![0; 0x18]);
                all.0.insert(Self::window(n), vec![0; 0xC0]);
                all.long(Self::entry(n) + WINDOW, Self::window(n));
                all.long(Self::entry(n) + FOLLOWS, if n + 1 < windows.len() { Self::entry(n + 1) } else { 0 });
                all.put(Self::window(n) + SIDES, &sides.map(i16::to_le_bytes).concat());
            }
            all
        }

        fn entry(n: usize) -> usize {
            0x100_0000 + n * 0x20
        }

        fn window(n: usize) -> usize {
            0x200_0000 + n * 0x100
        }

        fn place(&self, at: usize) -> Option<(usize, usize)> {
            let (start, bytes) = self.0.range(..=at).next_back()?;
            (at - start < bytes.len()).then_some((*start, at - start))
        }

        fn put(&mut self, at: usize, bytes: &[u8]) {
            let (start, from) = self.place(at).unwrap();
            self.0.get_mut(&start).unwrap()[from..from + bytes.len()].copy_from_slice(bytes);
        }

        fn long(&mut self, at: usize, value: usize) {
            self.put(at, &(value as u32).to_le_bytes());
        }

        fn look(&self, picture: [u32; 2]) -> Option<Vec<[f32; 4]>> {
            let mut to = vec![Rect::default()];
            let from = |at: usize, to: &mut [u8]| {
                let (start, from) = self.place(at)?;
                to.copy_from_slice(self.0[&start].get(from..from + to.len())?);
                Some(())
            };
            read(LIST_AT, picture, from, &mut to)?;
            Some(to.iter().map(|r| [r.x, r.y, r.w, r.h]).collect())
        }
    }

    const PICTURE: [u32; 2] = [1920, 1080];
    const MAIN_AT: [f32; 4] = [1792.0, 48.0, 113.0, 203.0];
    const LOG_AT: [f32; 4] = [16.0, 930.0, 1775.0, 135.0];

    #[test]
    fn all_windows_that_show() {
        assert_eq!(Fake::new(&[]).look(PICTURE), Some(vec![]));
        assert_eq!(Fake::new(&[MAIN, LOG]).look(PICTURE), Some(vec![MAIN_AT, LOG_AT]));
        // Stretched, as with a larger interface.
        assert_eq!(Fake::new(&[MAIN]).look([3840, 1620]), Some(vec![[3584.0, 72.0, 226.0, 304.5]]));
    }

    #[test]
    fn those_that_the_game_does_not_show_are_left_out() {
        let leave_out: [fn(&mut Fake); 3] = [
            |f| f.long(Fake::window(0) + STATE, HIDDEN),
            |f| f.put(Fake::window(0) + GONE, &[1]),
            |f| f.put(Fake::window(0) + SIDES + 4, &[0; 2]), // its right side is left of the left one
        ];
        for change in leave_out {
            let mut game = Fake::new(&[MAIN, LOG]);
            change(&mut game);
            assert_eq!(game.look(PICTURE), Some(vec![LOG_AT]));
        }
        // An entry that is not used any more, with a window that is gone from memory.
        let mut game = Fake::new(&[MAIN, LOG, LOG]);
        game.put(Fake::entry(1) + UNUSED, &[1]);
        game.long(Fake::entry(1) + WINDOW, 0xDEAD_0000);
        assert_eq!(game.look(PICTURE), Some(vec![MAIN_AT, LOG_AT]));
    }

    #[test]
    fn whatever_cannot_be_true_is_not_known() {
        let wrong: [fn(&mut Fake); 7] = [
            |f| _ = f.0.remove(&LIST_AT),
            |f| f.long(LIST_AT + FIRST, 0x1234),
            |f| f.long(Fake::entry(1) + WINDOW, 0x1234),
            |f| f.long(Fake::entry(1) + FOLLOWS, Fake::entry(0)), // it goes round and round
            |f| f.long(LIST_AT + ACTIVE, 0x1234),
            |f| f.put(LIST_AT + SCREEN, &[0; 2]),
            |f| f.put(Fake::window(1) + SIDES, &i16::MIN.to_le_bytes()),
        ];
        for (n, change) in wrong.into_iter().enumerate() {
            let mut game = Fake::new(&[MAIN, LOG]);
            change(&mut game);
            assert_eq!(game.look(PICTURE), None, "{n}");
        }
    }

    #[test]
    fn a_game_without_the_code_that_we_know() {
        assert_eq!(find_windows(&[]), None);
        assert_eq!(find_windows(&[0x90; 4096]), None);
    }
}
