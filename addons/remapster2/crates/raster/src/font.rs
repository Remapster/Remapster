//! Looks at a font before anything reads it.

/// What is wrong with the file of a font from anybody, in plain words, if anything is.
pub fn mistake(data: &[u8]) -> Option<String> {
    let cannot = || Some("This is no font that the map can read.".into());
    let Some(faces) = faces(data) else { return cannot() };
    for face in faces {
        let Some(tables) = tables(data, face) else { return cannot() };
        // usvg draws such letters as pictures of their own, and reads those without our rules for a picture: it would open any
        // file that one names.
        if tables.iter().any(|tag| matches!(tag, b"SVG " | b"COLR" | b"CBDT" | b"sbix")) {
            return Some(
                "The letters of this font are coloured pictures. The map needs one with plain letters.".into(),
            );
        }
    }
    None
}

fn four(data: &[u8], at: usize) -> Option<[u8; 4]> {
    data.get(at..)?.first_chunk().copied()
}

/// Where the faces begin. A collection, a ttc, has several.
fn faces(data: &[u8]) -> Option<Vec<usize>> {
    if four(data, 0)? != *b"ttcf" {
        return Some(vec![0]);
    }
    let count = u32::from_be_bytes(four(data, 8)?) as usize;
    let one = |n: usize| Some(u32::from_be_bytes(four(data, 12 + 4 * n)?) as usize);
    (1..=64).contains(&count).then(|| (0..count).map(one).collect())?
}

fn tables(data: &[u8], face: usize) -> Option<Vec<[u8; 4]>> {
    let [high, low, ..] = four(data, face.checked_add(4)?)?;
    let count = usize::from(u16::from_be_bytes([high, low]));
    (0..count).map(|n| four(data, face + 12 + 16 * n)).collect()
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
}
