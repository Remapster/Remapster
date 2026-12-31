//! DATs of FINAL FANTASY XI. `chunk` and `texture` know nothing of maps; `map` is what is special about those. The format is in README.md.
pub mod chunk;
pub mod dxt3;
pub mod map;
pub mod palette;
pub mod picture;
pub mod texture;

pub type Result<T> = std::result::Result<T, String>;

fn u16_at(b: &[u8], at: usize) -> u16 {
    u16::from_le_bytes([b[at], b[at + 1]])
}

fn u32_at(b: &[u8], at: usize) -> u32 {
    u32::from_le_bytes([b[at], b[at + 1], b[at + 2], b[at + 3]])
}
