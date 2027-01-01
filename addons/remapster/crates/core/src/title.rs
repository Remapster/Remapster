//! The title of the full map: the region, the zone and the map that show. Each is a button that opens a list of others, see `list`.
use crate::{
    draw::{DrawList, Rect, WHITE},
    input::{Area, Button, Hits},
    names::Subject,
    pack::Index,
    sheet::{Icon, Pictures, Sheet, faint},
    state::{Action, Choose},
    theme::Theme,
    words::{Word, Words},
    work::MapId,
};
use std::f32::consts::TAU;

// On a screen 1080 high.
/// Beside what is in a button.
const PAD: f32 = 10.0;
/// From one button to the next, with the mark that stands between them.
const STEP: f32 = 18.0;

/// What a name that is too long ends with, and how much of it stays at least.
const CUT: &str = "...";
const LEAST: usize = 3;

/// In the order of its parts: the region, the zone and the map.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Title {
    /// An empty one is not there.
    pub names: [String; 3],
    /// What the list of each has to choose from. `None`: nothing, so it is no button.
    lists: [Option<Choose>; 3],
}

/// Whether two lists are those of the same part, whatever region they are for.
pub fn is_same(a: Choose, b: Choose) -> bool {
    std::mem::discriminant(&a) == std::mem::discriminant(&b)
}

impl Title {
    pub fn new(index: &Index, (zone, map): Subject, words: &Words) -> Self {
        let region = index.region_of(zone);
        let several = index.maps_of(zone).len() > 1;
        // The only map of a zone needs no name. On a floor that has none yet the others can be chosen all the same.
        let map = several.then(|| {
            let name = map.and_then(|map| index.map_name(MapId { zone, map }, words.get(Word::Map)));
            name.unwrap_or_else(|| words.get(Word::NoMap).into())
        });
        Self {
            names: [
                region.map_or_else(String::new, |(_, name)| name.into()),
                index.names.get(&zone).cloned().unwrap_or_else(|| format!("{} {zone}", words.get(Word::Zone))),
                map.unwrap_or_default(),
            ],
            lists: [
                region.map(|_| Choose::Region),
                region.map(|(number, _)| Choose::Zone(number)),
                several.then_some(Choose::Map),
            ],
        }
    }

    /// The font sizes of its parts, on a screen 1080 high.
    pub fn sizes(theme: &Theme) -> [f32; 3] {
        let size = &theme.text.size;
        [size.map, size.title, size.map]
    }

    /// Shortens the names until all of them fit into this width: first that of the region, which goes away where that is not enough, and
    /// that of the map last. `sheet`: has the
    /// letters of the theme.
    pub fn fit(&mut self, room: f32, sheet: &Sheet, theme: &Theme, scale: f32) {
        let sizes = Self::sizes(theme).map(|size| size / theme.text.size.menu);
        let wide = |n: usize, text: &str| sheet.written(text) * sizes[n];
        for n in 0..3 {
            let all = self.around(theme, scale) + (0..3).map(|n| wide(n, &self.names[n])).sum::<f32>();
            let most = wide(n, &self.names[n]) - (all - room);
            if all <= room {
                break;
            }
            // In a small window the name of the zone says more than what is left of the region.
            let shortest = |name: &str| name.chars().take(LEAST).collect::<String>().trim_end().to_string() + CUT;
            if n == 0 && wide(0, &shortest(&self.names[0])) > most {
                (self.names[0], self.lists[0]) = (String::new(), None);
                continue;
            }
            let mut letters: Vec<char> = self.names[n].chars().collect();
            while letters.len() > LEAST {
                letters.pop();
                self.names[n] = letters.iter().collect::<String>().trim_end().to_string() + CUT;
                if wide(n, &self.names[n]) <= most {
                    break;
                }
            }
        }
    }

    /// How much of the width is not text.
    fn around(&self, theme: &Theme, scale: f32) -> f32 {
        let there = self.names.iter().filter(|name| !name.is_empty()).count() as f32;
        let lists = self.lists.iter().flatten().count() as f32;
        (there * 2.0 * PAD + (there - 1.0).max(0.0) * STEP + lists * theme.text.size.map) * scale
    }
}

/// Where and how a title is drawn.
pub struct On<'a> {
    /// The pictures of the theme.
    pub sheet: &'a Sheet,
    pub clip: Rect,
    pub theme: &'a Theme,
    pub scale: f32,
    /// Where the first button starts, and the middle of all of them.
    pub start: [f32; 2],
    /// The list that is open.
    pub open: Option<Choose>,
    pub mouse: Option<[f32; 2]>,
}

