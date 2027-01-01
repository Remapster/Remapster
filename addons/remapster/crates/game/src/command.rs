//! `//rmap` on Windower, `/rmap` on Ashita.
use rm_core::{
    behaviour::{CONE_FROM, TURNINGS},
    read::find,
    settings::old,
    state::{Action, Layer, Name},
    widget::Widget,
};

#[derive(Debug, PartialEq)]
pub enum Command {
    Act(Action),
    /// Of the view in front, which the launcher's side knows.
    Layer(Layer),
    /// The number of a gamepad's back button.
    Pad(u8),
    /// For developers: whom the map got from the game, from this one on.
    Who(usize),
    /// The same for the doors, lifts and ships that the game has in its table.
    Doors(usize),
    Stats,
    Version,
    Help,
    /// None of ours, or one with something behind it that it does not know.
    Unknown,
}

/// The most used commands come last.
pub const HELP: [&str; 12] = [
    "rmap compass, rmap minimap: shows it or not",
    "rmap size 60: how large buttons, texts, minimap and compass are, from 50 to 150 percent; size: says how large they are now",
    "rmap rotate north, rotate you, rotate camera: what is up on the minimap; rotate: the next of them",
    "rmap cone: shows what the camera sees, or not; cone camera, cone you: where that starts",
    "rmap hidecompass: hides the game's own compass with its clock and position, or gives it back",
    "rmap window: the full map is a window that you can move and resize, or maximized; window reset: puts that window back",
    "rmap theme: which themes there are; theme NAME: that one for all; theme minimap NAME, also fullmap or compass: only for that",
    "rmap theme zip NAME: makes a zip to share of a theme package; GUIDE.md in the folder data/themes says how to make one",
    "rmap reset: undoes what you changed; reset all: also what counts for all characters",
    "rmap layer monsters: shows or hides travel, shops, npcs, monsters, players, party or pins, on the full map also route",
    "rmap watch NAME: a ring around the dots of that name; unwatch NAME, or unwatch for all of them",
    "rmap: settings, edit, full, close, pin, center, back, in, out, lock, paper, show, hide, top, under, stats, version",
];
/// Where gamepads work.
pub const PAD_HELP: &str = "rmap pad 9: which button of a gamepad without XInput closes the full map";

/// What comes after the command's name.
pub fn parse(line: &str) -> Command {
    let line = line.trim();
    if line.is_empty() || line.eq_ignore_ascii_case("help") { Command::Help } else { read(line) }
}

