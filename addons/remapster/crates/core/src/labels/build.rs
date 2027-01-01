//! What there is to write on a map: its names, exits and markers, and the pictures that they need.
use super::{EXIT_ART, Exit, ICONS, Item, Labels, Leader, Line, PORTAL_ART, Sizes, Start, Tip, faded};
use crate::{
    draw::{Argb, Rect},
    pack::{self, Index, MapData},
    paint::escaped,
    scale::Scale,
    sheet,
    state::{Action, Layer},
    theme::{Theme, Tint},
    widget::Widget,
    words::{Word, Words},
    work::{Art, ArtRequest, MapId},
};
use std::{cmp::Reverse, fmt::Write};

/// Pixels per map unit of a name's font size. A map that fits on the screen takes about as much, so there a name looks as on the
/// composed map.
pub(super) const TEXT: f32 = 1.8;

/// The composed map writes small names half see-through, which is too faint for a small text on a screen.
const FAINTEST: f32 = 0.75;

const DOT: f32 = 1.8;

/// How the id of the number at a sign begins, as `mg compose` writes it: `sign.exit.zone_line:z1p0.number`.
const SIGN: &str = "sign.";

/// About the room for what is drawn in the window of the full map.
const OPENING: [f32; 2] = [1490.0, 820.0];
const CLOSEST_OPENING: f32 = 4.0;

impl Labels {
    pub fn new(map: MapId, data: &MapData, index: &Index, of: Scale, theme: &Theme, words: &Words) -> Self {
        let scale = of.ui();
        let sizes = theme.names.size;
        let [plate, icon] =
            [sizes.plate, sizes.icons * theme.markers.size.scale].map(|size| (size * scale).round().max(1.0));
        let sides = [4.0 * scale.round().max(1.0), plate, icon, icon];
        let art = ICONS.iter().zip(sides).map(|(name, size)| Art::Icon {
            name: (*name).into(),
            size: size as u32,
            on_map: true,
        });
        let [left, top, right, bottom] =
            index.zones.get(&map.zone).and_then(|z| z.maps.get(&map.map)?.drawn).unwrap_or(pack::SHEET);
        let fits = (OPENING[0] / (right - left)).min(OPENING[1] / (bottom - top));
        let opening = fits.clamp(1.0, CLOSEST_OPENING) * of.screen;
        let (items, line) = (Vec::new(), Rect::default());
        let (layers, walls) = (Layer::ALL.into_iter().collect(), data.walls.clone());
        let mut new = Self {
            placed: 0,
            scale: of,
            look: Sizes { sizes, pad: theme.names.pad, tip: theme.text.size.icons },
            markers: theme.markers.clone(),
            tips: theme.style(theme.text.size.weight, Tint::OnInk),
            on_ink: theme.map_fill(Tint::OnInk),
            leader: theme.colour(Tint::Name).premultiplied(),
            font: Some(&theme.names.font).filter(|f| !f.is_empty()).map(|f| escaped(f)),
            opening,
            art: art.collect(),
            items,
            layers,
            version: 0,
            walls,
            line,
        };

        // In the order in which they are dealt with: a tie stays with the one that comes first in the file. An exit without a
        // name comes after those that have one and after the home points, then a marker of a way to travel; the shops come last.
        let exit_of = |id: &str| data.exits.iter().find(|e| e.label.as_deref() == Some(id));
        let mut labels: Vec<_> = data.labels.iter().filter(|l| !l.lines.is_empty()).collect();
        labels.sort_by_key(|l| (Reverse(exit_of(&l.id).is_some()), Reverse(l.priority)));
        let named = labels.iter().take_while(|l| exit_of(&l.id).is_some()).count();
        // Their texts come after all names, as those matter more when the sheet is full.
        let mut tips = Vec::new();
        for label in &labels[..named] {
            let leader = data.leaders.iter().find(|l| l.label == label.id);
            let e = exit_of(&label.id).expect("it is one of these");
            // It is only a number, where many ways lead into one zone. A box on the map has the zone's name.
            if label.id.starts_with(SIGN) {
                tips.push((new.items.len(), leads_to(map, index, e, words)));
            }
            new.label(label, leader, Some((exit(index, e), e)));
        }
        let bare = data.exits.iter().filter(|e| !labels.iter().any(|l| e.label.as_ref() == Some(&l.id)));
        // Players look for the home points more than for anything beside them.
        let is_home = |m: &pack::Marker| m.kind.starts_with("homepoint");
        let markers = |new: &mut Self, tips: &mut Vec<_>, layer, home| {
            let all = data.markers.iter().filter_map(|m| Some((m, index.kinds.get(&m.kind)?)));
            for (m, kind) in all.filter(|(m, kind)| Layer::from(kind.layer) == layer && is_home(m) == home) {
                tips.push((new.items.len(), kind.name.clone()));
                let (icon, stands) = (new.marker(&kind.icon), Some(kind.anchor));
                new.items.push(Item { icon, stands, layer: Some(layer), ..Item::new([m.x, m.y]) });
            }
        };
        markers(&mut new, &mut tips, Layer::Travel, true);
        for e in bare {
            let own = e.kind.as_ref().and_then(|k| index.kinds.get(k));
            let icon = own.map_or(if e.walks() { EXIT_ART } else { PORTAL_ART }, |kind| new.marker(&kind.icon));
            let stands = own.map(|kind| kind.anchor);
            tips.push((new.items.len(), leads_to(map, index, e, words)));
            let exit = Some(exit(index, e));
            new.items.push(Item { exit, icon, stands, layer: Some(Layer::Travel), ..Item::new([e.x, e.y]) });
        }
        markers(&mut new, &mut tips, Layer::Travel, false);
        for label in &labels[named..] {
            new.label(label, data.leaders.iter().find(|l| l.label == label.id), None);
        }
        markers(&mut new, &mut tips, Layer::Shops, false);
        for (item, text) in tips {
            let text = new.picture(Art::Text { text, size: new.look.tip * scale, style: new.tips.clone() });
            new.items[item].tip = Some(Tip { text, covers: Rect::default(), sprites: Vec::new() });
        }
        new
    }

