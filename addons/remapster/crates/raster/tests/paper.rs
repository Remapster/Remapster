//! `themes/paper.zip` is made of the folder `themes/paper`, the same way each time, and so are our other packages. After a change in
//! a folder:
//!
//!     KEEP=1 cargo test -p rm-raster --test paper
use rm_raster::zip;
use std::{collections::BTreeSet, env, fs, path::Path};

fn list(folder: &Path, inside: &str, to: &mut Vec<(String, Vec<u8>)>) {
    for entry in fs::read_dir(folder).unwrap().flatten() {
        let name = format!("{inside}{}", entry.file_name().to_str().unwrap());
        if entry.path().is_dir() {
            list(&entry.path(), &format!("{name}/"), to);
        } else {
            to.push((name, fs::read(entry.path()).unwrap()));
        }
    }
}

/// PICTURES.md names each picture, and none that is not there. The markers are in data/markers.toml.
#[test]
fn the_list_has_all_pictures() {
    let paper = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../themes/paper");
    let text = fs::read_to_string(paper.join("PICTURES.md")).unwrap();
    let mut named = BTreeSet::new();
    for line in text.lines().filter(|line| line.starts_with("| `")) {
        let cell = line.split('|').nth(1).unwrap();
        let names: Vec<_> = cell.split('`').skip(1).step_by(2).map(String::from).collect();
        if let ([first, last], true) = (&names[..], cell.contains(" to ")) {
            let (stem, from) = first.split_at(first.len() - 1);
            let to: u32 = last.strip_prefix(stem).unwrap().parse().unwrap();
            named.extend((from.parse().unwrap()..=to).map(|n| format!("{stem}{n}")));
        } else {
            named.extend(names);
        }
    }
    let mut files = Vec::new();
    list(&paper.join("paper/icons"), "", &mut files);
    let there: BTreeSet<_> = files.iter().filter_map(|(name, _)| name.strip_suffix(".svg")).map(String::from).collect();
    assert_eq!(named, there);
}

#[test]
fn each_zip_is_what_its_folder_has() {
    let themes = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../themes");
    let folders = fs::read_dir(&themes).unwrap().flatten().map(|entry| entry.path()).filter(|path| path.is_dir());
    let folders: Vec<_> = folders.collect();
    assert_eq!(folders.len(), 5);
    for folder in folders {
        let mut files = Vec::new();
        list(&folder, "", &mut files);
        files.sort();
        let made = zip::write(&files);
        let path = folder.with_extension("zip");
        if env::var_os("KEEP").is_some() {
            fs::write(&path, &made).unwrap();
        }
        let same = fs::read(&path).is_ok_and(|there| there == made);
        assert!(
            same,
            "{} is not what is in its folder. The head of tests/paper.rs says how to make it.",
            path.display()
        );
    }
}
