//! A skin, `data/skins/<name>/skin.toml`: how everything looks. The file explains its own values. Where things are is in `places`.
//!
//! What a skin leaves out is as in the paper skin, so one from before an update still works after it.
use crate::{
    pack::Theme,
    read::{Colour, Mistake, Reader, Section, find, listed, number},
    state::Layer,
};
use toml::de::DeValue;

pub const PAPER: &str = include_str!("../../../data/skins/paper/skin.toml");

/// A section with nothing but numbers: the name of each in the file, and from where to where it can go.
macro_rules! numbers {
    ($(#[$about:meta])* $name:ident { $($(#[$one:meta])* $field:ident $key:literal $from:literal $to:literal,)* }) => {
        $(#[$about])*
        #[derive(Clone, Copy, Debug, Default, PartialEq)]
        pub struct $name { $($(#[$one])* pub $field: f32,)* }
        impl $name {
            fn read(&mut self, s: &mut Section) {
                $(s.number($key, $from..=$to, &mut self.$field);)*
            }
        }
    };
}

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Skin {
    /// In the order of `Tint`.
    colours: Vec<Colour>,
    pub text: Text,
    pub sizes: Sizes,
    pub border: Border,
    pub window: Window,
    pub ruler: Ruler,
    pub menu: Menu,
    pub names: Names,
    /// In the order of `Word`.
    words: Vec<String>,
}

macro_rules! named {
    ($(#[$about:meta])* $name:ident, $count:literal: $($one:ident $key:literal,)*) => {
        $(#[$about])*
        #[derive(Clone, Copy, Debug, PartialEq, Eq)]
        pub enum $name { $($one),* }
        impl $name {
            /// In their order, with their names in the file.
            pub const ALL: [(&'static str, Self); $count] = [$(($key, Self::$one)),*];
        }
    };
}

named! {
    /// A colour of the skin. The pictures take it by its name: `fill-ink`, `stroke-ink`.
    Tint, 35:
    Paper "paper", Grid "grid", Button "button", Ink "ink", Gold "gold", Arrow "arrow", Text "text", OnInk "on-ink", Ruler "ruler", OnRuler "on-ruler", BarDark "bar-dark", BarLight "bar-light", Panel "panel", Cream "cream",
    Party "party", Alliance "alliance", Player "player", Npc "npc", Monster "monster", Target "target", Watched "watched", Scan "scan", Tracked "tracked",
    Fire "fire", Earth "earth", Water "water", Wind "wind", Ice "ice", Lightning "lightning", Light "light", Dark "dark",
    PinRed "pin-red", PinGreen "pin-green", PinBlue "pin-blue", PinPurple "pin-purple",
}

named! {
    /// Everything that is written besides names. Those of the layers are in the order of `Layer`.
    Word, 92:
    Travel "travel", Shops "shops", Npcs "npcs", Monsters "monsters", Players "players", Party "party", Pins "pins",
    Back "back", Pin "pin", Unpin "unpin", Close "close", Centre "centre", NoMap "no-map", Map "map", Zone "zone", HereToo "same-map",
    CentreHere "centre-here", Copy "copy", Open "open", Details "details", HideTravel "hide-travel", HideShops "hide-shops",
    Watch "watch", Unwatch "unwatch", Rotate "rotate", Lock "lock",
    Settings "settings", Skin "skin", Layout "layout", Shape "shape", Circle "circle", Square "square", Size "size", Over "over",
    Fade "fade", Paper "paper", ZoomIn "zoom-in", ZoomOut "zoom-out", Layers "layers", Full "full", DoLock "do-lock", DoUnlock "do-unlock", North "north",
    Position "position", Clock "clock", Day "day", Weather "weather", Edit "edit", Share "share", Reset "reset",
    EditHelp "edit-help", Done "done", Undo "undo",
    Clear "clear", Sunny "sunny", Clouds "clouds", Fog "fog", Heat "heat", Rain "rain", Dust "dust", Gust "gust", Snow "snow",
    Thunder "thunder", Aurora "aurora", Gloom "gloom", OnMinimap "on-minimap",
    Scan "scan", NoScan "no-scan", Level "level", Continuity "tracking-continuity",
    AddPin "add-pin", EditPin "edit-pin", DeletePin "delete-pin", NoRoom "no-room", NoPins "no-pins", Number "number", Name "name",
    // In the order of the symbols.
    EasyPrey "easy-prey", DecentChallenge "decent-challenge", EvenMatch "even-match", Tough "tough", VeryTough "very-tough",
    IncrediblyTough "incredibly-tough", Impossible "impossible-to-gauge",
    // In the order of the days.
    Firesday "firesday", Earthsday "earthsday", Watersday "watersday", Windsday "windsday", Iceday "iceday",
    Lightningday "lightningday", Lightsday "lightsday", Darksday "darksday",
}

/// The names of what a picture can use besides those of `Tint`.
pub const MORE_COLOURS: [&str; 3] = ["white", "pin", "cut"];

/// Those that the maps have too.
const OF_THE_MAPS: [Tint; 6] = [Tint::Paper, Tint::Grid, Tint::Ruler, Tint::OnRuler, Tint::BarDark, Tint::BarLight];

impl Tint {
    pub fn name(self) -> &'static str {
        Self::ALL[self as usize].0
    }
}

impl Word {
    pub fn of_layer(layer: Layer) -> Self {
        Self::ALL[layer as usize].1
    }

    pub fn of_day(day: u8) -> Self {
        Self::ALL[Self::Firesday as usize + usize::from(day)].1
    }
}

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Text {
    /// The family's name.
    pub font: String,
    pub size: TextSizes,
}

numbers! {
    TextSizes {
        weight "weight" 100.0 900.0,
        /// Of the position and the clock.
        strong "strong" 100.0 900.0,
        position "position" 6.0 40.0,
        /// In the header: the zone and the map.
        title "title" 10.0 80.0,
        map "map" 8.0 60.0,
        /// Beside a button, on the panel, and for "No map yet".
        tips "tips" 8.0 40.0,
        /// Of the floors.
        numbers "numbers" 8.0 60.0,
        menu "menu" 8.0 28.0,
        /// Above an icon on the map.
        icons "icons" 8.0 40.0,
        /// How strong the second of two texts is.
        second "second" 0.0 1.0,
    }
}

numbers! {
    Sizes {
        buttons "buttons" 8.0 100.0,
        arrow "arrow" 8.0 100.0,
        north "north" 8.0 100.0,
        markers "markers" 8.0 60.0,
        dots "dots" 4.0 40.0,
        weather "weather" 8.0 100.0,
        pins "pins" 12.0 80.0,
        handles "handles" 12.0 60.0,
        // The rest are parts or multiples of another size.
        party "party" 0.5 3.0,
        floors "floors" 0.3 3.0,
        around "around" 1.0 3.0,
        edge "edge" 0.5 3.0,
        pill "pill" 2.0 10.0,
        pill_high "pill-high" 0.1 1.0,
        in_pill "in-pill" 0.5 3.0,
    }
}

/// Around the minimap.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Border {
    pub size: BorderSizes,
    /// From the lowest to the one on top.
    pub lines: Vec<Line>,
    /// Drawn over the lines, as large as the map with `around` on each side. Empty: none.
    pub picture: String,
}

numbers! {
    BorderSizes {
        /// How far it goes beyond the map's edge.
        around "around" 0.0 200.0,
        /// How round the corners of a square are.
        radius "radius" 0.0 300.0,
        /// Between the edge of the map and what is in a corner or, on a square, beside the edge.
        gap "gap" -100.0 100.0,
        /// The same for the marks of those who are farther away.
        marks "marks" 0.0 100.0,
    }
}

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Line {
    pub colour: Tint,
    pub width: f32,
    pub strength: f32,
    /// How far its middle is inside the map's edge.
    pub inside: f32,
}

numbers! {
    /// The window of the full map, the panel and the notes.
    Window {
        header "header" 24.0 120.0,
        strip "strip" 24.0 160.0,
        band "band" 0.0 40.0,
        inset "inset" 0.0 200.0,
        track "track" 40.0 400.0,
        beside "beside" 8.0 80.0,
        gap "gap" 0.0 40.0,
        tool "tools" 16.0 100.0,
        bar "bar" 12.0 100.0,
        disc "disc" 16.0 120.0,
        knob "knob" 6.0 60.0,
        icons "icons" 8.0 80.0,
        centre "centre" 8.0 100.0,
        steps "steps" 8.0 80.0,
        here "here" 6.0 60.0,
        line "line" 0.0 12.0,
        panel "panel" 8.0 128.0,
        shade "shade" 8.0 256.0,
        tip "tip" 8.0 64.0,
        rule "rule" 0.0 1.0,
        hover "hover" 0.0 1.0,
        quiet "quiet" 0.0 1.0,
    }
}

numbers! {
    /// The letters and numbers of the cells, in strips along the edges of the full map.
    Ruler {
        width "width" 8.0 60.0,
        letters "letters" 6.0 40.0,
        /// How much wider than the font has them, for the letters alone.
        wide "wide" 0.5 2.0,
        bar "bar" 0.0 30.0,
        line "line" 0.0 6.0,
        // How strong things are.
        rule "rule" 0.0 1.0,
        cells "cells" 0.0 1.0,
        mouse "mouse" 0.0 1.0,
        you "you" 0.0 1.0,
    }
}

numbers! {
    /// The menu and the panel of the settings.
    Menu {
        row "row" 16.0 44.0,
        icons "icons" 8.0 40.0,
        pad "pad" 0.0 40.0,
        beside "beside" 0.0 40.0,
        away "away" 0.0 60.0,
        gap "gap" 0.0 30.0,
        corners "corners" 8.0 64.0,
        row_corners "row-corners" 4.0 40.0,
        quiet "quiet" 0.0 1.0,
    }
}

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Names {
    /// Empty: each name has the font of the map's artist.
    pub font: String,
    /// What a plate adds beside its text and above it.
    pub pad: [f32; 2],
    pub size: NameSizes,
}

numbers! {
    /// The names on the full map.
    NameSizes {
        smallest "smallest" 6.0 40.0,
        largest "largest" 10.0 80.0,
        plate "plate" 8.0 64.0,
        icons "icons" 8.0 60.0,
        line "line" 0.0 8.0,
        glow "glow" 0.0 8.0,
        strength "glow-strength" 0.0 1.0,
        /// Of a way out whose map is not there yet: its plate and its text.
        quiet "quiet" 0.0 1.0,
        quiet_text "quiet-text" 0.0 1.0,
    }
}

impl Skin {
    /// Of the colours of dots, which have to be seen.
    pub const LEAST_ALPHA: u8 = 0x80;

    /// The skin that we ship, from the file as it was when this was built.
    pub fn paper() -> Self {
        let mut skin = Self::default();
        skin.read(PAPER);
        skin
    }

    /// Takes over what is right. Gives the mistakes, and the names of what is not in the file.
    pub fn read(&mut self, text: &str) -> (Vec<Mistake>, Vec<String>) {
        self.words.resize(Word::ALL.len(), String::new());
        self.colours.resize(Tint::ALL.len(), Colour::default());
        let mut r = Reader::new(text);
        r.section("colours", |s| {
            for ((name, tint), colour) in Tint::ALL.into_iter().zip(&mut self.colours) {
                // Else a skin could hide the dots and leave the rings around those that somebody watches.
                let dot = matches!(tint, Tint::Party | Tint::Alliance | Tint::Player | Tint::Npc | Tint::Monster);
                s.colour(name, if dot { Self::LEAST_ALPHA } else { 0 }, colour);
            }
        });
        r.section("text", |s| {
            s.text("font", 60, &mut self.text.font);
            self.text.size.read(s);
        });
        r.section("sizes", |s| self.sizes.read(s));
        r.section("border", |s| {
            self.border.size.read(s);
            s.text("picture", 40, &mut self.border.picture);
            s.value("lines", &mut self.border.lines, lines);
        });
        r.section("window", |s| self.window.read(s));
        r.section("ruler", |s| self.ruler.read(s));
        r.section("menu", |s| self.menu.read(s));
        r.section("names", |s| {
            s.text("font", 60, &mut self.names.font);
            s.pair("pad", 0.0..=60.0, &mut self.names.pad);
            self.names.size.read(s);
        });
        r.section("words", |s| {
            for ((name, _), word) in Word::ALL.into_iter().zip(&mut self.words) {
                s.text(name, 80, word);
            }
        });
        r.end()
    }

    pub fn colour(&self, tint: Tint) -> Colour {
        self.colours.get(tint as usize).copied().unwrap_or_default()
    }

    /// This skin on the maps of a theme: the colours that are those of the maps change with them. One that the skin has of its own
    /// stays as it is. `ours`: the skin that we ship.
    pub fn on(&self, theme: &Theme, ours: &Self) -> Self {
        let mut skin = self.clone();
        for tint in OF_THE_MAPS.map(|tint| tint as usize) {
            if self.colours[tint] == ours.colours[tint] {
                skin.colours[tint] = theme.change(self.colours[tint]);
            }
        }
        if self.on_our_paper(ours) {
            skin.colours[Tint::Paper as usize] = theme.paper;
        }
        skin
    }

    /// Whether the paper of the maps goes on beside them. A skin with a colour of its own there has that instead.
    pub fn on_our_paper(&self, ours: &Self) -> bool {
        self.colour(Tint::Paper) == ours.colour(Tint::Paper)
    }

    pub fn word(&self, word: Word) -> &str {
        self.words.get(word as usize).map_or("", |w| w)
    }

    /// One class to fill and one to draw lines with, for each colour.
    pub fn css(&self) -> String {
        let mut css = String::new();
        // White is for pictures that the core colours itself.
        // The colour of a pin is set for each picture, by `rules`, and what cuts it shows only while it does.
        let more = [("white", Colour([0xFF; 4])), ("pin", self.colour(Tint::PinRed)), ("cut", Colour([0; 4]))];
        Tint::ALL
            .map(|(name, tint)| (name, self.colour(tint)))
            .into_iter()
            .chain(more)
            .for_each(|(name, colour)| css.push_str(&rules(name, colour)));
        css
    }

    /// SVG attributes for a text of the interface.
    pub fn style(&self, weight: f32, colour: Tint) -> String {
        self.written(weight, colour.name())
    }

    /// The same in a colour by its name in `css`.
    pub fn written(&self, weight: f32, colour: &str) -> String {
        let font = crate::paint::escaped(&self.text.font);
        format!(r#"class="fill-{colour}" font-family="{font}" font-weight="{}""#, weight.round())
    }
}

/// The style rules of a colour by this name.
pub fn rules(name: &str, Colour([r, g, b, a]): Colour) -> String {
    let (rgb, alpha) = (Colour([r, g, b, 0xFF]), f32::from(a) / 255.0);
    format!(".fill-{name}{{fill:{rgb};fill-opacity:{alpha}}}\n.stroke-{name}{{stroke:{rgb};stroke-opacity:{alpha}}}\n")
}

fn lines(value: &DeValue) -> Result<Vec<Line>, String> {
    let needs = || {
        "a list of lines such as { colour = \"ink\", width = 4, strength = 1, inside = 0 }, at most 12, with a width from 0 to 100, \
         a strength from 0 to 1 and inside from -200 to 200"
            .to_string()
    };
    let all = value.as_array().filter(|all| all.len() <= 12).ok_or_else(needs)?;
    let mut lines = Vec::new();
    for one in all.iter() {
        let one = one.get_ref().as_table().filter(|t| t.len() == 4).ok_or_else(needs)?;
        let get = |key: &str, least: f32, most: f32| {
            one.get(key).and_then(|v| number(v.get_ref())).filter(|v| (least..=most).contains(v)).ok_or_else(needs)
        };
        let name = one.get("colour").and_then(|v| v.get_ref().as_str()).ok_or_else(needs)?;
        let colour = find(&Tint::ALL, name).ok_or_else(|| format!("a colour of this file: {}", listed(&Tint::ALL)))?;
        lines.push(Line {
            colour,
            width: get("width", 0.0, 100.0)?,
            strength: get("strength", 0.0, 1.0)?,
            inside: get("inside", -200.0, 200.0)?,
        });
    }
    Ok(lines)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_skin_we_ship_has_every_value_and_every_colour_of_its_pictures() {
        let mut skin = Skin::default();
        let (mistakes, missing) = skin.read(PAPER);
        assert_eq!((mistakes, missing), (vec![], vec![]));
        assert!(skin.css().contains(".fill-ink{fill:#33261b;fill-opacity:1}"), "{}", skin.css());
        // Whatever class a picture uses must be one the skin gives a colour, or it would come out black.
        for file in std::fs::read_dir(concat!(env!("CARGO_MANIFEST_DIR"), "/../../data/skins/paper/icons")).unwrap() {
            let file = file.unwrap().path();
            if file.extension().is_some_and(|e| e == "png") {
                continue; // a marker: its colours are its own
            }
            let svg = std::fs::read_to_string(&file).unwrap();
            let classes: Vec<_> =
                svg.split("class=\"").skip(1).flat_map(|s| s.split('"').next().unwrap().split(' ')).collect();
            // White: the lines take their colour from the map.
            assert!(!classes.is_empty() || file.ends_with("label-line.svg"));
            for class in classes {
                assert!(skin.css().contains(&format!(".{class}{{")), "{class}");
            }
        }
    }

    #[test]
    fn what_a_skin_leaves_out_is_as_in_the_paper_skin() {
        let mut skin = Skin::paper();
        let (mistakes, missing) = skin.read("[colours]\nink = \"#010203\"\n");
        assert!(mistakes.is_empty() && !missing.is_empty());
        assert_eq!(skin.colour(Tint::Ink), Colour([1, 2, 3, 255]));
        assert_eq!(Skin { colours: Skin::paper().colours, ..skin }, Skin::paper());
    }

    #[test]
    fn lines_of_the_border() {
        let mut skin = Skin::paper();
        for (wrong, says) in [
            ("[1]", "a list of lines such as"),
            ("[{ colour = \"ink\", width = 4 }]", "a list of lines such as"),
            ("[{ colour = \"pink\", width = 4, strength = 1, inside = 0 }]", "a colour of this file: paper"),
        ] {
            let (mistakes, _) = skin.read(&format!("[border]\nlines = {wrong}\n"));
            assert!(mistakes.len() == 1 && mistakes[0].line == 2 && mistakes[0].says.contains(says), "{mistakes:?}");
        }
        assert_eq!(skin, Skin::paper());
        assert!(skin.read("[border]\nlines = []").0.is_empty() && skin.border.lines.is_empty());
    }
}