    /// The number of a picture, which many can share.
    fn picture(&mut self, art: Art) -> usize {
        self.art.iter().position(|a| *a == art).unwrap_or_else(|| {
            self.art.push(art);
            self.art.len() - 1
        })
    }

    fn marker(&mut self, name: &str) -> usize {
        self.picture(sheet::marker(name, self.look.sizes.icons, self.scale, &self.markers))
    }

    /// `exit`: with what the pack has of it.
    fn label(&mut self, label: &pack::Label, leader: Option<&pack::Leader>, exit: Option<(Exit, &pack::Exit)>) {
        // Pixels per map unit for everything that belongs to the text.
        let k = TEXT * self.scale.ui();
        let size = |text: Option<&String>| text?.trim().trim_end_matches("px").parse::<f32>().ok();
        let own = size(label.style.get("font-size")).unwrap_or(9.0);
        let (first, last) = (&label.lines[0], &label.lines[label.lines.len() - 1]);
        // Small letters are about 0.45 of the size high.
        let middle = [first.x, (first.y + last.y) / 2.0 - own * 0.225];
        let leader = leader.filter(|l| l.points.len() > 1);
        let hangs = leader.map_or(middle, |l| l.points[l.points.len() - 1]);
        // The map has the arrow, which grows with it. So the name comes in to the tip, and not to the exit behind it.
        let arrow = exit.as_ref().filter(|_| leader.is_none()).and_then(|(_, e)| e.arrow);
        let place = exit.as_ref().map(|(_, e)| arrow.map_or([e.x, e.y], |[_, tip]| tip));
        let mut item = Item::new(leader.map(|l| l.points[0]).or(place).unwrap_or(middle));
        if let Some((_, e)) = exit.as_ref().filter(|_| arrow.is_some()) {
            (item.place, item.arrow) = ([e.x, e.y], arrow);
        }
        item.away = [hangs[0] - item.of[0], hangs[1] - item.of[1]];
        item.anchor = match label.anchor.as_str() {
            "start" => 0.0,
            "end" => 1.0,
            _ => 0.5,
        };
        item.turned = label.rotate.to_radians();
        let mut font = attributes(label, &["font-weight", "font-style", "letter-spacing"]);
        match &self.font {
            Some(own) => font += &format!(" font-family=\"{own}\""),
            None => font += &attributes(label, &["font-family"]),
        }
        let name = [Tint::NameWater, Tint::WayOut, Tint::WayHome].map(Tint::name);
        let name = name.into_iter().find(|n| *n == label.colour.replace('_', "-")).unwrap_or(Tint::Name.name());
        // Between them in either order, as each has its own line in the file.
        let (smallest, largest) = (self.look.sizes.smallest, self.look.sizes.largest.max(self.look.sizes.smallest));
        for line in &label.lines {
            let size = size(line.font_size.as_ref()).unwrap_or(own) * TEXT;
            let size = if size.is_finite() { size.clamp(smallest, largest) } else { smallest } * self.scale.ui();
            let mut text = |style| {
                self.art.push(Art::Text { text: line.text.clone(), size, style });
                self.art.len() - 1
            };
            let (text, glow) = if exit.is_some() {
                (text(format!("{}{font}", self.on_ink)), None)
            } else {
                let opacity = label
                    .style
                    .get("fill-opacity")
                    .and_then(|v| v.parse().ok())
                    .filter(|v: &f32| v.is_finite())
                    .unwrap_or(1.0);
                let opacity = (opacity * label.opacity).clamp(FAINTEST, 1.0);
                let width = 2.0 * self.look.sizes.glow * self.scale.ui();
                let glow = format!(
                    "class=\"fill-paper stroke-paper\" stroke-width=\"{width}\" stroke-linejoin=\"round\"{font}"
                );
                (text(format!("class=\"fill-{name}\"{font} opacity=\"{opacity}\"")), Some(text(glow)))
            };
            let at = [line.x - hangs[0], line.y - hangs[1]].map(|v| v * k);
            item.lines.push(Line { text, glow, size, at });
        }
        item.leader = leader.map(|l| Leader::new(l, self.scale.ui(), self.look.sizes.line, self.leader));
        item.exit = exit.map(|e| e.0);
        self.items.push(item);
    }

