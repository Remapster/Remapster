//! On DATs that are made here, from the format in README.md. Nothing of the game is in them.
use mapdat::map::MapDat;
use mapdat::picture::Picture;
use mapdat::texture::Kind;
use std::path::{Path, PathBuf};
use std::process::Command;

fn chunk(name: &[u8; 4], kind: u32, mut body: Vec<u8>) -> Vec<u8> {
    body.resize(body.len().next_multiple_of(16), 0);
    [name.to_vec(), (kind | (body.len() as u32 / 16 + 1) << 7).to_le_bytes().to_vec(), vec![0; 8], body].concat()
}

/// A map DAT of 512 px whose picture is all zeros: name, kind, corner, and the px it starts at.
fn made(kind: Kind, corner: (i16, i16), start: (u16, u16)) -> Vec<u8> {
    let name = b"menumap m_999_00";
    let info: Vec<u8> =
        [40u32, 512, 512, 1 | 8 << 16, 0, 0, 0, 0, 0, 32].iter().flat_map(|v| v.to_le_bytes()).collect();
    let (flag, lead, pixels) = match kind {
        Kind::Dxt3 => (
            0xA1,
            [b"3TXD".to_vec(), 0x40000u32.to_le_bytes().to_vec(), 0x800u32.to_le_bytes().to_vec()].concat(),
            0x40000,
        ),
        Kind::Palette => (0xB1, 10u32.to_le_bytes().to_vec(), 0x40400),
    };
    let texture = [vec![flag], name.to_vec(), info, lead, vec![0; pixels]].concat();
    let (l, t) = corner;
    let quad: Vec<u8> = [l, t, l + 512, t, l, t + 512, l + 512, t + 512].iter().flat_map(|v| v.to_le_bytes()).collect();
    let source: Vec<u8> = [512, 512, start.0, start.1].iter().flat_map(|v: &u16| v.to_le_bytes()).collect();
    let head = [name.to_vec(), vec![1], name.to_vec(), vec![1, 0, 1]].concat();
    let element = [head, quad, source, vec![0], vec![0x7F; 16], vec![1, 0, 2, 2], name.to_vec()].concat();
    [
        chunk(b"m_99", 1, vec![0; 16]),
        chunk(b"m_99", 0x20, texture),
        chunk(b"m_99", 0x31, element),
        chunk(b"end\0", 0, vec![]),
    ]
    .concat()
}

/// Paper with a soft grain, a dark line, a small blue pond at the top left, and nothing at all along the right edge.
fn map(size: u32) -> Picture {
    let k = size / 256;
    let px = |x: u32, y: u32| match (x / k, y / k) {
        (250.., _) => [0, 0, 0, 0],
        (20..32, 10..22) => [60, 120, 200, 255],
        (100..102, _) => [60, 40, 20, 255],
        _ => {
            let g = ((x * 7 + y * 13) % 23) as u8;
            [225 + g / 2, 200 + g, 140 + g, 255]
        }
    };
    Picture { size, rgba: (0..size * size).flat_map(|i| px(i % size, i / size)).collect() }
}

fn at(p: &Picture, x: u32, y: u32) -> [u8; 4] {
    p.rgba[((y * p.size + x) * 4) as usize..][..4].try_into().unwrap()
}

fn u32_at(b: &[u8], at: usize) -> u32 {
    u32::from_le_bytes(b[at..at + 4].try_into().unwrap())
}

const KINDS: [Kind; 2] = [Kind::Dxt3, Kind::Palette];

#[test]
fn a_picture_comes_back_from_each_kind_put_into_each_kind() {
    for from in KINDS {
        for to in KINDS {
            for size in [512, 1024] {
                let (want, old) = (map(size), MapDat::parse(made(from, (-288, -272), (0, 1))).unwrap());
                let new = old.with(&want, to, None).unwrap();
                let (got, says) = (new.picture().unwrap(), format!("{from:?} to {to:?} at {size}"));
                assert_eq!(
                    (new.kind, new.size, new.corner, new.name.as_str()),
                    (to, size, (-288, -272), "menumap m_999_00"),
                    "{says}"
                );
                assert!(got.apart(&want).mean < 2.5, "{says}: off by {}", got.apart(&want).mean);
                let k = size / 256;
                let [r, g, b, a] = at(&got, 26 * k, 16 * k); // the right way up, and still blue
                assert!(
                    r < 90 && (100..140).contains(&g) && b > 180 && a == 255,
                    "{says}: the pond is {r} {g} {b} {a}"
                );
                assert_eq!((at(&got, 254 * k, 9)[3], at(&got, 9, 254 * k)[3]), (0, 255), "{says}: what is not there");
            }
        }
    }
}

