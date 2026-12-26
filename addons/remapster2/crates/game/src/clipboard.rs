//! Puts a text on the Windows clipboard, and gets one from there, without the game ever waiting for it.
//!
//! Both can ask whoever filled the clipboard last, and a program that hangs does not answer. So this has a thread of its own,
//! which ends by itself. Nobody waits for it, and while it is stuck nothing else is copied or pasted.
use std::{
    ptr::{copy_nonoverlapping, null, null_mut},
    sync::atomic::{AtomicBool, Ordering::SeqCst},
};
use windows_sys::{
    Win32::{
        Foundation::GlobalFree,
        System::{
            DataExchange::{CloseClipboard, EmptyClipboard, GetClipboardData, OpenClipboard, SetClipboardData},
            Memory::{GMEM_MOVEABLE, GlobalAlloc, GlobalLock, GlobalSize, GlobalUnlock},
        },
        UI::WindowsAndMessaging::{CreateWindowExW, DestroyWindow, HWND_MESSAGE},
    },
    w,
};

const CF_UNICODETEXT: u32 = 13;

static BUSY: AtomicBool = AtomicBool::new(false);

/// Does nothing when the clipboard is in use.
pub fn copy(text: String) {
    aside(move || put(&text));
}

/// Gives the text of the clipboard to `then`, on another thread, if there is one.
pub fn paste(then: impl FnOnce(String) + Send + 'static) {
    aside(move || _ = get().map(then));
}

fn aside(work: impl FnOnce() + Send + 'static) {
    if BUSY.swap(true, SeqCst) {
        return;
    }
    let works = std::thread::Builder::new().name("remapster2 clipboard".into()).spawn(move || {
        work();
        BUSY.store(false, SeqCst);
    });
    if works.is_err() {
        BUSY.store(false, SeqCst);
    }
}

fn get() -> Option<String> {
    // Far more than the longest name.
    const MOST: usize = 4096;
    // SAFETY: Windows gives a block of that many bytes, which stays while the clipboard is open. It is this thread's, which closes it.
    unsafe {
        if OpenClipboard(null_mut()) == 0 {
            return None;
        }
        let block = GetClipboardData(CF_UNICODETEXT);
        let from = if block.is_null() { null() } else { GlobalLock(block).cast::<u16>().cast_const() };
        let text = (!from.is_null()).then(|| {
            let text = std::slice::from_raw_parts(from, (GlobalSize(block) / 2).min(MOST));
            let end = text.iter().position(|c| *c == 0).unwrap_or(text.len());
            let text = String::from_utf16_lossy(&text[..end]);
            GlobalUnlock(block);
            text
        });
        CloseClipboard();
        text
    }
}

fn put(text: &str) {
    let text: Vec<u16> = text.encode_utf16().chain([0]).collect();
    // SAFETY: the block has room for all of `text` and belongs to us until the clipboard takes it, which gives a handle back.
    // Whatever cannot be had is null, and then the rest is not done. The window is of this thread, which also closes it: the
    // clipboard needs one as its owner, and it is not to be the game's. The text stays when its owner is gone.
    unsafe {
        let block = GlobalAlloc(GMEM_MOVEABLE, size_of_val(&text[..]));
        if block.is_null() {
            return;
        }
        let mut taken = false;
        let to = GlobalLock(block).cast::<u16>();
        if !to.is_null() {
            copy_nonoverlapping(text.as_ptr(), to, text.len());
            GlobalUnlock(block);
            let window =
                CreateWindowExW(0, w!("STATIC"), null(), 0, 0, 0, 0, 0, HWND_MESSAGE, null_mut(), null_mut(), null());
            if !window.is_null() {
                if OpenClipboard(window) != 0 {
                    taken = EmptyClipboard() != 0 && !SetClipboardData(CF_UNICODETEXT, block).is_null();
                    CloseClipboard();
                }
                DestroyWindow(window);
            }
        }
        if !taken {
            GlobalFree(block);
        }
    }
}
