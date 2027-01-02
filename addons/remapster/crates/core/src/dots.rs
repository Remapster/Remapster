//! Who is where: the dots of the characters that the game shows near the player, and their marks on the minimap's rim.
//!
//! The rule of this file: a watched name changes the look of a dot that shows without it, and nothing else. It never makes a
//! dot, moves one, keeps one, or puts anything on the rim. The same holds for the one that was tracked.
use crate::{
    draw::{WHITE, length},
    minimap::Layout,
    pack,
    settings::WATCHED,
    sheet::{Icon, Pictures},
    state::{Crowd, Group, Kind, Layer, Layers, Name, Snapshot, Someone, World},
    view::View,
    work::MapId,
};

/// Without a new list for this many seconds, nobody knows where anybody is.
const STALE: f32 = 1.0;
/// How long a dot takes to where the newest list has it, in seconds: as long as it took the list to come, within these.
const GLIDE: [f32; 2] = [0.05, 0.5];
/// Whoever is this many yalms from where they were did not walk there.
const JUMP: f32 = 25.0;
/// Farther above or below the player than this, in yalms, is another storey or a hill.
const HEIGHT: f32 = 6.0;
/// Whoever is in the air for this many lists, a second, did not just jump.
const IN_AIR: u8 = 5;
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
    /// The one that was tracked until its dot showed, or that was clicked in its place. It has the ring too, until it is gone.
    followed: Option<(u16, Name)>,
}

struct Dot {
    index: u16,
    name: Name,
    layer: Layer,
    look: Icon,
    /// The map that they are on, `None` while nobody knows.
    on: Option<MapId>,
    /// For so many lists that is an old floor, as the game sees none there.
    in_air: u8,
    from: World,
    to: World,
    watched: bool,
}

/// Somebody who shows, for the compass.
pub struct Seen {
    pub index: u16,
    pub name: Name,
    pub look: Icon,
    pub at: World,
    /// The one of a watched name, or of the one that was tracked.
    pub ring: bool,
}

/// The view that the dots are drawn in. Always of the map that the player is on: nobody shows on another floor.
pub struct Scene<'a> {
    pub view: &'a View,
    pub id: MapId,
    pub map: &'a pack::Map,
    pub layers: Layers,
    pub target: Option<u16>,
    /// How high up the player is.
    pub height: f32,
}

/// From the bottom to the top. `None` is the target, whoever that is. The pins lie between the two.
const OTHERS: &[Option<Icon>] = &[Some(Icon::Monster), Some(Icon::Npc), Some(Icon::Player)];
const OURS: &[Option<Icon>] = &[Some(Icon::Ally), Some(Icon::Pet), Some(Icon::Member), None];

impl Default for Dots {
    fn default() -> Self {
        let [all, old] = [(); 2].map(|_| Vec::with_capacity(ROOM));
        Self { number: None, zone: 0, age: 0.0, glide: GLIDE[0], all, old, watched: Vec::new(), followed: None }
    }
}