fn read(line: &str) -> Command {
    let (word, rest) = line.split_once(' ').unwrap_or((line, ""));
    let rest = rest.trim();
    match (word.to_ascii_lowercase().as_str(), rest) {
        ("full", "") => Command::Act(Action::ToggleFull),
        ("close", "") => Command::Act(Action::CloseFull),
        // What the Lua side binds to the Escape key, while that does something here.
        ("escape", "") => Command::Act(Action::Escape),
        ("pin", "") => Command::Act(Action::TogglePin),
        ("window", "") => Command::Act(Action::ToggleMaximized),
        ("window", reset) if reset.eq_ignore_ascii_case("reset") => Command::Act(Action::ResetWindow),
        ("center" | "centre", "") => Command::Act(Action::Centre),
        ("back", "") => Command::Act(Action::Back),
        ("show", "") => Command::Act(Action::Show(true)),
        ("hide", "") => Command::Act(Action::Show(false)),
        ("in", "") => Command::Act(Action::ZoomIn),
        ("out", "") => Command::Act(Action::ZoomOut),
        ("rotate", "") => Command::Act(Action::Turn(None)),
        ("rotate", way) => find(TURNINGS, way).map_or(Command::Unknown, |to| Command::Act(Action::Turn(Some(to)))),
        ("cone", "") => Command::Act(Action::ToggleCone),
        ("cone", from) => find(CONE_FROM, from).map_or(Command::Unknown, |from| Command::Act(Action::ConeFrom(from))),
        ("lock", "") => Command::Act(Action::ToggleLock),
        ("paper", "") => Command::Act(Action::TogglePaper),
        ("compass", "") => Command::Act(Action::ToggleWidget(Widget::Compass)),
        ("hidecompass", "") => Command::Act(Action::ToggleHideCompass),
        ("minimap", "") => Command::Act(Action::ToggleWidget(Widget::Minimap)),
        ("size", "") => Command::Act(Action::InterfaceTo(None)),
        ("size", n) => size(n).map_or(Command::Unknown, |n| Command::Act(Action::InterfaceTo(Some(n)))),
        ("top", "") => Command::Act(Action::OnTop(true)),
        ("under", "") => Command::Act(Action::OnTop(false)),
        ("settings", "") => Command::Act(Action::Settings),
        ("edit", "") => Command::Act(Action::Edit),
        ("theme" | "themes", _) => theme(rest),
        // What was called so before there were themes. It says which there are.
        (word, _) if old::is_command(word) => Command::Act(Action::Themes),
        ("share", "") => Command::Act(Action::Share),
        ("reset", "") => Command::Act(Action::Reset),
        ("reset", all) if all.eq_ignore_ascii_case("all") => Command::Act(Action::ResetAll),
        ("layer", name) => Layer::from_name(name).map_or(Command::Unknown, Command::Layer),
        ("watch", _) if !name(rest).is_empty() => Command::Act(Action::Watch(name(rest), true)),
        ("unwatch", _) => Command::Act(Action::Watch(name(rest), false)),
        ("pad", n) => n.parse().map_or(Command::Unknown, Command::Pad),
        ("who", _) => who(rest),
        ("stats", "") => Command::Stats,
        ("version", "") => Command::Version,
        _ => Command::Unknown,
    }
}

/// In percent, with the sign or without.
fn size(text: &str) -> Option<u16> {
    text.strip_suffix('%').unwrap_or(text).trim_end().parse().ok()
}

fn who(text: &str) -> Command {
    let (first, rest) = text.split_once(' ').unwrap_or((text, ""));
    let doors = first.eq_ignore_ascii_case("doors");
    let from = if doors { rest.trim() } else { text };
    let from = if from.is_empty() { Some(1) } else { from.parse().ok() };
    from.map_or(Command::Unknown, if doors { Command::Doors } else { Command::Who })
}

fn theme(text: &str) -> Command {
    if text.is_empty() {
        return Command::Act(Action::Themes);
    }
    let (first, rest) = text.split_once(' ').unwrap_or((text, ""));
    if first.eq_ignore_ascii_case("zip") && !name(rest).is_empty() {
        return Command::Act(Action::ZipTheme(name(rest)));
    }
    // No pack can have the name of a widget.
    let widget = Widget::from_name(first).or(first.eq_ignore_ascii_case("full").then_some(Widget::Fullmap));
    let of = if widget.is_some() { rest } else { text }.trim_matches('"').trim();
    let (package, pack) = of.split_once('/').map_or((None, of), |(package, pack)| (Some(name(package)), pack));
    if name(pack).is_empty() { Command::Unknown } else { Command::Act(Action::UseTheme(widget, package, name(pack))) }
}

/// The name as somebody wrote it, with quotes or without.
fn name(text: &str) -> Name {
    Name::new(text.trim_matches('"').trim())
}

#[cfg(test)]
mod tests {
    use super::*;
    use rm_core::behaviour::{ConeFrom, Turning};

    fn watch(name: &str, on: bool) -> Command {
        Command::Act(Action::Watch(Name::new(name), on))
    }

