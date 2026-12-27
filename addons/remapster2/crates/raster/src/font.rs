//! Looks at a font before anything reads it.
use crate::svg;
use resvg::usvg::{
    Group, Node,
    fontdb::{Database, Source, Style},
};
use std::{
    sync::Arc,
    time::{Duration, Instant},
};

/// The faces of a collection.
const FACES: usize = 8;
/// Of the names of its family in all languages together, in bytes. Each is copied for each face.
const NAMES: usize = 16 << 10;
/// The points of one letter. Ours have up to 150.
pub const POINTS: usize = 3000;
/// How far a letter may reach, and the next one be away, by the size of the text.
pub const WIDE: f32 = 4.0;
/// For all letters of a file together. Ours need a hundredth of it. The library stops at a million steps for each letter, which are
/// some milliseconds, and a file can have thousands of such letters.
const PATIENCE: Duration = Duration::from_secs(3);

/// What is wrong with the file of a font from anybody, in plain words, if anything is.
pub fn mistake(data: &[u8]) -> Option<String> {
    let cannot = || Some("This is no font that the map can read.".into());
    let Some(faces) = faces(data) else { return cannot() };
    let mut names = 0;
    for face in faces {
        let Some(tables) = tables(data, face) else { return cannot() };
        // usvg draws such letters as pictures of their own, and reads those without our rules for a picture: it would open any
        // file that one names.
        if tables.iter().any(|table| matches!(&table.tag, b"SVG " | b"COLR" | b"CBDT" | b"sbix")) {
            return Some(
                "The letters of this font are coloured pictures. The map needs one with plain letters.".into(),
            );
        }
        for table in tables.iter().filter(|table| table.tag == *b"name") {
            names += family(data, table.start).unwrap_or(0);
        }
    }
    (names > NAMES).then(|| "The names inside this font are too long.".into())
}

/// The font without its rules for putting letters in place of others: one can turn a letter into thousands. What stays away are
/// ligatures, such as one shape for "fi".
pub fn tamed(mut data: Vec<u8>) -> Vec<u8> {
    let all: Vec<_> = faces(&data).into_iter().flatten().filter_map(|face| tables(&data, face)).flatten().collect();
    for table in all.iter().filter(|table| matches!(&table.tag, b"GSUB" | b"morx" | b"mort")) {
        // Its length. An empty one is as none.
        data[table.entry + 12..table.entry + 16].fill(0);
    }
    data
}

/// What is wrong with the letters of a tamed font.
pub fn letters(data: &Arc<Vec<u8>>) -> Option<String> {
    const SIZE: f32 = 100.0;
    let start = Instant::now();
    let mut fonts = Database::new();
    let faces = fonts.load_font_source(Source::Binary(data.clone()));
    if faces.is_empty() {
        return Some("This is no font that the map can read.".into());
    }
    for id in &faces {
        let Some(face) = fonts.face(*id).cloned() else { continue };
        // Alone, or another one with the same name would be drawn in its place.
        let mut one = fonts.clone();
        faces.iter().filter(|other| *other != id).for_each(|other| one.remove_face(*other));
        one.set_serif_family(face.families.first().map(|(name, _)| name.clone()).unwrap_or_default());
        let one = resvg::usvg::FontdbResolver::new(move || one);
        let style = if face.style == Style::Normal { "normal" } else { "italic" };
        for letter in ('!'..='~').chain('\u{a1}'..='\u{17e}') {
            if start.elapsed() > PATIENCE {
                return Some("The letters of this font take too long to draw. Use a plainer font.".into());
            }
            let text = format!(
                "<svg xmlns='http://www.w3.org/2000/svg' width='1' height='1'><text font-family='serif' font-size='{SIZE}' \
                 font-weight='{}' font-style='{style}'>&#{};</text></svg>",
                face.weight.0,
                u32::from(letter)
            );
            let Ok(tree) = svg::parse(text.as_bytes(), "", &one) else { continue };
            let Some(Node::Text(text)) = tree.root().children().first() else { continue };
            let Some(ink) = text.flattened().abs_bounding_box() else { continue };
            let room = text.abs_bounding_box();
            let far = |at: f32| at.abs() > WIDE * SIZE;
            if [ink, room].iter().any(|r| far(r.left()) || far(r.right()) || far(r.top()) || far(r.bottom())) {
                return Some(format!("The letter {letter} of this font is much larger than a letter should be."));
            }
            if points(text.flattened()) > POINTS {
                return Some(format!(
                    "The letter {letter} of this font has more than {POINTS} points. Use a plainer font."
                ));
            }
        }
    }
    None
}

/// How many points the shapes have.
pub fn points(group: &Group) -> usize {
    let one = |node: &Node| match node {
        Node::Group(group) => points(group),
        Node::Path(path) => path.data().points().len(),
        Node::Text(text) => points(text.flattened()),
        Node::Image(_) => 0,
    };
    group.children().iter().map(one).sum()
}

fn four(data: &[u8], at: usize) -> Option<[u8; 4]> {
    data.get(at..)?.first_chunk().copied()
}

fn two(data: &[u8], at: usize) -> Option<usize> {
    four(data, at).map(|b| u16::from_be_bytes([b[0], b[1]]).into())
}

