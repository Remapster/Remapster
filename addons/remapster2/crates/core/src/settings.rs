//! What a player changed: only what differs from the layout. One file is for all characters and one for each of them, and the
//! second goes over the first.
use crate::{
    places::{self, EDGES, Edge, FAR, NO_PINS, Place, Places, SHAPES, SIZES, Shape, Spot, Widget, ZONE_KINDS, ZOOMS},
    read::{Mistake, Reader, find, listed},
    state::{Chord, Layer, Layers, Name},
};
use std::fmt::Write;
use toml::de::DeValue;

#[derive(Clone, Debug, Default, PartialEq)]
pub struct Settings {
    pub skin: Option<Name>,
    pub layout: Option<Name>,
    /// `Some(None)`: no key.
    pub open: Option<Option<Chord>>,
    pub place: Option<(Edge, [f32; 2])>,
    pub size: Option<f32>,
    pub shape: Option<Shape>,
    pub turns: Option<bool>,
    pub locked: Option<bool>,
    pub over: Option<bool>,
    pub fades: Option<bool>,
    /// The old paper behind the maps.
    pub paper: Option<bool>,
    pub tracking_continuity: Option<bool>,
    /// Of the minimap and of the full map, as `ViewKind` counts them.
    pub layers: [Option<Layers>; 2],
    /// The minimap's, in the order of `ZoneKind`.
    pub zoom: [Option<f32>; 4],
    /// In the order of `Widget`: where it was moved to, and whether it was switched on or off.
    pub widgets: [Moved; Widget::ALL.len()],
    /// The names whose dots have a ring.
    pub watched: Option<Vec<Name>>,
}

#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Moved {
    pub at: Option<Place>,
    pub show: Option<bool>,
}

/// What there is without a choice.
pub const SKIN: &str = "paper";
pub const LAYOUT: &str = "default";

/// More names than anybody watches.
pub const WATCHED: usize = 50;

impl Settings {
    /// Puts these over a layout.
    pub fn apply(&self, places: &mut Places) {
        let over = |to: &mut bool, from: Option<bool>| *to = from.unwrap_or(*to);
        let m = &mut places.minimap;
        if let Some((corner, offset)) = self.place {
            (m.corner, m.offset) = (corner, offset);
        }
        m.size = self.size.unwrap_or(m.size);
        m.shape = self.shape.unwrap_or(m.shape);
        over(&mut m.turns, self.turns);
        over(&mut m.locked, self.locked);
        over(&mut m.over, self.over);
        over(&mut m.fades, self.fades);
        over(&mut places.paper, self.paper);
        over(&mut places.tracking_continuity, self.tracking_continuity);
        places.full.open = self.open.unwrap_or(places.full.open);
        let [minimap, full] = self.layers;
        places.layers.minimap = minimap.unwrap_or(places.layers.minimap);
        places.layers.full = full.unwrap_or(places.layers.full);
        for (start, own) in places.zoom.start.iter_mut().zip(self.zoom) {
            *start = own.unwrap_or(*start).clamp(places.zoom.min, places.zoom.max);
        }
        for (spot, own) in places.widgets.iter_mut().zip(self.widgets) {
            // One that the layout does not have stays away.
            if let Some(spot) = spot {
                if let Some(at) = own.at {
                    (spot.at, spot.shift) = (at, [0.0; 2]);
                }
                over(&mut spot.show, own.show);
            }
        }
    }

