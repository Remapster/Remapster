//! Who is where: the dots of the characters that the game shows near the player, and their marks on the minimap's rim.
//!
//! The rule of this file: a watched name changes the look of a dot that shows without it, and nothing else. It never makes a
//! dot, moves one, keeps one, or puts anything on the rim.
use crate::{
    draw::WHITE,
    layout::Layout,
    pack,
    sheet::{EDGE, Icon, Pictures},
    state::{Crowd, Group, Kind, Layer, Layers, Name, Snapshot, World},
    view::View,
    work::MapId,
    zones::Floor,
};

/// Without a new list for this many seconds, nobody knows where anybody is.
const STALE: f32 = 1.0;
/// How long a dot takes to where the newest list has it, in seconds: as long as it took the list to come, within these.
const GLIDE: [f32; 2] = [0.05, 0.5];
/// Whoever is this many yalms from where they were did not walk there.
const JUMP: f32 = 25.0;
/// Farther above or below the player than this, in yalms, is another storey or a hill.
const HEIGHT: f32 = 6.0;
/// More than are ever near a player, so that a list takes no memory in the middle of the game.
const ROOM: usize = 1024;

pub struct Dots {
    /// Of the newest list; `None` when there is none that counts.
    number: Option<u32>,
    zone: u16,
    /// Seconds since it came, and how long its dots glide.
    age: f32,
    glide: f32,
    /// In the order of their index.
    all: Vec<Dot>,
    /// Those of the list before, only while a new one is taken in.
    old: Vec<Dot>,
    watched: Vec<Name>,
}

struct Dot {
    index: u16,
    name: Name,
    layer: Layer,
    look: Icon,
    floor: Floor,
    from: World,
    to: World,
    watched: bool,
}

/// The view that the dots are drawn in.
pub struct Scene<'a> {
    pub view: &'a View,
    pub id: MapId,
    pub map: &'a pack::Map,
    pub layers: Layers,
    pub target: Option<u16>,
    /// How high up the player is, on their own map only: there it says whether somebody is above them.
    pub height: Option<f32>,
}

/// From the bottom to the top.
const ORDER: [Icon; 5] = [Icon::Monster, Icon::Npc, Icon::Player, Icon::Ally, Icon::Member];

impl Default for Dots {
    fn default() -> Self {
        let [all, old] = [(); 2].map(|_| Vec::with_capacity(ROOM));
        Self { number: None, zone: 0, age: 0.0, glide: GLIDE[0], all, old, watched: Vec::new() }
    }
}

impl Dots {
    /// `in_index`: whether there is such a map.
    pub fn take(&mut self, crowd: &Crowd, in_index: impl Fn(MapId) -> bool) {
        if self.number == Some(crowd.number) {
            return;
        }
        std::mem::swap(&mut self.all, &mut self.old);
        self.all.clear();
        if self.number.is_none() || self.zone != crowd.zone || self.age > STALE {
            self.old.clear();
        }
        // The characters of a list may be anywhere in the glide of the one before.
        let t = self.gone();
        self.all.extend(crowd.who.iter().map(|s| {
            let old = self.old.binary_search_by_key(&s.index, |d| d.index).ok().map(|n| &self.old[n]);
            // The game uses an index again for somebody else.
            let old = old.filter(|d| d.name == s.name);
            // The first floor that anybody knows of them counts at once.
            let mut floor = old.map(|d| d.floor).filter(|f| f.id().is_some()).unwrap_or_default();
            floor.see(crowd.number, crowd.zone, s.map, &in_index);
            let (layer, look) = match (s.group, s.kind) {
                (Group::Party, _) => (Layer::Party, Icon::Member),
                (Group::Alliance, _) => (Layer::Party, Icon::Ally),
                (Group::None, Kind::Player) => (Layer::Players, Icon::Player),
                (Group::None, Kind::Npc) => (Layer::Npcs, Icon::Npc),
                (Group::None, Kind::Monster) => (Layer::Monsters, Icon::Monster),
            };
            let before = old.map(|d| between(d.from, d.to, t));
            // Written so that nan jumps too.
            let walked = before.filter(|b| (b.east - s.at.east).hypot(b.north - s.at.north) < JUMP);
            let watched = self.watched.iter().any(|w| w.is(&s.name));
            Dot { index: s.index, name: s.name, layer, look, floor, from: walked.unwrap_or(s.at), to: s.at, watched }
        }));
        self.all.sort_unstable_by_key(|d| d.index);
        (self.number, self.zone) = (Some(crowd.number), crowd.zone);
        self.glide = self.age.clamp(GLIDE[0], GLIDE[1]);
        self.age = 0.0;
    }

