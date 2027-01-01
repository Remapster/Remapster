//! What 0.2.0 and the test versions after it wrote, where this version writes something else. Nobody but their testers has such files.
//!
//! To let go of them, delete this file, and then what the compiler names: some lines in `settings.rs`, `package.rs`, `read.rs` and the
//! game's `command.rs`, and `move_old` in the raster's `files.rs`. The section `[widgets]` and the keys `skin`, `layout` and `shape`
//! are mistakes then, as in any file. Only `no-pins` needs a thought: see `layers`.
use super::{Choice, Moved, Settings, shape};
use crate::{
    behaviour::Turning,
    parts::{self, Part},
    read::{Reader, Section},
    state::{Layer, Layers, Name},
};
use toml::de::DeValue;

/// What said how the map looks before there were themes, and what ours were called.
const LOOKS: [(&str, &str); 2] = [("skin", "paper"), ("layout", "default")];
/// The first name of our package. Settings that have it mean `paper`, so nobody else can have it.
pub const PACKAGE: &str = "remapster";
/// In a list of layers: the pins are off.
pub const NO_PINS: &str = "no-pins";

/// Whether the file names a skin or a layout which is not ours: the player's own, and we have it no more.
pub fn names_a_look(text: &str) -> bool {
    let mut found = false;
    Reader::new(text).top(|s| {
        for (key, ours) in LOOKS {
            s.old(key, |value| found |= value.as_str().is_none_or(|v| !v.trim().eq_ignore_ascii_case(ours)));
        }
    });
    found
}

/// They say nothing any more, and are no mistakes.
pub fn looks(s: &mut Section) {
    LOOKS.into_iter().for_each(|(key, _)| s.old(key, |_| ()));
}

/// The commands for them.
pub fn is_command(word: &str) -> bool {
    LOOKS.into_iter().any(|(key, _)| key == word)
}

pub fn choice(read: Choice) -> Choice {
    let old = Choice::new(Name::new(PACKAGE), Name::new("paper"));
    if read == old { Choice::default() } else { read }
}

/// It was a switch: with the player, or north up.
pub fn turns(value: &DeValue) -> Option<Turning> {
    value.as_bool().map(|with| if with { Turning::You } else { Turning::North })
}

/// `all` is what a list of layers says. One from before there were pins says nothing about them, and they show. So every version writes
/// `no-pins` where they are off. Whoever deletes this has to go on taking that word, or the lists of all players are mistakes.
pub fn layers(all: Vec<Option<Layer>>) -> Layers {
    let pins = (!all.contains(&None)).then_some(Layer::Pins);
    all.into_iter().flatten().filter(|l| *l != Layer::Pins).chain(pins).collect()
}

/// The shape of the minimap, from the time when there was one of each for all looks.
pub fn minimap(s: &mut Section, before: &mut Moved) {
    s.old("shape", |value| before.shape = shape(value).ok());
}