    /// Takes out what is as it would be anyway, so that a file can still change it. `under`: the settings that these go over, and
    /// `places`: the layout with those on it.
    pub fn thin_out(&mut self, under: &Self, places: &Places) {
        fn same<T: PartialEq>(own: &mut Option<T>, theirs: &T) {
            own.take_if(|own| own == theirs);
        }
        same(&mut self.skin, &under.skin.unwrap_or(Name::new(SKIN)));
        same(&mut self.layout, &under.layout.unwrap_or(Name::new(LAYOUT)));
        self.watched.take_if(|own| own[..] == *under.watched.as_deref().unwrap_or_default());
        let m = &places.minimap;
        same(&mut self.place, &(m.corner, m.offset));
        same(&mut self.size, &m.size);
        same(&mut self.shape, &m.shape);
        same(&mut self.turns, &m.turns);
        same(&mut self.locked, &m.locked);
        same(&mut self.over, &m.over);
        same(&mut self.fades, &m.fades);
        same(&mut self.paper, &places.paper);
        same(&mut self.tracking_continuity, &places.tracking_continuity);
        same(&mut self.open, &places.full.open);
        same(&mut self.layers[0], &places.layers.minimap);
        same(&mut self.layers[1], &places.layers.full);
        self.zoom.iter_mut().zip(&places.zoom.start).for_each(|(own, start)| same(own, start));
        for (own, spot) in self.widgets.iter_mut().zip(&places.widgets) {
            if let Some(Spot { at, shift, show }) = spot {
                own.at.take_if(|own| own == at && *shift == [0.0; 2]);
                same(&mut own.show, show);
            }
        }
    }

    /// These, and for what they do not say the others.
    pub fn over(&self, under: &Self) -> Self {
        let widget = |n: usize| {
            let (own, under) = (self.widgets[n], under.widgets[n]);
            Moved { at: own.at.or(under.at), show: own.show.or(under.show) }
        };
        Self {
            skin: self.skin.or(under.skin),
            layout: self.layout.or(under.layout),
            open: self.open.or(under.open),
            place: self.place.or(under.place),
            size: self.size.or(under.size),
            shape: self.shape.or(under.shape),
            turns: self.turns.or(under.turns),
            locked: self.locked.or(under.locked),
            over: self.over.or(under.over),
            fades: self.fades.or(under.fades),
            paper: self.paper.or(under.paper),
            tracking_continuity: self.tracking_continuity.or(under.tracking_continuity),
            layers: [0, 1].map(|n| self.layers[n].or(under.layers[n])),
            zoom: std::array::from_fn(|n| self.zoom[n].or(under.zoom[n])),
            widgets: std::array::from_fn(widget),
            watched: self.watched.clone().or_else(|| under.watched.clone()),
        }
    }

