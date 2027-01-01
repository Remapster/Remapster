//! Finds places in the game's code by what is written there.

/// Every place where the code matches; `??` is any byte.
pub fn find(code: &[u8], signature: &str) -> Vec<usize> {
    let signature: Vec<Option<u8>> = signature.split(' ').map(|b| u8::from_str_radix(b, 16).ok()).collect();
    let same = |w: &[u8]| w.iter().zip(&signature).all(|(b, s)| s.is_none_or(|s| s == *b));
    code.windows(signature.len()).enumerate().filter(|(_, w)| same(w)).map(|(i, _)| i).collect()
}

/// Where the jump or call goes whose distance is at `at`.
pub fn target(code: &[u8], at: usize) -> Option<usize> {
    Some((at + 4).wrapping_add(number(code, at)?))
}

/// The address that the code has here.
pub fn number(code: &[u8], at: usize) -> Option<usize> {
    Some(u32::from_le_bytes(code.get(at..at + 4)?.try_into().ok()?) as usize)
}
