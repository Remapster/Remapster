//! A theme: how one widget looks, and where things are on it. `themes/paper/paper/` is ours, whose files explain their own
//! values.
//!
//! A theme comes from several files, one laid over the other: what the nearer one leaves out is as in the one below it, and at the
//! bottom is always ours. So one from before an update still works after it, and three colours are a whole theme.
use crate::{
    map_look::{MapLook, MapTint, Tone},
    parts::{self, Arrangement, Entries, Part, Spot},
    read::{Colour, Mistake, Reader, Section, find, listed, number},
    widget::Widget,
};
use std::sync::LazyLock;
use toml::de::DeValue;

/// Ours: the file for all widgets, and then that of each.
const OURS: &str = include_str!("../../../themes/paper/paper/theme.toml");
const OURS_OF: [&str; Widget::ALL.len()] = [
    include_str!("../../../themes/paper/paper/minimap/theme.toml"),
    include_str!("../../../themes/paper/paper/fullmap/theme.toml"),
    include_str!("../../../themes/paper/paper/compass/theme.toml"),
];

/// What not every widget has: the section, its keys, or none for all of it, and who has them. Everything else is for all.
#[rustfmt::skip]
const ONLY: [(&str, &[&str], &[Widget]); 23] = [
    ("place", &["corner", "offset"], &[Widget::Minimap, Widget::Compass]),
    ("place", &["size", "shape"], &[Widget::Minimap]),
    ("place", &["width", "height"], &[Widget::Compass]),
    ("bar", &[], &[Widget::Compass]),
    ("place", &["margin", "header", "strip", "controls", "ruler"], &[Widget::Fullmap]),
    ("buttons", &[], &[Widget::Minimap]),
    ("border", &[], &[Widget::Minimap]),
    ("text", &["strong"], &[Widget::Minimap, Widget::Compass]),
    ("text", &["position"], &[Widget::Minimap]),
    ("sizes", &["buttons", "north", "markers", "weather", "pill", "pill-high", "in-pill"], &[Widget::Minimap]),
    ("text", &["title", "map", "numbers", "icons"], &[Widget::Fullmap]),
    ("sizes", &["handles"], &[Widget::Fullmap]),
    ("window", &["header", "strip", "band", "inset", "track", "beside", "gap", "tools", "bar", "disc", "knob", "icons", "centre",
        "steps", "here", "line", "panel", "shade", "hover", "quiet"], &[Widget::Fullmap]),
    ("ruler", &[], &[Widget::Fullmap]),
    ("names", &[], &[Widget::Fullmap]),
    ("markers", &[], &Widget::MAPS),
    ("cone", &[], &Widget::MAPS),
    ("entries", &[], &[Widget::Fullmap]),
    ("menu", &["row", "icons", "pad", "beside", "away", "gap", "corners", "row-corners"], &Widget::MAPS),
    ("menu", &["quiet"], &[Widget::Fullmap]),
    ("text", &["tips"], &Widget::MAPS),
    ("text", &["second"], &[Widget::Fullmap]),
    ("sizes", &["arrow", "pins", "floors"], &Widget::MAPS),
];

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
pub struct Theme {
    /// In the order of `Tint`.
    colours: Vec<Colour>,
    pub text: Text,
    pub sizes: Sizes,
    pub border: Border,
    pub window: Window,
    pub ruler: Ruler,
    pub bar: Bar,
    pub menu: Menu,
    pub names: Names,
    pub markers: Markers,
    pub cone: Cone,
    pub place: Arrangement,
    /// Which of the game's own windows the windows here look like, from 1 to 8. 0: they have the pictures of the theme.
    pub game: Game,
    /// In the order of `Part`. `None`: this theme does not have it.
    pub buttons: [Option<Spot>; Part::ALL.len()],
    pub entries: Entries,
}

/// A list of things with their names in the files.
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
pub(crate) use named;