impl Title {
    /// `texts`: its names, drawn. `whole`: they are of the map that shows, else only of its zone. Returns the button of the open list.
    pub fn draw(&self, list: &mut DrawList, on: &On, texts: &Sheet, whole: bool, hits: &mut Hits) -> Option<Rect> {
        let (scale, high) = (on.scale, (on.theme.window.tool * on.scale).round());
        let ([mut x, middle], pad) = (on.start, PAD * scale);
        let mut opened = None;
        for n in 0..if whole { 3 } else { 2 } {
            if self.names[n].is_empty() {
                continue;
            }
            let mut p = Pictures { list: &mut *list, clip: on.clip, sheet: on.sheet };
            if x > on.start[0] {
                let at = [x + STEP * scale / 2.0, middle].map(f32::round);
                p.icon(Icon::Drop, at, -TAU / 4.0, faint(WHITE, on.theme.window.quiet));
                x += STEP * scale;
            }
            let arrow = if self.lists[n].is_some() { on.theme.text.size.map * scale } else { 0.0 };
            let wide = 2.0 * pad + texts.places[n].advance.round() + arrow;
            let at = Rect { x, y: (middle - high / 2.0).round(), w: wide, h: high };
            // Capitals are about 0.7 of their size high.
            let base = middle + 0.35 * Title::sizes(on.theme)[n] * scale;
            let mut strong = if n == 1 { 1.0 } else { on.theme.text.size.second };
            if let Some(choose) = self.lists[n] {
                let area = Area::of(at.and(on.clip));
                let is_open = on.open.is_some_and(|open| is_same(open, choose));
                if is_open || on.mouse.is_some_and(|m| area.has(m)) {
                    strong = 1.0;
                    p.stretch(Icon::Chosen, at, false, faint(WHITE, if is_open { 1.0 } else { on.theme.window.hover }));
                }
                let button = Button { does: Action::List(choose), area };
                hits.buttons.push(button);
                if on.open.is_some() {
                    hits.choices.push(button);
                }
                opened = opened.or(is_open.then_some(at));
                p.icon(Icon::Drop, [(x + wide - pad - arrow / 2.0).round(), middle], 0.0, faint(WHITE, 0.8 * strong));
            }
            Pictures { list: &mut *list, clip: on.clip, sheet: texts }.text(n, [x + pad, base], faint(WHITE, strong));
            x += wide;
        }
        opened
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::scale::Scale;
    use crate::{
        draw::Tex,
        sheet,
        widget::Widget,
        work::{Art, OnSheet},
    };

    /// Each letter is as wide as half of its size.
    fn letters(theme: &Theme) -> Sheet {
        let items = sheet::items(Widget::Fullmap, theme, &Words::ours(), Scale::new(1080.0, 100.0), &[]);
        let place = |art: &Art| match art {
            Art::Text { size, .. } => OnSheet { advance: size / 2.0, ..Default::default() },
            _ => OnSheet::default(),
        };
        let places = items.iter().map(place).collect();
        Sheet::new(Tex::Sheet(Widget::Fullmap), [64.0; 2], places, &items, &Default::default())
    }

    #[test]
    fn long_names_get_shorter_the_region_first() {
        let theme = Theme::ours(Widget::Fullmap);
        let sheet = letters(&theme);
        let names = ["The Shining City of Adoulin", "The Eldieme Necropolis [S]", "Map 12"];
        let lists = [Some(Choose::Region), Some(Choose::Zone(0)), Some(Choose::Map)];
        let fit = |room: f32| {
            let mut title = Title { names: names.map(Into::into), lists };
            title.fit(room, &sheet, &theme, 1.0);
            let sizes = Title::sizes(&theme);
            let wide = |n: usize| title.names[n].chars().count() as f32 * sizes[n] / 2.0;
            (title.names.clone(), title.around(&theme, 1.0) + wide(0) + wide(1) + wide(2))
        };
        assert_eq!(fit(2000.0).0, names);
        let (mut last, mut seen) = (names.map(str::len), [0; 3]);
        for room in (300..1000).rev() {
            let (now, wide) = fit(room as f32);
            assert!(wide <= room as f32, "{now:?} needs {wide} of {room}");
            for n in 0..3 {
                assert!(now[n].len() <= last[n]);
                if now[n] != names[n] {
                    seen[n] += 1;
                    let gone = n == 0 && now[0].is_empty();
                    assert!(gone || now[n].ends_with(CUT) && !now[n].contains(" ..."), "{now:?}");
                    // The region gave way before.
                    assert!(n == 0 || now[0].is_empty(), "{now:?}");
                }
            }
            last = [0, 1, 2].map(|n| now[n].len());
        }
        assert!(seen[0] > seen[1] && seen[1] > 100 && seen[2] == 0, "{seen:?}");
        // With no room at all it is still a title.
        assert_eq!(fit(0.0).0, ["", "The...", "Map..."]);
        assert_eq!(fit(f32::INFINITY).0, names);
    }
}
