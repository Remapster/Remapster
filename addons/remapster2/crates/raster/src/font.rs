//! Looks at a font before anything reads it.
use crate::svg;
use resvg::usvg::{
    FontdbResolver, Group, Node,
    fontdb::{Database, Source, Style},
};
use std::{ops::RangeInclusive, sync::Arc, time::Instant};

/// The faces of a collection.
const FACES: usize = 8;
/// Of the names of its family in all languages together, in bytes. Each is copied for each face.
const NAMES: usize = 16 << 10;
/// The points of one letter. Ours have up to 150.
pub const POINTS: usize = 3000;
/// How far a letter may reach, and the next one be away, by the size of the text.
pub const WIDE: f32 = 4.0;
/// A letter may take so many times as long as one of ours, on the average of its kind. It is drawn again for each text that has it, and
/// the library stops only at a million steps, which are 280 times as long. Of 960 faces on a computer the slowest needs 16 times.
/// It is no time in seconds, as a good font would be refused then on a slow computer, or while the game leaves us no time.
const SLOW: f32 = 40.0;
/// The look at all fonts of a package may take as long as so many of our letters. A face has 316 letters to look at, so these are
/// 190 faces like ours, or a second. While it lasts nothing else is done: no map is drawn, no pin is written.
pub const ALL: f32 = 60_000.0;
/// The letters that are looked at, by their kinds: those that most texts are made of may not hide behind the others.
const KINDS: [&[RangeInclusive<char>]; 3] = [
    &['a'..='z', 'A'..='Z', '0'..='9'],
    &['!'..='/', ':'..='@', '['..='`', '{'..='~'],
    &['\u{a1}'..='\u{ff}', '\u{100}'..='\u{17e}'],
];

/// What came of a look at the letters of a font.
#[derive(Debug, Default)]
pub struct Looked {
    pub mistake: Option<String>,
    /// How long it took, in letters of ours.
    pub cost: f32,
    /// It is one too many, and may be a good one.
    pub is_too_many: bool,
}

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

/// Looks at the letters of a tamed font. `ours`: our fonts, which it is measured by. `left`: what it may cost.
pub fn letters(data: &Arc<Vec<u8>>, ours: &FontdbResolver, left: f32) -> Looked {
    let mut looked = Looked::default();
    looked.mistake = look(data, ours, left, &mut looked);
    looked
}

fn look(data: &Arc<Vec<u8>>, ours: &FontdbResolver, left: f32, looked: &mut Looked) -> Option<String> {
    const SIZE: f32 = 100.0;
    const TOO_MANY: &str = "The fonts of this package take too long together, so this one is left out.";
    if left <= 0.0 {
        looked.is_too_many = true;
        return Some(TOO_MANY.into());
    }
    let mut fonts = Database::new();
    let faces = fonts.load_font_source(Source::Binary(data.clone()));
    if faces.is_empty() {
        return Some("This is no font that the map can read.".into());
    }
    let text = |letter: char, weight: u16, style: &str| {
        format!(
            "<svg xmlns='http://www.w3.org/2000/svg' width='1' height='1'><text font-family='serif' font-size='{SIZE}' \
             font-weight='{weight}' font-style='{style}'>&#{};</text></svg>",
            u32::from(letter)
        )
    };
    let timed = |text: &str, fonts: &FontdbResolver| {
        let start = Instant::now();
        let tree = svg::parse(text.as_bytes(), "", fonts);
        (start.elapsed().as_secs_f32(), tree)
    };
    for id in &faces {
        let Some(face) = fonts.face(*id).cloned() else { continue };
        // Alone, or another one with the same name would be drawn in its place.
        let mut one = fonts.clone();
        faces.iter().filter(|other| *other != id).for_each(|other| one.remove_face(*other));
        one.set_serif_family(face.families.first().map(|(name, _)| name.clone()).unwrap_or_default());
        let one = FontdbResolver::new(move || one);
        let style = if face.style == Style::Normal { "normal" } else { "italic" };
        // One of ours, anew for each kind, as a computer is not always as fast. The least of some is without what others did meanwhile.
        let plain = text('g', 400, "normal");
        let unit = || (0..5).map(|_| timed(&plain, ours).0).fold(f32::INFINITY, f32::min).max(1e-7);
        let (mut kind, mut one_of_ours, mut cost) = (KINDS.len(), 0.0, 0.0);
        let all = KINDS.iter().enumerate().flat_map(|(n, all)| all.iter().cloned().flatten().map(move |l| (n, l)));
        for (n, letter) in all {
            if n != kind {
                (kind, one_of_ours, cost) = (n, unit(), 0.0);
            }
            let text = text(letter, face.weight.0, style);
            let (mut took, tree) = timed(&text, &one);
            let mut tries = 1.0;
            while took > SLOW * one_of_ours && tries < 3.0 {
                took = took.min(timed(&text, &one).0);
                tries += 1.0;
            }
            cost += took / one_of_ours;
            looked.cost += tries * took / one_of_ours;
            if cost > SLOW * KINDS[n].iter().cloned().flatten().count() as f32 {
                return Some("The letters of this font take too long to draw. Use a plainer font.".into());
            }
            if looked.cost > left {
                looked.is_too_many = true;
                return Some(TOO_MANY.into());
            }
            let Ok(tree) = tree else { continue };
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
        let letters = |data| letters(&Arc::new(data), &crate::look::PLAIN, ALL).mistake;
        assert_eq!(letters(ours.clone()), None);
        // The size of the square that all letters are drawn on.
        let mut large = ours;
        let at = table(&large, b"head") + 18;
        large[at..at + 2].copy_from_slice(&100_u16.to_be_bytes());
        assert!(letters(large).unwrap().contains("much larger"));
    }

    /// Eight faces whose letters go through parts inside of parts. All of them together took 17 s, and one face alone 1.4 s, but then
    /// each text that was drawn with it took as long again.
    #[test]
    fn a_font_that_is_slow_to_draw_is_given_up_at_once() {
        let packed = &include_bytes!("../../../tests/slow-letters.ttc.zst")[..];
        let mut data = Vec::new();
        std::io::Read::read_to_end(&mut ruzstd::decoding::StreamingDecoder::new(packed).unwrap(), &mut data).unwrap();
        for faces in [8, 1] {
            data[11] = faces;
            assert_eq!(mistake(&data), None);
            let looked = letters(&Arc::new(tamed(data.clone())), &crate::look::PLAIN, ALL);
            assert!(looked.mistake.as_ref().unwrap().contains("take too long to draw"), "{looked:?}");
            assert!(looked.cost < ALL / 5.0, "it leaves enough for the other fonts: {looked:?}");
        }
    }

    #[test]
    fn no_letter_becomes_another_one() {
        let mut data = face(&[b"GSUB", b"glyf", b"morx"]);
        (0..3).for_each(|n| data[12 + 16 * n + 15] = 9);
        let data = tamed(data);
        assert_eq!([0, 1, 2].map(|n| data[12 + 16 * n + 15]), [0, 9, 0]);
    }
}
