//! Writes a picture of the whole screen as the addon draws it, without the game.
use rm_core::{
    Core,
    draw::{DrawList, Pixels},
    state::{Action, Crowd, Group, Kind, Layer, Name, Snapshot, Someone, ViewKind, World},
    work::{MapId, Wanted},
};
use rm_preview::{Painter, write_png};
use rm_raster::{Folders, Worker};
use std::path::Path;

const USAGE: &str = "rm-preview PACK ZONE-MAP EAST NORTH HEADING ZOOM WIDTHxHEIGHT OUT.png [SKIN.toml] [OPTIONS]
  PACK         folder of the map pack
  EAST NORTH   where the player stands, in yalms
  HEADING      where the player looks, in degrees: 0 north, 90 east
  ZOOM         clicks on zoom in; below 0 on zoom out
  SKIN.toml    instead of data/skin.toml
  --full           opens the full map; ZOOM is then its zoom
  --pin            and pins it
  --go ZONE-MAP    and goes to another map; several times for several maps
  --mouse X,Y      where the mouse is, in pixels
  --menu X,Y       opens the menu for what is there on the full map
  --details        and then shows the details of that marker
  --crowd COUNT    made-up characters around the player; the first four are the party, and the eighth is the target
  --watch NAME     watches a name; those of the crowd are Name0, Name1 and so on
  --layer NAME     switches a layer on or off, in both views";

/// What the game would show behind the map.
const BACKGROUND: [u8; 4] = [0x50, 0x64, 0x5A, 0xFF];

fn main() {
    if let Err(e) = run() {
        eprintln!("{e}");
        std::process::exit(1);
    }
}

fn map_id(text: &str) -> Result<MapId, String> {
    let (zone, map) = text.split_once('-').ok_or(USAGE)?;
    Ok(MapId { zone: zone.parse().map_err(|_| USAGE)?, map: map.parse().map_err(|_| USAGE)? })
}

fn place(text: &str) -> Result<[f32; 2], String> {
    let (x, y) = text.split_once(',').ok_or(USAGE)?;
    Ok([x.parse().map_err(|_| USAGE)?, y.parse().map_err(|_| USAGE)?])
}

fn run() -> Result<(), String> {
    // The menu closes with whatever comes after it.
    let mut last = Vec::new();
    let (mut arguments, mut then, mut mouse, mut count) = (Vec::new(), Vec::new(), None, 0);
    let mut all = std::env::args().skip(1);
    while let Some(argument) = all.next() {
        match argument.as_str() {
            "--full" => then.push(Action::ToggleFull),
            "--pin" => then.push(Action::TogglePin),
            "--go" => then.push(Action::Go(map_id(&all.next().ok_or(USAGE)?)?)),
            "--mouse" => mouse = Some(place(&all.next().ok_or(USAGE)?)?),
            "--menu" => last.push(Action::OpenMenu(place(&all.next().ok_or(USAGE)?)?)),
            "--details" => last.push(Action::Details),
            "--crowd" => count = all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?,
            "--watch" => then.push(Action::Watch(Name::new(&all.next().ok_or(USAGE)?), true)),
            "--layer" => {
                let layer = Layer::from_name(&all.next().ok_or(USAGE)?).ok_or(USAGE)?;
                then.extend([ViewKind::Minimap, ViewKind::Full].map(|view| Action::ToggleLayer(view, layer)));
            }
            option if option.starts_with("--") => return Err(USAGE.into()),
            _ => arguments.push(argument),
        }
    }
    let ([pack, map, east, north, heading, zoom, screen, out], skin) = match &arguments[..] {
        [a @ .., skin] if a.len() == 8 => (a.try_into().map_err(|_| USAGE)?, Some(skin)),
        a => (<&[String; 8]>::try_from(a).map_err(|_| USAGE)?, None),
    };
    let number = |text: &String| text.parse::<f32>().map_err(|_| format!("not a number: {text}\n{USAGE}"));
    let id = map_id(map)?;
    let (w, h) = screen.split_once('x').ok_or(USAGE)?;
    let screen = [w.parse::<u16>().map_err(|_| USAGE)?.into(), h.parse::<u16>().map_err(|_| USAGE)?.into()];
    let mut now = Snapshot {
        number: 0,
        visible: true,
        zone: id.zone,
        map: Some(id.map),
        at: World { east: number(east)?, north: number(north)?, height: 0.0 },
        heading: number(heading)?.to_radians(),
        mouse,
        target: Some(7),
        ..Default::default()
    };

    let data = Path::new(env!("CARGO_MANIFEST_DIR")).join("../../data");
    let skin = std::fs::read_to_string(skin.map_or(data.join("skin.toml"), Into::into)).map_err(|e| e.to_string())?;
    let mut core = Core::new(&skin)?;
    let clicks = number(zoom)? as i32;
    let click = if clicks > 0 { Action::ZoomIn } else { Action::ZoomOut };
    then.extend((0..clicks.unsigned_abs()).map(|_| click));
    then.append(&mut last);

    let who: Vec<_> = (0..count).map(|i| someone(i, &now)).collect();
    let mut worker = Worker::new(Folders { maps: pack.into(), data });
    let (mut list, mut painter, mut wanted) = (DrawList::default(), Painter::default(), Wanted::default());
    // Painting takes long, and only the last frame is looked at. The others give the painter their uploads.
    let mut nothing = Pixels::default();
    // One action after the other, each when the last one shows. In the end until the zoom has settled and nothing is left to do;
    // the frames are 1/30 s apart.
    let (mut quiet, mut then) = (0, then.into_iter());
    while quiet < 60 {
        now.number += 1;
        core.crowd(&Crowd { number: now.number, zone: now.zone, who: who.clone() });
        core.frame(now.number as f64 / 30.0, screen, &now, &mut list);
        painter.paint(&list, &mut nothing)?;
        list.uploads.clear();
        wanted = core.wanted().unwrap_or(wanted);
        quiet += 1;
        if let Some(done) = worker.step(&wanted, &mut Vec::new) {
            core.done(done);
            quiet = 0;
        } else if quiet > 1
            && let Some(action) = then.next()
        {
            core.act(action);
            quiet = 0;
        }
    }
    let mut picture = Pixels { w: screen[0], h: screen[1], data: BACKGROUND.repeat((screen[0] * screen[1]) as usize) };
    painter.paint(&list, &mut picture)?;
    write_png(&picture, Path::new(out))
}

/// Within 50 yalms of the player, on their map.
fn someone(i: u16, now: &Snapshot) -> Someone {
    let (angle, far) = (f32::from(i) * 2.4, 8.0 + f32::from(i * 7 % 42));
    let World { east, north, height } = now.at;
    let kind = [Kind::Player, Kind::Npc, Kind::Monster][usize::from(i % 3)];
    let group = match i {
        0..=3 => Group::Party,
        4..=5 => Group::Alliance,
        _ => Group::None,
    };
    let at = World {
        east: east + far * angle.sin(),
        north: north + far * angle.cos(),
        height: height
            + if i % 7 == 3 {
                10.0
            } else if i % 7 == 5 {
                -10.0
            } else {
                0.0
            },
    };
    Someone { index: i, kind, group, at, map: now.map, name: Name::new(&format!("Name{i}")) }
}
