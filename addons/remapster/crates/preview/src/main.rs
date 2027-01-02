//! Writes a picture of the whole screen as the addon draws it, without the game.
use rm_core::{
    Core,
    behaviour::{ConeFrom, TURNINGS},
    draw::{DrawList, Pixels},
    input::Hits,
    packets::{Found, Order, Packet},
    parts::Part,
    pins::{Look, Pin, PinColour, Symbol},
    read::find,
    scan::Heard,
    state::{
        Action, Choose, Crowd, Door, Eye, Group, Kind, Layer, Lift, Moving, Name, Ship, Snapshot, Someone, Tab, Time,
        ViewKind, Weather, World,
    },
    widget::Widget,
    work::{Done, MapId, Wanted},
};
use rm_preview::{Painter, write_png};
use rm_raster::{Folders, Worker};
use std::{
    path::{Path, PathBuf},
    sync::OnceLock,
};

const USAGE: &str = "rm-preview PACK ZONE-MAP EAST NORTH HEADING ZOOM WIDTHxHEIGHT OUT.png [OPTIONS]
  PACK         folder of the map pack
  EAST NORTH   where the player stands, in yalms
  HEADING      where the player looks, in degrees: 0 north, 90 east
  ZOOM         clicks on zoom in; below 0 on zoom out
  --game FOLDER    the folder of the game, for themes that look like its own windows
  --game-window N  which of its eight looks the player has chosen there
  --themes FOLDER  the folder with theme packages
  --theme NAME     a theme of it for everything: package/pack, or the pack alone
  --minimap NAME   one only for the minimap
  --fullmap NAME   one only for the full map
  --compass NAME   one only for the compass
  --player FOLDER  the folder with a player's settings
  --at MINUTE      the game's time of day; the day is Lightsday and the moon nearly full
  --weather N      by the game's numbers, 0 to 19
  --settings       opens the panel of the settings
  --tab NAME       and shows this part of it: general, full, minimap or compass
  --edit           begins the edit mode
  --do ACTION      cone, cone-from-you, shape, fade, paper, larger, smaller, themes, compass, minimap, by-height, by-distance, wider, narrower,
                   higher, lower, or the name of a part to switch
  --camera ANGLE   where the camera looks, in degrees; without it that is HEADING
  --turn WAY       what is up on the minimap: north, you or camera
  --eye BACK,HALF  the camera is so many yalms behind the player and sees so many degrees to each side; without it there is no cone
  --menu-open      a menu of the game is open
  --full           opens the full map; ZOOM is then its zoom
  --pin            and pins it
  --go ZONE-MAP    and goes to another map; several times for several maps
  --list PART      opens the list under that part of its title: region, zone or map
  --region N       and then the zones of this region, counted from 0
  --scroll N       and goes down in the list by so many steps of the wheel
  --mouse X,Y      where the mouse is, in pixels
  --menu X,Y       opens the menu for what is there on the full map
  --details        and then shows the details of that marker
  --crowd COUNT    made-up characters around the player; the first four are the party, the seventh
                   is the pet, and the ninth the target
  --foe X,Y        an enemy so many yalms to the east and north of the player; several times for several
  --watch NAME     watches a name; those of the crowd are Name0, Name1 and so on
  --scan AGE       a widescan so many seconds ago, from where the player stands, with made-up results: 1 to 60, all monsters
                   but every fourth
  --track INDEX    and one of those is tracked
  --moved X,Y      the player has walked so many yalms to the east and north since the scan
  --pins COUNT     so many pins around the player, one of each symbol and then again, most of them with a name
  --pin-at X,Y     opens the window for the pin here on the full map, in pixels, or for a new one
  --type TEXT      and types a name there
  --ship EAST,NORTH,HEADING  a ship is there, on a map to which ships come
  --lift DOOR,HEIGHT,WAY   a lift such as @6l0 is so high, in yalms, and runs up, down or not at all: 1, -1 or 0
  --close DOOR,AGE a door of the game such as _6ke, open until then, has closed so many seconds ago: a bridge goes up, a gate closes, gas comes. The last AGE is that of all
  --free DOOR      a door of the game such as _472 whose way is free
  --shut DOOR      a door of the game such as _k5m that is closed and was never open
  --layer NAME     switches a layer on or off, in both views; the route only on the full map";

