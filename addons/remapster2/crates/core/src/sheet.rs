//! The sheet of small pictures that every map view uses: what is on it, and how to draw from it. Nothing on it changes with the
//! map. What does is in `names`.
use crate::{
    draw::{Argb, DrawList, Rect, Tex, WHITE},
    layout::even,
    paint::{Paint, quad},
    skin::{Choice, Skin},
    state::{Cell, Layer},
    view::View,
    work::{Art, Place},
};

/// The pictures of the sheet, in the order of the request. The texts come after them.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Icon {
    ZoomIn,
    ZoomOut,
    Lock,
    Unlocked,
    /// Opens the full map.
    Expand,
    Arrow,
    North,
    /// Turns around the north marker and points outward.
    NorthPoint,
    /// Lies under the position.
    Pill,

    // The full map. First what `Pictures::stretch` makes larger: only the corners keep their size.
    /// The window with its border.
    Panel,
    /// Lies on the map along its edges.
    Shade,
    /// Lies under a tooltip.
    Tip,
    /// Lies under the zoom.
    Bar,
    /// Lies under the button that goes back to the player.
    Disc,
    /// Around it while the mouse is on it.
    Ring,
    /// Around a button that is on, and fainter around the one under the mouse.
    Chosen,
    /// Around any other floor.
    Floor,
    Back,
    Pin,
    Close,
    Centre,
    Minus,
    Plus,
    Knob,
    /// The player's floor.
    Here,
    /// Four pixels wide and high, the two in the middle white.
    Dot,

    // The switches of the layers, in the order of `Layer`.
    Travel,
    Shops,
    Npcs,
    Monsters,
    Players,
    Party,

    // Who is there.
    Npc,
    Monster,
    Player,
    /// Of the alliance.
    Ally,
    /// Of the party.
    Member,
    /// Beside a dot: higher up than the player, or farther down.
    Above,
    Below,
    /// Around the dot of the target.
    Target,
    /// Around the dots of those whose name is watched.
    Watched,
    /// On the rim, pointing outward: a member of the party who is farther away, and the target.
    Edge,
    EdgeTarget,

    // The menu.
    /// Lies under it, stretched, and under the entry with the mouse on it.
    Menu,
    MenuRow,
    /// Beside a switch that is on. As large as the icons of the entries.
    Check,
}

/// On a screen 1080 high.
type Size = fn(&Skin) -> f32;

impl Icon {
    /// The file and the size.
    const ALL: [(Self, &str, Size); 46] = [
        (Self::ZoomIn, "zoom-in", |s| s.sizes.buttons),
        (Self::ZoomOut, "zoom-out", |s| s.sizes.buttons),
        (Self::Lock, "lock", |s| s.sizes.buttons),
        (Self::Unlocked, "unlocked", |s| s.sizes.buttons),
        (Self::Expand, "expand", |s| s.sizes.buttons),
        (Self::Arrow, "arrow", |s| s.sizes.arrow),
        (Self::North, "north", |s| s.sizes.north),
        (Self::NorthPoint, "north-point", |s| s.sizes.north),
        (Self::Pill, "pill", |s| s.sizes.text * PILL),
        (Self::Panel, "panel", |_| 32.0),
        (Self::Shade, "shade", |_| 64.0),
        (Self::Tip, "tip", |_| 16.0),
        (Self::Bar, "disc", |_| BAR),
        (Self::Disc, "disc", |_| DISC),
        (Self::Ring, "ring", |_| DISC),
        (Self::Chosen, "chosen", |_| TOOL),
        (Self::Floor, "floor", |_| TOOL),
        (Self::Back, "back", |_| 32.0),
        (Self::Pin, "pin", |_| 32.0),
        (Self::Close, "close", |_| 32.0),
        (Self::Centre, "centre", |_| 34.0),
        (Self::Minus, "minus", |_| 24.0),
        (Self::Plus, "plus", |_| 24.0),
        (Self::Knob, "knob", |_| KNOB),
        (Self::Here, "arrow", |_| 22.0),
        (Self::Dot, "dot", |_| 0.0),
        (Self::Travel, "layer-travel", |_| LAYER),
        (Self::Shops, "layer-shops", |_| LAYER),
        (Self::Npcs, "layer-npcs", |_| LAYER),
        (Self::Monsters, "layer-monsters", |_| LAYER),
        (Self::Players, "layer-players", |_| LAYER),
        (Self::Party, "layer-party", |_| LAYER),
        (Self::Npc, "dot-npc", |s| s.sizes.dots),
        (Self::Monster, "dot-monster", |s| s.sizes.dots),
        (Self::Player, "dot-player", |s| s.sizes.dots),
        (Self::Ally, "dot-alliance", |s| s.sizes.dots * MEMBER),
        (Self::Member, "dot-party", |s| s.sizes.dots * MEMBER),
        (Self::Above, "above", |s| s.sizes.dots * HEIGHT),
        (Self::Below, "below", |s| s.sizes.dots * HEIGHT),
        (Self::Target, "target", |s| s.sizes.dots * AROUND),
        (Self::Watched, "watched", |s| s.sizes.dots * AROUND),
        (Self::Edge, "edge", |s| s.sizes.dots * EDGE),
        (Self::EdgeTarget, "edge-target", |s| s.sizes.dots * EDGE),
        (Self::Menu, "menu", |_| 20.0),
        (Self::MenuRow, "menu-row", |_| 12.0),
        (Self::Check, "check", |s| s.menu.icons),
    ];
}

