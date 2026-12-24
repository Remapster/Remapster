//! Lines for the game's chat. Every thread has its own queue to the launcher's thread, so none of them waits for another.
use crate::addon::own;
use rm_core::swap::{Receiver, Sender, queue};
use std::sync::{Mutex, OnceLock};

/// Whose line it is.
#[derive(Clone, Copy)]
pub enum Line {
    Launcher,
    Drawing,
    Tiles,
}

struct Ends {
    say: Mutex<Sender<String>>,
    hear: Mutex<Receiver<String>>,
}

static LINES: OnceLock<[Ends; 3]> = OnceLock::new();

/// Once, at load, before any other thread of ours runs.
pub fn open() {
    LINES.get_or_init(|| {
        std::array::from_fn(|_| {
            let (say, hear) = queue(16);
            Ends { say: Mutex::new(say), hear: Mutex::new(hear) }
        })
    });
}

impl Line {
    /// A line that finds its queue full is lost: nobody has read the 16 before it.
    pub fn say(self, text: impl Into<String>) {
        if let Some(mut say) = LINES.get().and_then(|l| own(&l[self as usize].say)) {
            let _ = say.send(text.into());
        }
    }
}

/// The next line to print, on the launcher's thread.
pub fn next() -> Option<String> {
    LINES.get()?.iter().find_map(|l| own(&l.hear)?.receive())
}