named! {
    /// A colour of the theme. The pictures take it by its name: `fill-ink`, `stroke-ink`.
    Tint, 49:
    Button "button", Ink "ink", Gold "gold", Arrow "arrow", Text "text", OnInk "on-ink", OnButton "on-button", Panel "panel", Cream "cream",
    Party "party", Alliance "alliance", Pet "pet", Player "player", Npc "npc", Monster "monster", Target "target", Watched "watched", Scan "scan", Tracked "tracked",
    Fire "fire", Earth "earth", Water "water", Wind "wind", Ice "ice", Lightning "lightning", Light "light", Dark "dark", Ring "ring",
    PinRed "pin-red", PinGreen "pin-green", PinBlue "pin-blue", PinPurple "pin-purple",
    // Those of the maps, which `MapLook` has.
    Paper "paper", Grid "grid", Ruler "ruler", OnRuler "on-ruler", BarDark "bar-dark", BarLight "bar-light", Cone "cone", ConeEdge "cone-edge",
    Name "name", NameWater "name-water", WayOut "way-out", WayHome "way-home",
    Building "building", Floor "floor", Wall "wall", Drawing "drawing", OneWay "one-way",
}

/// The names of what a picture can use besides those of `Tint`.
pub const MORE_COLOURS: [&str; 2] = ["white", "pin"];

/// Those that are in map.toml and not in theme.toml.
const OF_THE_MAPS: [(Tint, MapTint); 17] = [
    (Tint::Paper, MapTint::Paper),
    (Tint::Grid, MapTint::Grid),
    (Tint::Ruler, MapTint::Ruler),
    (Tint::OnRuler, MapTint::OnRuler),
    (Tint::BarDark, MapTint::BarDark),
    (Tint::BarLight, MapTint::BarLight),
    (Tint::Cone, MapTint::Cone),
    (Tint::ConeEdge, MapTint::ConeEdge),
    (Tint::Name, MapTint::Name),
    (Tint::NameWater, MapTint::NameWater),
    (Tint::WayOut, MapTint::WayOut),
    (Tint::WayHome, MapTint::WayHome),
    (Tint::Building, MapTint::Building),
    (Tint::Floor, MapTint::Floor),
    (Tint::Wall, MapTint::Wall),
    (Tint::Drawing, MapTint::Drawing),
    (Tint::OneWay, MapTint::OneWay),
];

impl Tint {
    pub fn name(self) -> &'static str {
        Self::ALL[self as usize].0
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
        /// In the header: the zone, and the region and the map beside it.
        title "title" 10.0 80.0,
        map "map" 8.0 60.0,
        /// Beside a button, on the panel, and for "No map yet".
        tips "tips" 8.0 40.0,
        /// Of the seconds until the next widescan.
        numbers "numbers" 8.0 60.0,
        menu "menu" 8.0 28.0,
        /// Above an icon on the map.
        icons "icons" 8.0 40.0,
        /// How strong the second of two texts is.
        second "second" 0.0 1.0,
        /// How wide the dark line around the letters is, by their size.
        rim "rim" 0.0 0.4,
        /// How much farther apart they are than the font has them, by their size.
        space "space" 0.0 0.3,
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
        track "track" 40.0 400.0,
        gap "gap" 0.0 40.0,
        tool "tools" 16.0 100.0,
        knob "knob" 6.0 60.0,
        icons "icons" 8.0 80.0,
        centre "centre" 8.0 100.0,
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
    /// The compass. The pixels are those of one as high as the theme has it: all of it grows with its height.
    Bar {
        /// From an end to where what is right beside the player lies.
        ends "ends" 0.0 200.0,
        /// The letters of north, east, south and west, and of what is between them.
        letters "letters" 6.0 60.0,
        between "between" 6.0 60.0,
        between_strength "between-strength" 0.0 1.0,
        tick "tick" 0.0 60.0,
        tick_width "tick-width" 0.0 10.0,
        tick_strength "tick-strength" 0.0 1.0,
        notch "notch" 4.0 60.0,
        /// The arrow at an end.
        arrow "arrow" 4.0 60.0,
        /// How far the dots stay from the upper and the lower edge.
        edge "edge" 0.0 20.0,
        // Multiples of a dot: whoever is right here, and 50 yalms away or more.
        near "near" 0.6 4.0,
        far "far" 0.4 4.0,
        /// What is around a dot is never smaller than this.
        least "least-around" 4.0 60.0,
        /// How strong all of it is while the game has a menu open.
        quiet "quiet" 0.0 1.0,
    }
}

