//! Puts our package `paper.zip` into the player's folder `themes`, and a newer one in its place as long as the player did not change
//! it.
//!
//! The file `shipped-themes.toml` beside the settings has the hash of the one that we wrote last. It is not part of the settings: the
//! folder `themes` is one for all characters, and a reset leaves it alone.
use std::{
    fs,
    io::{self, Write},
    path::{Path, PathBuf},
    process,
    time::Duration,
};

/// Other packages with its name in the folder `themes`.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Others {
    None,
    /// One is enough: ours is not written then.
    Zip,
    /// Somebody works on it, so ours is left alone altogether.
    Folder,
}

/// The package in the folder `themes`.
pub const FILE: &str = "paper.zip";
/// Beside the settings.
const KEPT: &str = "shipped-themes.toml"; // no character has a name with a -
/// What a game left behind that ended while it wrote. No game writes for so long.
const OLD: Duration = Duration::from_secs(3600);

/// FNV-1a. It has to be the same in every version of the addon, and only tells whether somebody changed the file.
pub fn hash(data: &[u8]) -> u64 {
    data.iter().fold(0xcbf2_9ce4_8422_2325, |hash, byte| (hash ^ u64::from(*byte)).wrapping_mul(0x0100_0000_01b3))
}

/// Writes `ours` if it is missing or the one that is there is an older one of ours. Says whether the file is new.
pub fn ship(themes: &Path, settings: &Path, ours: &[u8], others: Others) -> io::Result<bool> {
    let (path, kept) = (themes.join(FILE), settings.join(KEPT));
    clean(themes);
    clean(settings);
    if others == Others::Folder {
        return Ok(false);
    }
    let there = read(&path)?.map(|data| hash(&data));
    if there.is_none() && others == Others::Zip {
        return Ok(false);
    }
    let new = hash(ours);
    let last = read(&kept)?.and_then(|text| hash_in(&String::from_utf8_lossy(&text)));
    if there.is_some_and(|there| there != new && Some(there) != last) {
        return Ok(false); // the player's own
    }
    let writes = there != Some(new);
    if writes {
        // Somebody may have put another one there meanwhile, and then that one stays.
        put(&path, ours, || Ok(read(&path)?.map(|data| hash(&data)) == there))?;
        if read(&path)?.is_none_or(|data| hash(&data) != new) {
            return Ok(false);
        }
    }
    if last != Some(new) {
        let text = format!(
            "# The addon wrote themes/{FILE}, and this is how it knows that nobody changed it since. Leave this file alone.\n\
             paper = \"{new:016x}\"\n"
        );
        put(&kept, text.as_bytes(), || Ok(true))?;
    }
    Ok(writes)
}

fn hash_in(text: &str) -> Option<u64> {
    let value = text.lines().find_map(|line| line.trim().strip_prefix("paper = \"")?.strip_suffix('"'))?;
    u64::from_str_radix(value, 16).ok()
}

/// `None`: there is no such file.
fn read(path: &Path) -> io::Result<Option<Vec<u8>>> {
    match fs::read(path) {
        Ok(data) => Ok(Some(data)),
        Err(e) if e.kind() == io::ErrorKind::NotFound => Ok(None),
        Err(e) => Err(e),
    }
}

/// Another file first, so that there is always a whole one, whatever happens to the game. Its name is that of this game alone, as
/// two can start at once. `still`: whether it may take the place, asked when all is written.
fn put(path: &Path, data: &[u8], still: impl Fn() -> io::Result<bool>) -> io::Result<()> {
    let folder = path.parent().unwrap_or(path);
    fs::create_dir_all(folder)?;
    let new = beside(path, process::id());
    let write = || {
        let mut file = fs::File::create(&new)?;
        file.write_all(data)?;
        file.sync_all()?;
        drop(file);
        if still()? { fs::rename(&new, path) } else { fs::remove_file(&new) }
    };
    let done = write();
    if done.is_err() {
        _ = fs::remove_file(&new);
        // The other game was faster, and has it open now.
        if read(path).is_ok_and(|there| there.as_deref() == Some(data)) {
            return Ok(());
        }
    }
    done
}