    /// Before each frame, `passed` seconds after the last one.
    pub fn after(&mut self, passed: f32, now: &Snapshot) {
        self.age += passed;
        if !now.visible || now.zone != self.zone || self.age > STALE {
            self.number = None;
            self.all.clear();
        }
    }

    /// An empty name is all of them.
    pub fn watch(&mut self, name: Name, on: bool) {
        self.watched.retain(|w| !w.is(&name) && !(name.is_empty() && !on));
        if on && !name.is_empty() {
            self.watched.push(name);
        }
        for dot in &mut self.all {
            dot.watched = self.watched.iter().any(|w| w.is(&dot.name));
        }
    }

    /// How much of the glide is over, 0 to 1.
    fn gone(&self) -> f32 {
        (self.age / self.glide).min(1.0)
    }

    /// Everybody who shows in a view, the target last, with their place on the screen: those on its map whose layer is on.
    fn shown<'a>(&'a self, s: &'a Scene) -> impl Iterator<Item = (&'a Dot, [f32; 2], f32)> {
        let t = self.gone();
        self.all.iter().filter(|d| d.floor.id() == Some(s.id) && s.layers.has(d.layer)).filter_map(move |d| {
            let at = between(d.from, d.to, t);
            Some((d, s.view.place(s.map.place(at)?), at.height))
        })
    }

    /// `holds`: whether a dot whose middle is here shows.
    pub fn draw(&self, p: &mut Pictures, s: &Scene, holds: impl Fn([f32; 2]) -> bool) {
        if self.all.is_empty() {
            return;
        }
        let is_target = |d: &Dot| s.target == Some(d.index);
        for look in ORDER.map(Some).into_iter().chain([None]) {
            for (d, at, height) in self.shown(s) {
                let here = if is_target(d) { None } else { Some(d.look) };
                if here != look || !holds(at) {
                    continue;
                }
                for (icon, on) in [(Icon::Target, is_target(d)), (Icon::Watched, d.watched)] {
                    if on {
                        p.icon(icon, at, 0.0, WHITE);
                    }
                }
                p.icon(d.look, at, 0.0, WHITE);
                let up = s.height.map_or(0.0, |h| height - h);
                if up.abs() > HEIGHT {
                    let icon = if up > 0.0 { Icon::Above } else { Icon::Below };
                    let [dot, arrow] = [p.size(d.look), p.size(icon)];
                    p.icon(icon, [at[0] + (dot + arrow) / 2.0, at[1] - up.signum() * dot / 4.0], 0.0, WHITE);
                }
            }
        }
    }

    /// The marks just inside the minimap's rim, for the party and the target when their dots would show but are farther away.
    /// `north`: where its marker is.
    pub fn draw_edges(&self, p: &mut Pictures, s: &Scene, layout: &Layout, dot: f32, north: [f32; 2]) {
        for (d, at, _) in self.shown(s) {
            let icon = match d.look {
                _ if s.target == Some(d.index) => Icon::EdgeTarget,
                Icon::Member => Icon::Edge,
                _ => continue,
            };
            if !layout.holds(at, dot / 2.0) {
                let [x, y] = [at[0] - s.view.middle[0], at[1] - s.view.middle[1]];
                let angle = x.atan2(-y);
                p.icon(icon, layout.edge_spot(angle, dot * EDGE, north), angle, WHITE);
            }
        }
    }
}

fn between(from: World, to: World, t: f32) -> World {
    let mix = |a: f32, b: f32| a + (b - a) * t;
    World { east: mix(from.east, to.east), north: mix(from.north, to.north), height: mix(from.height, to.height) }
}
