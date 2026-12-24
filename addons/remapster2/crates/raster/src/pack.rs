//! Reading the files of the map pack. They may be damaged in any way, so nothing they claim about themselves is believed.
use rm_core::pack::{FORMAT, Index};
use ruzstd::decoding::StreamingDecoder;
use std::{fs::File, io::Read, path::Path};

/// The largest of the 68 sample maps is 1.1 MB.
pub const FILE_LIMIT: usize = 4 << 20;
/// zstd's own window up to level 19. The decoder keeps this much before it gives out a byte.
const WINDOW_LIMIT: u64 = 8 << 20;

pub fn index(maps: &Path) -> Result<Index, String> {
    let index: Index =
        serde_json::from_slice(&unpack(&read(&maps.join("index.json.zst"))?)?).map_err(|e| e.to_string())?;
    if index.format != FORMAT {
        return Err(format!("format {} instead of {FORMAT}", index.format));
    }
    Ok(index)
}

pub fn svg(maps: &Path, file: &str) -> Result<Vec<u8>, String> {
    unpack(&read(&maps.join(format!("{file}.svg.zst")))?)
}

pub fn read(path: &Path) -> Result<Vec<u8>, String> {
    limited(File::open(path).map_err(|e| format!("{}: {e}", path.display()))?)
}

/// One zstd frame with a checksum, and nothing after it.
fn unpack(mut packed: &[u8]) -> Result<Vec<u8>, String> {
    let mut decoder =
        StreamingDecoder::new_with_max_window_size(&mut packed, WINDOW_LIMIT).map_err(|e| e.to_string())?;
    let data = limited(&mut decoder)?;
    let frame = decoder.into_frame_decoder();
    if frame.get_checksum_from_data().is_none() || frame.get_checksum_from_data() != frame.get_calculated_checksum() {
        return Err("wrong checksum".into());
    }
    if !packed.is_empty() {
        return Err("more data after the end".into());
    }
    Ok(data)
}

fn limited(from: impl Read) -> Result<Vec<u8>, String> {
    let mut data = Vec::new();
    from.take(FILE_LIMIT as u64 + 1).read_to_end(&mut data).map_err(|e| e.to_string())?;
    if data.len() > FILE_LIMIT {
        return Err("too large".into());
    }
    Ok(data)
}

#[cfg(test)]
mod tests {
    use super::*;
    use ruzstd::encoding::{CompressionLevel::Fastest, compress_to_vec};

    #[test]
    fn a_whole_frame_comes_back() {
        assert_eq!(unpack(&compress_to_vec(&b"<svg/>"[..], Fastest)).unwrap(), b"<svg/>");
    }

    #[test]
    fn a_wrong_checksum_and_a_missing_one_are_refused() {
        let mut packed = compress_to_vec(&b"<svg/>"[..], Fastest);
        let end = packed.len();
        packed[end - 1] ^= 1;
        assert_eq!(unpack(&packed).unwrap_err(), "wrong checksum");
        // Bit 2 of the byte after the magic number says that a checksum follows.
        packed[4] &= !4;
        packed.truncate(end - 4);
        assert_eq!(unpack(&packed).unwrap_err(), "wrong checksum");
    }

    #[test]
    fn data_after_the_frame_is_refused() {
        let mut packed = compress_to_vec(&b"<svg/>"[..], Fastest);
        packed.push(0);
        assert_eq!(unpack(&packed).unwrap_err(), "more data after the end");
    }

    #[test]
    fn a_frame_of_gigabytes_stops_at_the_limit() {
        // Magic number, "a window descriptor follows, no size, no checksum", a window of 1 MB, then blocks that each repeat one
        // byte 128 KB long: 4 GB from 128 KB of file.
        let mut packed = vec![0x28, 0xB5, 0x2F, 0xFD, 0, 10 << 3];
        for _ in 0..32 * 1024 {
            packed.extend([0x02, 0x00, 0x10, b' ']);
        }
        assert_eq!(unpack(&packed).unwrap_err(), "too large");
        // The same with a window of 2 GB, which the decoder would have to keep.
        packed[5] = 21 << 3;
        assert!(unpack(&packed).unwrap_err().contains("window"), "{:?}", unpack(&packed));
    }
}
