//! Reads and writes the zips that theme packages come in. They come from strangers, so this takes only what the usual programs
//! write, and refuses the whole zip when anything in it is odd. Nothing is ever unpacked to the disk.
use crc32fast::hash as checksum;
use flate2::{Compress, Compression, Decompress, FlushCompress, FlushDecompress, Status};
use rm_core::settings::is_device;
use std::collections::BTreeSet;

/// The largest zip, the largest file in one, and all of them together.
pub const ZIP: usize = 8 << 20;
pub const FILE: usize = 4 << 20;
pub const ALL: usize = 12 << 20;
/// So many files, and as many folders.
pub const FILES: usize = 1000;
/// The list of what is in it.
const LIST: usize = 256 << 10;
/// Of a name with its folders, in bytes.
const NAME: usize = 120;

const LOCAL: u32 = 0x0403_4b50;
const CENTRAL: u32 = 0x0201_4b50;
const END: u32 = 0x0605_4b50;
const END_64: u32 = 0x0706_4b50;
/// The sizes and the checksum come after the contents.
const LATER: u16 = 1 << 3;
const UTF_8: u16 = 1 << 11;

pub struct Zip {
    pub data: Vec<u8>,
    pub files: Vec<File>,
}

#[derive(Clone, Debug, PartialEq)]
pub struct File {
    /// With its folders, between two of which is a slash.
    pub name: String,
    pub size: usize,
    checksum: u32,
    deflated: bool,
    /// Where its contents begin and end.
    at: [usize; 2],
}

/// Reads numbers one after the other. Past the end there is nothing.
struct Bytes<'a>(&'a [u8]);

impl<'a> Bytes<'a> {
    fn take(&mut self, n: usize) -> Result<&'a [u8], String> {
        let (taken, rest) = self.0.split_at_checked(n).ok_or("it ends too early")?;
        self.0 = rest;
        Ok(taken)
    }

    fn two(&mut self) -> Result<u16, String> {
        self.take(2).map(|b| u16::from_le_bytes([b[0], b[1]]))
    }

    fn four(&mut self) -> Result<u32, String> {
        self.take(4).map(|b| u32::from_le_bytes([b[0], b[1], b[2], b[3]]))
    }

    fn size(&mut self) -> Result<usize, String> {
        match self.four()? {
            u32::MAX => Err("it is of the kind zip64, for huge files".into()),
            size => Ok(size as usize),
        }
    }
}

/// Memory for a size that a file says. It is asked for in a way that can fail, as a game without memory would end.
pub fn room(size: usize) -> Result<Vec<u8>, String> {
    let mut data = Vec::new();
    data.try_reserve_exact(size).map_err(|_| "there is no memory for it now")?;
    Ok(data)
}

impl Zip {
    /// Looks at everything but the contents.
    pub fn open(data: Vec<u8>) -> Result<Self, String> {
        if data.len() > ZIP {
            return Err(format!("it has more than {} MB", ZIP >> 20));
        }
        let (list, count, end) = find_list(&data)?;
        let mut files = Vec::new();
        // Of the files and the folders, in small letters, as Windows sees no difference.
        let (mut names, mut folders) = (BTreeSet::new(), BTreeSet::new());
        let (mut all, mut places) = (0_usize, Vec::new());
        let mut left = Bytes(&data[list..end]);
        for _ in 0..count {
            let one = read_entry(&mut left)?;
            let name = named(one.name)?;
            let small = name.to_lowercase();
            let parents = small.trim_end_matches('/').match_indices('/').map(|(at, _)| small[..at].to_string());
            folders.extend(parents);
            let (is_folder, small) = (small.ends_with('/'), small.trim_end_matches('/').to_string());
            if is_folder != one.is_folder || is_folder && one.size > 0 {
                return Err(format!("nobody can say whether \"{name}\" is a file or a folder"));
            }
            if is_folder {
                folders.insert(small);
            } else if !names.insert(small) {
                return Err(format!("\"{name}\" is in it twice"));
            }
            // In a 32-bit program two sizes from a file can be more than a number holds.
            all = one.size.saturating_add(all);
            if one.size > FILE || all > ALL || names.len() > FILES || folders.len() > FILES {
                return Err(format!(
                    "it is too large: there can be {FILES} files with at most {} MB each and {} MB together",
                    FILE >> 20,
                    ALL >> 20
                ));
            }
            let start = one.check_local(&data[..list])?;
            let stop = start.checked_add(one.packed).filter(|stop| *stop <= list).ok_or("a file ends outside of it")?;
            places.push([one.local, stop]);
            if !is_folder {
                files.push(File {
                    name,
                    size: one.size,
                    checksum: one.checksum,
                    deflated: one.method == 8,
                    at: [start, stop],
                });
            }
        }
        if !left.0.is_empty() {
            return Err("its list has more in it than it says".into());
        }
        places.sort_unstable();
        if places.windows(2).any(|two| two[0][1] > two[1][0]) {
            return Err("two files in it share a place".into());
        }
        if let Some(both) = names.intersection(&folders).next() {
            return Err(format!("\"{both}\" is a file and a folder"));
        }
        Ok(Self { data, files })
    }

