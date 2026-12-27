//! The few things we ask of Windows, in safe wrappers.
use std::{
    ffi::{CStr, OsString},
    os::windows::ffi::OsStringExt,
    path::PathBuf,
    ptr::{null, null_mut},
};
use windows_sys::Win32::{
    Foundation::{CloseHandle, GENERIC_READ, HMODULE, HWND, INVALID_HANDLE_VALUE, RECT, SYSTEMTIME},
    Storage::FileSystem::{
        CreateFileA, FILE_ATTRIBUTE_NORMAL, FILE_SHARE_READ, FILE_SHARE_WRITE, OPEN_EXISTING, ReadFile,
    },
    System::{
        Diagnostics::Debug::ReadProcessMemory,
        LibraryLoader::*,
        Memory::*,
        SystemInformation::{GetSystemTime, GetTickCount},
        Threading::*,
    },
    UI::{Input::KeyboardAndMouse::*, WindowsAndMessaging::*},
};

/// Keeps the DLL in memory until the game closes, whatever a launcher unloads: hooks, a thread or another addon may still
/// come back to it.
pub fn pin() {
    let mut m = null_mut();
    let flags = GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_PIN;
    // SAFETY: with FROM_ADDRESS the name is an address inside the module, here our own code.
    unsafe { GetModuleHandleExW(flags, pin as *const () as *const u16, &mut m) };
}

/// The folder that this DLL was loaded from.
pub fn own_folder() -> Option<PathBuf> {
    let mut m = null_mut();
    let flags = GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT;
    let mut name = [0u16; 1024];
    // SAFETY: as in `pin`; the buffer's length goes with it.
    let length = unsafe {
        GetModuleHandleExW(flags, own_folder as *const () as *const u16, &mut m);
        GetModuleFileNameW(m, name.as_mut_ptr(), name.len() as u32)
    } as usize;
    // A path that did not fit fills the buffer.
    let path = name.get(..length).filter(|p| !p.is_empty() && p.len() < name.len())?;
    Some(PathBuf::from(OsString::from_wide(path)).parent()?.to_owned())
}

/// A file of the game, such as "ROM/0/14.DAT", from the folder that the game itself was loaded from. It is only read, and asked for
/// with the same call and the same way of writing the path as the game has: that is what XIPivot looks for, so the files of a mod come
/// through. `None`: it is not there, or longer than `most`.
pub fn game_file(name: &str, most: usize) -> Option<Vec<u8>> {
    let mut path = vec![0u8; 1024];
    // SAFETY: the name of the module ends with a zero, and the buffer's length goes with it.
    let length = unsafe {
        let game = GetModuleHandleA(c"FFXiMain.dll".as_ptr().cast());
        if game.is_null() { 0 } else { GetModuleFileNameA(game, path.as_mut_ptr(), path.len() as u32) }
    } as usize;
    path.truncate(length);
    // No second byte of a letter in the code pages of the game is a stroke that is followed by this name.
    let folder = path.len().checked_sub("FFXiMain.dll".len()).filter(|_| length < 1024)?;
    path.truncate(folder);
    path.extend(b"//");
    path.extend(name.bytes().chain([0]));
    let mut content = vec![0; most + 1];
    let mut got = 0;
    // SAFETY: the path ends with a zero. The handle is used only if it is one, and closed once. At most `content.len()` bytes are written.
    unsafe {
        let share = FILE_SHARE_READ | FILE_SHARE_WRITE;
        let file =
            CreateFileA(path.as_ptr(), GENERIC_READ, share, null(), OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, null_mut());
        if file == INVALID_HANDLE_VALUE {
            return None;
        }
        let ok = ReadFile(file, content.as_mut_ptr(), content.len() as u32, &mut got, null_mut());
        CloseHandle(file);
        (ok != 0).then_some(())?;
    }
    content.truncate(got as usize);
    (got as usize <= most).then_some(content)
}

pub fn lowest_priority() {
    // SAFETY: the handle always means the calling thread.
    unsafe { SetThreadPriority(GetCurrentThread(), THREAD_PRIORITY_LOWEST) };
}

/// Whether the process still has this much address space in one piece. 32-bit games run out of that before memory.
pub fn has_free_block(bytes: usize) -> bool {
    // SAFETY: reserves a range that nobody else has, touches nothing, and gives it back.
    unsafe {
        let p = VirtualAlloc(null(), bytes, MEM_RESERVE, PAGE_NOACCESS);
        !p.is_null() && VirtualFree(p, 0, MEM_RELEASE) != 0
    }
}

/// The game's address space. Its end is where a 32-bit game fails first.
pub struct Memory {
    /// In use or kept for somebody.
    pub used: usize,
    pub largest_free: usize,
    pub handles: u32,
}