#[test]
fn all_sizes_in_the_file_agree() {
    let old = made(Kind::Palette, (-160, -256), (0, 1));
    let new = MapDat::parse(old.clone()).unwrap().with(&map(1024), Kind::Dxt3, None).unwrap();
    let b = new.bytes();
    assert_eq!((b[0x30], u32_at(b, 0x45), u32_at(b, 0x49), &b[0x69..0x6D]), (0xA1, 1024, 1024, &b"3TXD"[..]));
    assert_eq!((u32_at(b, 0x6D), u32_at(b, 0x71)), (1024 * 1024, 4096), "bytes, and bytes in a row of blocks");
    assert_eq!(
        (new.drawn, new.start),
        ((1024, 1024), (0, 2)),
        "the element draws all of it, from the same place of the map"
    );
    assert_eq!(b.len(), 1024 * 1024 + 272);
    // all else is the original's
    let (tail, was) = (&b[b.len() - 0x90..], &old[old.len() - 0x90..]);
    let other: Vec<usize> = (0..0x90).filter(|&i| tail[i] != was[i]).collect();
    assert_eq!((&b[..0x24], &b[0x31..0x45], other), (&old[..0x24], &old[0x31..0x45], vec![69, 71, 74]));
}

#[test]
fn the_start_can_be_set() {
    let old = MapDat::parse(made(Kind::Dxt3, (0, 0), (0, 1))).unwrap();
    assert_eq!(old.with(&map(1024), Kind::Dxt3, Some((0, 0))).unwrap().start, (0, 0));
}

#[test]
fn alpha_is_counted_to_80_hex() {
    let old = MapDat::parse(made(Kind::Dxt3, (0, 0), (0, 0))).unwrap();
    let half = Picture { size: 512, rgba: [200, 100, 50, 128].repeat(512 * 512) };
    let dxt3 = old.with(&half, Kind::Dxt3, None).unwrap();
    assert_eq!(dxt3.bytes()[0x75..0x7D], [0x44; 8]);
    let palette = old.with(&half, Kind::Palette, None).unwrap();
    assert_eq!(palette.bytes()[0x6D..0x71], [50, 100, 200, 64]);
    let full = old.with(&map(512), Kind::Dxt3, None).unwrap();
    assert_eq!(full.bytes()[0x75..0x7D], [0x88; 8]);
}

#[test]
fn the_first_colour_of_a_block_is_the_larger_one() {
    let new = MapDat::parse(made(Kind::Dxt3, (0, 0), (0, 0))).unwrap().with(&map(512), Kind::Dxt3, None).unwrap();
    let two = |b: &[u8], k: usize| u16::from_le_bytes([b[k], b[k + 1]]);
    assert!(new.bytes()[0x75..0x75 + 0x40000].as_chunks::<16>().0.iter().all(|b| two(b, 8) >= two(b, 10)));
}

#[test]
fn a_rare_colour_stays_in_the_palette() {
    // a million px of paper in thousands of shades, against 16 px of red
    let mut p = map(1024);
    for i in 0..1024 * 1024 {
        let g = (i * 7919 % 4096) as u32;
        p.rgba[i * 4..i * 4 + 4].copy_from_slice(&[
            (200 + g % 50) as u8,
            (170 + g / 50 % 50) as u8,
            (110 + g / 7 % 50) as u8,
            255,
        ]);
    }
    (0..16).for_each(|i| p.rgba[(5000 + i) * 4..][..4].copy_from_slice(&[190, 30, 30, 255]));
    let got = MapDat::parse(made(Kind::Dxt3, (0, 0), (0, 0)))
        .unwrap()
        .with(&p, Kind::Palette, None)
        .unwrap()
        .picture()
        .unwrap();
    let [r, g, b, _] = at(&got, 5008 % 1024, 5008 / 1024);
    assert!(r > 170 && g < 60 && b < 60, "{r} {g} {b}");
}

