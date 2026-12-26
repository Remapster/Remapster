//! What a player changed. One file is for all characters and one for each of them, and the second goes over the first.
//!
//! How the map behaves is kept where it differs from `Behaviour`. What a theme arranges is kept in three ways: the widget's place and
//! size go for every theme, and so does whether a part shows, but only when a player switched it. Where parts are, and the shape,
//! belongs to one theme, as each arranges them its own way.
use crate::{
    behaviour::{self, Behaviour, CONE_FROM, ConeFrom, NO_PINS, TURNINGS, Turning, ZONE_KINDS, ZOOMS},
    places::{self, EDGES, Edge, FAR, HEIGHTS, Part, Place, SHAPES, SIZES, Shape, Spot, WIDTHS},
    read::{Mistake, Names, Reader, find, listed},
    state::{Chord, Layer, Layers, Name},
    theme::Theme,
    widget::{PerWidget, Widget},
};
use std::{collections::BTreeMap, fmt::Write};
use toml::de::DeValue;

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Settings {
    pub themes: PerWidget<Option<Choice>>,
    pub stands: PerWidget<Stand>,
    /// Whether the minimap and the compass show.
    pub on: PerWidget<Option<bool>>,
    /// Of the compass.
    pub by_height: Option<bool>,
    pub by_distance: Option<bool>,
    /// In the order of `Part`: whether the player switched it on or off.
    pub shows: [Option<bool>; Part::ALL.len()],
    pub buttons: BTreeMap<Choice, Moved>,
    /// `Some(None)`: no key.
    pub open: Option<Option<Chord>>,
    pub turns: Option<Turning>,
    pub locked: Option<bool>,
    pub over: Option<bool>,
    pub fades: Option<bool>,
    pub faded: Option<f32>,
    /// The old paper behind the maps.
    pub paper: Option<bool>,
    pub cone: Option<bool>,
    pub cone_from: Option<ConeFrom>,
    pub tracking_continuity: Option<bool>,
    /// The game's own compass.
    pub hides_compass: Option<bool>,
    /// Of the minimap and of the full map, as `ViewKind` counts them.
    pub layers: [Option<Layers>; 2],
    /// The least and the most of the minimap, and in the order of `ZoneKind` where it starts.
    pub limits: [Option<f32>; 2],
    pub zoom: [Option<f32>; 4],
    /// The names whose dots have a ring.
    pub watched: Option<Vec<Name>>,
}

/// A pack of a package, by their names in small letters: those are the same however they are written.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct Choice {
    pub package: Name,
    pub pack: Name,
}

/// Where a widget is and how large.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Stand {
    pub place: Option<(Edge, [f32; 2])>,
    /// Of the compass it is the width.
    pub size: Option<f32>,
    /// Only of the compass.
    pub high: Option<f32>,
}

/// What a player moved in one theme.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Moved {
    pub shape: Option<Shape>,
    /// In the order of `Part`.
    pub at: [Option<Place>; Part::ALL.len()],
}

/// More names than anybody watches.
pub const WATCHED: usize = 50;
/// More themes than anybody moves something in.
const TABLES: usize = 200;

impl Default for Choice {
    /// What there is without a choice: ours.
    fn default() -> Self {
        Self::new(Name::new("paper"), Name::new("paper"))
    }
}

impl Choice {
    pub fn new(package: Name, pack: Name) -> Self {
        let small = |name: Name| Name(name.0.map(|b| b.to_ascii_lowercase()));
        Self { package: small(package), pack: small(pack) }
    }

    /// "package/pack".
    pub fn read(text: &str) -> Option<Self> {
        let (package, pack) = text.split_once('/')?;
        let read = Self::new(folder(package.trim())?, folder(pack.trim())?);
        // As the first test versions with themes called it.
        let old = Self::new(Name::new("remapster"), Name::new("paper"));
        Some(if read == old { Self::default() } else { read })
    }

    pub fn is_ours(&self) -> bool {
        *self == Self::default()
    }
}

impl std::fmt::Display for Choice {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        write!(f, "{}/{}", self.package.as_str(), self.pack.as_str())
    }
}

