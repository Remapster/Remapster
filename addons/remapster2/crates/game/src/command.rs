//! `//rmap` on Windower, `/rmap` on Ashita.
use rm_core::state::{Action, Layer, Name};

#[derive(Debug, PartialEq)]
pub enum Command {
    Act(Action),
    /// Of the view in front, which the launcher's side knows.
    Layer(Layer),
    /// The number of a gamepad's back button.
    Pad(u8),
    /// For developers: whom the map got from the game, from this one on.
    Who(usize),
    Stats,
    Version,
    Help,
}

pub const HELP: [&str; 5] = [
    "rmap: settings, edit, full, close, pin, center, back, in, out, rotate, lock, paper, show, hide, top, under, stats, version",
    "rmap skin NAME, layout NAME: how the map looks, and what is on it; GUIDE.md in the folder data says how to make one",
    "rmap reset: undoes what you changed; reset all: also what counts for all characters",
    "rmap layer monsters: shows or hides travel, shops, npcs, monsters, players, party or pins",
    "rmap watch NAME: a ring around the dots of that name; unwatch NAME, or unwatch for all of them",
];
/// Where gamepads work.
pub const PAD_HELP: &str = "rmap pad 9: which button of a gamepad without XInput closes the full map";

/// What comes after the command's name.
pub fn parse(line: &str) -> Command {
    let line = line.trim();
    let (word, rest) = line.split_once(' ').unwrap_or((line, ""));
    let rest = rest.trim();
    match (word.to_ascii_lowercase().as_str(), rest) {
        ("full", "") => Command::Act(Action::ToggleFull),
        ("close", "") => Command::Act(Action::CloseFull),
        // What the Lua side binds to the Escape key, while that does something here.
        ("escape", "") => Command::Act(Action::Escape),
        ("pin", "") => Command::Act(Action::TogglePin),
        ("center" | "centre", "") => Command::Act(Action::Centre),
        ("back", "") => Command::Act(Action::Back),
        ("show", "") => Command::Act(Action::Show(true)),
        ("hide", "") => Command::Act(Action::Show(false)),
        ("in", "") => Command::Act(Action::ZoomIn),
        ("out", "") => Command::Act(Action::ZoomOut),
        ("rotate", "") => Command::Act(Action::ToggleRotate),
        ("lock", "") => Command::Act(Action::ToggleLock),
        ("paper", "") => Command::Act(Action::TogglePaper),
        ("top", "") => Command::Act(Action::OnTop(true)),
        ("under", "") => Command::Act(Action::OnTop(false)),
        ("settings", "") => Command::Act(Action::Settings),
        ("edit", "") => Command::Act(Action::Edit),
        ("skin", _) if !name(rest).is_empty() => Command::Act(Action::UseSkin(name(rest))),
        ("layout", _) if !name(rest).is_empty() => Command::Act(Action::UseLayout(name(rest))),
        ("share", "") => Command::Act(Action::Share),
        ("reset", "") => Command::Act(Action::Reset),
        ("reset", all) if all.eq_ignore_ascii_case("all") => Command::Act(Action::ResetAll),
        ("layer", name) => Layer::from_name(name).map_or(Command::Help, Command::Layer),
        ("watch", _) if !name(rest).is_empty() => Command::Act(Action::Watch(name(rest), true)),
        ("unwatch", _) => Command::Act(Action::Watch(name(rest), false)),
        ("pad", n) => n.parse().map_or(Command::Help, Command::Pad),
        ("who", "") => Command::Who(1),
        ("who", n) => n.parse().map_or(Command::Help, Command::Who),
        ("stats", "") => Command::Stats,
        ("version", "") => Command::Version,
        _ => Command::Help,
    }
}

/// The name as somebody wrote it, with quotes or without.
fn name(text: &str) -> Name {
    Name::new(text.trim_matches('"').trim())
}

#[cfg(test)]
mod tests {
    use super::*;

    fn watch(name: &str, on: bool) -> Command {
        Command::Act(Action::Watch(Name::new(name), on))
    }

    #[test]
    fn words_in_any_case() {
        assert_eq!(parse("  FULL "), Command::Act(Action::ToggleFull));
        assert_eq!(parse("escape"), Command::Act(Action::Escape));
        assert_eq!(parse("Pad  7"), Command::Pad(7));
        assert_eq!((parse("stats"), parse("version")), (Command::Stats, Command::Version));
        assert_eq!(parse("Skin Paper"), Command::Act(Action::UseSkin(Name::new("Paper"))));
        assert_eq!((parse("reset"), parse("RESET All")), (Command::Act(Action::Reset), Command::Act(Action::ResetAll)));
        assert_eq!((parse("who"), parse("who 11")), (Command::Who(1), Command::Who(11)));
        for wrong in [
            "",
            "reset me",
            "skin",
            "edit on",
            "full map",
            "pad",
            "pad x",
            "pad 300",
            "who me",
            "watch",
            "watch \"\"",
            "layer",
            "layer trees",
        ] {
            assert_eq!(parse(wrong), Command::Help, "{wrong}");
        }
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
