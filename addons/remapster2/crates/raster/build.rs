//! Lists the files of the built-in theme package, so that they become part of the program. No file on the player's computer can
//! break that one.
use std::{env, fmt::Write, fs, path::Path};

fn main() {
    let root = Path::new(&env::var("CARGO_MANIFEST_DIR").unwrap()).join("../../data/themes/remapster");
    let mut all = Vec::new();
    list(&root, "", &mut all);
    all.sort();
    assert!(!all.is_empty(), "{} has no files", root.display());
    let mut code = String::from("&[\n");
    for name in all {
        let file = root.join(&name).canonicalize().unwrap();
        writeln!(code, "    ({name:?}, include_bytes!({file:?})),").unwrap();
    }
    fs::write(Path::new(&env::var("OUT_DIR").unwrap()).join("ours.rs"), code + "]\n").unwrap();
}

fn list(folder: &Path, inside: &str, to: &mut Vec<String>) {
    println!("cargo:rerun-if-changed={}", folder.display());
    for entry in fs::read_dir(folder).unwrap().flatten() {
        let name = format!("{inside}{}", entry.file_name().to_str().unwrap());
        if entry.path().is_dir() {
            list(&entry.path(), &format!("{name}/"), to);
        } else if name.contains("/icons/") || name.contains("/fonts/") && !name.ends_with(".txt") {
            to.push(name);
        }
    }
}