/// The width of what lies under the position, as a multiple of the text's size: room for "(O-15)". Its height is that of the
/// drawing in `pill.svg`.
pub const PILL: f32 = 4.5;
pub const PILL_HEIGHT: f32 = 24.4 / 64.0;
/// Sizes in the full map, on a screen 1080 high.
pub const TOOL: f32 = 42.0;
pub const BAR: f32 = 34.0;
pub const DISC: f32 = 46.0;
pub const KNOB: f32 = 18.0;
pub const DIGITS_SIZE: f32 = 22.0;
pub const WORDS_SIZE: f32 = 17.0;

const LAYER: f32 = 32.0;
/// As multiples of a dot's size: of somebody in the party, the arrow beside a dot, what lies around it, and what stands on the
/// rim.
const MEMBER: f32 = 1.2;
const HEIGHT: f32 = 0.9;
const AROUND: f32 = 2.0;
pub const EDGE: f32 = 1.6;

/// "(A-" and so on, then "1)" and so on: two of them make a position.
pub const COLUMNS: usize = Icon::ALL.len();
pub const ROWS: usize = COLUMNS + Cell::GRID;
/// "0" to "9".
const DIGITS: usize = ROWS + Cell::GRID;
const WORDS: usize = DIGITS + 10;

#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Word {
    Back,
    Pin,
    Unpin,
    Close,
    Centre,
    NoMap,
    // In the order of `Layer`.
    Travel,
    Shops,
    Npcs,
    Monsters,
    Players,
    Party,
}
#[rustfmt::skip]
const ALL_WORDS: [&str; 12] = [
    "Back", "Keep open", "Unpin", "Close", "Back to you", "No map yet",
    "Travel", "Shops", "NPCs", "Monsters", "Other players", "Party and alliance",
];
/// One letter each, for what nobody knows before the game runs, such as a name: everything of ASCII that can be seen, from the
/// space on.
const LETTERS: usize = WORDS + ALL_WORDS.len();
const ASCII: std::ops::RangeInclusive<u8> = b' '..=b'~';
/// The icons of the menu's entries, and then their texts.
const CHOICES: usize = LETTERS + (*ASCII.end() - *ASCII.start()) as usize + 1;
const CHOICE_TEXTS: usize = CHOICES + Choice::ALL.len();
/// The pictures of markers and exits come last.
pub const MARKS: usize = CHOICE_TEXTS + Choice::ALL.len();