    #[test]
    fn words_in_any_case() {
        assert_eq!(parse("  FULL "), Command::Act(Action::ToggleFull));
        assert_eq!(parse("Window"), Command::Act(Action::ToggleMaximized));
        assert_eq!(parse("window Reset"), Command::Act(Action::ResetWindow));
        assert_eq!(parse("escape"), Command::Act(Action::Escape));
        assert_eq!(parse("rotate"), Command::Act(Action::Turn(None)));
        assert_eq!(parse("Rotate Camera"), Command::Act(Action::Turn(Some(Turning::Camera))));
        assert_eq!(parse("rotate you"), Command::Act(Action::Turn(Some(Turning::You))));
        assert_eq!(parse("cone"), Command::Act(Action::ToggleCone));
        assert_eq!(parse("cone you"), Command::Act(Action::ConeFrom(ConeFrom::You)));
        assert_eq!(parse("Pad  7"), Command::Pad(7));
        assert_eq!(parse("Compass"), Command::Act(Action::ToggleWidget(Widget::Compass)));
        assert_eq!(parse("HideCompass"), Command::Act(Action::ToggleHideCompass));
        assert_eq!(parse("minimap"), Command::Act(Action::ToggleWidget(Widget::Minimap)));
        let size = |n| Command::Act(Action::InterfaceTo(n));
        assert_eq!([parse("size"), parse("Size 60"), parse("size 75 %")], [None, Some(60), Some(75)].map(size));
        assert_eq!((parse("stats"), parse("version")), (Command::Stats, Command::Version));
        assert_eq!((parse("reset"), parse("RESET All")), (Command::Act(Action::Reset), Command::Act(Action::ResetAll)));
        assert_eq!((parse("who"), parse("who 11")), (Command::Who(1), Command::Who(11)));
        assert_eq!((parse("who doors"), parse("Who Doors 11")), (Command::Doors(1), Command::Doors(11)));
        for help in ["", " ", "help", "HELP"] {
            assert_eq!(parse(help), Command::Help);
        }
        for wrong in [
            "foo",
            "help me",
            "reset me",
            "edit on",
            "compass on",
            "rotate me",
            "cone off",
            "hidecompass on",
            "full map",
            "window 1",
            "pad",
            "pad x",
            "pad 300",
            "size small",
            "size -5",
            "who me",
            "who doors me",
            "watch",
            "watch \"\"",
            "layer",
            "layer trees",
        ] {
            assert_eq!(parse(wrong), Command::Unknown, "{wrong}");
        }
    }

    #[test]
    fn themes_by_name() {
        let theme = |widget, package: Option<&str>, pack: &str| {
            Command::Act(Action::UseTheme(widget, package.map(Name::new), Name::new(pack)))
        };
        assert_eq!(parse("theme"), Command::Act(Action::Themes));
        assert_eq!(parse("Theme Moonlight"), theme(None, None, "Moonlight"));
        assert_eq!(parse("theme \"moon/night-2\""), theme(None, Some("moon"), "night-2"));
        assert_eq!(parse("theme MINIMAP moon/night"), theme(Some(Widget::Minimap), Some("moon"), "night"));
        assert_eq!(parse("theme fullmap  night"), theme(Some(Widget::Fullmap), None, "night"));
        assert_eq!(parse("theme compass night"), theme(Some(Widget::Compass), None, "night"));
        assert_eq!(parse("theme full night"), theme(Some(Widget::Fullmap), None, "night"));
        assert_eq!(parse("theme zip moon"), Command::Act(Action::ZipTheme(Name::new("moon"))));
        assert_eq!(parse("theme zip"), theme(None, None, "zip"));
        for wrong in ["theme minimap", "theme a/", "theme \"\"", "theme minimap a/"] {
            assert_eq!(parse(wrong), Command::Unknown, "{wrong}");
        }
        assert_eq!(parse("skin chalk"), Command::Act(Action::Themes));
        assert_eq!(parse("layout"), Command::Act(Action::Themes));
    }

    #[test]
    fn layers_by_name() {
        for layer in Layer::ALL {
            assert_eq!(parse(&format!("layer {}", layer.name())), Command::Layer(layer));
        }
        assert_eq!(parse("LAYER Npcs"), Command::Layer(Layer::Npcs));
    }

    #[test]
    fn names_with_spaces_and_quotes() {
        assert_eq!(parse("watch Goblin Bounty Hunter"), watch("Goblin Bounty Hunter", true));
        assert_eq!(parse("Watch \"Leaping Lizzy\""), watch("Leaping Lizzy", true));
        assert_eq!(parse("unwatch  Leaping Lizzy "), watch("Leaping Lizzy", false));
        assert_eq!(parse("unwatch"), watch("", false), "all of them");
    }
}