impl Settings {
    /// Puts these over how the map behaves.
    pub fn behave(&self, b: &mut Behaviour) {
        let over = |to: &mut bool, from: Option<bool>| *to = from.unwrap_or(*to);
        over(&mut b.minimap, self.on[Widget::Minimap]);
        over(&mut b.compass, self.on[Widget::Compass]);
        over(&mut b.by_height, self.by_height);
        over(&mut b.by_distance, self.by_distance);
        over(&mut b.locked, self.locked);
        over(&mut b.over, self.over);
        over(&mut b.fades, self.fades);
        over(&mut b.paper, self.paper);
        over(&mut b.cone, self.cone);
        over(&mut b.tracking_continuity, self.tracking_continuity);
        over(&mut b.hides_compass, self.hides_compass);
        b.turns = self.turns.unwrap_or(b.turns);
        b.cone_from = self.cone_from.unwrap_or(b.cone_from);
        b.faded = self.faded.unwrap_or(b.faded);
        b.open = self.open.unwrap_or(b.open);
        let [minimap, full] = self.layers;
        b.layers.minimap = minimap.unwrap_or(b.layers.minimap);
        b.layers.full = full.unwrap_or(b.layers.full);
        let [min, max] = self.limits;
        b.zoom.min = min.unwrap_or(b.zoom.min);
        // One of the two may be of another file than the other.
        b.zoom.max = max.unwrap_or(b.zoom.max).max(b.zoom.min);
        for (start, own) in b.zoom.start.iter_mut().zip(self.zoom) {
            *start = own.unwrap_or(*start).clamp(b.zoom.min, b.zoom.max);
        }
    }

    /// Puts these over how the theme `of` arranges a widget.
    pub fn arrange(&self, widget: Widget, of: Choice, theme: &mut Theme) {
        let place = &mut theme.place;
        if let Some((corner, offset)) = self.stands[widget].place {
            (place.corner, place.offset) = (corner, offset);
        }
        let Stand { size, high, .. } = self.stands[widget];
        match widget {
            Widget::Minimap => place.size = size.unwrap_or(place.size),
            Widget::Compass => {
                place.width = size.unwrap_or(place.width);
                return high.into_iter().for_each(|high| theme.grow(high));
            }
            Widget::Fullmap => return,
        }
        let moved = self.buttons.get(&of).copied().unwrap_or_default();
        place.shape = moved.shape.unwrap_or(place.shape);
        for ((button, at), show) in theme.buttons.iter_mut().zip(moved.at).zip(self.shows) {
            // One that has no place, neither from the theme nor from the player, is not there, whatever they switched.
            let show = show.unwrap_or(button.is_some_and(|b| b.show));
            *button = at.map(|at| Spot { at, shift: [0.0; 2], show }).or(button.map(|b| Spot { show, ..b }));
        }
    }

    /// Takes out what is as it would be anyway, so that a file can still change it. `under`: the settings that these go over;
    /// `behaviour` and `theme`: with those on them. `theme` is the minimap's and `of` says which: what is kept of others stays.
    pub fn thin_out(&mut self, under: &Self, behaviour: &Behaviour, of: Choice, theme: &Theme) {
        fn same<T: PartialEq>(own: &mut Option<T>, theirs: &T) {
            own.take_if(|own| own == theirs);
        }
        for widget in Widget::ALL {
            same(&mut self.themes[widget], &under.themes[widget].unwrap_or_default());
            // Not what is as in the theme: it would jump with the next one.
            let (own, under) = (&mut self.stands[widget], &under.stands[widget]);
            own.place.take_if(|own| Some(*own) == under.place);
            own.size.take_if(|own| Some(*own) == under.size);
            own.high.take_if(|own| Some(*own) == under.high);
        }
        self.shows.iter_mut().zip(under.shows).for_each(|(own, under)| _ = own.take_if(|own| Some(*own) == under));
        if let Some(moved) = self.buttons.get_mut(&of) {
            same(&mut moved.shape, &theme.place.shape);
            for (own, button) in moved.at.iter_mut().zip(&theme.buttons) {
                own.take_if(|own| button.is_some_and(|b| b.at == *own && b.shift == [0.0; 2]));
            }
        }
        self.buttons.retain(|_, moved| *moved != Moved::default());
        self.watched.take_if(|own| own[..] == *under.watched.as_deref().unwrap_or_default());
        let b = behaviour;
        same(&mut self.on[Widget::Minimap], &b.minimap);
        same(&mut self.on[Widget::Compass], &b.compass);
        same(&mut self.by_height, &b.by_height);
        same(&mut self.by_distance, &b.by_distance);
        same(&mut self.turns, &b.turns);
        same(&mut self.locked, &b.locked);
        same(&mut self.over, &b.over);
        same(&mut self.fades, &b.fades);
        same(&mut self.faded, &b.faded);
        same(&mut self.paper, &b.paper);
        same(&mut self.cone, &b.cone);
        same(&mut self.cone_from, &b.cone_from);
        same(&mut self.tracking_continuity, &b.tracking_continuity);
        same(&mut self.hides_compass, &b.hides_compass);
        same(&mut self.open, &b.open);
        same(&mut self.layers[0], &b.layers.minimap);
        same(&mut self.layers[1], &b.layers.full);
        same(&mut self.limits[0], &b.zoom.min);
        same(&mut self.limits[1], &b.zoom.max);
        self.zoom.iter_mut().zip(&b.zoom.start).for_each(|(own, start)| same(own, start));
    }