/// The parts of the minimap from that time, each with its place and whether it shows. All of it is now what the player moved in our theme.
pub fn widgets(r: &mut Reader, mut before: Moved, to: &mut Settings) {
    if r.has("widgets") {
        r.section("widgets", |s| {
            for (n, (name, _)) in Part::ALL.into_iter().enumerate() {
                s.old(name, |value| {
                    let get = |key: &str| value.as_table().and_then(|t| t.get(key));
                    before.at[n] = get("at").and_then(|v| parts::place(v.get_ref()));
                    to.shows[n] = get("show").and_then(|v| v.get_ref().as_bool()).or(to.shows[n]);
                });
            }
        });
    }
    if before != Moved::default() {
        to.buttons.insert(Choice::default(), before);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{
        behaviour::Behaviour,
        parts::{Edge, Place, Shape},
        read::Mistake,
        settings::Stand,
        state::Key,
        widget::Widget,
    };

    fn read(text: &str) -> (Settings, Vec<Mistake>) {
        let mut s = Settings::default();
        let mistakes = s.read(text);
        (s, mistakes)
    }

    #[test]
    fn a_file_of_0_2_0_keeps_all_that_there_still_is() {
        let text = "skin = \"paper\"\nlayout = \"default\"\nopen = \"f5\"\n[minimap]\ncorner = \"left\"\noffset = [1, 2]\nsize = 200\n\
                    shape = \"square\"\nfades = true\n[widgets]\nclock = { at = 90, show = true }\nlock = { show = false }\nfull = { at = \"top\" }\n";
        let (s, mistakes) = read(text);
        assert_eq!((mistakes, names_a_look(text)), (vec![], false));
        assert_eq!(
            s.stands[Widget::Minimap],
            Stand { place: Some((Edge { x: -1, y: 0 }, [1.0, 2.0])), size: Some(200.0), high: None }
        );
        let moved = s.buttons[&Choice::default()];
        assert_eq!(
            (s.buttons.len(), moved.shape, moved.at[Part::Clock as usize]),
            (1, Some(Shape::Square), Some(Place::Rim(90.0)))
        );
        assert_eq!(moved.at.iter().flatten().count(), 2);
        assert_eq!([Part::Clock, Part::Lock, Part::Full].map(|p| s.shows[p as usize]), [Some(true), Some(false), None]);
        assert_eq!((s.fades, s.open.flatten().map(|k| k.key)), (Some(true), Some(Key::F(5))));
        // Written new it has the new sections, and is the same.
        let new = s.write().unwrap();
        assert!(!new.contains("widgets") && !new.contains("skin"), "{new}");
        assert_eq!(read(&new), (s, vec![]));
        // One with a look of its own is told of, and is no mistake.
        for other in ["skin = \"chalk\"", "layout = \"corners\"", "skin = 5"] {
            assert_eq!((read(other), names_a_look(other)), ((Settings::default(), vec![]), true));
        }
    }

    #[test]
    fn the_old_switch_for_turning_keeps_its_meaning() {
        for (text, turns) in [("true", Turning::You), ("false", Turning::North), ("\"camera\"", Turning::Camera)] {
            let (s, mistakes) = read(&format!("[minimap]\nturns = {text}\n"));
            assert_eq!((s.turns, mistakes), (Some(turns), vec![]));
            assert_eq!(read(&s.write().unwrap()).0, s, "written in the new way");
        }
        // Who never touched it gets the new start.
        let mut b = Behaviour::default();
        read("[minimap]\nlocked = false\n").0.behave(&mut b);
        assert_eq!(b.turns, Turning::North);
    }

    #[test]
    fn a_list_of_layers_from_before_the_pins_shows_them() {
        let full = |list: &str| read(&format!("[layers]\nfull = [{list}]\n")).0.layers[1].unwrap();
        for (list, pins) in [("\"travel\"", true), ("", true), ("\"travel\", \"no-pins\"", false)] {
            assert_eq!(full(list).has(Layer::Pins), pins, "{list}");
        }
    }

    /// As 0.3.0 wrote it, before the settings had a page for each widget. Buttons that somebody moved stay where they are, the others
    /// go where the theme has them now.
    #[test]
    fn a_file_from_before_the_tabs_keeps_all() {
        let text = "interface-size = 90\n[minimap]\non = false\nsize = 300\nlocked = false\n[compass]\non = true\nwidth = 640\n\
                    [fullmap]\nmaximized = false\n[layers]\nfull = [\"travel\"]\n[shows]\nsettings = false\n\
                    clock = true\n[buttons.\"paper/paper\"]\nzoom-in = 315\nzoom-out = 45\n";
        let (s, mistakes) = read(text);
        assert_eq!(mistakes, vec![], "{:?}", s.write());
        assert_eq!((s.on[Widget::Minimap], s.on[Widget::Compass]), (Some(false), Some(true)));
        assert_eq!((s.interface, s.locked, s.maximized), (Some(90.0), Some(false), Some(false)));
        assert_eq!([Part::Settings, Part::Clock].map(|p| s.shows[p as usize]), [Some(false), Some(true)]);
        let mut theme = crate::theme::Theme::ours(Widget::Minimap);
        s.arrange(Widget::Minimap, Choice::default(), &mut theme);
        let at = |part| theme.spot(part).map(|spot| (spot.at, spot.shift));
        let rim = |angle| Some((Place::Rim(angle), [0.0; 2]));
        assert_eq!(
            [Part::ZoomIn, Part::ZoomOut].map(at),
            [rim(315.0), rim(45.0)],
            "without what the theme shifts its own by"
        );
        assert_eq!([Part::Full, Part::Settings].map(at), [rim(315.0), None]);
        assert_eq!(read(&s.write().unwrap()), (s, vec![]));
    }

    #[test]
    fn our_package_had_another_name() {
        assert!(Choice::read("remapster/paper").unwrap().is_ours());
        assert!(!Choice::read("remapster/moss").unwrap().is_ours());
    }
}
