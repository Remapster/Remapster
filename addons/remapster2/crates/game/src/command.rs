//! `//rmap` on Windower, `/rmap` on Ashita.
use rm_core::state::Action;

pub enum Command {
    Act(Action),
    Stats,
    Help,
}

pub const HELP: &str = "rmap: show, hide, in, out, rotate, lock, top, under, stats";

/// What comes after the command's name.
pub fn parse(line: &str) -> Command {
    match line.trim().to_ascii_lowercase().as_str() {
        "show" => Command::Act(Action::Show(true)),
        "hide" => Command::Act(Action::Show(false)),
        "in" => Command::Act(Action::ZoomIn),
        "out" => Command::Act(Action::ZoomOut),
        "rotate" => Command::Act(Action::ToggleRotate),
        "lock" => Command::Act(Action::ToggleLock),
        "top" => Command::Act(Action::OnTop(true)),
        "under" => Command::Act(Action::OnTop(false)),
        "stats" => Command::Stats,
        _ => Command::Help,
    }
}