static GAME: OnceLock<PathBuf> = OnceLock::new();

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
    let (mut themes, mut player, mut time, mut weather) = (PathBuf::new(), PathBuf::new(), None, None);
    let (mut scan, mut track, mut moved) = (None, None, [0.0; 2]);
    let (mut camera, mut sees, mut menu_open) = (None, None, false);
    let mut foes = Vec::new();
    let (mut pins, mut has_pins, mut chooses, mut types) = (0, false, false, None::<String>);
    let mut lists = None::<String>;
    let (mut scrolled, mut region) = (0, None);
    let (mut frees, mut game_window, mut closes, mut doors, mut lifts, mut ships) =
        (Vec::new(), 0, None, Vec::new(), Vec::new(), Vec::new());
    let mut all = std::env::args().skip(1);
    while let Some(argument) = all.next() {
        match argument.as_str() {
            "--game" => _ = GAME.set(all.next().ok_or(USAGE)?.into()),
            "--game-window" => game_window = all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?,
            "--themes" => themes = all.next().ok_or(USAGE)?.into(),
            "--player" => player = all.next().ok_or(USAGE)?.into(),
            "--theme" | "--minimap" | "--fullmap" | "--compass" => {
                let of = all.next().ok_or(USAGE)?;
                let (package, pack) = of.split_once('/').map_or((None, &of[..]), |(a, b)| (Some(Name::new(a)), b));
                then.push(Action::UseTheme(Widget::from_name(&argument[2..]), package, Name::new(pack)));
            }
            "--at" => time = Time::new(all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?, 6, 20),
            "--weather" => weather = Weather::new(all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?),
            "--settings" => last.push(Action::Settings),
            "--tab" => last.push(Action::Tab(match all.next().ok_or(USAGE)?.as_str() {
                "general" => Tab::General,
                "full" => Tab::Full,
                "minimap" => Tab::Minimap,
                "compass" => Tab::Compass,
                _ => return Err(USAGE.into()),
            })),
            "--edit" => last.push(Action::Edit),
            "--do" => then.push(match all.next().ok_or(USAGE)?.as_str() {
                "cone" => Action::ToggleCone,
                "cone-from-you" => Action::ConeFrom(ConeFrom::You),
                "shape" => Action::ToggleShape,
                "fade" => Action::ToggleFade,
                "paper" => Action::TogglePaper,
                "themes" => Action::Themes,
                "compass" => Action::ToggleWidget(Widget::Compass),
                "minimap" => Action::ToggleWidget(Widget::Minimap),
                "by-height" => Action::ToggleByHeight,
                "by-distance" => Action::ToggleByDistance,
                "wider" => Action::Wide(true),
                "narrower" => Action::Wide(false),
                "higher" => Action::High(true),
                "lower" => Action::High(false),
                "larger" => Action::Size(true),
                "smaller" => Action::Size(false),
                name => Action::TogglePart(find(&Part::ALL, name).ok_or(USAGE)?),
            }),
            "--full" => then.push(Action::ToggleFull),
            "--pin" => then.push(Action::TogglePin),
            "--go" => then.push(Action::Go(map_id(&all.next().ok_or(USAGE)?)?)),
            "--list" => lists = Some(all.next().ok_or(USAGE)?),
            "--region" => region = Some(all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?),
            "--scroll" => scrolled = all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?,
            "--camera" => {
                let angle: f32 = all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?;
                camera = Some(angle.to_radians());
            }
            "--turn" => then.push(Action::Turn(Some(find(TURNINGS, &all.next().ok_or(USAGE)?).ok_or(USAGE)?))),
            "--eye" => sees = Some(place(&all.next().ok_or(USAGE)?)?),
            "--menu-open" => menu_open = true,
            "--mouse" => mouse = Some(place(&all.next().ok_or(USAGE)?)?),
            "--menu" => last.push(Action::OpenMenu(place(&all.next().ok_or(USAGE)?)?)),
            "--details" => last.push(Action::Details),
            "--crowd" => count = all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?,
            "--watch" => then.push(Action::Watch(Name::new(&all.next().ok_or(USAGE)?), true)),
            "--scan" => scan = Some(all.next().ok_or(USAGE)?.parse::<f64>().map_err(|_| USAGE)?),
            "--track" => track = Some(all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?),
            "--pins" => pins = all.next().ok_or(USAGE)?.parse().map_err(|_| USAGE)?,
            "--pin-at" => {
                last.push(Action::OpenMenu(place(&all.next().ok_or(USAGE)?)?));
                chooses = true;
            }
            "--foe" => foes.push(place(&all.next().ok_or(USAGE)?)?),
            "--type" => types = Some(all.next().ok_or(USAGE)?),
            "--moved" => moved = place(&all.next().ok_or(USAGE)?)?,
            "--ship" => {
                let of = all.next().ok_or(USAGE)?;
                let numbers: Vec<_> =
                    of.split(',').map(str::parse::<f32>).collect::<Result<_, _>>().map_err(|_| USAGE)?;
                let [east, north, heading] = numbers[..] else { return Err(USAGE.into()) };
                ships.push(Ship { at: World { east, north, height: 0.0 }, heading: heading.to_radians() });
            }
            "--lift" => {
                let of = all.next().ok_or(USAGE)?;
                let [name, height, way] = of.split(',').collect::<Vec<_>>()[..] else { return Err(USAGE.into()) };
                let [height, way] = [height, way].map(str::parse::<f32>);
                let (height, way) = (height.map_err(|_| USAGE)?, way.map_err(|_| USAGE)?);
                lifts.push(Lift {
                    door: Door::try_from(name.to_string())?,
                    height,
                    rises: (way != 0.0).then_some(way > 0.0),
                });
            }
            "--close" => {
                let of = all.next().ok_or(USAGE)?;
                let (name, age) = of.split_once(',').ok_or(USAGE)?;
                doors.push((Door::try_from(name.to_string())?, true));
                closes = Some(age.parse::<f64>().map_err(|_| USAGE)?);
            }
            kind @ ("--free" | "--shut") => {
                frees.push((Door::try_from(all.next().ok_or(USAGE)?)?, kind == "--free"));
            }
            "--layer" => {
                let layer = Layer::from_name(&all.next().ok_or(USAGE)?).ok_or(USAGE)?;
                let views =
                    [ViewKind::Full, ViewKind::Minimap].into_iter().take(if layer == Layer::Route { 1 } else { 2 });
                then.extend(views.map(|view| Action::ToggleLayer(view, layer)));
            }
            option if option.starts_with("--") => return Err(USAGE.into()),
            _ => arguments.push(argument),
        }
    }
    let [pack, map, east, north, heading, zoom, screen, out] =
        <&[String; 8]>::try_from(&arguments[..]).map_err(|_| USAGE)?;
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
        camera,
        menu_open,
        mouse,
        target: Some(8),
        time,
        weather,
        can_scan: true,
        ..Default::default()
    };

    if let Some([back, half]) = sees {
        let to = camera.unwrap_or(now.heading);
        let at = World { east: now.at.east - back * to.sin(), north: now.at.north - back * to.cos(), ..now.at };
        (now.camera, now.eye) = (Some(to), Some(Eye { at, half: half.to_radians() }));
    }

    let mut core = Core::new();
    let clicks = number(zoom)? as i32;
    let click = if clicks > 0 { Action::ZoomIn } else { Action::ZoomOut };
    then.extend((0..clicks.unsigned_abs()).map(|_| click));
    then.append(&mut last);

    let foe = |(index, [x, y]): (u16, [f32; 2])| {
        let at = World { east: now.at.east + x, north: now.at.north + y, ..now.at };
        Someone { index, kind: Kind::Monster, at, map: now.map, name: Name::new("Foe"), ..Default::default() }
    };
    let who: Vec<_> = (0..count).map(|i| someone(i, &now)).chain((900..).zip(foes).map(foe)).collect();
    now.game_window = game_window;
    rm_raster::skin::read_with(|n| std::fs::read(GAME.get()?.join(format!("ROM/0/{}.DAT", 13 + n))).ok());
    let mut worker = Worker::new(Folders { maps: pack.into(), themes, settings: player });
    let (mut list, mut painter, mut wanted) = (DrawList::default(), Painter::default(), Wanted::default());
    // Painting takes long, and only the last frame is looked at. The others give the painter their uploads.
    let mut nothing = Pixels::default();
    // One action after the other, each when the last one shows. In the end until the zoom has settled and nothing is left to do;
    // the frames are 1/30 s apart.
    let (mut quiet, mut then, mut clock) = (0, then.into_iter(), 0.0);
    // A scan shows its age, and news from a file makes more frames, so the time stops when the last one is to be there.
    let mut end = f64::INFINITY;
    while quiet < 60 {
        now.number += 1;
        core.crowd(&Crowd { number: now.number, zone: now.zone, who: who.clone(), fallen: vec![] });
        let all = doors.iter().chain(&frees).copied().collect();
        core.moving(&Moving { zone: now.zone, doors: all, lifts: lifts.clone(), ships: ships.clone() });
        core.frame((now.number as f64 / 30.0 + clock).min(end), screen, &now, &mut list);
        painter.paint(&list, &mut nothing)?;
        list.uploads.clear();
        core.chat().into_iter().for_each(|line| eprintln!("{line}"));
        wanted = core.wanted().unwrap_or(wanted);
        quiet += 1;
        if let Some(done) = worker.step(&wanted, &mut Vec::new) {
            match done {
                // Those of the file come again when it changes, also when another preview wrote it.
                Done::Pins { .. } if pins > 0 => {
                    if !std::mem::replace(&mut has_pins, true) {
                        let pins = (0..pins).map(|n| pin(n, &now)).collect();
                        core.done(Done::Pins { pins, applied: Vec::new(), good: true });
                    }
                }
                Done::More => {}
                // Nobody plays here who could be new.
                Done::Files(mut files) => {
                    files.first_start = false;
                    core.done(Done::Files(files));
                }
                Done::Say(line) | Done::Console(line) | Done::Log(line) => eprintln!("{line}"),
                done => core.done(done),
            }
            quiet = 0;
        } else if quiet > 1
            && let Some(action) = then.next()
        {
            core.act(action);
            quiet = 0;
        } else if quiet > 1 && std::mem::take(&mut chooses) {
            // The entry of the menu that is open now.
            let mut hits = Hits::default();
            core.hits(&mut hits);
            let entry = hits.choices.iter().find(|c| matches!(c.does, Action::AddPin(_) | Action::EditPin(_)));
            core.act(entry.ok_or("no pin can be there")?.does);
            quiet = 0;
        } else if quiet > 1
            && let Some(part) = lists.take()
        {
            let mut hits = Hits::default();
            core.hits(&mut hits);
            let of = hits.buttons.iter().map(|b| b.does).find(|does| match does {
                Action::List(Choose::Region) => part == "region",
                Action::List(Choose::Zone(_)) => part == "zone",
                Action::List(Choose::Map) => part == "map",
                _ => false,
            });
            core.act(of.ok_or("the title has no such list")?);
            region.into_iter().for_each(|n| core.act(Action::List(Choose::Zone(n))));
            quiet = 0;
        } else if quiet > 1 && scrolled > 0 {
            core.act(Action::Scroll { down: true });
            (scrolled, quiet) = (scrolled - 1, 0);
        } else if quiet > 1
            && let Some(text) = types.take()
        {
            core.act(Action::PinName);
            core.paste(&text);
            quiet = 0;
        } else if quiet > 1
            && let Some(age) = closes.take()
        {
            doors.iter_mut().for_each(|(_, free)| *free = false);
            clock = age;
            end = now.number as f64 / 30.0 + age;
            quiet = 0;
        } else if quiet > 1
            && let Some(age) = scan.take()
        {
            for packet in packets(track) {
                core.hear(&Heard { packet, zone: now.zone, at: now.at, jobs: Default::default() });
            }
            core.name(|index| {
                Some(Name::new(["Goblin Digger", "Leaping Lizzy", "Orcish Fodder"][usize::from(index % 3)]))
            });
            clock = age;
            end = now.number as f64 / 30.0 + age + 2.0;
            (now.at.east, now.at.north) = (now.at.east + moved[0], now.at.north + moved[1]);
            quiet = 0;
        }
    }
    let mut picture = Pixels { w: screen[0], h: screen[1], data: BACKGROUND.repeat((screen[0] * screen[1]) as usize) };
    painter.paint(&list, &mut picture)?;
    write_png(&picture, Path::new(out))
}