    /// Takes over what is right.
    pub fn read(&mut self, text: &str) -> Vec<Mistake> {
        fn some<T>(
            read: impl FnOnce(&DeValue) -> Result<T, String>,
        ) -> impl FnOnce(&DeValue) -> Result<Option<T>, String> {
            |value| read(value).map(Some)
        }
        fn flag(value: &DeValue) -> Result<bool, String> {
            value.as_bool().ok_or_else(|| "true or false, without quotes".into())
        }
        let mut r = Reader::new(text);
        r.top(|s| {
            for (key, to) in [("skin", &mut self.skin), ("layout", &mut self.layout)] {
                s.value(key, to, some(|v| v.as_str().and_then(folder).ok_or_else(|| NAME.into())));
            }
            s.value("open", &mut self.open, some(places::chord));
            s.value("watched", &mut self.watched, some(names));
            s.value("tracking_continuity", &mut self.tracking_continuity, some(flag));
        });
        r.section("minimap", |s| {
            let (mut corner, mut offset) = (self.place.map(|p| p.0), self.place.map(|p| p.1));
            let needs = || format!("one of these, in quotes: {}", listed(EDGES));
            s.value("corner", &mut corner, some(|v| v.as_str().and_then(|v| find(EDGES, v)).ok_or_else(needs)));
            let mut pair = offset.unwrap_or_default();
            s.pair("offset", -FAR..=FAR, &mut pair);
            if s.has("offset") {
                offset = Some(pair);
            }
            self.place = corner.zip(offset);
            let mut size = self.size.unwrap_or(260.0);
            s.number("size", SIZES, &mut size);
            if s.has("size") {
                self.size = Some(size);
            }
            let needs = || format!("one of these, in quotes: {}", listed(SHAPES));
            s.value("shape", &mut self.shape, some(|v| v.as_str().and_then(|v| find(SHAPES, v)).ok_or_else(needs)));
            s.value("turns", &mut self.turns, some(flag));
            s.value("locked", &mut self.locked, some(flag));
            s.value("over-menus", &mut self.over, some(flag));
            s.value("fades", &mut self.fades, some(flag));
        });
        r.section("maps", |s| s.value("paper", &mut self.paper, some(flag)));
        r.section("zoom", |s| {
            for ((name, _), to) in ZONE_KINDS.iter().zip(&mut self.zoom) {
                let mut number = to.unwrap_or(2.0);
                s.number(name, ZOOMS, &mut number);
                if s.has(name) {
                    *to = Some(number);
                }
            }
        });
        r.section("layers", |s| {
            for (key, to) in ["minimap", "full"].into_iter().zip(&mut self.layers) {
                let mut shown = to.unwrap_or_default();
                places::layers(s, key, &mut shown);
                if s.has(key) {
                    *to = Some(shown);
                }
            }
        });
        r.section("widgets", |s| {
            for ((name, _), to) in Widget::ALL.into_iter().zip(&mut self.widgets) {
                s.value(name, to, |value| {
                    let needs = || "{ at = 315, show = true }, or one of the two".to_string();
                    let table = value.as_table().ok_or_else(needs)?;
                    let mut moved = Moved::default();
                    for (key, value) in table.iter() {
                        match &**key.get_ref() {
                            "at" => moved.at = Some(places::place(value.get_ref()).ok_or_else(needs)?),
                            "show" => moved.show = Some(value.get_ref().as_bool().ok_or_else(needs)?),
                            _ => return Err(needs()),
                        }
                    }
                    Ok(moved)
                });
            }
        });
        r.end().0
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
        for (key, name) in [("skin", self.skin), ("layout", self.layout)] {
            name.into_iter().for_each(|n| put(format!("{key} = {}", quoted(&n.text()))));
        }
        self.open
            .into_iter()
            .for_each(|key| put(format!("open = \"{}\"", key.map_or(String::new(), |k| k.to_string()))));
        if let Some(watched) = &self.watched {
            let all: Vec<_> = watched.iter().map(|n| quoted(n.as_str())).filter(|n| n != "\"\"").collect();
            put(format!("watched = [{}]", all.join(", ")));
        }
        self.tracking_continuity.into_iter().for_each(|on| put(format!("tracking_continuity = {on}")));

        let mut lines = Vec::new();
        if let Some((corner, [x, y])) = self.place {
            lines.push(format!("corner = \"{}\"\noffset = [{x}, {y}]", corner.name()));
        }
        lines.extend(self.size.map(|size| format!("size = {size}")));
        lines.extend(self.shape.map(|shape| format!("shape = \"{}\"", SHAPES[shape as usize].0)));
        for (key, value) in
            [("turns", self.turns), ("locked", self.locked), ("over-menus", self.over), ("fades", self.fades)]
        {
            lines.extend(value.map(|value| format!("{key} = {value}")));
        }
        section(&mut out, "minimap", &mut lines);
        lines.extend(self.paper.map(|paper| format!("paper = {paper}")));
        section(&mut out, "maps", &mut lines);
        for ((name, _), zoom) in ZONE_KINDS.iter().zip(self.zoom) {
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
        for ((name, _), Moved { at, show }) in Widget::ALL.into_iter().zip(self.widgets) {
            let at = at.map(|at| match at {
                Place::Rim(angle) => format!("at = {angle}"),
                Place::Edge(edge) => format!("at = \"{}\"", edge.name()),
            });
            let all: Vec<_> = at.into_iter().chain(show.map(|show| format!("show = {show}"))).collect();
            if !all.is_empty() {
                lines.push(format!("{name} = {{ {} }}", all.join(", ")));
            }
        }
        section(&mut out, "widgets", &mut lines);
        Some(out)
    }
}

const HEAD: &str = "\
# What you changed in the game, over the layout. The addon writes this file, and an update never touches it.
# You can change it too; the game takes it over when you save. Without this file all is as in the layout again.
";

const NAME: &str = "the name of a skin's folder or of a layout's file in quotes, without .toml, such as \"paper\"";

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