    /// These, and for what they do not say the others.
    pub fn over(&self, under: &Self) -> Self {
        let mut buttons = under.buttons.clone();
        for (of, own) in &self.buttons {
            let under = buttons.entry(*of).or_default();
            let at = std::array::from_fn(|n| own.at[n].or(under.at[n]));
            *under = Moved { shape: own.shape.or(under.shape), at };
        }
        Self {
            themes: PerWidget::new(|w| self.themes[w].or(under.themes[w])),
            stands: PerWidget::new(|w| Stand {
                place: self.stands[w].place.or(under.stands[w].place),
                size: self.stands[w].size.or(under.stands[w].size),
                high: self.stands[w].high.or(under.stands[w].high),
            }),
            on: PerWidget::new(|w| self.on[w].or(under.on[w])),
            by_height: self.by_height.or(under.by_height),
            by_distance: self.by_distance.or(under.by_distance),
            shows: std::array::from_fn(|n| self.shows[n].or(under.shows[n])),
            buttons,
            open: self.open.or(under.open),
            turns: self.turns.or(under.turns),
            locked: self.locked.or(under.locked),
            over: self.over.or(under.over),
            fades: self.fades.or(under.fades),
            faded: self.faded.or(under.faded),
            paper: self.paper.or(under.paper),
            cone: self.cone.or(under.cone),
            cone_from: self.cone_from.or(under.cone_from),
            tracking_continuity: self.tracking_continuity.or(under.tracking_continuity),
            hides_compass: self.hides_compass.or(under.hides_compass),
            layers: std::array::from_fn(|n| self.layers[n].or(under.layers[n])),
            limits: std::array::from_fn(|n| self.limits[n].or(under.limits[n])),
            zoom: std::array::from_fn(|n| self.zoom[n].or(under.zoom[n])),
            watched: self.watched.clone().or_else(|| under.watched.clone()),
        }
    }

