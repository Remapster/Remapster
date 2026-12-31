use mapdat::Result;
use mapdat::chunk;
use mapdat::map::{LARGEST, MapDat};
use mapdat::picture::Picture;
use mapdat::texture::{Header, Kind};
use std::ffi::{OsStr, OsString};
use std::fs::{self, File};
use std::io::{self, BufReader, BufWriter, ErrorKind, Write};
use std::path::{Component, Path, PathBuf};
use std::process::ExitCode;

const HELP: &str = "\
mapdat puts a PNG into a map DAT of FINAL FANTASY XI, and takes one out.

  mapdat info <dat>...                          its chunks, of any DAT, and where a map is drawn
  mapdat extract <dat> <png>                    its picture as a PNG
  mapdat replace <original dat> <png> <out dat> the DAT with your picture instead

replace never changes the original, and does not write into the game's folder. Its options:
  --size <px>       the size of the map in the DAT: 512, 1024 or 2048. Without it: the largest that your PNG fills
  --kind <kind>     dxt3 (without it) or palette, which has 256 colours for the whole map
  --brightness <b>  full (without it) shows the colours of your PNG, half is as dark as the game's own maps
  --start <x>,<y>   the px of your picture that is drawn at the map's corner. Without it: at the same place of the map as in the
                    original. In most of the game's DATs that is one px of 512 down. 0,0 for a picture drawn from the zone's own data
";

/// A difference this large, on average of 255, says that the DAT does not show the picture.
const TOO_FAR: f64 = 8.;

fn main() -> ExitCode {
    let args: Vec<OsString> = std::env::args_os().skip(1).collect();
    match run(&args) {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            complain(&e);
            ExitCode::FAILURE
        }
    }
}

fn run(args: &[OsString]) -> Result<()> {
    let (command, rest) = args.split_first().map_or(("help", args), |(c, rest)| (c.to_str().unwrap_or("?"), rest));
    match (command, rest) {
        ("help" | "-h" | "--help", []) => say(HELP),
        ("-V" | "--version", []) => say(&format!("mapdat {}\n", env!("CARGO_PKG_VERSION"))),
        ("info", [dat]) => say(&info(Path::new(dat))?),
        ("info", [_, ..]) => {
            // one bad file does not hide the others
            let mut bad = 0;
            for dat in rest {
                match info(Path::new(dat)) {
                    Ok(said) => say(&said)?,
                    Err(e) => {
                        bad += 1;
                        complain(&e);
                    }
                }
            }
            if bad > 0 { Err(format!("{bad} of {} files could not be read", rest.len())) } else { Ok(()) }
        }
        ("extract", [dat, png]) => say(&extract(Path::new(dat), Path::new(png))?),
        ("replace", _) => say(&replace(rest)?),
        _ => Err("this is not how it is called. mapdat --help shows how".into()),
    }
}

/// Prints. When nobody reads any more, as after `| head`, it ends without a word.
fn say(text: &str) -> Result<()> {
    let mut out = io::stdout();
    match out.write_all(text.as_bytes()).and_then(|()| out.flush()) {
        Err(e) if e.kind() == ErrorKind::BrokenPipe => std::process::exit(0),
        done => done.map_err(|e| e.to_string()),
    }
}

fn complain(e: &str) {
    let _ = writeln!(io::stderr(), "mapdat: {e}");
}

fn at<T>(path: &Path, r: std::result::Result<T, impl ToString>) -> Result<T> {
    r.map_err(|e| format!("{}: {}", path.display(), e.to_string()))
}

fn load(path: &Path) -> Result<MapDat> {
    at(path, MapDat::parse(at(path, fs::read(path))?))
}

/// Every chunk of any DAT, and for a map where it is drawn.
fn info(path: &Path) -> Result<String> {
    let bytes = at(path, fs::read(path))?;
    let mut said = format!("{}\n", path.display());
    for c in at(path, chunk::read(&bytes))? {
        said += &format!(
            "  {:>9}  {:4}  {:02X}  {:>9} bytes  {}",
            c.all.start,
            c.letters.escape_debug(),
            c.kind,
            c.all.len(),
            c.what()
        );
        if c.kind == chunk::TEXTURE {
            said += &match Header::read(&bytes[c.content()]) {
                Ok(h) => format!(" {}, {} by {} px, {}", h.name.escape_debug(), h.width, h.height, h.stored()),
                Err(e) => format!(": {e}"),
            };
        }
        said.push('\n');
    }
    Ok(match MapDat::parse(bytes) {
        Ok(d) => {
            let ((w, h), (x, y), (left, top)) = (d.drawn, d.start, d.corner);
            let (east, down) = (-i32::from(left), -i32::from(top));
            said + &format!(
                "  map: drawn {w} by {h} px from {x},{y}; corner {left},{top}, so the world's origin is at px {east},{down} of 512\n"
            )
        }
        Err(e) => said + &format!("  {e}\n"),
    })
}

fn extract(dat: &Path, png: &Path) -> Result<String> {
    let d = load(dat)?;
    let mut data = Vec::new();
    at(dat, d.picture())?.write(&mut data)?;
    put(png, &data, &[dat], |_| Ok(()))?;
    Ok(format!("{}: {} px, from {}\n", png.display(), d.size, d.kind.name()))
}