impl Dots {
    /// `map`: the one that somebody is on. `has`: whether there is such a map, `None` when nobody knows.
    pub fn take(&mut self, crowd: &Crowd, map: impl Fn(&Someone) -> Option<u8>, has: impl Fn(MapId) -> Option<bool>) {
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
            let (layer, look) = match (s.group, s.kind) {
                (Group::Party, _) => (Layer::Party, Icon::Member),
                (Group::Alliance, _) => (Layer::Party, Icon::Ally),
                (Group::Pet, _) => (Layer::Party, Icon::Pet),
                (Group::None, Kind::Player) => (Layer::Players, Icon::Player),
                (Group::None, Kind::Npc) => (Layer::Npcs, Icon::Npc),
                (Group::None, Kind::Monster) => (Layer::Monsters, Icon::Monster),
            };
            let before = old.map(|d| between(d.from, d.to, t));
            // Written so that nan jumps too.
            let near = |b: &World| {
                length(b.east - s.at.east, b.north - s.at.north) < JUMP && (b.height - s.at.height).abs() < JUMP
            };
            let walked = before.filter(near);
            // The game also says 0 when no floor is within reach, as during a jump. Without a map 0 it says nothing new.
            let (on, in_air) = match map(s).map(|map| MapId { zone: crowd.zone, map }) {
                Some(id) if id.map == 0 && has(id) == Some(false) => {
                    let old = old.filter(|d| walked.is_some() && d.in_air < IN_AIR);
                    old.map_or((None, IN_AIR), |d| (d.on, d.in_air + 1))
                }
                // Where nobody knows whether there is one, it is map 0 once it has been that for longer than a jump.
                Some(id) if id.map == 0 && has(id).is_none() => {
                    let old = old.filter(|d| walked.is_some() && d.in_air < 2 * IN_AIR);
                    let old = old.filter(|d| d.on.is_some_and(|on| on.map != 0));
                    old.map_or((Some(id), 0), |d| (d.on, d.in_air + 1))
                }
                // While there is a doubt about the floor of the own pet it is on the last one that it was on. It is always near the
                // player, and must not flicker.
                None if s.group == Group::Pet => (old.filter(|_| walked.is_some()).and_then(|d| d.on), 0),
                on => (on, 0),
            };
            let watched = self.watched.iter().any(|w| w.is(&s.name));
            Dot {
                index: s.index,
                name: s.name,
                layer,
                look,
                on,
                in_air,
                from: walked.unwrap_or(s.at),
                to: s.at,
                watched,
            }
        }));
        self.all.sort_unstable_by_key(|d| d.index);
        (self.number, self.zone) = (Some(crowd.number), crowd.zone);
        self.glide = self.age.clamp(GLIDE[0], GLIDE[1]);
        self.age = 0.0;
        self.followed = self.followed.filter(|(index, name)| self.find(*index, name).is_some());
    }

    fn find(&self, index: u16, name: &Name) -> Option<&Dot> {
        let dot = &self.all[self.all.binary_search_by_key(&index, |d| d.index).ok()?];
        (name.is_empty() || dot.name == *name).then_some(dot)
    }

    /// The dot of the one with this index shows in a view, so here is its name and its place on the screen. `name`: what they are
    /// called, if that is known, as the game uses an index again for somebody else.
    pub fn live(&self, s: &Scene, index: u16, name: &Name) -> Option<(Name, [f32; 2])> {
        let dot = self.find(index, name).filter(|d| d.on == Some(s.id) && s.layers.has(d.layer))?;
        let at = s.map.place(between(dot.from, dot.to, self.gone()))?;
        Some((dot.name, s.view.place(at)))
    }

    /// This one and nobody else of that name has the ring from now on, until its dot is gone.
    pub fn follow(&mut self, one: (u16, Name)) {
        self.followed = Some(one);
    }

    /// Only watched names have a ring from now on.
    pub fn unring(&mut self) {
        self.followed = None;
    }

    /// The one with this index gets the ring as in `follow`, or loses it.
    pub fn ring(&mut self, index: u16) {
        let one = self.find(index, &Name::default()).map(|d| (d.index, d.name));
        self.followed = one.filter(|one| self.followed != Some(*one));
    }

    /// Before each frame, `passed` seconds after the last one.
    pub fn advance(&mut self, passed: f32, now: &Snapshot) {
        self.age += passed;
        if !now.visible || now.zone != self.zone || self.age > STALE {
            self.number = None;
            self.all.clear();
            self.followed = None;
        }
    }

    /// An empty name is all of them.
    pub fn watch(&mut self, name: Name, on: bool) {
        self.watched.retain(|w| !w.is(&name) && !(name.is_empty() && !on));
        if on && !name.is_empty() && self.watched.len() < WATCHED {
            self.watched.push(name);
        }
        self.followed = self.followed.filter(|(_, own)| on || !(name.is_empty() || own.is(&name)));
        self.mark();
    }

    pub fn watched(&self) -> &[Name] {
        &self.watched
    }

    /// Watches these names and no others.
    pub fn watch_only(&mut self, names: &[Name]) {
        self.watched.clear();
        self.watched.extend(names);
        self.mark();
    }

    /// Finds out whose dot has the ring.
    fn mark(&mut self) {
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
        self.all.iter().filter(|d| d.on == Some(s.id) && s.layers.has(d.layer)).filter_map(move |d| {
            let at = between(d.from, d.to, t);
            Some((d, s.view.place(s.map.place(at)?), at.height))
        })
    }

    /// Everybody on a map, whatever its layers show.
    pub fn everybody(&self, on: MapId) -> impl Iterator<Item = Seen> {
        let t = self.gone();
        self.all.iter().filter(move |d| d.on == Some(on)).map(move |d| Seen {
            index: d.index,
            name: d.name,
            look: d.look,
            at: between(d.from, d.to, t),
            ring: self.has_ring(d),
        })
    }

    fn has_ring(&self, d: &Dot) -> bool {
        d.watched || self.followed == Some((d.index, d.name))
    }

    /// The one here that shows, if any: whoever is the nearest within this many pixels. Its name, whether that is watched, its
    /// place on the screen, and whether it lies over the pins.
    pub fn at(&self, s: &Scene, [x, y]: [f32; 2], within: f32) -> Option<(Name, bool, [f32; 2], bool)> {
        let all = self.shown(s).filter(|(d, ..)| !d.name.is_empty());
        let far = all.map(|(d, at, _)| (length(at[0] - x, at[1] - y), d, at)).filter(|(far, ..)| *far <= within);
        let ours = |d: &Dot| s.target == Some(d.index) || matches!(d.look, Icon::Ally | Icon::Pet | Icon::Member);
        far.min_by(|a, b| a.0.total_cmp(&b.0)).map(|(_, d, at)| (d.name, d.watched, at, ours(d)))
    }

    /// The party, the alliance, the own pet and the target if `ours`, else everybody else. `holds`: whether a dot whose middle is here shows.
    pub fn draw(&self, p: &mut Pictures, s: &Scene, ours: bool, holds: impl Fn([f32; 2]) -> bool) {
        if self.all.is_empty() {
            return;
        }
        let is_target = |d: &Dot| s.target == Some(d.index);
        for &look in if ours { OURS } else { OTHERS } {
            for (d, at, height) in self.shown(s) {
                let here = if is_target(d) { None } else { Some(d.look) };
                if here != look || !holds(at) {
                    continue;
                }
                for (icon, on) in [(Icon::Target, is_target(d)), (Icon::Watched, self.has_ring(d))] {
                    if on {
                        p.icon(icon, at, 0.0, WHITE);
                    }
                }
                p.icon(d.look, at, 0.0, WHITE);
                let up = height - s.height;
                if up.abs() > HEIGHT {
                    p.floor(up, p.size(d.look), at);
                }
            }
        }
    }

    /// The marks just inside the minimap's rim, for the party and the target when their dots would show but are farther away.
    /// `north`: where its marker is.
    pub fn draw_edges(&self, p: &mut Pictures, s: &Scene, layout: &Layout, dot: f32, north: Option<[f32; 2]>) {
        for (d, at, _) in self.shown(s) {
            let icon = match d.look {
                _ if s.target == Some(d.index) => Icon::EdgeTarget,
                Icon::Member => Icon::Edge,
                _ => continue,
            };
            if !layout.holds(at, dot / 2.0) {
                let [x, y] = [at[0] - s.view.middle[0], at[1] - s.view.middle[1]];
                let angle = x.atan2(-y);
                p.icon(icon, layout.edge_spot(angle, p.size(icon), north), angle, WHITE);
            }
        }
    }
}