    /// Takes over what is right. Also reads a file of 0.2.0, whose skin and layout say nothing any more: gives back whether it names
    /// others than ours.
    pub fn read(&mut self, text: &str) -> (Vec<Mistake>, bool) {
        fn some<T>(
            read: impl FnOnce(&DeValue) -> Result<T, String>,
        ) -> impl FnOnce(&DeValue) -> Result<Option<T>, String> {
            |value| read(value).map(Some)
        }
        fn flag(value: &DeValue) -> Result<bool, String> {
            value.as_bool().ok_or_else(|| "true or false, without quotes".into())
        }
        fn named<T: Copy>(names: &Names<T>) -> impl FnOnce(&DeValue) -> Result<Option<T>, String> {
            let needs = || format!("one of these, in quotes: {}", listed(names));
            move |value| value.as_str().and_then(|v| find(names, v)).map(Some).ok_or_else(needs)
        }
        // It was a switch: with the player, or north up.
        fn turns(value: &DeValue) -> Result<Option<Turning>, String> {
            let switch = value.as_bool().map(|with| Some(if with { Turning::You } else { Turning::North }));
            switch.map_or_else(|| named(TURNINGS)(value), Ok)
        }
        fn shape(value: &DeValue) -> Result<Shape, String> {
            let found = value.as_str().and_then(|v| find(SHAPES, v));
            found.ok_or_else(|| format!("one of these, in quotes: {}", listed(SHAPES)))
        }
        let mut old = false;
        let mut r = Reader::new(text);
        r.top(|s| {
            for (key, ours) in [("skin", "paper"), ("layout", "default")] {
                s.old(key, |value| old |= value.as_str().is_none_or(|v| !v.trim().eq_ignore_ascii_case(ours)));
            }
            s.value("open", &mut self.open, some(behaviour::chord));
            s.value("watched", &mut self.watched, some(names));
            s.value("tracking_continuity", &mut self.tracking_continuity, some(flag));
        });
        r.section("themes", |s| {
            for (widget, to) in self.themes.iter_mut() {
                s.value(widget.name(), to, some(|v| v.as_str().and_then(Choice::read).ok_or_else(|| THEME.into())));
            }
        });
        // Of ours, from the time when there was one of each for all looks.
        let mut before = Moved::default();
        for (widget, stand) in self.stands.iter_mut().filter(|(w, _)| w.stays()) {
            r.section(widget.name(), |s| {
                s.value("on", &mut self.on[widget], some(flag));
                let (mut corner, mut offset) = (stand.place.map(|p| p.0), stand.place.map(|p| p.1));
                let needs = || format!("one of these, in quotes: {}", listed(EDGES));
                s.value("corner", &mut corner, some(|v| v.as_str().and_then(|v| find(EDGES, v)).ok_or_else(needs)));
                let mut pair = offset.unwrap_or_default();
                s.pair("offset", -FAR..=FAR, &mut pair);
                if s.has("offset") {
                    offset = Some(pair);
                }
                stand.place = corner.zip(offset);
                if widget == Widget::Compass {
                    s.maybe("width", WIDTHS, 808.0, &mut stand.size);
                    s.maybe("height", HEIGHTS, 30.0, &mut stand.high);
                    s.value("by-height", &mut self.by_height, some(flag));
                    s.value("by-distance", &mut self.by_distance, some(flag));
                } else {
                    s.maybe("size", SIZES, 260.0, &mut stand.size);
                    s.value("turns", &mut self.turns, turns);
                    s.value("locked", &mut self.locked, some(flag));
                    s.value("over-menus", &mut self.over, some(flag));
                    s.value("fades", &mut self.fades, some(flag));
                    s.maybe("faded", behaviour::FADED, 0.5, &mut self.faded);
                    s.old("shape", |value| before.shape = shape(value).ok());
                }
            });
        }
        r.section("shows", |s| {
            for ((name, _), to) in Part::ALL.into_iter().zip(&mut self.shows) {
                s.value(name, to, some(flag));
            }
        });
        r.section("game", |s| s.value("hide-compass", &mut self.hides_compass, some(flag)));
        r.section("maps", |s| {
            s.value("paper", &mut self.paper, some(flag));
            s.value("cone", &mut self.cone, some(flag));
            s.value("cone-from", &mut self.cone_from, named(CONE_FROM));
        });
        r.section("zoom", |s| {
            for (key, to) in ["min", "max"].into_iter().zip(&mut self.limits) {
                s.maybe(key, ZOOMS, 2.0, to);
            }
            if let [Some(min), Some(max)] = self.limits
                && min > max
            {
                s.wrong_as_whole("\"min\" has to be smaller than \"max\"");
                self.limits = [None; 2];
            }
            for ((name, _), to) in ZONE_KINDS.iter().zip(&mut self.zoom) {
                s.maybe(name, ZOOMS, 2.0, to);
            }
        });
        r.section("layers", |s| {
            for (key, to) in ["minimap", "full"].into_iter().zip(&mut self.layers) {
                let mut shown = to.unwrap_or_default();
                behaviour::layers(s, key, &mut shown);
                if s.has(key) {
                    *to = Some(shown);
                }
            }
        });
        if r.has("widgets") {
            r.section("widgets", |s| {
                for (n, (name, _)) in Part::ALL.into_iter().enumerate() {
                    s.old(name, |value| {
                        let get = |key: &str| value.as_table().and_then(|t| t.get(key));
                        before.at[n] = get("at").and_then(|v| places::place(v.get_ref()));
                        self.shows[n] = get("show").and_then(|v| v.get_ref().as_bool()).or(self.shows[n]);
                    });
                }
            });
        }
        if before != Moved::default() {
            self.buttons.insert(Choice::default(), before);
        }
        r.tables("buttons", TABLES, |name, s| {
            let of = Choice::read(name).ok_or(THEME)?;
            let mut moved = self.buttons.get(&of).copied().unwrap_or_default();
            s.value("shape", &mut moved.shape, some(shape));
            for ((name, _), to) in Part::ALL.into_iter().zip(&mut moved.at) {
                let needs =
                    || format!("an angle from -360 to 360, or in quotes a corner or an edge: {}", listed(EDGES));
                s.value(name, to, some(|v| places::place(v).ok_or_else(needs)));
            }
            self.buttons.insert(of, moved);
            Ok(())
        });
        (r.end().0, old)
    }

