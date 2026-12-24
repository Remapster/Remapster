//! `//rmap` on Windower, `/rmap` on Ashita.
use rm_core::state::Action;

pub enum Command {
    Act(Action),
    /// The number of a gamepad's back button.
    Pad(u8),
    Stats,
    Help,
}

pub const HELP: &str = "rmap: full, close, pin, center, back, in, out, rotate, lock, show, hide, top, under, stats";
/// Where gamepads work.
pub const PAD_HELP: &str = "rmap pad 9: which button of a gamepad without XInput closes the full map";

/// What comes after the command's name.
pub fn parse(line: &str) -> Command {
    let line = line.trim().to_ascii_lowercase();
    if let Some(n) = line.strip_prefix("pad ").and_then(|n| n.trim().parse().ok()) {
        return Command::Pad(n);
    }
    match line.as_str() {
        "full" => Command::Act(Action::ToggleFull),
        "close" => Command::Act(Action::CloseFull),
        "pin" => Command::Act(Action::TogglePin),
        "center" | "centre" => Command::Act(Action::Centre),
        "back" => Command::Act(Action::Back),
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
