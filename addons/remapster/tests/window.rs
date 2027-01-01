//! A file like those with the looks of the game's own windows, made up here: nothing in it is from the game.

/// A picture of upright stripes, red, green and blue in turn, 16 pixels each, and one pixel of each 4 by 4 empty.
fn made(name: &str, side: u32) -> Vec<u8> {
    let mut chunk = vec![0u8; 0x45];
    chunk[1..17].copy_from_slice(format!("menu    {name:<8}").as_bytes());
    for at in [0x15, 0x19] {
        chunk[at..at + 4].copy_from_slice(&side.to_le_bytes());
    }
    chunk[0x39..0x3D].copy_from_slice(b"1TXD");
    for n in 0..side * side / 16 {
        let colour = [0xF800u16, 0x07E0, 0x001F][n as usize / 4 % 3];
        chunk.extend([colour.to_le_bytes(), [0xFF, 0xFF], [0, 0], [0, 0xC0]].concat());
    }
    chunk.resize(chunk.len().next_multiple_of(16), 0);
    let mut whole = name.as_bytes()[..4].to_vec();
    whole.extend((((chunk.len() as u32 + 16) / 16) << 7 | 0x20).to_le_bytes());
    whole.extend([0; 8]);
    whole.extend(chunk);
    whole
}

/// A whole file.
pub fn file() -> Vec<u8> {
    let pictures = [("newtex", 128), ("hfr1", 32), ("corner", 32), ("vfr1", 32)];
    let mut whole: Vec<u8> = pictures.iter().flat_map(|(n, s)| made(n, *s)).collect();
    let mut pieces = vec![0u8; 704];
    for piece in pieces[83..].as_chunks_mut::<62>().0 {
        piece[26..42].copy_from_slice(&[127, 127, 127, 64].repeat(4));
        (piece[42], piece[44]) = (0, 2);
    }
    whole.extend(b"win0".iter().copied().chain(((720u32 / 16) << 7 | 0x31).to_le_bytes()).chain([0; 8]).chain(pieces));
    whole
}