/// Where the faces begin. A collection, a ttc, has several.
fn faces(data: &[u8]) -> Option<Vec<usize>> {
    if four(data, 0)? != *b"ttcf" {
        return Some(vec![0]);
    }
    let count = u32::from_be_bytes(four(data, 8)?) as usize;
    let one = |n: usize| Some(u32::from_be_bytes(four(data, 12 + 4 * n)?) as usize);
    (1..=FACES).contains(&count).then(|| (0..count).map(one).collect())?
}

struct Table {
    tag: [u8; 4],
    /// Where it stands in the list of tables, and where it begins.
    entry: usize,
    start: usize,
}

fn tables(data: &[u8], face: usize) -> Option<Vec<Table>> {
    let count = two(data, face.checked_add(4)?)?;
    let one = |n: usize| {
        let entry = face + 12 + 16 * n;
        let start = u32::from_be_bytes(four(data, entry + 8)?) as usize;
        // All 16 bytes are there.
        four(data, entry + 12)?;
        Some(Table { tag: four(data, entry)?, entry, start })
    };
    (0..count).map(one).collect()
}

/// How long the names of the family are in the table of names that begins here.
fn family(data: &[u8], start: usize) -> Option<usize> {
    let count = two(data, start.checked_add(2)?)?;
    let record = |n: usize| start.checked_add(6 + 12 * n);
    let ours =
        (0..count).filter(|n| record(*n).and_then(|at| two(data, at + 6)).is_some_and(|id| [1, 6, 16].contains(&id)));
    Some(ours.filter_map(|n| two(data, record(n)? + 8)).sum())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn face(tags: &[&[u8; 4]]) -> Vec<u8> {
        let mut data = vec![0, 1, 0, 0, 0, tags.len() as u8, 0, 0, 0, 0, 0, 0];
        for tag in tags {
            data.extend(*tag);
            data.extend([0; 12]);
        }
        data
    }

    #[test]
    fn letters_that_are_pictures_are_refused_in_every_face() {
        assert_eq!(mistake(&face(&[b"cmap", b"glyf"])), None);
        for tag in [b"SVG ", b"COLR", b"CBDT", b"sbix"] {
            assert!(mistake(&face(&[b"cmap", tag])).unwrap().contains("coloured"));
            let (first, second) = (face(&[b"glyf"]), face(&[b"glyf", tag]));
            let starts = [20, 20 + first.len() as u32].map(u32::to_be_bytes).concat();
            let all = [&b"ttcf\0\x01\0\0\0\0\0\x02"[..], &starts, &first, &second].concat();
            assert!(mistake(&all).unwrap().contains("coloured"));
        }
        for bad in [&b""[..], b"abc", b"ttcf\0\x01\0\0\xFF\xFF\xFF\xFF", &face(&[b"glyf"])[..14]] {
            assert!(mistake(bad).unwrap().contains("no font"));
        }
    }

    /// Where the bytes of a table are.
    fn table(data: &[u8], tag: &[u8; 4]) -> usize {
        tables(data, 0).unwrap().iter().find(|table| table.tag == *tag).unwrap().start
    }

    #[test]
    fn a_font_made_to_do_harm_is_refused() {
        // One name, that many records have.
        let named = |records: u16| {
            let mut data = face(&[b"name"]);
            data[20..24].copy_from_slice(&28_u32.to_be_bytes());
            data.extend([0_u16, records, 0].map(u16::to_be_bytes).concat());
            (0..records).for_each(|_| data.extend([3_u16, 1, 0x409, 1, 8000, 0].map(u16::to_be_bytes).concat()));
            data
        };
        assert_eq!(mistake(&named(2)), None);
        assert!(mistake(&named(3)).unwrap().contains("too long"));
        let folder = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../../themes/paper/paper/fonts");
        let ours = tamed(std::fs::read(folder.join("UncialAntiqua-Regular.ttf")).unwrap());
        assert_eq!(letters(&Arc::new(ours.clone())), None);
        // The size of the square that all letters are drawn on.
        let mut large = ours;
        let at = table(&large, b"head") + 18;
        large[at..at + 2].copy_from_slice(&100_u16.to_be_bytes());
        assert!(letters(&Arc::new(large)).unwrap().contains("much larger"));
    }

    /// Eight faces whose letters go through parts inside of parts. All of them together took 17 s.
    #[test]
    fn a_font_that_takes_too_long_is_given_up() {
        let packed = &include_bytes!("../../../tests/slow-letters.ttc.zst")[..];
        let mut data = Vec::new();
        std::io::Read::read_to_end(&mut ruzstd::decoding::StreamingDecoder::new(packed).unwrap(), &mut data).unwrap();
        assert_eq!(mistake(&data), None);
        let start = Instant::now();
        assert!(letters(&Arc::new(tamed(data))).unwrap().contains("take too long"));
        assert!(start.elapsed() < 2 * PATIENCE, "{:?}", start.elapsed());
    }

    #[test]
    fn no_letter_becomes_another_one() {
        let mut data = face(&[b"GSUB", b"glyf", b"morx"]);
        (0..3).for_each(|n| data[12 + 16 * n + 15] = 9);
        let data = tamed(data);
        assert_eq!([0, 1, 2].map(|n| data[12 + 16 * n + 15]), [0, 9, 0]);
    }
}
