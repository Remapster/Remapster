//! Puts a text on the Windows clipboard without the game ever waiting for it.
//!
//! Emptying the clipboard asks whoever filled it last, and a program that hangs does not answer. So this has a thread of its own,
//! which ends by itself. Nobody waits for it, and while it is stuck nothing else is copied.
use std::{
    ptr::{copy_nonoverlapping, null, null_mut},
    sync::atomic::{AtomicBool, Ordering::SeqCst},
};
use windows_sys::{
    Win32::{
        Foundation::GlobalFree,
        System::{
            DataExchange::{CloseClipboard, EmptyClipboard, OpenClipboard, SetClipboardData},
            Memory::{GMEM_MOVEABLE, GlobalAlloc, GlobalLock, GlobalUnlock},
        },
        UI::WindowsAndMessaging::{CreateWindowExW, DestroyWindow, HWND_MESSAGE},
    },
    w,
};

const CF_UNICODETEXT: u32 = 13;

static BUSY: AtomicBool = AtomicBool::new(false);

/// Does nothing when the clipboard is in use.
pub fn copy(text: String) {
    if BUSY.swap(true, SeqCst) {
        return;
    }
    let copies =
        std::thread::Builder::new().name("remapster2 clipboard".into()).stack_size(64 << 10).spawn(move || {
            put(&text);
            BUSY.store(false, SeqCst);
        });
    if copies.is_err() {
        BUSY.store(false, SeqCst);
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