    fn full() -> Settings {
        let mut s = Settings {
            skin: Some(Name::new("test-skin")),
            layout: Some(Name::new("round_2")),
            open: Some(Some(Chord { ctrl: true, alt: false, shift: true, key: Key::F(11) })),
            place: Some((Edge { x: -1, y: 1 }, [12.5, -3.0])),
            size: Some(312.0),
            shape: Some(Shape::Square),
            turns: Some(false),
            locked: Some(false),
            over: Some(true),
            fades: Some(true),
            paper: Some(false),
            tracking_continuity: Some(true),
            layers: [Some([Layer::Travel, Layer::Party].into_iter().collect()), Some(Layers::default())],
            zoom: [None, Some(5.656854), Some(0.71), None],
            widgets: Default::default(),
            watched: Some(vec![Name::new("Leaping Lizzy"), Name::new("a \"b\" \\ c")]),
        };
        s.widgets[1].at = Some(Place::Rim(72.5));
        s.widgets[8] = Moved { at: Some(Place::Edge(Edge { x: 0, y: -1 })), show: Some(true) };
        s
    }

    #[test]
    fn what_is_written_is_read_again() {
        for one in [full(), Settings { open: Some(None), watched: Some(vec![]), ..Default::default() }] {
            let text = one.write().unwrap();
            let mut again = Settings::default();
            assert_eq!(again.read(&text), [], "{text}");
            assert_eq!(again, one, "{text}");
        }
        assert_eq!(Settings::default().write(), None);
        // A name that is cut in the middle of a letter, and one that is no text.
        let watched = ["aaaaaaaaaaaaaaaaaaaaaaa\u{e4}", "\u{1}", "Lizzy"].map(Name::new).to_vec();
        let mut again = Settings::default();
        assert_eq!(again.read(&Settings { watched: Some(watched), ..Default::default() }.write().unwrap()), []);
        assert_eq!(again.watched.unwrap(), ["aaaaaaaaaaaaaaaaaaaaaaa", "Lizzy"].map(Name::new));
    }

    #[test]
    fn they_go_over_the_layout_and_each_other() {
        let mut places = Places::standard();
        full().apply(&mut places);
        assert_eq!((places.minimap.size, places.minimap.shape), (312.0, Shape::Square));
        assert_eq!(places.zoom.start, [2.0, 5.656854, 0.71, 2.0]);
        assert!(places.spot(Widget::Clock).is_some() && !places.minimap.turns);
        // Nothing is left when a player puts all back to what the layout has.
        let mut same = full();
        same.thin_out(&Settings::default(), &places);
        assert_eq!(
            same,
            Settings { skin: same.skin, layout: same.layout, watched: same.watched.clone(), ..Default::default() }
        );

        let shared = Settings { size: Some(100.0), fades: Some(true), ..Default::default() };
        let own = Settings { size: Some(200.0), ..Default::default() };
        assert_eq!(own.over(&shared), Settings { size: Some(200.0), fades: Some(true), ..Default::default() });
        assert_eq!(full().over(&shared), full());
    }

    #[test]
    fn a_name_of_a_folder_leads_nowhere_else() {
        for wrong in
            ["", "..", "a/b", "a\\b", "c:", "a b", "\u{e4}", "aaaaaaaaaaaaaaaaaaaaaaaaa", "a.toml", "Com1", "nul"]
        {
            assert_eq!(folder(wrong), None, "{wrong}");
            let mut s = Settings::default();
            let mistakes = s.read(&format!("skin = {}", quoted(wrong)));
            assert!(mistakes.len() == 1 && s.skin.is_none(), "{wrong}");
        }
    }
}