    /// The contents of a file. They must be as long as the zip says, and their checksum has to be right.
    pub fn read(&self, file: &File) -> Result<Vec<u8>, String> {
        let packed = self.data.get(file.at[0]..file.at[1]).ok_or("it ends too early")?;
        let mut data = room(file.size)?;
        if file.deflated {
            data.resize(file.size, 0);
            let mut unpack = Decompress::new(false);
            // One more byte would not fit, and then it is not at its end.
            let state = unpack.decompress(packed, &mut data, FlushDecompress::Finish);
            let whole = [unpack.total_in(), unpack.total_out()] == [packed.len() as u64, file.size as u64];
            if !matches!(state, Ok(Status::StreamEnd)) || !whole {
                return Err("it is damaged".into());
            }
        } else {
            data.extend_from_slice(packed);
        }
        if data.len() != file.size || checksum(&data) != file.checksum {
            return Err("it is damaged".into());
        }
        Ok(data)
    }
}

/// Where the list of the files begins, how many there are, and where it ends.
fn find_list(data: &[u8]) -> Result<(usize, usize, usize), String> {
    const SIZE: usize = 22;
    // At its end is a note, which may be empty and has at most 65535 bytes.
    let least = data.len().saturating_sub(SIZE + usize::from(u16::MAX));
    let fits = |at: &usize| {
        let end = &data[*at..];
        end.starts_with(&END.to_le_bytes()) && usize::from(u16::from_le_bytes([end[20], end[21]])) == end.len() - SIZE
    };
    let last = data.len().checked_sub(SIZE).ok_or("it is no zip")?;
    let at = (least..=last).rev().find(fits).ok_or("it is no zip, or not all of it is there")?;
    if at.checked_sub(20).is_some_and(|at| data[at..].starts_with(&END_64.to_le_bytes())) {
        return Err("it is of the kind zip64, for huge files".into());
    }
    let mut end = Bytes(&data[at + 4..]);
    let (disk, start_disk, here, count) = (end.two()?, end.two()?, end.two()?, usize::from(end.two()?));
    let (size, start) = (end.size()?, end.size()?);
    if disk != 0 || start_disk != 0 || usize::from(here) != count {
        return Err("it is one of several parts".into());
    }
    if count > 2 * FILES || size > LIST {
        return Err(format!("it has more than {FILES} files"));
    }
    if start.checked_add(size) != Some(at) {
        return Err("its list is not where it should be".into());
    }
    Ok((start, count, at))
}

struct Entry<'a> {
    name: &'a [u8],
    flags: u16,
    method: u16,
    checksum: u32,
    packed: usize,
    size: usize,
    is_folder: bool,
    local: usize,
}

fn read_entry<'a>(from: &mut Bytes<'a>) -> Result<Entry<'a>, String> {
    if from.four()? != CENTRAL {
        return Err("its list is damaged".into());
    }
    let (made_by, _needs, flags, method) = (from.two()?, from.two()?, from.two()?, from.two()?);
    let (_time, checksum, packed, size) = (from.four()?, from.four()?, from.size()?, from.size()?);
    let [name, extra, note] = [from.two()?, from.two()?, from.two()?].map(usize::from);
    let (disk, _inside, outside, local) = (from.two()?, from.two()?, from.four()?, from.size()?);
    let name = from.take(name)?;
    from.take(extra + note)?;
    // Bits for a password, for a part of a file, and for a hidden list.
    if flags & (1 | 1 << 5 | 1 << 6 | 1 << 13) != 0 {
        return Err("it has a password, and the map cannot ask for one".into());
    }
    if !matches!(method, 0 | 8) {
        return Err(
            "it is packed in a way that the map does not know. Make it with \"Compressed folder\" of Windows".into()
        );
    }
    if disk != 0 {
        return Err("it is one of several parts".into());
    }
    if method == 0 && packed != size {
        return Err("it is damaged".into());
    }
    // Unix and macOS say here what kind of file it is; in Windows a link is a "reparse point".
    let kind = if matches!(made_by >> 8, 3 | 19) { outside >> 16 & 0o170_000 } else { 0 };
    if !matches!(kind, 0 | 0o040_000 | 0o100_000) || outside & 0x400 != 0 {
        return Err("there is a link in it to another place".into());
    }
    let is_folder = name.ends_with(b"/");
    if kind == 0o040_000 && !is_folder {
        return Err("it is damaged".into());
    }
    Ok(Entry { name, flags, method, checksum, packed, size, is_folder, local })
}

