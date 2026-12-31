//! When the map turns itself off: one line for the player, and the rest in a small file that they can send to us.
use crate::{
    addon,
    chat::Line,
    error_text::{self, About},
    win,
};
use std::{
    fs,
    io::Write,
    path::{Path, PathBuf},
    sync::{
        OnceLock,
        atomic::{AtomicU32, Ordering::Relaxed},
    },
    time::Instant,
};

/// The version of the code, with the commit behind a + in a package. That of the maps is `MAPS`.
pub const VERSION: &str = match option_env!("REMAPSTER_VERSION") {
    Some(version) => version,
    None => env!("CARGO_PKG_VERSION"),
};
/// The number of the maps, from the pack. It has its own, as a new pack can be there while the game still has the old DLL.
static MAPS: AtomicU32 = AtomicU32::new(0);
/// A log that has grown to this begins again.
const LONGEST: u64 = 64 << 10;

/// What is not the same in both launchers.
pub struct Launcher {
    pub name: &'static str,
    /// As a player types it.
    pub command: &'static str,
    /// Where the players' folder is, as they find it.
    pub folder: &'static str,
}

struct Here {
    launcher: Launcher,
    folder: PathBuf,
    loaded: Instant,
}
static HERE: OnceLock<Here> = OnceLock::new();
const FILE: &str = "error.log";

pub fn open(launcher: Launcher, folder: PathBuf) {
    HERE.get_or_init(|| Here { launcher, folder, loaded: Instant::now() });
}

/// The tile thread has read the pack.
pub fn maps(version: u32) {
    MAPS.store(version, Relaxed);
}

pub fn version() -> String {
    let launcher = HERE.get().map_or("no launcher", |h| h.launcher.name);
    let whole = error_text::version(VERSION, MAPS.load(Relaxed));
    match whole.split_once('+') {
        Some((version, commit)) => format!("Remapster {version}, commit {commit}, for {launcher}"),
        None => format!("Remapster {whole}, built by hand, for {launcher}"),
    }
}

/// Our command, as a player types it.
pub fn command() -> &'static str {
    HERE.get().map_or("rmap", |here| here.launcher.command)
}

/// The map is off after an error, and `what` is for us.
pub fn off(line: Line, what: String) {
    if let Some(Here { launcher: Launcher { command, folder, .. }, .. }) = HERE.get() {
        line.say(format!(
            "The map turned itself off after an error. \"{command} show\" tries again. If it happens again, please send us this \
             file: {folder}/{FILE}"
        ));
    }
    log(what);
}

/// The map cannot run in this game, and `why` says what the player can do.
pub fn cannot(line: Line, why: &str) {
    line.say(why);
    log(why.into());
}

/// Writes `what` to the file. The thread for that ends by itself, and nobody waits for it: the caller may be the game.
pub fn log(what: String) {
    let writes = move || {
        let Some(here) = HERE.get() else { return };
        let _ = write(&here.folder, &error_text::entry(&what, &about(here)));
    };
    let _ = std::thread::Builder::new().name("remapster2 log".into()).spawn(writes);
}

fn about(here: &Here) -> About {
    let memory = win::memory();
    About {
        time: win::utc(),
        version: error_text::version(VERSION, MAPS.load(Relaxed)),
        launcher: here.launcher.name,
        seconds: here.loaded.elapsed().as_secs(),
        screen: addon::screen(),
        zone: addon::zone(),
        memory: [memory.used >> 20, memory.largest_free >> 20],
    }
}

fn write(folder: &Path, entry: &str) -> std::io::Result<()> {
    fs::create_dir_all(folder)?;
    let path = folder.join(FILE);
    let long = fs::metadata(&path).is_ok_and(|m| m.len() > LONGEST);
    let new = long || !path.exists();
    let mut file = fs::OpenOptions::new().create(true).append(!long).write(true).truncate(long).open(path)?;
    let head = if new { error_text::HEAD } else { "" };
    // All at once: two threads can be here.
    file.write_all(format!("{head}{entry}").replace('\n', "\r\n").as_bytes())
}