impl Icon {
    pub fn of_layer(layer: Layer) -> (Self, Word) {
        match layer {
            Layer::Travel => (Self::Travel, Word::Travel),
            Layer::Shops => (Self::Shops, Word::Shops),
            Layer::Npcs => (Self::Npcs, Word::Npcs),
            Layer::Monsters => (Self::Monsters, Word::Monsters),
            Layer::Players => (Self::Players, Word::Players),
            Layer::Party => (Self::Party, Word::Party),
        }
    }
}

/// Everything on the sheet. `scale`: pixels per pixel of a screen 1080 high. `marks`: the names of the markers' pictures.
pub fn items(skin: &Skin, scale: f32, marks: &[String]) -> Vec<Art> {
    let icons = Icon::ALL.map(|(icon, name, size)| {
        let size = if icon == Icon::Dot { 4 } else { (even(size(skin) * scale) as u32).max(1) };
        Art::Icon { name: name.into(), size }
    });
    let text = |text: String, size: f32, weight: u32| Art::Text {
        text,
        size: (size * scale).max(1.0),
        style: format!(r#"class="fill-text" font-weight="{weight}""#),
    };
    let columns = (0..Cell::GRID).map(|n| text(format!("({}-", (b'A' + n as u8) as char), skin.sizes.text, 600));
    let rows = (0..Cell::GRID).map(|n| text(format!("{})", n + 1), skin.sizes.text, 600));
    let digits = (0..10).map(|n| text(n.to_string(), DIGITS_SIZE, 500));
    let words = ALL_WORDS.iter().map(|w| text(w.to_string(), WORDS_SIZE, 500));
    let letters = ASCII.map(|c| text(char::from(c).to_string(), skin.menu.text, 500));
    let size = (even(skin.menu.icons * scale) as u32).max(1);
    let looks = || Choice::ALL.iter().map(|c| skin.menu.look(*c));
    let icons_of_choices = looks().map(|look| Art::Icon { name: look.icon.clone(), size });
    let choices = looks().map(|look| text(look.text.clone(), skin.menu.text, 500));
    let size = (even(skin.sizes.markers * scale) as u32).max(1);
    let marks = marks.iter().map(|name| Art::Icon { name: name.clone(), size });
    icons
        .into_iter()
        .chain(columns)
        .chain(rows)
        .chain(digits)
        .chain(words)
        .chain(letters)
        .chain(icons_of_choices)
        .chain(choices)
        .chain(marks)
        .collect()
}

/// A texture with small pictures, and where each is on it.
pub struct Sheet {
    pub tex: Tex,
    pub size: [f32; 2],
    pub places: Vec<Place>,
}

/// A colour with less of it: 0 is nothing, 1 all of it.
pub fn faint(color: Argb, share: f32) -> Argb {
    Argb::from_be_bytes(color.to_be_bytes().map(|c| (f32::from(c) * share.clamp(0.0, 1.0)).round() as u8))
}

/// Draws from a sheet, inside `clip`.
pub struct Pictures<'a> {
    pub list: &'a mut DrawList,
    pub clip: Rect,
    pub sheet: &'a Sheet,
}