impl Entry<'_> {
    /// The header before the contents must say the same as the list, as programs go by one or by the other. Gives back where the
    /// contents begin.
    fn check_local(&self, data: &[u8]) -> Result<usize, String> {
        let other = || Err("its list says something else than its files".to_string());
        let mut at = Bytes(data.get(self.local..).ok_or("a file is outside of it")?);
        let (sign, _needs, flags, method) = (at.four()?, at.two()?, at.two()?, at.two()?);
        let (_time, checksum, packed, size) = (at.four()?, at.four()?, at.size()?, at.size()?);
        let [name, extra] = [at.two()?, at.two()?].map(usize::from);
        if sign != LOCAL
            || (flags & !UTF_8, method) != (self.flags & !UTF_8, self.method)
            || at.take(name)? != self.name
        {
            return other();
        }
        let same = (checksum, packed, size) == (self.checksum, self.packed, self.size);
        if !same && !(flags & LATER != 0 && [checksum as usize, packed, size].iter().all(|n| *n == 0)) {
            return other();
        }
        at.take(extra)?;
        Ok(data.len() - at.0.len())
    }
}

/// A name that is one in Windows too, and leads nowhere else.
fn named(name: &[u8]) -> Result<String, String> {
    // A letter in an old code page is no part of any name that the map looks for.
    let name = String::from_utf8(name.to_vec())
        .unwrap_or_else(|_| name.iter().map(|b| if b.is_ascii() { char::from(*b) } else { '_' }).collect());
    let shown: String = name.chars().filter(|c| !c.is_control()).take(60).collect();
    if name.len() > NAME {
        return Err(format!("the name \"{shown}...\" is too long"));
    }
    let good = |part: &str| {
        let stem = part.split('.').next().unwrap_or_default().trim_end();
        !part.is_empty()
            && !part.ends_with(['.', ' '])
            && !part.chars().any(|c| c.is_control() || "\\:*?\"<>|".contains(c))
            && !is_device(stem)
    };
    let parts = name.strip_suffix('/').unwrap_or(&name);
    if parts.split('/').all(good) { Ok(name) } else { Err(format!("\"{shown}\" cannot be the name of a file")) }
}