impl Bar {
    /// Everything that is measured in pixels, for a bar so many times as high.
    fn grown(&self, by: f32) -> Self {
        let mut bar = *self;
        for size in [
            &mut bar.ends,
            &mut bar.letters,
            &mut bar.between,
            &mut bar.tick,
            &mut bar.tick_width,
            &mut bar.notch,
            &mut bar.arrow,
            &mut bar.edge,
            &mut bar.least,
        ] {
            *size *= by;
        }
        bar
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

/// Windows like those of the game.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Game {
    pub window: f32,
    /// What the game multiplies its pattern with, at the top of a window and at the bottom. No theme says that: it is in the game's file.
    pub ground: [Colour; 2],
    /// The same for what is always there and lets the game shine through, such as the compass.
    pub bar: [Colour; 2],
    /// The line under what is chosen, and the text of what is under the mouse.
    pub chosen: Colour,
    pub over: Colour,
    /// What lies on the maps looks as in our theme, whatever the windows look like.
    pub paper_map: bool,
}

impl Game {
    fn read(&mut self, s: &mut Section) {
        s.number("window", 0.0..=8.0, &mut self.window);
        s.colour("chosen", 0, &mut self.chosen);
        s.colour("over", 0, &mut self.over);
        s.flag("paper-map", &mut self.paper_map);
    }
}

numbers! {
    /// What the camera sees, on a map.
    Cone {
        /// Where it begins. It gets weaker from there, to nothing at its end.
        strength "strength" 0.0 1.0,
        /// In yalms.
        length "length" 5.0 200.0,
        /// How strong the lines along its two sides are, and how wide.
        edge "edge" 0.0 1.0,
        line "line" 0.0 6.0,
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

/// The pictures of what is on a map: home points, shops, ways out.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Markers {
    pub size: MarkerSizes,
    /// The picture under each of them, but for the ways out that have no picture of their own. Empty: none.
    pub plate: String,
}

numbers! {
    MarkerSizes {
        /// Of all of them, by the size that they have without it.
        scale "scale" 0.5 2.0,
        /// How large the plate is, by the longer side of the picture on it. With more, those of all kinds had no room
        /// together on the largest sheet of a screen 4320 high.
        plate "plate-size" 1.0 1.5,
    }
}

impl Theme {
    /// Of the colours of dots, which have to be seen.
    pub const LEAST_ALPHA: u8 = 0x80;

    /// The theme that we ship, from the files as they were when this was built.
    pub fn ours(widget: Widget) -> Self {
        let mut theme = Self::default();
        // What only the others have is read as well, though nothing uses it: a file for all of them is checked against it. First,
        // as some of it is there for all widgets too.
        for of in Widget::ALL.into_iter().filter(|of| *of != widget) {
            theme.read(OURS_OF[of as usize], Some(of));
        }
        theme.read(OURS, None);
        theme.read(OURS_OF[widget as usize], Some(widget));
        theme.on(MapLook::ours(Tone::Normal))
    }

    /// Takes over what is right. `widget`: whose file it is; `None` is one for all of them, in which nothing is wrong that any of them
    /// has. Gives the mistakes, and the names of what is not in the file.
    pub fn read(&mut self, text: &str, widget: Option<Widget>) -> (Vec<Mistake>, Vec<String>) {
        self.colours.resize(Tint::ALL.len(), Colour::default());
        let mut r = Reader::new(text);
        r.leave_out(|section, key| {
            if section == "colours" && OF_THE_MAPS.iter().any(|(tint, _)| tint.name() == key) {
                return Some(format!(
                    "\"{key}\" is a colour of the maps. Write it below [colours] in a file map.toml beside this one."
                ));
            }
            let widget = widget?;
            if (section, key) == ("", "base") {
                return Some(
                    "\"base\" belongs into the theme.toml above this folder, as it is for the whole pack.".into(),
                );
            }
            let of = ONLY.iter().find(|(s, keys, _)| *s == section && keys.contains(&key));
            let (_, _, of) = of.or_else(|| ONLY.iter().find(|(s, keys, _)| *s == section && keys.is_empty()))?;
            let what = if key.is_empty() { format!("the section [{section}]") } else { format!("\"{key}\"") };
            let other = of.first().filter(|_| !of.contains(&widget))?.name();
            Some(format!(
                "The {} has no use for {what}. Write it into the theme.toml of the folder {other}.",
                widget.called()
            ))
        });
        if widget.is_none() {
            r.top(|s| _ = s.take("base")); // whoever looks for the files reads it
        }
        r.section("colours", |s| {
            let [ink, on_button] = [Tint::Ink, Tint::OnButton].map(|tint| tint as usize);
            let is_ink = self.colours[on_button] == self.colours[ink];
            let of_the_maps = |tint| OF_THE_MAPS.iter().any(|(of, _)| *of == tint);
            for ((name, tint), colour) in
                Tint::ALL.into_iter().zip(&mut self.colours).filter(|((_, t), _)| !of_the_maps(*t))
            {
                // Else a theme could hide the dots and leave the rings around those that somebody watches.
                let dot =
                    matches!(tint, Tint::Party | Tint::Alliance | Tint::Pet | Tint::Player | Tint::Npc | Tint::Monster);
                s.colour(name, if dot { Self::LEAST_ALPHA } else { 0 }, colour);
            }
            // The pictures on the buttons have the colour of ink until somebody gives them one of their own.
            if is_ink && !s.has(Tint::OnButton.name()) {
                self.colours[on_button] = self.colours[ink];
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
        r.section("window", |s| {
            self.window.read(s);
            // Of the buttons that once lay on the map.
            for key in ["inset", "beside", "bar", "disc", "steps", "here"] {
                s.old(key, |_| ());
            }
        });
        r.section("ruler", |s| self.ruler.read(s));
        r.section("bar", |s| self.bar.read(s));
        r.section("menu", |s| self.menu.read(s));
        r.section("names", |s| {
            s.text("font", 60, &mut self.names.font);
            s.pair("pad", 0.0..=60.0, &mut self.names.pad);
            self.names.size.read(s);
            let sizes = &mut self.names.size;
            if sizes.smallest > sizes.largest {
                s.wrong_as_whole("\"smallest\" has to be smaller than \"largest\"");
                sizes.largest = sizes.smallest;
            }
        });
        r.section("markers", |s| {
            self.markers.size.read(s);
            s.text("plate", 40, &mut self.markers.plate);
        });
        r.section("cone", |s| self.cone.read(s));
        r.section("place", |s| self.place.read(s));
        r.section("game", |s| self.game.read(s));
        r.section("buttons", |s| {
            for ((name, _), button) in Part::ALL.into_iter().zip(&mut self.buttons) {
                s.value(name, button, parts::spot_from);
            }
        });
        r.section("entries", |s| self.entries.read(s));
        r.end()
    }

    /// The compass is this high now, and what is on it grows with it.
    pub fn grow(&mut self, height: f32) {
        let by = height / self.place.height.max(1.0);
        (self.place.height, self.bar) = (height, self.bar.grown(by));
        self.sizes.dots *= by;
    }

    /// Where something sits on the widget, if it shows.
    pub fn spot(&self, part: Part) -> Option<Spot> {
        self.buttons[part as usize].filter(|spot| spot.show)
    }

    pub fn colour(&self, tint: Tint) -> Colour {
        self.colours.get(tint as usize).copied().unwrap_or_default()
    }

    /// This theme with the colours of the maps in this look.
    pub fn on(mut self, look: &MapLook) -> Self {
        self.colours.resize(Tint::ALL.len(), Colour::default());
        for (tint, of) in OF_THE_MAPS {
            self.colours[tint as usize] = look.colour(of);
        }
        self
    }

    /// The theme that has the colours and the font of what lies on the maps: dots, ways out, names of pins, the ruler. This one, or ours.
    pub fn on_map(&self) -> &Self {
        static OURS: LazyLock<Theme> = LazyLock::new(|| Theme::ours(Widget::Fullmap));
        if self.game.paper_map { &OURS } else { self }
    }

    /// A colour of what lies on the maps.
    pub fn map_colour(&self, tint: Tint) -> Colour {
        let of_the_maps = OF_THE_MAPS.iter().any(|(of, _)| *of == tint);
        if of_the_maps { self.colour(tint) } else { self.on_map().colour(tint) }
    }

    /// Of the names of pins, whose rim is the paper: `ink`, or on dark maps, where nobody could read that, the colour of the map's own names.
    pub fn pin_names(&self) -> Colour {
        let [ink, name, paper] = [Tint::Ink, Tint::Name, Tint::Paper].map(|tint| self.map_colour(tint));
        if name.contrast(paper) > ink.contrast(paper) { name } else { ink }
    }

    /// Whether the pins and their names look the same in another theme, if their pictures and fonts are the same.
    pub fn pins_as(&self, other: &Self) -> bool {
        let sizes = |t: &Self| (t.sizes.pins, t.names.size.glow, t.game.paper_map);
        let texts = |t: &Self| (t.on_map().text.size.menu, t.on_map().text.size.weight);
        sizes(self) == sizes(other)
            && texts(self) == texts(other)
            && self.on_map().text.font == other.on_map().text.font
            && self.colours == other.colours
    }

    /// One class to fill and one to draw lines with, for each colour.
    pub fn css(&self) -> String {
        Self::css_of(|tint| self.colour(tint))
    }

    /// The same for the pictures that lie on the maps.
    pub fn map_css(&self) -> String {
        Self::css_of(|tint| self.map_colour(tint))
    }

    fn css_of(colour: impl Fn(Tint) -> Colour) -> String {
        let mut css = String::new();
        // White is for pictures that the core colours itself.
        // The colour of a pin is set for each picture, by `rules`.
        let more = [("white", Colour([0xFF; 4])), ("pin", colour(Tint::PinRed))];
        Tint::ALL
            .map(|(name, tint)| (name, colour(tint)))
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
        let TextSizes { rim, space, .. } = self.text.size;
        let mut more = String::new();
        if rim > 0.0 {
            more += &format!(r##" stroke="#000" stroke-width="{rim}em" paint-order="stroke""##);
        }
        if space > 0.0 {
            more += &format!(r#" letter-spacing="{space}em""#);
        }
        format!(r#"class="fill-{colour}" font-family="{font}" font-weight="{}"{more}"#, weight.round())
    }

    /// The colour of a text that lies on a map, among others that do not.
    pub fn map_fill(&self, tint: Tint) -> String {
        format!(r#"fill="{}""#, self.map_colour(tint))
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
        let colour = find(&Tint::ALL, name).ok_or_else(|| format!("a colour of a theme: {}", listed(&Tint::ALL)))?;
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
    use crate::parts::{Edge, Place};

    /// On all of our maps ink is easier to read than the colour of their names, and on a dark one nobody could read it.
    #[test]
    fn the_names_of_pins_can_be_read_on_light_and_dark_maps() {
        let ours = Theme::ours(Widget::Fullmap);
        for look in MapLook::all_ours() {
            let theme = ours.clone().on(look);
            assert_eq!(theme.pin_names(), theme.colour(Tint::Ink));
        }
        // Paper, ink and name of `midnight` and `blueprint` in the folder `themes`.
        for [paper, ink, name] in [["#161b33", "#10152b", "#dbe4f8"], ["#0f3f82", "#0a2f66", "#f2f7ff"]] {
            let mut theme = ours.clone();
            for (tint, text) in [(Tint::Paper, paper), (Tint::Ink, ink), (Tint::Name, name)] {
                theme.colours[tint as usize] = Colour::new(text).unwrap();
            }
            assert_eq!(theme.pin_names(), Colour::new(name).unwrap());
            assert!(theme.pin_names().contrast(theme.colour(Tint::Paper)) > 7.0);
        }
    }

    /// With `paper-map` the windows keep what the theme says, and what lies on the maps has all of it from ours, also in Dynamis.
    #[test]
    fn a_theme_can_leave_the_maps_to_ours() {
        let text = "[game]\npaper-map = true\n[colours]\nink = \"#010203\"\narrow = \"#040506\"\npin-red = \"#00ffff\"\n[text]\nfont = \"Arial\"\nrim = 0.2\nmenu = 20\n";
        let (ours, mut theme) = (Theme::ours(Widget::Fullmap), Theme::ours(Widget::Fullmap));
        assert_eq!(theme.read(text, None).0, []);
        let without = {
            let mut without = theme.clone();
            without.game.paper_map = false;
            without
        };
        for look in MapLook::all_ours() {
            let [ours, theme, without] = [&ours, &theme, &without].map(|t| t.clone().on(look));
            assert_eq!(theme.map_css(), ours.css());
            assert_eq!(theme.pin_names(), ours.pin_names());
            assert!(theme.css() == without.css() && theme.css() != ours.css(), "the windows are the same with it");
            assert_eq!(without.map_css(), without.css(), "and without it the maps are the theme's");
        }
        let written = |t: &Theme| t.on_map().written(400.0, "white");
        assert_eq!(written(&theme), ours.written(400.0, "white"));
        assert_ne!(written(&without), written(&theme));
        assert!(!theme.pins_as(&without));
    }

    /// What only the compass has is not that of the maps.
    #[test]
    fn ours_is_what_its_files_say() {
        for widget in Widget::ALL {
            let (ours, mut again) = (Theme::ours(widget), Theme::ours(widget));
            again.read(OURS, None);
            again.read(OURS_OF[widget as usize], Some(widget));
            assert!(ours == again, "{}", widget.name());
        }
        assert_eq!(Widget::ALL.map(|w| Theme::ours(w).sizes.party), [1.2, 1.2, 1.0]);
    }

    #[test]
    fn the_theme_we_ship_has_every_value_and_every_colour_of_its_pictures() {
        let sections = "[colours]\n[text]\n[sizes]\n[border]\n[window]\n[ruler]\n[bar]\n[menu]\n[names]\n[markers]\n[cone]\n[place]\n[buttons]\n[entries]\n[game]\n";
        let (none, all) = Theme::default().read(sections, None);
        assert!(none.is_empty() && all.len() > 140, "{none:?}, {}", all.len());
        for widget in Widget::ALL {
            let mut theme = Theme::default();
            let files = [theme.read(OURS, None), theme.read(OURS_OF[widget as usize], Some(widget))];
            for name in all.iter().filter(|name| *name != "base") {
                let (section, key) = name.split_once('.').unwrap();
                let there = files.iter().any(|(_, missing)| !missing.iter().any(|m| m == name || m == section));
                let ours = ONLY.iter().all(|(s, keys, of)| {
                    *s != section || !(keys.contains(&key) || keys.is_empty()) || of.contains(&widget)
                });
                // What two have can stand in the file for all, and in none of its own of the third.
                assert!(there || !ours, "{name} of the {}", widget.name());
            }
            assert_eq!(files.map(|(mistakes, _)| mistakes), [vec![], vec![]]);
            assert!(theme.css().contains(".fill-ink{fill:#33261b;fill-opacity:1}"), "{}", theme.css());
        }
        // Whatever class a picture uses must be one the theme gives a colour, or it would come out black.
        let css = Theme::ours(Widget::Minimap).css();
        for file in std::fs::read_dir(concat!(env!("CARGO_MANIFEST_DIR"), "/../../themes/paper/paper/icons")).unwrap() {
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
                assert!(css.contains(&format!(".{class}{{")), "{class}");
            }
        }
    }

    #[test]
    fn what_a_theme_leaves_out_is_as_below_it() {
        let ours = Theme::ours(Widget::Minimap);
        let mut theme = ours.clone();
        let (mistakes, missing) = theme.read("[colours]\nink = \"#010203\"\n", None);
        assert!(mistakes.is_empty() && !missing.is_empty());
        assert_eq!(theme.colour(Tint::Ink), Colour([1, 2, 3, 255]));
        assert_eq!(Theme { colours: ours.colours.clone(), ..theme }, ours);
        // A button that is left out stays, and one can be taken away.
        let mut theme = ours.clone();
        assert_eq!(theme.read("[buttons]\nlock = { at = \"left\", shift = [1, -2] }\nfull = false\n", None).0, []);
        let left = Place::Edge(Edge { x: -1, y: 0 });
        assert_eq!(theme.spot(Part::Lock), Some(Spot { at: left, shift: [1.0, -2.0], show: true }));
        assert_eq!((theme.spot(Part::Full), theme.spot(Part::ZoomIn)), (None, ours.spot(Part::ZoomIn)));
        // A corner of its own has nothing of the one below it.
        assert_eq!(theme.read("[place]\ncorner = \"left\"", None).0, []);
        assert_eq!((theme.place.offset, theme.place.size), ([0.0; 2], ours.place.size));
    }

    #[test]
    fn the_pictures_on_the_buttons_are_ink_until_they_have_a_colour() {
        let mut theme = Theme::ours(Widget::Minimap);
        let mut read = |text: &str| {
            assert_eq!(theme.read(&format!("[colours]\n{text}"), None).0, []);
            [Tint::Ink, Tint::OnButton].map(|tint| theme.colour(tint).0[0])
        };
        assert_eq!(read("ink = \"#010203\""), [1, 1]);
        assert_eq!(read("ink = \"#020203\"\non-button = \"#f00000\""), [2, 0xF0]);
        assert_eq!(read("ink = \"#030203\""), [3, 0xF0], "a pack that goes on from that one");
    }

    #[test]
    fn a_value_of_another_widget_is_a_mistake_only_in_the_folder_of_one() {
        let text = "[sizes]\nhandles = 30\narrow = 20\n[names]\nplate = 20\n[buttons]\nlock = 9\n";
        assert_eq!(Theme::ours(Widget::Minimap).read(text, None).0, []);
        let of = |widget| {
            let (mut theme, before) = (Theme::ours(widget), Theme::ours(widget));
            let mistakes = theme.read(text, Some(widget)).0;
            assert_eq!(theme.sizes.arrow, 20.0);
            assert_eq!(
                (theme.buttons == before.buttons, theme.names == before.names),
                (widget != Widget::Minimap, widget == Widget::Minimap)
            );
            mistakes.into_iter().map(|m| (m.line, m.says)).collect::<Vec<_>>()
        };
        let minimap = of(Widget::Minimap);
        assert_eq!(minimap.iter().map(|m| m.0).collect::<Vec<_>>(), [2, 4]);
        assert_eq!(
            minimap[0].1,
            "The minimap has no use for \"handles\". Write it into the theme.toml of the folder fullmap."
        );
        assert!(minimap[1].1.contains("the section [names]"), "{minimap:?}");
        assert_eq!(of(Widget::Fullmap).iter().map(|m| m.0).collect::<Vec<_>>(), [6]);
        // What nobody knows is one everywhere, and the base is for the whole pack.
        for (text, widget, says) in [
            ("[sizes]\nhandle = 30", None, "Did you mean \"handles\"?"),
            ("bass = \"a\"", None, "Did you mean \"base\"?"),
            ("base = \"a\"", Some(Widget::Minimap), "belongs into the theme.toml above"),
        ] {
            let mistakes = Theme::ours(Widget::Minimap).read(text, widget).0;
            assert!(mistakes.len() == 1 && mistakes[0].says.contains(says), "{mistakes:?}");
        }
        assert_eq!(Theme::ours(Widget::Minimap).read("base = \"a\"", None).0, []);
    }

    #[test]
    fn a_mistake_names_its_line() {
        // The start of the line to change, what it becomes, and words that the message has.
        for (widget, at, new, says) in [
            (Widget::Minimap, "size =", "size = 9000", "from 60 to 600, such as size = 260"),
            (Widget::Minimap, "corner =", "corner = \"up\"", "top-left, top, top-right"),
            (Widget::Minimap, "shape =", "shape = \"star\"", "circle, square"),
            (Widget::Minimap, "offset =", "offset = [0, 5000]", "two numbers from -4000 to 4000"),
            (Widget::Minimap, "zoom-in =", "zoom-in = true", "an angle from -360 to 360"),
            (Widget::Minimap, "lock =", "lock = \"rim\"", "a corner or an edge"),
            (Widget::Minimap, "lock =", "lock = { at = 3, move = 4 }", "show = false }"),
            (Widget::Minimap, "lock =", "lock = { show = false }", "show = false }"),
            (Widget::Fullmap, "map = [", "map = [\"open\"]", "centre, copy"),
            (Widget::Fullmap, "dot =", "dot = [\"watch\", \"watch\"]", "only once"),
            (Widget::Fullmap, "strip =", "strip = \"top\"", "left, right"),
            (Widget::Fullmap, "ruler =", "ruler = [\"up\"]", "left, top, right, bottom"),
            (Widget::Fullmap, "ruler =", "ruler = true", "a list such as ruler = [\"left\"]"),
        ] {
            let file = OURS_OF[widget as usize];
            let i = file.lines().position(|l| l.starts_with(at)).unwrap();
            let bad: Vec<_> = file.lines().enumerate().map(|(n, l)| if n == i { new } else { l }).collect();
            let (mistakes, _) = Theme::ours(widget).read(&bad.join("\n"), Some(widget));
            assert!(mistakes.len() == 1 && mistakes[0].line == i + 1, "{new}: {mistakes:?}");
            assert!(mistakes[0].says.contains(says), "{new}: {}", mistakes[0].says);
        }
        let mut theme = Theme::ours(Widget::Fullmap);
        let mistakes = theme.read("[names]\nsmallest = 30\nlargest = 20", None).0;
        assert!(mistakes.len() == 1 && mistakes[0].says.contains("has to be smaller"), "{mistakes:?}");
    }

    #[test]
    fn what_themes_once_said_of_the_buttons_on_the_map_is_no_mistake() {
        let old = "[place]\ncontrols = \"top-left\"\n[window]\ninset = 20\nbeside = 24\nbar = 34\ndisc = 46\nsteps = 24\nhere = 22";
        let mut theme = Theme::ours(Widget::Fullmap);
        let (mistakes, _) = theme.read(old, Some(Widget::Fullmap));
        assert!(mistakes.is_empty() && theme == Theme::ours(Widget::Fullmap), "{mistakes:?}");
    }

    #[test]
    fn the_ruler_has_the_sides_of_the_list() {
        for (text, sides) in [
            ("[place]\nmargin = 9", [true; 4]),
            ("[place]\nruler = []", [false; 4]),
            ("[place]\nruler = [\"bottom\", \"left\"]", [true, false, false, true]),
        ] {
            let mut theme = Theme::ours(Widget::Fullmap);
            assert!(theme.read(text, None).0.is_empty());
            assert_eq!(theme.place.ruler, sides);
        }
    }

    #[test]
    fn lines_of_the_border() {
        let mut theme = Theme::ours(Widget::Minimap);
        for (wrong, says) in [
            ("[1]", "a list of lines such as"),
            ("[{ colour = \"ink\", width = 4 }]", "a list of lines such as"),
            ("[{ colour = \"pink\", width = 4, strength = 1, inside = 0 }]", "a colour of a theme: button"),
        ] {
            let (mistakes, _) = theme.read(&format!("[border]\nlines = {wrong}\n"), None);
            assert!(mistakes.len() == 1 && mistakes[0].line == 2 && mistakes[0].says.contains(says), "{mistakes:?}");
        }
        assert_eq!(theme, Theme::ours(Widget::Minimap));
        assert!(theme.read("[border]\nlines = []", None).0.is_empty() && theme.border.lines.is_empty());
    }
}