    /// The pictures of all texts, and of what lies under and beside them. `version` 0 is given for no labels. The names come in
    /// the order of their importance, so when there are more than the sheet can hold, the least important ones are missing.
    pub fn request(&self, version: u32, widget: Widget, css: &str, map_css: &str) -> ArtRequest {
        let [css, map_css] = [css, map_css].map(String::from);
        ArtRequest { version, widget, css, map_css, items: self.art.clone(), ..Default::default() }
    }
}

impl Leader {
    fn new(leader: &pack::Leader, scale: f32, thinnest: f32, color: Argb) -> Self {
        let color = |opacity| faded(color, opacity);
        let from_place = |p: &[f32; 2]| [0, 1].map(|i| p[i] - leader.points[0][i]);
        let start = leader.start.as_ref().map(|s| {
            let shape = s
                .points
                .as_ref()
                .map(|points| Start::Shape(points.iter().map(|p| from_place(p).map(|v| v * TEXT * scale)).collect()));
            (shape.unwrap_or(Start::Dot(DOT.max(s.r.unwrap_or(0.0) * TEXT) * scale)), color(s.opacity))
        });
        let half = (leader.width * TEXT).max(thinnest) / 2.0 * scale;
        let points = leader.points.iter().map(from_place).collect();
        Self { points, half, color: color(leader.opacity), start }
    }
}

/// The label's own look for its text, as SVG attributes.
fn attributes(label: &pack::Label, names: &[&str]) -> String {
    let mut out = String::new();
    for name in names {
        if let Some(value) = label.style.get(*name) {
            let _ = write!(out, " {name}=\"{}\"", escaped(value));
        }
    }
    out
}

fn exit(index: &Index, e: &pack::Exit) -> Exit {
    let maps = index.zones.get(&e.zone).map(|z| &z.maps);
    let known = maps.is_some_and(|maps| e.map.is_none_or(|m| maps.contains_key(&m)));
    let does = e.map.map_or(Action::GoZone(e.zone), |map| Action::Go(MapId { zone: e.zone, map }));
    Exit { does, known }
}

/// Another map of the same zone by the map's name, all else by the zone's.
pub(super) fn leads_to(from: MapId, index: &Index, e: &pack::Exit, words: &Words) -> String {
    if let Some(map) = e.map.filter(|_| e.zone == from.zone) {
        if map == from.map {
            return words.get(Word::HereToo).into();
        }
        // The game's number of one that is not drawn yet could be the number of another one here.
        let name = index.map_name(MapId { zone: e.zone, map }, words.get(Word::Map));
        return name.unwrap_or_else(|| words.get(Word::NoMap).into());
    }
    index.names.get(&e.zone).cloned().unwrap_or_else(|| format!("{} {}", words.get(Word::Zone), e.zone))
}