#[test]
fn what_is_no_map_dat_is_refused() {
    let good = made(Kind::Dxt3, (0, 0), (0, 0));
    let with = |at: usize, v: &[u8]| {
        let mut b = good.clone();
        b[at..at + v.len()].copy_from_slice(v);
        b
    };
    let element = good.len() - 0x90;
    for (bytes, says) in [
        (b"GIF89a, not a DAT at all".to_vec(), "no DAT of chunks"),
        (good[..good.len() - 40].to_vec(), "no DAT of chunks"),
        (chunk(b"end\0", 0, vec![]), "no texture"),
        ([&good[..], &good[..]].concat(), "more than one texture"),
        (with(0x30, &[0x91]), "is kind 91 with 8 bits, which mapdat cannot read"),
        (with(0x69, b"1TXD"), "is \"DXT1\", which mapdat cannot read"),
        (with(0x45, &256u32.to_le_bytes()), "256 by 512 px"),
        (with(0x45, &[0, 8, 0, 0, 0, 8, 0, 0]), "too few bytes"),
        (with(element + 16 + 35, &[2]), "not one picture in one part"),
    ] {
        let e = MapDat::parse(bytes).err().unwrap_or_default();
        assert!(e.contains(says), "{says}: {e}");
    }
}

#[test]
fn info_names_every_chunk_of_any_dat() {
    let f = Folder::new("info");
    let texture = |flag: u8, dxt: &[u8; 4]| {
        let info: Vec<u8> =
            [40u32, 64, 32, 1 | 32 << 16, 0, 0, 0, 0, 0, 0].iter().flat_map(|v| v.to_le_bytes()).collect();
        [&[flag][..], b"grp     leaf    ", &info, dxt, &[0; 99]].concat()
    };
    let parts = [
        chunk(b"abcd", 0x7E, vec![1; 40]),
        chunk(b"tex1", 0x20, texture(0xA1, b"1TXD")),
        chunk(b"tex2", 0x20, texture(0x91, &[0; 4])),
        chunk(b"tex3", 0x20, vec![]),
    ];
    let (ok, said) = mapdat(&[&"info", &f.file("any.DAT", &parts.concat())]);
    assert!(ok, "{said}");
    for line in [
        "        0  abcd  7E         64 bytes  unknown\n",
        "       64  tex1  20        176 bytes  texture grp leaf, 64 by 32 px, \"DXT1\", which mapdat cannot read\n",
        "texture grp leaf, 64 by 32 px, kind 91 with 32 bits, which mapdat cannot read\n",
        "texture: its texture is cut short\n",
        "  no map: it has more than one texture\n",
    ] {
        assert!(said.contains(line), "{line}{said}");
    }
}

/// A folder that is gone at the end.
struct Folder(PathBuf);

impl Folder {
    fn new(name: &str) -> Self {
        let f = std::env::temp_dir().join(format!("mapdat-{name}-{}", std::process::id()));
        std::fs::create_dir_all(&f).unwrap();
        Folder(f)
    }
    fn file(&self, name: &str, data: &[u8]) -> PathBuf {
        std::fs::write(self.0.join(name), data).unwrap();
        self.0.join(name)
    }
    fn png(&self, name: &str, p: &Picture) -> PathBuf {
        let mut data = Vec::new();
        p.write(&mut data).unwrap();
        self.file(name, &data)
    }
}

impl Drop for Folder {
    fn drop(&mut self) {
        let _ = std::fs::remove_dir_all(&self.0);
    }
}

fn mapdat(args: &[&dyn AsRef<Path>]) -> (bool, String) {
    let out = Command::new(env!("CARGO_BIN_EXE_mapdat")).args(args.iter().map(|a| a.as_ref())).output().unwrap();
    (out.status.success(), String::from_utf8([out.stdout, out.stderr].concat()).unwrap())
}

#[test]
fn from_a_png_to_a_dat_and_back() {
    let f = Folder::new("round");
    let (dat, png) = (f.file("in.DAT", &made(Kind::Palette, (-8, 16), (0, 1))), f.png("map.png", &map(1024)));
    let (out, back) = (f.0.join("DATs/mine/ROM/1/2.DAT"), f.0.join("back.png"));
    let (ok, said) = mapdat(&[&"replace", &dat, &png, &out]);
    assert!(ok && said.contains("menumap m_999_00, 1024 px, dxt3. Read back"), "{said}");
    assert!(mapdat(&[&"info", &out]).1.contains("map: drawn 1024 by 1024 px from 0,2; corner -8,16,"));
    assert!(mapdat(&[&"extract", &out, &back]).0);
    let got = Picture::read(std::io::Cursor::new(std::fs::read(&back).unwrap())).unwrap();
    assert!(got.apart(&map(1024)).mean < 2.5);
    let (ok, said) =
        mapdat(&[&"replace", &dat, &png, &out, &"--size", &"512", &"--kind", &"palette", &"--start", &"0,0"]);
    assert!(ok && said.contains("512 px, made smaller from 1024, palette"), "{said}");
    assert_eq!(std::fs::read_dir(out.parent().unwrap()).unwrap().count(), 1, "no half file is left");
}

