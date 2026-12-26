//! The guard around everything that the game or a launcher calls: no panic leaves it, so none reaches their code.
use crate::{addon, chat::Line, error_text, report};
use std::{
    cell::RefCell,
    panic::{AssertUnwindSafe, catch_unwind},
};

/// Every way in. The log shows the name after an error.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[repr(u32)]
pub enum Entry {
    Load,
    Start,
    Stop,
    State,
    Mouse,
    Keys,
    Pad,
    Command,
    Chat,
    SetRenderTarget,
    Draw,
    EndScene,
    Present,
    Reset,
    Tiles,
    Packets,
    Typing,
}

impl Entry {
    fn line(self) -> Line {
        use Entry::*;
        match self {
            Load | Start | Stop | State | Mouse | Keys | Pad | Command | Chat | Packets => Line::Launcher,
            SetRenderTarget | Draw | EndScene | Present | Reset | Typing => Line::Drawing,
            Tiles => Line::Tiles,
        }
    }
}

thread_local!(static WHY: RefCell<String> = const { RefCell::new(String::new()) });

/// Keeps the reason of a panic instead of printing it: a game has no console.
pub fn keep_reasons() {
    std::panic::set_hook(Box::new(|info| {
        let text = error_text::clean(info.payload_as_str().unwrap_or("no reason given"));
        let at = info.location().map(|l| format!(" ({}:{})", l.file(), l.line())).unwrap_or_default();
        WHY.with(|w| {
            if let Ok(mut w) = w.try_borrow_mut() {
                *w = format!("{text}{at}");
            }
        });
    }));
}

/// Runs `f`. After a panic the map is off, chat and the log say so, and the caller goes on with `fallback`. On the drawing thread only the
/// session that was running before is ended: the launcher may have started the next one meanwhile.
pub fn run<T>(entry: Entry, fallback: T, f: impl FnOnce() -> T) -> T {
    let session = addon::live();
    match caught(entry, f) {
        Ok(value) => value,
        Err(why) => {
            let line = entry.line();
            if !matches!(line, Line::Drawing) {
                addon::turn_off();
                // The launcher comes again with each frame and each move of the mouse, and may fail each time. The player hears of
                // it once, or when it was something that they asked for.
                if session != 0 || matches!(entry, Entry::Load | Entry::Start | Entry::Stop | Entry::Command) {
                    report::off(line, why);
                }
            } else if addon::end(session) {
                report::off(line, why);
            }
            fallback
        }
    }
}

/// Runs `f`; the text for the log after a panic.
pub fn caught<T>(entry: Entry, f: impl FnOnce() -> T) -> Result<T, String> {
    catch_unwind(AssertUnwindSafe(|| {
        // In these two the stand-in's panic comes later, in the middle of the work.
        #[cfg(feature = "standin")]
        if !matches!(entry, Entry::Reset | Entry::Draw) {
            crate::standin::panic_if_asked(entry);
        }
        f()
    }))
    .map_err(|payload| {
        std::mem::forget(payload); // its own drop could panic
        let why = WHY.with(|w| w.try_borrow_mut().map(|mut w| std::mem::take(&mut *w)).unwrap_or_default());
        format!("error in {entry:?}: {why}")
    })
}
