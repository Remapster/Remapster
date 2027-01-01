//! Reading the files of the map pack. They may be damaged in any way, so nothing they claim about themselves is believed.
use rm_core::pack::{FORMAT, Index, MapData, UNITS};
use ruzstd::decoding::StreamingDecoder;
use std::{
    fs::File,
    io::Read,
    path::{Path, PathBuf},
};

/// The largest of the 68 sample maps is 1.1 MB.
pub const FILE_LIMIT: usize = 4 << 20;
/// zstd's own window up to level 19. The decoder keeps this much before it gives out a byte.
const WINDOW_LIMIT: u64 = 8 << 20;

pub fn index(maps: &Path) -> Result<Index, String> {
    let mut index: Index =
        serde_json::from_slice(&unpack(&read(&maps.join("index.json.zst"))?)?).map_err(|e| e.to_string())?;
    if index.format != FORMAT {
        return Err(format!("format {} instead of {FORMAT}", index.format));
    }
    // Only how a map opens depends on it, so one that makes no sense costs no map.
    for map in index.zones.values_mut().flat_map(|z| z.maps.values_mut()) {
        map.drawn = map.drawn.filter(|[left, top, right, bottom]| {
            0.0 <= *left && left < right && *right <= UNITS && 0.0 <= *top && top < bottom && *bottom <= UNITS
        });
    }
    Ok(index)
}

/// A file that the pack names, which can only be one in the folder itself.
pub fn named(folder: &Path, name: &str, ending: &str) -> Result<PathBuf, String> {
    let plain = !name.is_empty() && name.bytes().all(|b| b.is_ascii_alphanumeric() || b"-_".contains(&b));
    if plain { Ok(folder.join(format!("{name}{ending}"))) } else { Err(format!("{name:?} is no name of a file")) }
}

pub fn svg(maps: &Path, file: &str) -> Result<Vec<u8>, String> {
    unpack(&read(&named(maps, file, ".svg.zst")?)?)
}

/// The picture of a tone's paper, a JPEG.
pub fn paper(maps: &Path, tone: &str) -> Result<Vec<u8>, String> {
    unpack(&read(&named(maps, &format!("paper-{tone}"), ".jpg.zst")?)?)
}

/// The hand-drawn way of a map, and whether it is an SVG. Else it is a PNG.
pub fn route(maps: &Path, file: &str) -> Result<(Vec<u8>, bool), String> {
    let [svg, png] = [".svg.zst", ".png.zst"].map(|ending| named(maps, &format!("route-{file}"), ending));
    let svg = svg?;
    let is_svg = svg.exists();
    Ok((unpack(&read(&if is_svg { svg } else { png? })?)?, is_svg))
}

/// The labels and exits of a map. The core works with what they say as it is, so all of it is checked here.
pub fn data(maps: &Path, file: &str) -> Result<MapData, String> {
    let data: MapData =
        serde_json::from_slice(&unpack(&read(&named(maps, file, ".json.zst")?)?)?).map_err(|e| e.to_string())?;
    if data.format != FORMAT {
        return Err(format!("format {} instead of {FORMAT}", data.format));
    }
    if sound(&data) { Ok(data) } else { Err("a number or a text out of all bounds".into()) }
}

/// The 64 sample maps have at most 27 labels, 15 exits, 6 points on a leader, 4 lines on a label and 26 letters on a line. A
/// number that is too large for `f32` is infinite here and fails too, as nan would.
fn sound(data: &MapData) -> bool {
    const MANY: usize = 200;
    // A label can lie beside the map.
    let place = |x: f32, y: f32| [x, y].iter().all(|v| (-UNITS..=2.0 * UNITS).contains(v));
    let share = |v: f32| (0.0..=1.0).contains(&v);
    let size = |v: f32| (0.0..=32.0).contains(&v);
    let word = |s: &str| s.len() <= 300;
    let points = |p: &[[f32; 2]]| p.len() <= 50 && p.iter().all(|[x, y]| place(*x, *y));
    data.labels.len().max(data.leaders.len()).max(data.exits.len()) <= MANY
        && data.labels.iter().all(|l| {
            [&l.id, &l.class, &l.anchor].into_iter().chain(l.style.keys()).chain(l.style.values()).all(|s| word(s))
                && l.style.len() <= 20
                && l.rotate.is_finite()
                && share(l.opacity)
                && l.lines.len() <= 10
                && l.lines
                    .iter()
                    .all(|line| word(&line.text) && place(line.x, line.y) && line.font_size.as_deref().is_none_or(word))
        })
        && data.leaders.iter().all(|l| {
            points(&l.points)
                && share(l.opacity)
                && size(l.width)
                && l.start
                    .as_ref()
                    .is_none_or(|s| share(s.opacity) && s.r.is_none_or(size) && s.points.as_deref().is_none_or(points))
        })
        && data.exits.iter().all(|e| place(e.x, e.y))
        && data.markers.iter().all(|m| word(&m.kind) && place(m.x, m.y))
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
    fn a_name_cannot_lead_out_of_the_folder() {
        let named = |name| named(Path::new("maps"), name, ".svg").map(|p| p.to_str().unwrap().replace('\\', "/"));
        assert_eq!(named("layer-npcs_2").unwrap(), "maps/layer-npcs_2.svg");
        for bad in ["", "..", "../a", "/a", "C:a", "a/b", "a\\b", "a.b", "a\0"] {
            assert!(named(bad).is_err(), "{bad:?}");
        }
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