pub fn between(from: World, to: World, t: f32) -> World {
    let mix = |a: f32, b: f32| a + (b - a) * t;
    World { east: mix(from.east, to.east), north: mix(from.north, to.north), height: mix(from.height, to.height) }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_jump_keeps_the_map_for_a_second_where_no_map_0_is() {
        let mut dots = Dots::default();
        let on = [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 7].into_iter().zip(1..).map(|(map, number)| {
            let who = vec![Someone { map: Some(map), ..Default::default() }];
            dots.take(&Crowd { number, zone: 20, who, fallen: vec![] }, |s| s.map, |id| Some(id.map != 0));
            dots.all[0].on.map(|id| id.map)
        });
        let [one, none] = [Some(1), None];
        assert_eq!(on.collect::<Vec<_>>(), [one, one, one, one, one, one, one, one, none, none, one, Some(7)]);
    }

    #[test]
    fn a_jump_keeps_the_map_where_nobody_knows_of_a_map_0() {
        let mut dots = Dots::default();
        let mut number = 0;
        let mut on = |map| {
            number += 1;
            let who = vec![Someone { map: Some(map), ..Default::default() }];
            dots.take(&Crowd { number, zone: 100, who, fallen: vec![] }, |s| s.map, |_| None);
            dots.all[0].on.map(|id| id.map)
        };
        assert_eq!([on(0), on(1)], [Some(0), Some(1)]);
        assert!((0..9).all(|_| on(0) == Some(1)), "a jump");
        assert_eq!([on(1), on(0)], [Some(1); 2]);
        assert_eq!((0..12).map(|_| on(0)).last(), Some(Some(0)), "really there");
        assert_eq!(on(0), Some(0));
    }
}
