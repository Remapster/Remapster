//! Which colours of a theme are hard to tell apart on a map. Whoever makes a zip hears of it, and the zip is made all the same: whether it
//! matters is for them to say.
use crate::paper;
use rm_core::{
    map_look::{MapLook, MapTint, Sheet, Tone},
    read::Colour,
    theme::{Theme, Tint},
    widget::Widget,
};
use std::{collections::BTreeMap, sync::Arc};

/// The contrast that WCAG asks for with large letters and the shapes of a picture: 1 for the same colour, 21 for black on white.
const ENOUGH: f32 = 3.0;
/// So many lines are said at most.
const LINES: usize = 5;

/// What is hard to see on what, with the lowest contrast and where that is.
#[derive(Default)]
pub struct Notes {
    hard: BTreeMap<(String, &'static str, &'static str), (f32, Widget, Tone)>,
    /// The pictures over the maps whose middle colour is not the paper, by their name and that colour, and the first
    /// pack and zones that have them so. One that goes on from another pack is not named for the same picture.
    pictures: BTreeMap<(String, String), (String, Tone)>,
}

/// From so many steps of 255 on, a colour is another one.
const OTHER: u8 = 16;

impl Notes {
    pub fn look(&mut self, pack: &str, widget: Widget, theme: &Theme, looks: &[MapLook]) {
        // Most often all tones have the same one, and unpacking it takes a while.
        let mut middles: Vec<(Arc<Vec<u8>>, Colour)> = Vec::new();
        for ((_, tone), look) in Tone::ALL.into_iter().zip(looks) {
            if let Some(Sheet::Own(picture)) = &look.sheet {
                let known =
                    middles.iter().find(|(data, _)| Arc::ptr_eq(data, &picture.data)).map(|(_, middle)| *middle);
                let middle = known.or_else(|| {
                    let middle = paper::check(&picture.data).ok()?;
                    middles.push((picture.data.clone(), middle));
                    Some(middle)
                });
                let paper = look.colour(MapTint::Paper);
                if let Some(middle) =
                    middle.filter(|middle| middle.0.iter().zip(paper.0).any(|(a, b)| a.abs_diff(b) >= OTHER))
                {
                    let key = (picture.name.clone(), middle.to_string());
                    self.pictures.entry(key).or_insert_with(|| (pack.into(), tone));
                }
            }
            let grounds = [("floor", MapTint::Floor), ("ground", MapTint::Ground), ("paper", MapTint::Paper)];
            for (on, ground) in grounds.map(|(name, tint)| (name, look.colour(tint))) {
                let mut hard = |what, contrast: f32| {
                    let now = (contrast, widget, tone);
                    let worst = self.hard.entry((pack.into(), what, on)).or_insert(now);
                    if contrast < worst.0 {
                        *worst = now;
                    }
                };
                hard("walls", contrast(look.colour(MapTint::Wall), ground));
                let mut names = contrast(look.colour(MapTint::Name), ground);
                if on == "paper" {
                    names = names.min(contrast(look.colour(MapTint::NameWater), ground)); // those of the seas
                }
                hard("names", names);
                if on == "floor" {
                    // A dot has a ring around it, and one of the two is enough.
                    let dots = [Tint::Party, Tint::Alliance, Tint::Pet, Tint::Player, Tint::Npc, Tint::Monster];
                    let seen = dots.map(|dot| contrast(theme.colour(dot), ground));
                    let ring = contrast(theme.colour(Tint::Ring), ground);
                    hard("dots", seen.into_iter().fold(f32::INFINITY, f32::min).max(ring));
                }
            }
        }
    }

    /// One line for each, the worst first.
    pub fn lines(self) -> Vec<String> {
        let mut all: Vec<_> = self.hard.into_iter().filter(|(_, (contrast, ..))| *contrast < ENOUGH).collect();
        all.sort_by(|a, b| a.1.0.total_cmp(&b.1.0));
        let more = all.len().saturating_sub(LINES);
        let mut lines: Vec<_> = all
            .into_iter()
            .take(LINES)
            .map(|((pack, what, on), (contrast, widget, tone))| {
                let widget = if widget == Widget::Fullmap { "full map" } else { widget.name() };
                let zones = if tone == Tone::Normal { "" } else { &format!(" with the colours of {}", tone.name()) };
                format!(
                    "Hard to see in \"{pack}\": the {what} on the {on} of the {widget}{zones}. Their contrast is {:.1}, and {ENOUGH} is good.",
                    (contrast * 10.0).floor() / 10.0
                )
            })
            .collect();
        if more > 0 {
            lines.push(format!("There are {more} more like these."));
        }
        lines.extend(self.pictures.into_iter().map(|((name, middle), (pack, tone))| {
            let file = if tone == Tone::Normal { "map.toml" } else { &format!("map-{}.toml", tone.name()) };
            format!(
                "The maps of \"{pack}\" give the picture {name} the colour of their paper. To see it as it is, write paper = \"{middle}\" into {file}."
            )
        }));
        lines
    }
}

/// As WCAG counts it, when `over` is laid over `ground`.
fn contrast(over: Colour, ground: Colour) -> f32 {
    let strength = f32::from(over.0[3]) / 255.0;
    let light = |of: &dyn Fn(usize) -> f32| {
        let linear = [0, 1, 2].map(|n| {
            let v = of(n) / 255.0;
            if v <= 0.04045 { v / 12.92 } else { ((v + 0.055) / 1.055).powf(2.4) }
        });
        0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2] + 0.05
    };
    let below = |n: usize| f32::from(ground.0[n]);
    let (a, b) = (light(&|n| below(n) + (f32::from(over.0[n]) - below(n)) * strength), light(&below));
    a.max(b) / a.min(b)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn contrast_is_as_wcag_counts_it() {
        let of = |a, b| contrast(Colour::new(a).unwrap(), Colour::new(b).unwrap());
        assert!((of("#000000", "#ffffff") - 21.0).abs() < 0.01 && of("#123456", "#123456") == 1.0);
        assert!((of("#777777", "#ffffff") - 4.48).abs() < 0.01);
        assert!(of("#00000000", "#ffffff") == 1.0 && of("#00000080", "#ffffff") < 5.0);
    }

    #[test]
    fn there_is_nothing_to_say_about_ours() {
        let mut notes = Notes::default();
        for widget in Widget::MAPS {
            notes.look("paper", widget, &Theme::ours(widget), MapLook::all_ours());
        }
        assert_eq!(notes.lines(), Vec::<String>::new());
    }
}