fn replace(args: &[OsString]) -> Result<String> {
    let (mut files, mut size, mut kind, mut start, mut half) = (Vec::new(), None, Kind::Dxt3, None, false);
    let mut rest = args.iter();
    while let Some(arg) = rest.next() {
        let Some(a) = arg.to_str().filter(|a| a.starts_with("--")) else {
            files.push(Path::new(arg));
            continue;
        };
        let v = rest.next().and_then(|v| v.to_str()).ok_or(format!("{a} needs a value"))?;
        match a {
            "--size" => {
                size = Some(
                    v.parse()
                        .ok()
                        .filter(|&n| sizes().any(|s| s == n))
                        .ok_or(format!("no size {v}: a map has 512, 1024 or 2048 px"))?,
                )
            }
            "--kind" => {
                kind = [Kind::Dxt3, Kind::Palette]
                    .into_iter()
                    .find(|k| k.name() == v)
                    .ok_or(format!("no kind {v}: there are dxt3 and palette"))?
            }
            "--brightness" => {
                half = match v {
                    "full" => false,
                    "half" => true,
                    _ => return Err(format!("no brightness {v}: there are full and half")),
                }
            }
            "--start" => {
                let two = v.split_once(',').and_then(|(x, y)| Some((x.trim().parse().ok()?, y.trim().parse().ok()?)));
                start = Some(two.ok_or(format!("--start {v}: it takes two numbers, such as 0,0"))?)
            }
            _ => return Err(format!("no option {a}. mapdat --help shows them")),
        }
    }
    let [original, png, out] = files[..] else {
        return Err("replace takes three files: the original DAT, the PNG and the new DAT".into());
    };

    let old = load(original)?;
    let picture = at(png, Picture::read(BufReader::new(at(png, File::open(png))?)))?;
    let from = picture.size;
    let size = size.unwrap_or(picture.fitting());
    if size < 512 {
        return Err(format!("{}: it has {from} px; a map has at least 512", png.display()));
    }
    let picture = at(png, picture.smaller(size))?;
    if start.is_some_and(|(x, y): (u16, u16)| u32::from(x.max(y)) >= size) {
        return Err(format!("--start lies outside the picture of {size} px"));
    }
    let new = old.with(&picture, kind, start)?;
    let new = if half { new.half_bright() } else { new };
    let apart = put(out, new.bytes(), &[original, png], |file| {
        // what the file holds now, not what it should hold
        let written = load(file)?;
        let apart = written.picture()?.apart(&picture);
        if apart.mean > TOO_FAR || written.bytes() != new.bytes() {
            return Err(format!(
                "{}: not written. Read back, it is not your picture: off by {:.1} of 255 on average",
                out.display(),
                apart.mean
            ));
        }
        Ok(apart)
    })?;
    let less = if from == size { String::new() } else { format!(", made smaller from {from}") };
    Ok(format!(
        "{}: {}, {size} px{less}, {}. Read back: off by {:.2} of 255 on average, {} at most\n",
        out.display(),
        new.name,
        kind.name(),
        apart.mean,
        apart.most
    ))
}

fn sizes() -> impl Iterator<Item = u32> {
    (9..=LARGEST.ilog2()).map(|n| 1 << n)
}

/// Writes a file, but none that was read, and none in the game's folder. `check` sees it under another name first, and only a file that
/// passes takes the place of an older one. After a failure all is as it was.
fn put<T>(path: &Path, data: &[u8], read: &[&Path], check: impl FnOnce(&Path) -> Result<T>) -> Result<T> {
    let name = path.file_name().ok_or(format!("{}: no name of a file", path.display()))?;
    let folder = match path.parent() {
        Some(p) if !p.as_os_str().is_empty() => p,
        _ => Path::new("."),
    };
    // before the folders are made: nothing new inside the game's either
    let there = folder.ancestors().find(|f| f.exists()).unwrap_or(Path::new("."));
    let missing = folder.strip_prefix(there).unwrap_or(folder);
    if missing.components().any(|c| c == Component::ParentDir) {
        return Err(format!("{}: it goes back with .. from a folder that does not exist", path.display()));
    }
    let real = at(there, there.canonicalize())?;
    if let Some(game) = real.ancestors().find(|f| f.join("VTABLE.DAT").exists() && f.join("FTABLE.DAT").exists()) {
        return Err(format!(
            "{}: {} is the game's folder. Write the file elsewhere, and load it with XIPivot",
            path.display(),
            game.display()
        ));
    }
    if let Ok(target) = path.canonicalize()
        && let Some(same) = read.iter().find(|r| r.canonicalize().is_ok_and(|r| r == target))
    {
        return Err(format!("{}: that is the file it reads. Give the new one another name", same.display()));
    }

    let folder = real.join(missing);
    let new: Vec<&Path> = folder.ancestors().take_while(|f| !f.exists()).collect();
    let done = at(path, fs::create_dir_all(&folder)).and_then(|()| {
        let (part, mut to) = at(path, beside(&folder, name))?;
        let done = at(path, to.write_all(data).and_then(|()| to.flush()));
        drop(to);
        let done =
            done.and_then(|()| check(&part)).and_then(|v| at(path, fs::rename(&part, folder.join(name))).map(|()| v));
        if done.is_err() {
            let _ = fs::remove_file(&part);
        }
        done
    });
    if done.is_err() {
        new.iter().for_each(|f| drop(fs::remove_dir(f))); // only empty ones go
    }
    done
}

/// A new file beside the one called `name`. It takes no name that is there already, be it a file or a link.
fn beside(folder: &Path, name: &OsStr) -> io::Result<(PathBuf, BufWriter<File>)> {
    let mut n = 0;
    loop {
        let mut own = name.to_os_string();
        own.push(format!(".{}-{n}.part", std::process::id()));
        let part = folder.join(own);
        match File::create_new(&part) {
            Err(e) if e.kind() == ErrorKind::AlreadyExists && n < 100 => n += 1,
            file => return Ok((part, BufWriter::new(file?))),
        }
    }
}