/// Begins with a dot, so that nobody takes it for a package.
fn beside(path: &Path, id: u32) -> PathBuf {
    path.with_file_name(format!(".{}-{id}.new", path.file_name().unwrap_or_default().to_string_lossy()))
}

fn clean(folder: &Path) {
    for entry in fs::read_dir(folder).into_iter().flatten().flatten() {
        let name = entry.file_name().to_string_lossy().into_owned();
        let is_ours = [FILE, KEPT].iter().any(|file| name.starts_with(&format!(".{file}-"))) && name.ends_with(".new");
        let time = || entry.metadata().ok()?.modified().ok()?.elapsed().ok();
        if is_ours && time().is_some_and(|age| age > OLD) {
            _ = fs::remove_file(entry.path());
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::env;

    const ONE: &[u8] = b"the first paper";
    const TWO: &[u8] = b"the second paper";
    const MINE: &[u8] = b"what a player made of it";

    struct Here(PathBuf);

    impl Here {
        fn new(name: &str) -> Self {
            let here = Self(env::temp_dir().join(format!("remapster2-ship-{name}-{}", process::id())));
            _ = fs::remove_dir_all(&here.0);
            fs::create_dir_all(here.0.join("themes")).unwrap();
            here
        }

        fn ship(&self, ours: &[u8], others: Others) -> io::Result<bool> {
            ship(&self.0.join("themes"), &self.0.join("settings"), ours, others)
        }

        fn has(&self) -> Option<Vec<u8>> {
            read(&self.0.join("themes").join(FILE)).unwrap()
        }

        /// What a player or a game that stopped left: the package, and the hash of what we wrote last.
        fn left(&self, there: Option<&[u8]>, kept: Option<&[u8]>) {
            for (file, data) in [
                (self.0.join("themes").join(FILE), there.map(Into::into)),
                (self.0.join("settings").join(KEPT), kept.map(|of| format!("paper = \"{:016x}\"\n", hash(of)).into())),
            ] {
                fs::create_dir_all(file.parent().unwrap()).unwrap();
                match data {
                    Some(data) => fs::write(file, Vec::<u8>::clone(&data)).unwrap(),
                    None => _ = fs::remove_file(file),
                }
            }
        }

        fn kept(&self) -> Option<u64> {
            hash_in(&String::from_utf8(read(&self.0.join("settings").join(KEPT)).unwrap()?).unwrap())
        }

        fn files(&self) -> usize {
            ["themes", "settings"].iter().flat_map(|f| fs::read_dir(self.0.join(f)).unwrap()).count()
        }
    }

    impl Drop for Here {
        fn drop(&mut self) {
            _ = fs::remove_dir_all(&self.0);
        }
    }

    /// The numbers of FNV's authors. Another hash would take every paper of an older version for the player's own.
    #[test]
    fn the_hash_stays_the_same() {
        assert_eq!(
            [b"" as &[u8], b"a", b"foobar"].map(hash),
            [0xcbf29ce484222325, 0xaf63dc4c8601ec8c, 0x85944171f73967e8]
        );
    }

    /// Every row of the rule, which are also the states that a stop between any two steps leaves.
    #[test]
    fn only_our_own_is_replaced() {
        let here = Here::new("rule");
        let some = Some;
        for (there, kept, others, new, after, hashes) in [
            (None, None, Others::None, true, some(TWO), some(TWO)),
            (None, some(ONE), Others::None, true, some(TWO), some(TWO)), // deleted
            (None, some(TWO), Others::None, true, some(TWO), some(TWO)),
            (some(ONE), some(ONE), Others::None, true, some(TWO), some(TWO)), // an update
            (some(TWO), some(TWO), Others::None, false, some(TWO), some(TWO)),
            (some(TWO), some(ONE), Others::None, false, some(TWO), some(TWO)), // stopped before the hash was written
            (some(TWO), None, Others::None, false, some(TWO), some(TWO)),
            (some(ONE), None, Others::None, false, some(ONE), None), // nobody knows whose it is
            (some(MINE), some(ONE), Others::None, false, some(MINE), some(ONE)),
            (some(MINE), some(TWO), Others::None, false, some(MINE), some(TWO)),
            (some(ONE), some(ONE), Others::Folder, false, some(ONE), some(ONE)), // somebody works on it
            (some(ONE), some(ONE), Others::Zip, true, some(TWO), some(TWO)),
            (None, None, Others::Folder, false, None, None),
            (None, None, Others::Zip, false, None, None),
        ] {
            here.left(there, kept);
            // Half of a file, as a game that stopped leaves it.
            let half = beside(&here.0.join("themes").join(FILE), 1);
            fs::write(&half, &TWO[..4]).unwrap();
            let row = format!("{there:?} {kept:?} {others:?}");
            assert_eq!(here.ship(TWO, others).unwrap(), new, "{row}");
            assert_eq!((here.has().as_deref(), here.kept()), (after, hashes.map(hash)), "{row}");
            assert!(half.exists(), "maybe another game writes it now");
            fs::remove_file(half).unwrap();
            assert!(!here.ship(TWO, others).unwrap(), "{row}: and then it is done");
            assert_eq!(here.files(), usize::from(after.is_some()) + usize::from(hashes.is_some()), "{row}");
        }
    }

    #[test]
    fn what_was_left_behind_goes() {
        let here = Here::new("old");
        let old = beside(&here.0.join("themes").join(FILE), 1);
        fs::write(&old, "x").unwrap();
        let time = std::time::SystemTime::now() - 2 * OLD;
        fs::File::options().write(true).open(&old).unwrap().set_modified(time).unwrap();
        here.ship(ONE, Others::None).unwrap();
        assert!(!old.exists() && here.files() == 2);
    }

    /// A file that comes while we write stays.
    #[test]
    fn nothing_is_written_over() {
        let here = Here::new("meanwhile");
        let path = here.0.join("themes").join(FILE);
        put(&path, ONE, || {
            fs::write(&path, MINE).unwrap();
            Ok(false)
        })
        .unwrap();
        assert_eq!((here.has().as_deref(), fs::read_dir(here.0.join("themes")).unwrap().count()), (Some(MINE), 1));
    }

    /// The folder cannot be written, or the settings cannot.
    #[test]
    fn what_fails_leaves_all_as_it_was() {
        let here = Here::new("fails");
        fs::write(here.0.join("settings"), "a file in the place of the folder").unwrap();
        assert!(here.ship(ONE, Others::None).is_err() && here.has().is_none());
        fs::remove_file(here.0.join("settings")).unwrap();
        fs::remove_dir(here.0.join("themes")).unwrap();
        fs::write(here.0.join("themes"), "x").unwrap();
        assert!(here.ship(ONE, Others::None).is_err());
        assert_eq!(here.kept(), None);
    }

    /// The test starts itself: each of these is a game of its own.
    #[test]
    fn games_that_start_at_once() {
        const FOLDER: &str = "REMAPSTER_TEST_SHIP";
        let large = |of: &[u8]| of.repeat(40_000);
        if let Some(folder) = env::var_os(FOLDER) {
            let (themes, settings) = (Path::new(&folder).join("themes"), Path::new(&folder).join("settings"));
            for _ in 0..30 {
                ship(&themes, &settings, &large(TWO), Others::None).unwrap();
                let there = read(&themes.join(FILE)).unwrap().unwrap();
                assert!(there == large(TWO) || there == large(ONE), "half of a file");
            }
            return;
        }
        for old in [None, Some(large(ONE))] {
            let here = Here::new(if old.is_some() { "update" } else { "first" });
            here.left(old.as_deref(), old.as_deref());
            let name = "ship::tests::games_that_start_at_once";
            let start = |_| {
                let mut game = process::Command::new(env::current_exe().unwrap());
                game.args([name, "--exact"]).env(FOLDER, &here.0).stdout(process::Stdio::null()).spawn().unwrap()
            };
            let games: Vec<_> = (0..6).map(start).collect();
            for mut game in games {
                assert!(game.wait().unwrap().success());
            }
            assert!(here.has() == Some(large(TWO)) && here.kept() == Some(hash(&large(TWO))) && here.files() == 2);
        }
    }
}