/// A zip with these files.
pub fn write(files: &[(String, Vec<u8>)]) -> Vec<u8> {
    let (mut out, mut list) = (Vec::new(), Vec::new());
    for (name, data) in files {
        let mut packed = Vec::with_capacity(data.len());
        let done = Compress::new(Compression::best(), false).compress_vec(data, &mut packed, FlushCompress::Finish);
        // What does not get smaller, such as a PNG, does not end within its own size.
        let deflated = matches!(done, Ok(Status::StreamEnd)) && packed.len() < data.len();
        let contents = if deflated { &packed } else { data };
        let start = out.len() as u32;
        // Version 2.0, a name in UTF-8, the method, and the first day that a zip can have.
        let mut about = Vec::new();
        about.extend([20u16, UTF_8, if deflated { 8 } else { 0 }, 0, 0x21].iter().flat_map(|n| n.to_le_bytes()));
        let sizes = [checksum(data), contents.len() as u32, data.len() as u32];
        about.extend(sizes.iter().flat_map(|n| n.to_le_bytes()));
        about.extend([name.len() as u16, 0].iter().flat_map(|n| n.to_le_bytes()));

        out.extend(LOCAL.to_le_bytes());
        out.extend(&about);
        out.extend(name.as_bytes());
        out.extend(contents);

        list.extend(CENTRAL.to_le_bytes());
        list.extend(20u16.to_le_bytes());
        list.extend(&about);
        list.extend([0u8; 10]); // no note, the first disk, nothing about the file
        list.extend(start.to_le_bytes());
        list.extend(name.as_bytes());
    }
    let (start, count) = (out.len() as u32, files.len() as u16);
    out.extend(&list);
    out.extend(END.to_le_bytes());
    out.extend([0, 0, count, count].iter().flat_map(|n: &u16| n.to_le_bytes()));
    out.extend([list.len() as u32, start].iter().flat_map(|n| n.to_le_bytes()));
    out.extend([0; 2]);
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    fn files() -> Vec<(String, Vec<u8>)> {
        let of = |name: &str, data: &[u8]| (name.to_string(), data.to_vec());
        vec![
            of("package.toml", &b"name = 1\n".repeat(50)),
            of("moon/icons/a.png", &(0..=255).collect::<Vec<u8>>()),
            of("moon/theme.toml", b""),
        ]
    }

    /// Where the header of file `n` begins, and its line in the list.
    fn places(zip: &[u8], n: usize) -> [usize; 2] {
        let of = |sign: u32| {
            let all: Vec<_> = (0..zip.len()).filter(|i| zip[*i..].starts_with(&sign.to_le_bytes())).collect();
            all[n]
        };
        [of(LOCAL), of(CENTRAL)]
    }

    #[track_caller]
    fn refused(zip: Vec<u8>, says: &str) {
        let zip = Zip::open(zip).and_then(|zip| {
            let all: Result<Vec<_>, _> = zip.files.iter().map(|file| zip.read(file)).collect();
            all
        });
        let why = zip.expect_err(says);
        assert!(why.contains(says), "{why}, not: {says}");
    }

    /// Changes bytes of a good zip: in the header of file `n`, in the list, or in both. Two places as the list is two bytes longer.
    fn changed(n: usize, [local, list]: [bool; 2], at: usize, to: &[u8]) -> Vec<u8> {
        let mut zip = write(&files());
        let [first, second] = places(&zip, n);
        for (yes, start) in [(local, first + 4 + at), (list, second + 6 + at)] {
            if yes {
                zip[start..start + to.len()].copy_from_slice(to);
            }
        }
        zip
    }

    const BOTH: [bool; 2] = [true; 2];
    const LIST_ONLY: [bool; 2] = [false, true];

    #[test]
    fn what_is_written_is_read() {
        let zip = Zip::open(write(&files())).unwrap();
        let read: Vec<_> = zip.files.iter().map(|file| (file.name.clone(), zip.read(file).unwrap())).collect();
        assert_eq!(read, files());
        assert!(zip.files[0].deflated && !zip.files[1].deflated);
        assert!(Zip::open(write(&[])).unwrap().files.is_empty());
    }

    #[test]
    fn a_note_at_the_end_is_no_harm() {
        let mut zip = write(&files());
        let at = zip.len() - 2;
        zip[at] = 30;
        zip.extend(b"PK\x05\x06 is how a zip ends, not this");
        zip.truncate(at + 2 + 30);
        assert_eq!(Zip::open(zip).unwrap().files.len(), 3);
    }

    #[test]
    fn each_rule_refuses_the_whole_zip() {
        refused(vec![], "no zip");
        refused(b"PK".repeat(40), "no zip");
        refused(vec![0; ZIP + 1], "more than 8 MB");
        let good = write(&files());
        for end in 0..good.len() {
            assert!(Zip::open(good[..end].to_vec()).is_err(), "cut at {end}");
        }
        let mut before = b"MZ".to_vec();
        before.extend(&good);
        refused(before, "not where it should be");

        refused(changed(0, BOTH, 2, &[1]), "password");
        refused(changed(0, LIST_ONLY, 2, &[1]), "password");
        refused(changed(0, BOTH, 4, &[12]), "does not know");
        refused(changed(0, LIST_ONLY, 2, &[2]), "something else");
        refused(changed(0, LIST_ONLY, 10, &[9, 9]), "something else");
        refused(changed(0, LIST_ONLY, 18, &[1]), "something else");
        refused(changed(0, BOTH, 10, &[9, 9]), "damaged");
        // It says less than there is, more than there is, and more than there can be.
        refused(changed(0, BOTH, 18, &[1, 0]), "damaged");
        refused(changed(0, BOTH, 18, &[0xFF, 0xFF]), "damaged");
        refused(changed(0, BOTH, 18, &[0, 0, 0, 1]), "too large");
        refused(changed(1, BOTH, 14, &[0xFE, 0xFF, 0xFF, 0xFF].repeat(2)), "too large");
        refused(changed(0, BOTH, 18, &[0xFF; 4]), "zip64");
        refused(changed(1, BOTH, 18, &[0, 0]), "damaged");
        refused(changed(0, BOTH, 14, &[0xFF, 0xFF, 0]), "outside");

        // Behind the lengths of the name, the extra and the note in the list: disk, inside, outside, start.
        refused(changed(0, LIST_ONLY, 28, &[1]), "several parts");
        refused(changed(1, LIST_ONLY, 36, &[0, 0]), "something else");
        refused(changed(0, LIST_ONLY, 36, &[0, 0, 0, 1]), "outside");
        refused(changed(0, LIST_ONLY, 33, &[4]), "a link");
        let mut link = changed(0, LIST_ONLY, 34, &(0o120_777u16).to_le_bytes());
        let list = places(&link, 0)[1];
        link[list + 5] = 3;
        refused(link, "a link");

        // The end: disks, counts, the size and the start of the list, and the sign of zip64 before it.
        for (back, to, says) in [
            (18, &[1u8][..], "several parts"),
            (14, &[2], "several parts"),
            (12, &[2, 0], "several parts"),
            (10, &[1], "not where it should be"),
            (6, &[1], "not where it should be"),
            (6, &[0xFF; 4], "zip64"),
        ] {
            let mut zip = good.clone();
            let at = zip.len() - back;
            zip[at..at + to.len()].copy_from_slice(to);
            refused(zip, says);
        }
        for (count, says) in [(2u8, "more in it than it says"), (4, "ends too early")] {
            let mut zip = good.clone();
            let end = zip.len();
            (zip[end - 14], zip[end - 12]) = (count, count);
            refused(zip, says);
        }
    }

    #[test]
    fn names_that_are_none_in_windows_or_lead_elsewhere_are_refused() {
        let named = |name: &str| write(&[(name.to_string(), vec![1])]);
        for name in [
            "../a",
            "a/../b",
            "a/..",
            "./a",
            "/a",
            "a//b",
            "a\\b",
            "..\\a",
            "c:/a",
            "c:a",
            "a\0",
            "a\nb",
            "a?",
            "a*b",
            "a.",
            "a ",
            "a./b",
            "con",
            "a/NUL.toml",
            "com1.svg",
            "aux .txt",
            "",
        ] {
            refused(named(name), "cannot be the name of a file");
        }
        refused(named(&"a/".repeat(70)), "too long");
        for name in ["a", "a.b/c.d", ".git/x", "console.txt", "B\u{e4}r.svg"] {
            assert_eq!(Zip::open(named(name)).unwrap().files[0].name, name);
        }
        let two = |a: &str, b: &str| write(&[(a.to_string(), vec![1]), (b.to_string(), vec![2])]);
        refused(two("a/B.svg", "A/b.SVG"), "twice");
        refused(two("a", "A/b"), "a file and a folder");
        refused(two("a/b", "a"), "a file and a folder");
        // A folder has a line of its own in most zips, and nothing in it.
        assert_eq!(Zip::open(write(&[("a/".into(), vec![]), ("a/b".into(), vec![1])])).unwrap().files.len(), 1);
        refused(write(&[("a/".into(), vec![1])]), "a file or a folder");
    }

    #[test]
    fn there_is_an_end_to_what_a_zip_can_have() {
        let many = |n: usize| write(&(0..n).map(|n| (format!("f{n}"), vec![])).collect::<Vec<_>>());
        assert_eq!(Zip::open(many(FILES)).unwrap().files.len(), FILES);
        refused(many(FILES + 1), "too large");
        refused(many(2 * FILES + 1), "more than 1000 files");
        let bomb = |files: usize, size: usize| {
            write(&(0..files).map(|n| (format!("f{n}"), vec![0; size])).collect::<Vec<_>>())
        };
        assert!(bomb(1, FILE + 1).len() < 10_000);
        refused(bomb(1, FILE + 1), "too large");
        refused(bomb(ALL / FILE + 1, FILE), "too large");
        assert!(Zip::open(bomb(ALL / FILE, FILE)).is_ok());
    }

    /// Files whose places lie over each other can hold a thousand times what the zip has.
    #[test]
    fn files_that_share_a_place_are_refused() {
        // A whole zip lies in the contents of a file, and the list says that its file is there.
        let inner = write(&[("b".into(), vec![9; 3])]);
        // Numbers that nothing makes smaller, so that they lie there as they are.
        let noise = std::iter::successors(Some(0x9E37_79B1_u32), |n| {
            let n = n ^ n << 13;
            let n = n ^ n >> 17;
            Some(n ^ n << 5)
        })
        .map(|n| (n >> 11) as u8);
        let around: Vec<u8> = inner.iter().copied().chain(noise).take(4000).collect();
        let mut zip = write(&[("a".into(), around), ("b".into(), vec![9; 3])]);
        // Of three, as the one inside has both as well.
        let ([inside, _], [_, list]) = (places(&zip, 1), places(&zip, 2));
        zip[list + 42..list + 46].copy_from_slice(&(inside as u32).to_le_bytes());
        refused(zip, "share a place");
    }
}