impl Pictures<'_> {
    /// At the size it has on the sheet. `turn`: clockwise, about its middle.
    pub fn icon(&mut self, icon: Icon, middle: [f32; 2], turn: f32, color: Argb) {
        self.turned(self.sheet.places[icon as usize], middle, turn, color);
    }

    /// How wide it is.
    pub fn size(&self, icon: Icon) -> f32 {
        self.sheet.places[icon as usize].w as f32
    }

    /// The picture of a marker, by its number among them, on whole pixels.
    pub fn mark(&mut self, n: usize, middle: [f32; 2]) {
        if let Some(p) = self.sheet.places.get(MARKS + n) {
            self.turned(*p, middle.map(f32::round), 0.0, WHITE);
        }
    }

    fn turned(&mut self, p: Place, middle: [f32; 2], turn: f32, color: Argb) {
        let (w, h) = (p.w as f32, p.h as f32);
        let view = View::new([w / 2.0, h / 2.0], middle, 1.0, turn);
        self.put(p, [0.0, 0.0, w, h], Rect { x: 0.0, y: 0.0, w, h }.corners().map(|c| view.place(c)), color);
    }

    /// Fills `to` with a picture in nine pieces: its corners keep their size, and the row and the column in its middle are
    /// stretched. `hollow` leaves out the piece in the middle.
    pub fn stretch(&mut self, icon: Icon, to: Rect, hollow: bool, color: Argb) {
        let p = self.sheet.places[icon as usize];
        let half = p.w as f32 / 2.0;
        let (corner_w, corner_h) = (half.min(to.w / 2.0), half.min(to.h / 2.0));
        let xs = [to.x, to.x + corner_w, to.x + to.w - corner_w, to.x + to.w];
        let ys = [to.y, to.y + corner_h, to.y + to.h - corner_h, to.y + to.h];
        let from = [0.0, half, half, 2.0 * half];
        for n in 0..9 {
            let (i, j) = (n % 3, n / 3);
            let at = Rect { x: xs[i], y: ys[j], w: xs[i + 1] - xs[i], h: ys[j + 1] - ys[j] };
            if at.w > 0.0 && at.h > 0.0 && !(hollow && n == 4) {
                self.put(p, [from[i], from[j], from[i + 1], from[j + 1]], at.corners(), color);
            }
        }
    }

    pub fn fill(&mut self, to: Rect, color: Argb) {
        self.put(self.sheet.places[Icon::Dot as usize], [2.0; 4], to.corners(), color);
    }

    /// A straight line with its middle at `at`, as smooth as one in a tile. `upright`: at that x, from one y to the other.
    pub fn line(&mut self, at: f32, width: f32, [from, to]: [f32; 2], upright: bool, color: Argb) {
        let p = self.sheet.places[Icon::Dot as usize];
        // The picture goes from nothing to white between the middles of its first two pixels. A line thinner than a pixel is
        // a paler one of a pixel.
        let (half, color) = (width.max(1.0) / 2.0, faint(color, width));
        for (a, b, part) in [
            (at - half - 0.5, at - half + 0.5, [0.5, 1.5]),
            (at - half + 0.5, at + half - 0.5, [2.0, 2.0]),
            (at + half - 0.5, at + half + 0.5, [2.5, 3.5]),
        ] {
            if a < b {
                let (to, part) = if upright {
                    (Rect { x: a, y: from, w: b - a, h: to - from }, [part[0], 2.0, part[1], 2.0])
                } else {
                    (Rect { x: from, y: a, w: to - from, h: b - a }, [2.0, part[0], 2.0, part[1]])
                };
                self.put(p, part, to.corners(), color);
            }
        }
    }

    /// The cell on the map.
    pub fn position(&mut self, middle: [f32; 2], size: f32, cell: Cell) {
        let [column, row] = [cell.column, cell.row].map(usize::from);
        self.texts(&[COLUMNS + column, ROWS + row], middle, size, WHITE);
    }

    pub fn number(&mut self, n: u8, middle: [f32; 2], size: f32) {
        let digits = [n / 100, n / 10 % 10, n % 10].map(|d| DIGITS + usize::from(d));
        let first = if n > 99 { 0 } else { 1 + usize::from(n < 10) };
        self.texts(&digits[first..], middle, size, WHITE);
    }

    pub fn word(&mut self, word: Word, middle: [f32; 2], size: f32, color: Argb) {
        self.texts(&[WORDS + word as usize], middle, size, color);
    }

    pub fn width(&self, word: Word) -> f32 {
        self.sheet.places[WORDS + word as usize].advance
    }

    /// Of an entry of the menu.
    pub fn choice_icon(&mut self, choice: Choice, middle: [f32; 2], color: Argb) {
        self.turned(self.sheet.places[CHOICES + choice as usize], middle, 0.0, color);
    }

    /// Its text, with the start of its base line at `start`. Returns where it ends.
    pub fn choice_text(&mut self, choice: Choice, start: [f32; 2], color: Argb) -> f32 {
        self.text(CHOICE_TEXTS + choice as usize, start, color)
    }

    pub fn choice_width(&self, choice: Choice) -> f32 {
        self.sheet.places[CHOICE_TEXTS + choice as usize].advance
    }

    /// Writes letter by letter, in the size of the menu's text, with the start of the base line at `start`. What is not ASCII is
    /// a question mark.
    pub fn write(&mut self, text: &str, mut start: [f32; 2], color: Argb) {
        for c in text.chars() {
            self.text(letter(c), start, color);
            // Each letter is on whole pixels, but what that takes away does not add up.
            start[0] += self.sheet.places[letter(c)].advance;
        }
    }

    pub fn written(&self, text: &str) -> f32 {
        text.chars().map(|c| self.sheet.places[letter(c)].advance).sum()
    }

    /// Texts one after another, their middle at `middle`.
    fn texts(&mut self, texts: &[usize], middle: [f32; 2], size: f32, color: Argb) {
        let width: f32 = texts.iter().map(|t| self.sheet.places[*t].advance).sum();
        // Capitals are about 0.7 of the size high.
        let mut start = [middle[0] - width / 2.0, middle[1] + size * 0.35];
        for t in texts {
            start[0] = self.text(*t, start, color);
        }
    }

    /// A text on whole pixels, with the start of its base line at `start`. Returns the x where the next one goes on.
    pub fn text(&mut self, text: usize, start: [f32; 2], color: Argb) -> f32 {
        let p = self.sheet.places[text];
        let ([x, base], w, h) = (start.map(f32::round), p.w as f32, p.h as f32);
        let at = Rect { x: x + p.dx.round(), y: base + p.dy.round(), w, h };
        self.put(p, [0.0, 0.0, w, h], at.corners(), color);
        x + p.advance.round()
    }

    /// `part`: left, top, right and bottom in pixels of the picture.
    fn put(&mut self, p: Place, [left, top, right, bottom]: [f32; 4], corners: [[f32; 2]; 4], color: Argb) {
        if p.w == 0 {
            return; // could not be drawn
        }
        let ([w, h], x, y) = (self.sheet.size, p.x as f32, p.y as f32);
        let part = Rect { x: (x + left) / w, y: (y + top) / h, w: (right - left) / w, h: (bottom - top) / h };
        quad(self.list, self.clip, corners, Paint { tex: self.sheet.tex, part, color, mask: None });
    }
}