    /// The file, or nothing when there is nothing to keep.
    pub fn write(&self) -> Option<String> {
        if *self == Self::default() {
            return None;
        }
        let mut out = String::from(HEAD);
        let mut put = |line: String| {
            out.push_str(&line);
            out.push('\n');
        };
        self.open
            .into_iter()
            .for_each(|key| put(format!("open = \"{}\"", key.map_or(String::new(), |k| k.to_string()))));
        if let Some(watched) = &self.watched {
            let all: Vec<_> = watched.iter().map(|n| quoted(n.as_str())).filter(|n| n != "\"\"").collect();
            put(format!("watched = [{}]", all.join(", ")));
        }
        self.tracking_continuity.into_iter().for_each(|on| put(format!("tracking_continuity = {on}")));

        let mut lines = Vec::new();
        for (widget, of) in self.themes.iter() {
            lines.extend(of.map(|of| format!("{} = \"{of}\"", widget.name())));
        }
        section(&mut out, "themes", &mut lines);
        for (widget, stand) in self.stands.iter() {
            lines.extend(self.on[widget].map(|on| format!("on = {on}")));
            if let Some((corner, [x, y])) = stand.place {
                lines.push(format!("corner = \"{}\"\noffset = [{x}, {y}]", corner.name()));
            }
            let (size, compass) = if widget == Widget::Compass { ("width", true) } else { ("size", false) };
            lines.extend(stand.size.map(|to| format!("{size} = {to}")));
            lines.extend(stand.high.map(|high| format!("height = {high}")));
            if compass {
                for (key, value) in [("by-height", self.by_height), ("by-distance", self.by_distance)] {
                    lines.extend(value.map(|value| format!("{key} = {value}")));
                }
            }
            if widget == Widget::Minimap {
                lines.extend(self.turns.map(|turns| format!("turns = \"{}\"", TURNINGS[turns as usize].0)));
                for (key, value) in [("locked", self.locked), ("over-menus", self.over), ("fades", self.fades)] {
                    lines.extend(value.map(|value| format!("{key} = {value}")));
                }
                lines.extend(self.faded.map(|faded| format!("faded = {faded}")));
            }
            section(&mut out, widget.name(), &mut lines);
        }
        for ((name, _), show) in Part::ALL.into_iter().zip(self.shows) {
            lines.extend(show.map(|show| format!("{name} = {show}")));
        }
        section(&mut out, "shows", &mut lines);
        for (of, Moved { shape, at }) in &self.buttons {
            lines.extend(shape.map(|shape| format!("shape = \"{}\"", SHAPES[shape as usize].0)));
            for ((name, _), at) in Part::ALL.into_iter().zip(at) {
                lines.extend(at.map(|at| match at {
                    Place::Rim(angle) => format!("{name} = {angle}"),
                    Place::Edge(edge) => format!("{name} = \"{}\"", edge.name()),
                }));
            }
            section(&mut out, &format!("buttons.\"{of}\""), &mut lines);
        }
        lines.extend(self.hides_compass.map(|hides| format!("hide-compass = {hides}")));
        section(&mut out, "game", &mut lines);
        lines.extend(self.paper.map(|paper| format!("paper = {paper}")));
        lines.extend(self.cone.map(|cone| format!("cone = {cone}")));
        lines.extend(self.cone_from.map(|from| format!("cone-from = \"{}\"", CONE_FROM[from as usize].0)));
        section(&mut out, "maps", &mut lines);
        let limits = ["min", "max"].into_iter().zip(self.limits);
        for (name, zoom) in limits.chain(ZONE_KINDS.iter().map(|(name, _)| *name).zip(self.zoom)) {
            lines.extend(zoom.map(|zoom| format!("{name} = {zoom}")));
        }
        section(&mut out, "zoom", &mut lines);
        for (key, layers) in ["minimap", "full"].into_iter().zip(self.layers) {
            lines.extend(layers.map(|layers| {
                let on = Layer::ALL.into_iter().filter(|l| layers.has(*l)).map(Layer::name);
                let all = on.chain((!layers.has(Layer::Pins)).then_some(NO_PINS));
                format!("{key} = [{}]", all.map(|name| format!("\"{name}\"")).collect::<Vec<_>>().join(", "))
            }));
        }
        section(&mut out, "layers", &mut lines);
        Some(out)
    }
}