/// Goes through all of it, which takes a few milliseconds. So only when somebody asks, or after an error.
pub fn memory() -> Memory {
    let mut m = Memory { used: 0, largest_free: 0, handles: 0 };
    let mut about = MEMORY_BASIC_INFORMATION::default();
    let mut at = 0usize;
    // SAFETY: both only write what they are given, with its size. An address behind the last one makes the first fail.
    unsafe {
        while VirtualQuery(at as *const _, &mut about, size_of_val(&about)) != 0 {
            if about.State == MEM_FREE {
                m.largest_free = m.largest_free.max(about.RegionSize);
            } else {
                m.used += about.RegionSize;
            }
            let Some(next) = (about.BaseAddress as usize).checked_add(about.RegionSize).filter(|next| *next > at)
            else {
                break;
            };
            at = next;
        }
        GetProcessHandleCount(GetCurrentProcess(), &mut m.handles);
    }
    m
}

/// Year, month, day, hour, minute and second.
pub fn utc() -> [u16; 6] {
    let mut t = SYSTEMTIME::default();
    // SAFETY: fills in what it is given.
    unsafe { GetSystemTime(&mut t) };
    [t.wYear, t.wMonth, t.wDay, t.wHour, t.wMinute, t.wSecond]
}

pub fn read_into(address: usize, to: &mut [u8]) -> Option<()> {
    let mut got = 0;
    // SAFETY: writes at most `to.len()` bytes to `to`. A bad address makes the call fail; it does not fault.
    let ok = unsafe {
        ReadProcessMemory(GetCurrentProcess(), address as *const _, to.as_mut_ptr().cast(), to.len(), &mut got)
    };
    (ok != 0 && got == to.len()).then_some(())
}

/// Reads memory of the game that may not be there.
pub fn read(address: usize) -> Option<usize> {
    let mut b = [0; 4];
    read_into(address, &mut b)?;
    Some(u32::from_le_bytes(b) as usize)
}

/// Where a loaded module's first section starts, which is its code, and a copy of it.
pub fn code(module: &CStr) -> Option<(usize, Vec<u8>)> {
    // SAFETY: the name ends with a zero.
    let base = unsafe { GetModuleHandleA(module.as_ptr().cast()) } as usize;
    if base == 0 {
        return None;
    }
    let header = base + read(base + 0x3C)?;
    let section = header + 24 + (read(header + 20)? & 0xFFFF);
    let (size, start) = (read(section + 8)?, base + read(section + 12)?);
    let mut code = vec![0; size.min(64 << 20)];
    read_into(start, &mut code)?;
    Some((start, code))
}

pub fn export(module: &CStr, name: &CStr) -> Option<unsafe extern "system" fn() -> isize> {
    // SAFETY: both names end with a zero. A module that is not loaded gives null, which has no exports.
    unsafe {
        let m: HMODULE = GetModuleHandleA(module.as_ptr().cast());
        if m.is_null() { None } else { GetProcAddress(m, name.as_ptr().cast()) }
    }
}

/// Width and height of what a window shows inside its border.
pub fn client_size(window: HWND) -> Option<[f32; 2]> {
    let mut r = RECT::default();
    // SAFETY: a window that is gone makes the call fail.
    let ok = unsafe { GetClientRect(window, &mut r) } != 0;
    (ok && r.right > 0 && r.bottom > 0).then_some([r.right as f32, r.bottom as f32])
}

pub fn is_minimized(window: HWND) -> bool {
    // SAFETY: a window that is gone is none.
    unsafe { IsIconic(window) != 0 }
}

/// The clock that input events carry.
pub fn milliseconds() -> u32 {
    // SAFETY: takes nothing.
    unsafe { GetTickCount() }
}

const MODIFIERS: [VIRTUAL_KEY; 3] = [VK_CONTROL, VK_MENU, VK_SHIFT];

/// Whether Ctrl, Alt and Shift are down now. Asked for when it matters: whoever keeps count of their events is wrong after Alt+Tab,
/// when another window gets the release.
pub fn modifiers_now() -> [bool; 3] {
    // SAFETY: takes any key code.
    MODIFIERS.map(|key| unsafe { GetAsyncKeyState(key.into()) } < 0)
}

/// Whether they were down when the message came about that this thread handles. By now they can be up.
pub fn modifiers_of_message() -> [bool; 3] {
    // SAFETY: takes any key code.
    MODIFIERS.map(|key| unsafe { GetKeyState(key.into()) } < 0)
}

/// Whether the left button is down now, the right one for who has swapped them.
pub fn left_button() -> bool {
    // SAFETY: both take any number. `GetAsyncKeyState` knows the buttons by their place on the mouse.
    unsafe {
        let button = if GetSystemMetrics(SM_SWAPBUTTON) != 0 { VK_RBUTTON } else { VK_LBUTTON };
        GetAsyncKeyState(button.into()) < 0
    }
}

/// Writes to a page that may be read-only.
///
/// # Safety
/// `at` is an aligned `usize` in memory that is there, and whoever reads it can deal with the new value.
pub unsafe fn write_protected(at: *mut usize, value: usize) -> Result<(), ()> {
    let mut old = 0;
    // SAFETY: the caller's promise. The page stays executable meanwhile, as other threads may run code that lies on it.
    unsafe {
        if VirtualProtect(at.cast(), size_of::<usize>(), PAGE_EXECUTE_READWRITE, &mut old) == 0 {
            return Err(());
        }
        at.write_volatile(value);
        VirtualProtect(at.cast(), size_of::<usize>(), old, &mut old);
    }
    Ok(())
}