fn letter(c: char) -> usize {
    let c = u8::try_from(c).ok().filter(|c| ASCII.contains(c)).unwrap_or(b'?');
    LETTERS + usize::from(c - ASCII.start())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_request_has_the_order_of_the_numbers() {
        for (n, (icon, ..)) in Icon::ALL.iter().enumerate() {
            assert_eq!(*icon as usize, n);
        }
        let skin = Skin::parse(include_str!("../../../data/skin.toml")).unwrap();
        let items = items(&skin, 1.0, &[]);
        let text = |n: usize| match &items[n] {
            Art::Text { text, .. } => text.as_str(),
            Art::Icon { .. } => panic!("{n} is no text"),
        };
        assert_eq!([text(COLUMNS), text(ROWS + 14), text(DIGITS + 7)], ["(A-", "15)", "7"]);
        assert_eq!([text(WORDS + Word::Back as usize), text(WORDS + Word::NoMap as usize)], ["Back", "No map yet"]);
        assert_eq!([text(letter('A')), text(letter('~')), text(letter('\u{e4}'))], ["A", "~", "?"]);
        assert_eq!(
            [text(CHOICE_TEXTS), text(MARKS - 1)],
            [Choice::Centre, Choice::Lock].map(|c| &skin.menu.look(c).text)
        );
        assert_eq!(items.len(), MARKS);
        assert_eq!(ALL_WORDS[Word::Party as usize], "Party and alliance");
        for layer in Layer::ALL {
            let (icon, _) = Icon::of_layer(layer);
            assert_eq!(Icon::ALL[icon as usize].1, format!("layer-{}", layer.name()));
        }
    }
}