const HEAD: &str = "\
# What you changed in the game. The addon writes this file, and an update never touches it.
# You can change it too; the game takes it over when you save. Without this file all is as at the start again.
";

const THEME: &str = "the names of a theme package and of a pack in it, such as \"paper/paper\"";

fn section(out: &mut String, name: &str, lines: &mut Vec<String>) {
    if !lines.is_empty() {
        let _ = writeln!(out, "\n[{name}]\n{}", lines.join("\n"));
        lines.clear();
    }
}

/// The name of a folder or a file of ours: letters, digits, - and _, so that it can never lead anywhere else.
pub fn folder(name: &str) -> Option<Name> {
    let plain = (1..=24).contains(&name.len()) && name.bytes().all(|b| b.is_ascii_alphanumeric() || b"-_".contains(&b));
    (plain && !is_device(name)).then(|| Name::new(name))
}

/// Windows keeps these for itself in every folder, with any ending.
pub fn is_device(name: &str) -> bool {
    let numbered = name.len() == 4 && name.ends_with(|c: char| c.is_ascii_digit());
    let word = if numbered { &name[..3] } else { name };
    let all: &[&str] = if numbered { &["com", "lpt"] } else { &["con", "prn", "aux", "nul"] };
    all.iter().any(|d| word.eq_ignore_ascii_case(d))
}

fn names(value: &DeValue) -> Result<Vec<Name>, String> {
    let needs = || format!("a list of at most {WATCHED} names with up to 24 letters each, such as [\"Leaping Lizzy\"]");
    let all = value.as_array().filter(|all| all.len() <= WATCHED).ok_or_else(needs)?;
    let name = |v: &toml::Spanned<DeValue>| {
        let text = v.get_ref().as_str().filter(|s| (1..=24).contains(&s.len()) && !s.chars().any(char::is_control));
        text.map(Name::new).ok_or_else(needs)
    };
    all.iter().map(name).collect()
}

