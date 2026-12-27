//! Files that are always whole, whatever happens to the game while it writes one: another file first, then that takes the place.
use std::{
    fs,
    io::{self, Write},
    path::{Path, PathBuf},
    process,
    sync::atomic::{AtomicU32, Ordering::Relaxed},
    thread::sleep,
    time::{Duration, Instant, SystemTime},
};

/// What a game left behind that ended while it wrote. No game writes for so long.
pub const OLD: Duration = Duration::from_secs(3600);
/// How long a file that somebody has open is waited for.
const PATIENCE: Duration = Duration::from_millis(100);

/// Writes a new file beside `path`. `put` gets that one and puts it there with `replace`, or leaves it if it should not be there after
/// all. Nothing stays of a try that fails.
pub fn write(path: &Path, data: &[u8], put: impl FnOnce(&Path) -> io::Result<()>) -> io::Result<()> {
    fs::create_dir_all(path.parent().unwrap_or(path))?;
    let new = beside(path);
    let mut file = fs::File::create_new(&new)?;
    let written = file.write_all(data).and_then(|()| file.sync_all());
    drop(file);
    let done = written.and_then(|()| put(&new));
    _ = fs::remove_file(&new); // if it is still there
    done
}

/// Puts the new file in the place of `path`. On Windows that fails while somebody has the old one open, and most often that is for a
/// moment only: another game, or a program that looks for viruses.
pub fn replace(new: &Path, path: &Path) -> io::Result<()> {
    let since = Instant::now();
    loop {
        match fs::rename(new, path) {
            Err(_) if cfg!(windows) && since.elapsed() < PATIENCE => sleep(Duration::from_millis(5)),
            done => return done,
        }
    }
}

/// No other game has one with its name, as two can write at once. It begins with a dot, so that nobody takes it for a package.
pub fn beside(path: &Path) -> PathBuf {
    static NEXT: AtomicU32 = AtomicU32::new(0);
    // Two games can have the same number, each in a Windows of its own.
    let time = SystemTime::now().duration_since(SystemTime::UNIX_EPOCH).map_or(0, |t| t.as_nanos());
    let name = path.file_name().unwrap_or_default().to_string_lossy();
    path.with_file_name(format!(".{name}-{}-{}-{time}.new", process::id(), NEXT.fetch_add(1, Relaxed)))
}

/// Takes away what games left that ended while they wrote.
pub fn clean(folder: &Path) {
    let number = |part: Option<&str>| part.is_some_and(|p| !p.is_empty() && p.bytes().all(|b| b.is_ascii_digit()));
    for entry in fs::read_dir(folder).into_iter().flatten().flatten() {
        let name = entry.file_name().to_string_lossy().into_owned();
        let is_ours = name.strip_prefix('.').and_then(|n| n.strip_suffix(".new")).is_some_and(|name| {
            let mut parts = name.rsplit('-');
            number(parts.next()) && number(parts.next()) && parts.next().is_some()
        });
        let time = || entry.metadata().ok()?.modified().ok()?.elapsed().ok();
        if is_ours && time().is_some_and(|age| age > OLD) {
            _ = fs::remove_file(entry.path());
        }
    }
}

/// This file, or one that is not there yet, cannot be written until the function that comes back is called. It has to be there on
/// Windows, where somebody has it open.
#[cfg(test)]
pub fn held(path: &Path) -> impl FnOnce() + use<> {
    #[cfg(windows)]
    {
        use std::os::windows::fs::OpenOptionsExt;
        let open = fs::File::options().read(true).share_mode(1).open(path).unwrap(); // others may read it, and no more
        move || drop(open)
    }
    #[cfg(not(windows))]
    {
        let folder = path.parent().unwrap().to_path_buf();
        let before = fs::metadata(&folder).unwrap().permissions();
        let mut locked = before.clone();
        locked.set_readonly(true);
        fs::set_permissions(&folder, locked).unwrap();
        move || fs::set_permissions(&folder, before).unwrap()
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::env;

    fn folder(name: &str) -> PathBuf {
        let folder = env::temp_dir().join(format!("remapster2-whole-{name}-{}", process::id()));
        _ = fs::remove_dir_all(&folder);
        fs::create_dir_all(&folder).unwrap();
        folder
    }

    /// As when somebody sends one command to all of their games.
    #[test]
    fn of_two_that_write_at_once_one_is_there_and_whole() {
        let folder = folder("two");
        let path = folder.join("default.toml");
        let texts = [vec![b'a'; 100], vec![b'b'; 60_000]];
        std::thread::scope(|s| {
            for text in &texts {
                // On Windows somebody always has it open here, so not every try ends well. What is there has to be whole all the same.
                let once = || assert!(write(&path, text, |new| replace(new, &path)).is_ok() || cfg!(windows));
                s.spawn(move || (0..200).for_each(|_| once()));
            }
            (0..2000).filter_map(|_| fs::read(&path).ok()).for_each(|there| assert!(texts.contains(&there)));
        });
        assert_eq!(fs::read_dir(&folder).unwrap().count(), 1);
        fs::remove_dir_all(folder).unwrap();
    }

    #[test]
    fn a_try_that_fails_leaves_nothing() {
        let folder = folder("fails");
        let path = folder.join("default.toml");
        fs::write(&path, "old").unwrap();
        assert!(write(&path, b"new", |_| Err(io::ErrorKind::StorageFull.into())).is_err());
        assert_eq!((fs::read_dir(&folder).unwrap().count(), fs::read(&path).unwrap()), (1, b"old".to_vec()));
        // What a player calls like that is not ours.
        for (name, goes) in
            [(".x.toml-12-34.new", true), ("x-12-34.new", false), (".x-new.new", false), (".12-34.new", false)]
        {
            fs::write(folder.join(name), "").unwrap();
            let file = fs::File::options().write(true).open(folder.join(name)).unwrap();
            file.set_modified(SystemTime::now() - 2 * OLD).unwrap();
            drop(file);
            clean(&folder);
            assert_eq!(!folder.join(name).exists(), goes, "{name}");
        }
        fs::remove_dir_all(folder).unwrap();
    }

    /// Somebody who has the old one open for a moment, as another game that reads it.
    #[test]
    fn a_file_that_is_held_is_waited_for() {
        let folder = folder("held");
        let path = folder.join("default.toml");
        fs::write(&path, "old").unwrap();
        let try_it = || write(&path, b"new", |new| replace(new, &path));
        let release = held(&path);
        assert!(try_it().is_err() && fs::read(&path).unwrap() == b"old");
        release();
        if cfg!(windows) {
            let release = held(&path);
            std::thread::scope(|s| {
                s.spawn(|| {
                    sleep(PATIENCE / 3);
                    release();
                });
                try_it().unwrap();
            });
        } else {
            try_it().unwrap();
        }
        assert_eq!((fs::read_dir(&folder).unwrap().count(), fs::read(&path).unwrap()), (1, b"new".to_vec()));
        fs::remove_dir_all(folder).unwrap();
    }
}