#[test]
fn it_never_writes_over_what_it_reads_nor_into_the_game() {
    let f = Folder::new("safe");
    let old = made(Kind::Dxt3, (0, 0), (0, 0));
    let (dat, png) = (f.file("in.DAT", &old), f.png("map.png", &map(512)));
    let game = f.0.join("game/ROM/1");
    std::fs::create_dir_all(&game).unwrap();
    for t in ["VTABLE.DAT", "FTABLE.DAT"] {
        f.file(&format!("game/{t}"), b"");
    }
    let inside = f.file("game/ROM/1/2.DAT", &old);
    let round = f.0.join("game/../in.DAT");
    for (args, says) in [
        ([&dat, &png, &dat], "that is the file it reads"),
        ([&dat, &png, &round], "that is the file it reads"),
        ([&dat, &png, &png], "that is the file it reads"),
        ([&inside, &png, &inside], "is the game's folder"),
        ([&dat, &png, &game.join("new/3.DAT")], "is the game's folder"),
    ] {
        let (ok, said) = mapdat(&[&"replace", args[0], args[1], args[2]]);
        assert!(!ok && said.contains(says), "{says}: {said}");
    }
    assert_eq!((std::fs::read(&dat).unwrap(), std::fs::read(&inside).unwrap()), (old.clone(), old));
    assert!(!game.join("new").exists());
}

#[test]
fn a_png_that_is_no_map_is_refused() {
    let f = Folder::new("png");
    let dat = f.file("in.DAT", &made(Kind::Dxt3, (0, 0), (0, 0)));
    let (small, text) = (f.png("small.png", &map(256)), f.file("text.png", b"no picture"));
    let (out, good) = (f.0.join("out.DAT"), f.png("good.png", &map(512)));
    assert!(mapdat(&[&"replace", &dat, &small, &out]).1.contains("a map has at least 512"));
    assert!(!mapdat(&[&"replace", &dat, &text, &out]).0);
    assert!(mapdat(&[&"replace", &dat, &good, &out, &"--size", &"2048"]).1.contains("fewer than 2048"));
    assert!(mapdat(&[&"replace", &dat, &good, &out, &"--size", &"700"]).1.contains("no size 700"));
    assert!(!out.exists());
}

#[test]
fn a_png_with_few_colours_or_without_alpha_is_read() {
    let mut data = Vec::new();
    let mut e = png::Encoder::new(&mut data, 2, 2);
    e.set_color(png::ColorType::Indexed);
    e.set_depth(png::BitDepth::Two);
    e.set_palette(vec![255, 0, 0, 0, 0, 255]);
    e.write_header().unwrap().write_image_data(&[0b0001_0000, 0b0100_0000]).unwrap();
    let p = Picture::read(std::io::Cursor::new(data)).unwrap();
    assert_eq!(p.rgba, [[255, 0, 0, 255], [0, 0, 255, 255], [0, 0, 255, 255], [255, 0, 0, 255]].concat());
}

#[test]
fn the_licences_of_all_that_is_built_in_are_there() {
    let (lock, licences) = (include_str!("../Cargo.lock"), include_str!("../LICENCES.txt"));
    let crates: Vec<&str> = lock.split("[[package]]").filter(|p| p.contains("source = ")).collect();
    assert!(crates.len() > 5);
    for c in crates {
        let of = |key: &str| c.lines().find_map(|l| l.strip_prefix(key)).unwrap().trim_matches('"').to_string();
        let name = format!("{} {}", of("name = "), of("version = "));
        // only an option of flate2, which nothing here turns on
        assert!(name.starts_with("zlib-rs ") || licences.lines().any(|l| l == name), "{name} is not in LICENCES.txt");
    }
}