pub fn quoted(text: &str) -> String {
    let mut out = String::from("\"");
    for c in text.chars().filter(|c| !c.is_control()) {
        if matches!(c, '"' | '\\') {
            out.push('\\');
        }
        out.push(c);
    }
    out + "\""
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::state::Key;

    fn moonlight() -> Choice {
        Choice::read("Moonlight/night_2").unwrap()
    }

    fn full() -> Settings {
        let mut s = Settings {
            open: Some(Some(Chord { ctrl: true, alt: false, shift: true, key: Key::F(11) })),
            turns: Some(Turning::Camera),
            locked: Some(false),
            over: Some(true),
            fades: Some(true),
            faded: Some(0.25),
            paper: Some(false),
            cone: Some(false),
            cone_from: Some(ConeFrom::You),
            tracking_continuity: Some(true),
            hides_compass: Some(true),
            layers: [Some([Layer::Travel, Layer::Party].into_iter().collect()), Some(Layers::default())],
            limits: [None, Some(12.0)],
            zoom: [None, Some(5.656854), Some(0.71), None],
            watched: Some(vec![Name::new("Leaping Lizzy"), Name::new("a \"b\" \\ c")]),
            ..Default::default()
        };
        s.themes[Widget::Minimap] = Some(moonlight());
        let place = Some((Edge { x: -1, y: 1 }, [12.5, -3.0]));
        s.stands[Widget::Minimap] = Stand { place, size: Some(312.0), high: None };
        s.stands[Widget::Compass] = Stand { place, size: Some(640.0), high: Some(44.0) };
        (s.on[Widget::Minimap], s.on[Widget::Compass]) = (Some(false), Some(true));
        (s.by_height, s.by_distance) = (Some(false), Some(false));
        (s.shows[Part::Clock as usize], s.shows[Part::ZoomIn as usize]) = (Some(true), Some(false));
        let mut moved = Moved { shape: Some(Shape::Square), ..Default::default() };
        moved.at[1] = Some(Place::Rim(72.5));
        moved.at[8] = Some(Place::Edge(Edge { x: 0, y: -1 }));
        s.buttons.insert(moonlight(), moved);
        s.buttons.insert(Choice::default(), Moved { shape: Some(Shape::Circle), ..Default::default() });
        s
    }

    fn read(text: &str) -> (Settings, Vec<Mistake>, bool) {
        let mut s = Settings::default();
        let (mistakes, old) = s.read(text);
        (s, mistakes, old)
    }

    #[test]
    fn what_is_written_is_read_again() {
        for one in [full(), Settings { open: Some(None), watched: Some(vec![]), ..Default::default() }] {
            let text = one.write().unwrap();
            assert_eq!(read(&text), (one, vec![], false), "{text}");
        }
        assert_eq!(Settings::default().write(), None);
        // A name that is cut in the middle of a letter, and one that is no text.
        let watched = ["aaaaaaaaaaaaaaaaaaaaaaa\u{e4}", "\u{1}", "Lizzy"].map(Name::new).to_vec();
        let (again, mistakes, _) = read(&Settings { watched: Some(watched), ..Default::default() }.write().unwrap());
        assert_eq!(mistakes, []);
        assert_eq!(again.watched.unwrap(), ["aaaaaaaaaaaaaaaaaaaaaaa", "Lizzy"].map(Name::new));
    }

    #[test]
    fn they_go_over_the_theme_and_each_other() {
        let (mut theme, mut b) = (Theme::ours(Widget::Minimap), Behaviour::default());
        full().behave(&mut b);
        full().arrange(Widget::Minimap, moonlight(), &mut theme);
        assert_eq!((theme.place.size, theme.place.shape), (312.0, Shape::Square));
        assert_eq!((b.zoom.start, b.zoom.max, b.faded), ([2.0, 5.656854, 0.71, 2.0], 12.0, 0.25));
        assert!(theme.spot(Part::Clock).is_some() && theme.spot(Part::ZoomIn).is_none());
        assert_eq!((b.turns, b.cone, b.cone_from), (Turning::Camera, false, ConeFrom::You));
        // Of what a player puts back to how it is, only that stays which goes for other themes as well.
        let mut same = full();
        same.thin_out(&Settings::default(), &b, moonlight(), &theme);
        let mut left = Settings {
            themes: full().themes,
            stands: full().stands,
            shows: full().shows,
            watched: full().watched,
            ..Default::default()
        };
        left.buttons.insert(Choice::default(), Moved { shape: Some(Shape::Circle), ..Default::default() });
        assert_eq!(same, left);
        // And nothing of what those for all characters have already.
        same.thin_out(&full(), &b, moonlight(), &theme);
        left.buttons.retain(|of, _| of.is_ours());
        assert_eq!(same, Settings { buttons: left.buttons, ..Default::default() });

        let size = |size: f32| {
            let mut s = Settings::default();
            s.stands[Widget::Minimap].size = Some(size);
            s
        };
        let shared = Settings { fades: Some(true), ..size(100.0) };
        assert_eq!(size(200.0).over(&shared), Settings { fades: Some(true), ..size(200.0) });
        assert_eq!(full().over(&shared), full());
        // Each button of each theme for itself.
        let mut own = Settings::default();
        own.buttons.entry(moonlight()).or_default().at[2] = Some(Place::Rim(9.0));
        let both = own.over(&full()).buttons[&moonlight()];
        assert_eq!(
            (both.at[1], both.at[2], both.shape),
            (Some(Place::Rim(72.5)), Some(Place::Rim(9.0)), Some(Shape::Square))
        );
    }

    #[test]
    fn what_shows_follows_the_player_and_where_it_is_the_theme() {
        let bare = |text: &str| {
            let mut theme = Theme::ours(Widget::Minimap);
            assert_eq!(theme.read(text, None).0, []);
            theme
        };
        let with = |own: &Settings, of: Choice, mut theme: Theme| {
            own.arrange(Widget::Minimap, of, &mut theme);
            theme
        };
        let (has, has_not) =
            ("[buttons]\nclock = 90\nday = { at = 80, show = false }", "[buttons]\nclock = false\nday = false");
        // Nothing was switched: as the theme says.
        let own = Settings::default();
        assert!(with(&own, moonlight(), bare(has)).spot(Part::Clock).is_some());
        assert!(with(&own, moonlight(), bare(has)).spot(Part::Day).is_none());
        // Switched off, and on: in each theme that has it, at its own place there.
        let mut own = Settings::default();
        (own.shows[Part::Clock as usize], own.shows[Part::Day as usize]) = (Some(false), Some(true));
        let theme = with(&own, moonlight(), bare(has));
        assert!(theme.spot(Part::Clock).is_none() && theme.spot(Part::Day).unwrap().at == Place::Rim(80.0));
        assert!(with(&own, moonlight(), bare(has_not)).spot(Part::Day).is_none(), "it has no place");
        // Until the player gives it one.
        own.buttons.entry(moonlight()).or_default().at[Part::Day as usize] = Some(Place::Rim(3.0));
        assert_eq!(with(&own, moonlight(), bare(has_not)).spot(Part::Day).unwrap().at, Place::Rim(3.0));
        assert!(with(&own, Choice::default(), bare(has_not)).spot(Part::Day).is_none(), "in another theme");
        // A place alone switches nothing on.
        own.shows = Default::default();
        assert!(with(&own, moonlight(), bare(has_not)).spot(Part::Day).is_none());
    }

    #[test]
    fn a_file_of_0_2_0_keeps_all_that_there_still_is() {
        let text = "skin = \"paper\"\nlayout = \"default\"\nopen = \"f5\"\n[minimap]\ncorner = \"left\"\noffset = [1, 2]\nsize = 200\n\
                    shape = \"square\"\nfades = true\n[widgets]\nclock = { at = 90, show = true }\nlock = { show = false }\nfull = { at = \"top\" }\n";
        let (s, mistakes, old) = read(text);
        assert_eq!((mistakes, old), (vec![], false));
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
        assert_eq!(read(&new), (s, vec![], false));
        // One with a look of its own is told of, and is no mistake.
        for other in ["skin = \"chalk\"", "layout = \"corners\"", "skin = 5"] {
            assert_eq!(read(other), (Settings::default(), vec![], true));
        }
    }

    #[test]
    fn the_old_switch_for_turning_keeps_its_meaning() {
        for (text, turns) in [("true", Turning::You), ("false", Turning::North), ("\"camera\"", Turning::Camera)] {
            let (s, mistakes, _) = read(&format!("[minimap]\nturns = {text}\n"));
            assert_eq!((s.turns, mistakes), (Some(turns), vec![]));
            assert_eq!(read(&s.write().unwrap()).0, s, "written in the new way");
        }
        // Who never touched it gets the new start.
        let mut b = Behaviour::default();
        read("[minimap]\nlocked = false\n").0.behave(&mut b);
        assert_eq!(b.turns, Turning::North);
    }

    #[test]
    fn mistakes_are_told() {
        for (text, says) in [
            ("[themes]\nminimap = \"moonlight\"", "such as \"paper/paper\""),
            ("[themes]\nfullmap = \"a/../b\"", "such as \"paper/paper\""),
            ("[buttons.\"paper\"]\nclock = 3", "such as \"paper/paper\""),
            ("[buttons.\"a/b\"]\nclock = true", "an angle from -360 to 360"),
            ("[buttons.\"a/b\"]\nclok = 3", "Did you mean \"clock\"?"),
            ("[buttons]\nclock = 3", "such as \"paper/paper\""),
            ("[shows]\nclock = 3", "true or false"),
            ("[compass]\non = 1", "true or false"),
            ("[compass]\nsize = 300", "size"),
            ("[game]\nhide-compass = 1", "true or false"),
            ("[minimap]\nturns = \"up\"", "north, you, camera"),
            ("[minimap]\nturns = 1", "north, you, camera"),
            ("[maps]\ncone-from = \"me\"", "camera, you"),
            ("[compass]\nheight = 300", "a number from 16 to 80"),
            ("[minimap]\nwidth = 300", "width"),
            ("[zoom]\nmin = 5\nmax = 3", "has to be smaller"),
            ("[zoom]\ncity = 100", "a number from 0.1 to 64"),
        ] {
            let (s, mistakes, _) = read(text);
            assert!(mistakes.len() == 1 && mistakes[0].says.contains(says), "{text}: {mistakes:?}");
            assert!(s == Settings::default() || !s.buttons.is_empty(), "{text}: {s:?}");
        }
    }

    #[test]
    fn a_name_of_a_folder_leads_nowhere_else() {
        for wrong in
            ["", "..", "a/b", "a\\b", "c:", "a b", "\u{e4}", "aaaaaaaaaaaaaaaaaaaaaaaaa", "a.toml", "Com1", "nul"]
        {
            assert_eq!(folder(wrong), None, "{wrong}");
            assert_eq!(Choice::read(&format!("a/{wrong}")), None, "{wrong}");
        }
        assert_eq!(Choice::read("A/b").map(|c| c.to_string()).as_deref(), Some("a/b"));
    }
}