/// A widescan with its results, as the game would tell of it.
fn packets(track: Option<u16>) -> impl Iterator<Item = Packet> {
    let one = |i: u16| {
        let (angle, far) = (f32::from(i) * 2.4, 12.0 + f32::from(i * 11 % 53));
        let kind = if i.is_multiple_of(4) { Kind::Npc } else { Kind::Monster };
        let away = [far * angle.sin(), far * angle.cos()].map(f32::round);
        Packet::Found(Found { index: i, level: 10 + i as u8 % 9, kind, away, ..Default::default() })
    };
    let begins = [Packet::Sent(Order::Scan), Packet::List(true)].into_iter();
    begins.chain((1..=60).map(one)).chain(track.map(|index| Packet::Sent(Order::Track(index))))
}

fn pin(n: u16, now: &Snapshot) -> Pin {
    let (angle, far) = (f32::from(n) * 2.4, 12.0 + 9.0 * f32::from(n).sqrt());
    let look = Look {
        symbol: Symbol::ALL[usize::from(n) % Symbol::ALL.len()].1,
        colour: PinColour::ALL[usize::from(n / 2 % 4)].1,
        number: (n % 10) as u8,
    };
    let names = ["Leaping Lizzy", "", "NM, every 21 hours", "Mining", "Gr\u{fc}ne H\u{f6}hle", "Meet here"];
    Pin {
        map: MapId { zone: now.zone, map: now.map.unwrap_or(0) },
        at: Pin::place([now.at.east + far * angle.sin(), now.at.north + far * angle.cos()]).unwrap_or_default(),
        look,
        name: names[usize::from(n) % names.len()].into(),
    }
}

/// Within 50 yalms of the player, on their map.
fn someone(i: u16, now: &Snapshot) -> Someone {
    let (angle, far) = (f32::from(i) * 2.4, 8.0 + f32::from(i * 7 % 42));
    let World { east, north, height } = now.at;
    let kind = if i == 6 { Kind::Npc } else { [Kind::Player, Kind::Npc, Kind::Monster][usize::from(i % 3)] };
    let group = match i {
        0..=3 => Group::Party,
        4..=5 => Group::Alliance,
        6 => Group::Pet,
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
