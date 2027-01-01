//! The game's widescan and tracking on the map: the button, the circle of the last scan, whom it found, and the one that is
//! tracked.
//!
//! The rule of this file: nothing goes to the server but what `scan`, `click` and `arrive` put into `orders`. The first two are
//! clicks of the player. The third ends tracking, once, and only with the setting `tracking_continuity`.
//!
//! What anybody sends comes back as `Packet::Sent`, so a scan and tracking that began in the game's own menu are the same here.
use crate::{
    dots::{Dots, Scene, between},
    draw::{Argb, Rect, WHITE, length},
    input::{Area, Button},
    minimap::Layout,
    packets::{Found, Order, Packet},
    sheet::{Icon, Pictures, faint},
    state::{Action, Kind, Layer, Name, World},
    work::MapId,
};
use std::{collections::VecDeque, f32::consts::TAU};

/// Seconds from one scan to the next, whoever made the first.
pub const REST: f64 = 10.0;
/// How long a scan shows, in seconds: all of it at first, and then less and less.
const WHOLE: f64 = 10.0;
const GONE: f64 = 60.0;
/// What we sent comes back at once, or not at all.
const ECHO: f64 = 5.0;
/// How long the tracked one takes to where the newest packet has it, in seconds: as long as that took to come, within these.
const GLIDE: [f64; 2] = [0.05, 1.0];
/// Whoever is this many yalms from where they were did not walk there.
const JUMP: f32 = 40.0;
/// Farther above or below the player than this, in yalms, is another storey or a hill.
const HEIGHT: f32 = 6.0;
/// How strong the ground of the circle is, by its line.
const GROUND: f32 = 0.13;

/// The game's numbers of two jobs.
const BEASTMASTER: u8 = 9;
const RANGER: u8 = 11;
/// How far everybody scans, in yalms, at any level. In the notes of 10 December 2013 Square Enix gave all jobs what a Ranger has at
/// first (https://forum.square-enix.com/ffxi/threads/38764, the fifth post); https://wiki.ffo.jp/html/2869.html has the number.
const EVERYBODY: f32 = 150.0;
/// Farther for a job from a level on, from the same page and https://www.bg-wiki.com/ffxi/Wide_Scan. The farthest that the main or
/// the sub job reaches counts; they do not add up. Another source is another row.
const RANGES: [(u8, u8, f32); 6] = [
    (BEASTMASTER, 60, 200.0),
    (BEASTMASTER, 80, 250.0),
    (RANGER, 20, 200.0),
    (RANGER, 40, 250.0),
    (RANGER, 60, 300.0),
    (RANGER, 80, 350.0),
];

/// A job by the game's number, and its level as it is now, also when that is held down.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Job {
    pub number: u8,
    pub level: u8,
}

/// How far somebody with this main and this sub job scans, in yalms.
pub fn range(jobs: [Job; 2]) -> f32 {
    let reached = |(of, from, _): &&(u8, u8, f32)| jobs.iter().any(|job| job.number == *of && job.level >= *from);
    RANGES.iter().filter(reached).map(|(.., far)| *far).fold(EVERYBODY, f32::max)
}

/// A packet, and how things were at that moment.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Heard {
    pub packet: Packet,
    pub zone: u16,
    pub at: World,
    /// The main and the sub job. Only for a scan that is sent.
    pub jobs: [Job; 2],
}

/// What the button of the full map does now.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub enum Ready {
    Yes,
    /// How many seconds are left.
    Rests(f32),
    /// The game allows no widescan here.
    #[default]
    No,
}

#[derive(Default)]
pub struct Scan {
    /// The button works again at this time.
    rests: f64,
    last: Option<Round>,
    /// In the order in which they came. Until the next scan or zone, also when they do not show any more.
    found: Vec<Found>,
    /// Where they are.
    zone: u16,
    track: Option<Track>,
    /// Tracking of this one has ended, whatever is still on its way from the server.
    ended: Option<u16>,
    orders: VecDeque<Order>,
    /// What we sent and have not heard of since, with the time when we stop waiting for it.
    echoes: Vec<(Order, f64)>,
    /// Somebody new has no name yet.
    nameless: bool,
}

/// The last scan, whoever made it.
struct Round {
    at: World,
    /// Where it was made. Nobody knows more of the height of those that it found.
    map: MapId,
    /// By the jobs, or as far as the farthest whom it has found.
    range: f32,
    began: f64,
    /// Its list has begun, and not ended.
    listing: bool,
    /// Its list has begun. What comes before that is of an older scan.
    listed: bool,
}

struct Track {
    index: u16,
    level: u8,
    name: Name,
    kind: Kind,
    from: World,
    to: World,
    /// The time of the last packet, and how long the way from there takes.
    since: f64,
    glide: f64,
    /// Its height is not known before the first packet.
    exact: bool,
}

impl Track {
    fn at(&self, clock: f64) -> World {
        between(self.from, self.to, (((clock - self.since) / self.glide) as f32).clamp(0.0, 1.0))
    }
}

/// The one under the mouse.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Tip {
    pub at: [f32; 2],
    pub name: Name,
    pub level: u8,
}

/// The one that is tracked, for the compass.
pub struct Tracked {
    pub index: u16,
    pub level: u8,
    pub name: Name,
    pub kind: Kind,
    /// Not a number while nobody knows.
    pub at: World,
    /// The height is known too.
    pub exact: bool,
}

/// What a view says about what is drawn in it.
pub struct Sight<'a> {
    pub scene: &'a Scene<'a>,
    pub dots: &'a Dots,
    pub clock: f64,
    /// Half of a dot.
    pub half: f32,
    /// The player is on this map, so dots show.
    pub here: bool,
    /// Tracking ends in sight, so it does not begin there either.
    pub ends: bool,
}

impl Scan {
    // ---- What the player does ----

    /// The button, if it does not rest.
    pub fn scan(&mut self, clock: f64) {
        if self.ready(clock, true) == Ready::Yes {
            self.rests = clock + REST;
            self.order(clock, Order::Scan);
        }
    }

    /// A click on somebody whom a scan has found, or who is tracked.
    pub fn click(&mut self, clock: f64, index: u16) {
        if self.track.as_ref().is_some_and(|t| t.index == index) {
            self.stop();
            self.order(clock, Order::Stop);
        } else if self.found.iter().any(|f| f.index == index) {
            self.follow(clock, index);
            self.order(clock, Order::Track(index));
        }
    }

    /// The live dot of the tracked one shows, and the player wants tracking to end there.
    pub fn arrive(&mut self, clock: f64) {
        if self.track.is_some() {
            self.stop();
            self.order(clock, Order::Stop);
        }
    }

    /// The button rests as if somebody had scanned this many seconds ago.
    pub fn rest(&mut self, clock: f64, ago: f64) {
        self.rests = clock + REST - ago;
    }

    fn order(&mut self, clock: f64, order: Order) {
        self.orders.push_back(order);
        self.echoes.push((order, clock + ECHO));
    }

    /// The next one that has to go to the server.
    pub fn next_order(&mut self) -> Option<Order> {
        self.orders.pop_front()
    }

    // ---- What the game does ----

    /// `map`: the one that the player is on.
    pub fn hear(&mut self, clock: f64, heard: &Heard, map: Option<MapId>) {
        match heard.packet {
            Packet::Sent(order) => {
                self.echoes.retain(|(_, until)| *until > clock);
                let ours = self.echoes.iter().position(|(o, _)| *o == order).map(|n| self.echoes.remove(n));
                match order {
                    Order::Scan => {
                        self.rests = clock + REST;
                        self.found.clear();
                        self.zone = heard.zone;
                        let began = |map| Round {
                            at: heard.at,
                            map,
                            range: range(heard.jobs),
                            began: clock,
                            listing: false,
                            listed: false,
                        };
                        self.last = map.filter(|m| m.zone == heard.zone).map(began);
                    }
                    // For our own ones all is done.
                    _ if ours.is_some() => {}
                    Order::Track(index) if self.track.as_ref().is_some_and(|t| t.index == index) => {}
                    Order::Track(index) => self.follow(clock, index),
                    Order::Stop => self.stop(),
                }
            }
            Packet::List(begins) => {
                if let Some(last) = &mut self.last {
                    (last.listing, last.listed) = (begins && !last.listed, last.listed || begins);
                }
            }
            Packet::Found(one) => {
                if let Some(last) = self.last.as_mut().filter(|l| l.listing) {
                    // It has reached at least that far, whatever the table says. In Norg one was found at 153.5 yalms.
                    last.range = last.range.max(length(one.away[0], one.away[1]));
                    self.found.retain(|f| f.index != one.index);
                    self.found.push(one);
                    self.nameless = true;
                }
            }
            Packet::At { index, at } => {
                // It has begun before the addon was there.
                if self.track.is_none() && self.ended != Some(index) {
                    self.follow(clock, index);
                }
                if let Some(track) = self.track.as_mut().filter(|t| t.index == index) {
                    let now = track.at(clock);
                    let walked = track.exact && length(now.east - at.east, now.north - at.north) < JUMP;
                    track.from = if walked { now } else { at };
                    (track.to, track.exact) = (at, true);
                    track.glide = (clock - track.since).clamp(GLIDE[0], GLIDE[1]);
                    track.since = clock;
                }
            }
            Packet::Lost(index) => self.track = self.track.take().filter(|t| t.index != index),
            Packet::Zone => self.leave(),
        }
    }

    /// The player is not in that zone any more. The button still rests.
    fn leave(&mut self) {
        (self.last, self.track, self.ended, self.nameless) = (None, None, None, false);
        self.found.clear();
        self.orders.clear();
        self.echoes.clear();
    }

    fn stop(&mut self) {
        self.ended = self.track.take().map(|t| t.index).or(self.ended);
    }

    fn follow(&mut self, clock: f64, index: u16) {
        self.ended = None;
        let found = self.found.iter().find(|f| f.index == index).copied();
        // Of somebody whom no scan has found we only know the name. It is most likely a monster.
        let one = found.unwrap_or(Found { index, kind: Kind::Monster, ..Default::default() });
        let at = found.zip(self.last.as_ref()).map(|(f, last)| place(last, &f)).unwrap_or(World {
            // Nowhere, until a packet says more.
            east: f32::NAN,
            ..Default::default()
        });
        self.nameless |= one.name.is_empty();
        self.track = Some(Track {
            index,
            level: one.level,
            name: one.name,
            kind: one.kind,
            from: at,
            to: at,
            since: clock,
            glide: GLIDE[0],
            exact: false,
        });
    }

    /// Before each frame, with the zone that the player is in, if any.
    pub fn advance(&mut self, clock: f64, zone: Option<u16>) {
        if (self.last.is_some() || !self.found.is_empty()) && zone.is_some_and(|zone| zone != self.zone) {
            self.leave();
        }
        if self.last.is_some() && self.strength(clock) <= 0.0 {
            // Those whom it has found stay known: their live dots can still be clicked. Without a name it could be anybody by now.
            self.last = None;
            self.found.retain(|f| !f.name.is_empty());
        }
    }

    /// Looks up the names that the packets do not have. `name`: what the game itself calls the one with this index.
    pub fn name(&mut self, name: impl Fn(u16) -> Option<Name>) {
        if !std::mem::take(&mut self.nameless) {
            return;
        }
        let found = self.found.iter_mut().map(|f| (f.index, &mut f.name));
        for (index, to) in found.chain(self.track.iter_mut().map(|t| (t.index, &mut t.name))) {
            if to.is_empty() {
                *to = name(index).unwrap_or_default();
            }
        }
    }

    // ---- What there is to see ----

    pub fn ready(&self, clock: f64, allowed: bool) -> Ready {
        let left = (self.rests - clock).min(REST);
        match allowed {
            false => Ready::No,
            _ if left > 0.0 => Ready::Rests(left as f32),
            _ => Ready::Yes,
        }
    }

    /// How much of the last scan is left to see.
    fn strength(&self, clock: f64) -> f32 {
        let began = self.last.as_ref().map_or(f64::MIN, |l| l.began);
        ((GONE - (clock - began)) / (GONE - WHOLE)).clamp(0.0, 1.0) as f32
    }

    /// How far the last scan reached, where it was made. `mask`: what cuts the view, if anything does.
    pub fn draw_range(&self, p: &mut Pictures, s: &Sight, color: Argb, width: f32, mask: Option<Rect>) {
        let (view, strength) = (s.scene.view, self.strength(s.clock));
        let Some(last) = self.last.as_ref().filter(|l| l.map == s.scene.id) else { return };
        let Some(middle) = s.scene.map.place(last.at) else { return };
        let radius = last.range * s.scene.map.scale * view.pixels_per_unit;
        let middle = view.place(middle);
        p.circle(middle, radius, faint(color, strength * GROUND), mask);
        p.arc(middle, radius, width, [0.0, TAU], faint(color, strength), mask);
    }

    /// Everybody whom the last scan has found. Those with a live dot only get their button on it. `holds`: whether a dot whose
    /// middle is here shows. `to`: where the buttons go. Gives the nearest to the mouse.
    pub fn draw_found(
        &self,
        p: &mut Pictures,
        s: &Sight,
        holds: impl Fn([f32; 2]) -> bool,
        mouse: Option<[f32; 2]>,
        mut to: Option<&mut Vec<Button>>,
    ) -> Option<Tip> {
        let last = self.last.as_ref().filter(|l| l.map == s.scene.id);
        let (look, mut tip) = (faint(WHITE, self.strength(s.clock)), None);
        let tracked = self.track.as_ref().map(|t| t.index);
        for one in &self.found {
            if tracked == Some(one.index) {
                continue;
            }
            let live = s.live(one.index, &one.name);
            let scanned = || {
                let last = last.filter(|_| s.scene.layers.has(layer(one.kind)))?;
                Some((one.name, s.scene.view.place(s.scene.map.place(place(last, one))?)))
            };
            let Some((name, at)) = live.or_else(scanned).filter(|(_, at)| holds(*at)) else { continue };
            if live.is_none() {
                p.icon(icon(one.kind), at, 0.0, look);
            }
            if let Some(to) = &mut to {
                to.push(s.button(one.index, at, live.is_some()));
            }
            s.point(mouse, Tip { at, name, level: one.level }, &mut tip);
        }
        tip
    }

    /// Where the tracked one is in this view, how high up if that is known, and whether its own dot shows there.
    fn tracked(&self, s: &Sight) -> Option<(&Track, [f32; 2], Option<f32>, bool)> {
        let track = self.track.as_ref()?;
        if let Some((_, at)) = s.live(track.index, &track.name) {
            return Some((track, at, None, true));
        }
        let world = track.at(s.clock);
        let shows = s.here || self.last.as_ref().is_some_and(|l| l.map == s.scene.id);
        let at = s.scene.map.place(world).filter(|_| shows)?;
        Some((track, s.scene.view.place(at), track.exact.then_some(world.height), false))
    }

    /// The one that is tracked, in every layer: somebody has asked for it. The rest is as in `draw_found`. `rim`: on the minimap,
    /// its layout and where its north marker is; whoever is farther away has a mark there.
    pub fn draw_tracked(
        &self,
        p: &mut Pictures,
        s: &Sight,
        holds: impl Fn([f32; 2]) -> bool,
        mouse: Option<[f32; 2]>,
        to: Option<&mut Vec<Button>>,
        rim: Option<(&Layout, Option<[f32; 2]>)>,
    ) -> Option<Tip> {
        let (track, at, height, live) = self.tracked(s)?;
        if !holds(at) {
            let (layout, north) = rim?;
            let [x, y] = [at[0] - s.scene.view.middle[0], at[1] - s.scene.view.middle[1]];
            let angle = x.atan2(-y);
            p.icon(Icon::EdgeTracked, layout.edge_spot(angle, p.size(Icon::EdgeTracked), north), angle, WHITE);
            return None;
        }
        if !live {
            p.icon(icon(track.kind), at, 0.0, WHITE);
        }
        p.icon(Icon::Tracked, at, 0.0, WHITE);
        let up = height.map_or(0.0, |height| height - s.scene.height);
        if up.abs() > HEIGHT {
            p.floor(up, p.size(Icon::Tracked), at);
        }
        to.into_iter().for_each(|to| to.push(s.button(track.index, at, false)));
        let mut tip = None;
        s.point(mouse, Tip { at, name: track.name, level: track.level }, &mut tip);
        tip
    }

    /// The tracked one, wherever it is.
    pub fn whom(&self, clock: f64) -> Option<Tracked> {
        let Track { index, level, name, kind, exact, .. } = *self.track.as_ref()?;
        Some(Tracked { index, level, name, kind, at: self.track.as_ref()?.at(clock), exact })
    }

    /// The tracked one, if its own dot shows here.
    pub fn met(&self, s: &Sight, holds: impl Fn([f32; 2]) -> bool) -> Option<(u16, Name)> {
        let track = self.track.as_ref()?;
        let (name, at) = s.live(track.index, &track.name)?;
        holds(at).then_some((track.index, name))
    }
}

impl Sight<'_> {
    /// The dot that shows of somebody.
    fn live(&self, index: u16, name: &Name) -> Option<(Name, [f32; 2])> {
        self.dots.live(self.scene, index, name).filter(|_| self.here)
    }

    /// A little larger than what shows, as that is small.
    fn button(&self, index: u16, at: [f32; 2], live: bool) -> Button {
        let does = if live && self.ends { Action::Ring(index) } else { Action::Track(index) };
        Button { does, area: Area { middle: at, half: [1.5 * self.half; 2], round: true } }
    }

    /// Takes the one that is nearer to the mouse.
    fn point(&self, mouse: Option<[f32; 2]>, new: Tip, tip: &mut Option<Tip>) {
        let Some([x, y]) = mouse else { return };
        let far = |tip: &Tip| length(tip.at[0] - x, tip.at[1] - y);
        if far(&new) < 1.5 * self.half && tip.as_ref().is_none_or(|old| far(&new) <= far(old)) {
            *tip = Some(new);
        }
    }
}

/// Counted from where the scan was made. The height is that of the player then, and says nothing.
fn place(last: &Round, one: &Found) -> World {
    World { east: last.at.east + one.away[0], north: last.at.north + one.away[1], ..last.at }
}

fn layer(kind: Kind) -> Layer {
    if kind == Kind::Monster { Layer::Monsters } else { Layer::Npcs }
}

fn icon(kind: Kind) -> Icon {
    if kind == Kind::Monster { Icon::FoundMonster } else { Icon::FoundNpc }
}

#[cfg(test)]
mod tests {
    use super::*;

    const MAP: MapId = MapId { zone: 9, map: 0 };

    fn heard(packet: Packet) -> Heard {
        Heard { packet, zone: 9, at: World { east: 100.0, north: -50.0, height: 3.0 }, jobs: Default::default() }
    }
    fn tell(scan: &mut Scan, clock: f64, packet: Packet) {
        scan.hear(clock, &heard(packet), Some(MAP));
    }
    fn sent(scan: &mut Scan) -> Vec<Order> {
        std::iter::from_fn(|| scan.next_order()).collect()
    }
    fn one(index: u16) -> Packet {
        Packet::Found(Found { index, level: 5, kind: Kind::Monster, away: [10.0, 20.0], ..Default::default() })
    }
    /// The player scanned at this time, and these were found.
    fn scanned(clock: f64, found: &[u16]) -> Scan {
        let mut scan = Scan::default();
        tell(&mut scan, clock, Packet::Sent(Order::Scan));
        tell(&mut scan, clock, Packet::List(true));
        found.iter().for_each(|index| tell(&mut scan, clock, one(*index)));
        tell(&mut scan, clock, Packet::List(false));
        scan
    }

    #[test]
    fn the_farther_of_two_jobs_counts() {
        let job = |number, level| Job { number, level };
        let (none, warrior) = (Job::default(), 1);
        for (main, sub, far) in [
            (none, none, 150.0),
            (job(warrior, 1), none, 150.0),
            (job(warrior, 99), job(warrior, 49), 150.0),
            (job(warrior, 99), job(BEASTMASTER, 49), 150.0),
            (job(warrior, 99), job(RANGER, 49), 250.0),
            (job(BEASTMASTER, 59), none, 150.0),
            (job(BEASTMASTER, 60), none, 200.0),
            (job(BEASTMASTER, 99), job(RANGER, 49), 250.0),
            (job(BEASTMASTER, 60), job(RANGER, 30), 200.0),
            (job(RANGER, 1), none, 150.0),
            (job(RANGER, 20), none, 200.0),
            (job(RANGER, 40), none, 250.0),
            (job(RANGER, 60), none, 300.0),
            // Held down to 30 by level sync.
            (job(RANGER, 30), job(BEASTMASTER, 15), 200.0),
            (job(RANGER, 80), job(BEASTMASTER, 40), 350.0),
        ] {
            assert_eq!(range([main, sub]), far, "{main:?} {sub:?}");
        }
    }

    #[test]
    fn a_new_start_rests_for_what_is_left() {
        let mut scan = Scan::default();
        assert_eq!(scan.ready(0.0, true), Ready::Yes);
        scan.rest(0.0, 4.0);
        assert_eq!(scan.ready(0.0, true), Ready::Rests(6.0));
        assert_eq!(scan.ready(6.0, true), Ready::Yes);
        scan.rest(0.0, 500.0);
        assert_eq!(scan.ready(0.0, true), Ready::Yes);
    }

    #[test]
    fn the_button_rests_after_every_scan_also_in_the_next_zone() {
        let mut scan = Scan::default();
        assert_eq!([true, false].map(|allowed| scan.ready(0.0, allowed)), [Ready::Yes, Ready::No]);
        scan.scan(100.0);
        scan.scan(100.1);
        scan.scan(109.9);
        assert_eq!(sent(&mut scan), [Order::Scan], "once in ten seconds");
        tell(&mut scan, 100.02, Packet::Sent(Order::Scan));
        tell(&mut scan, 103.0, Packet::Zone);
        assert_eq!(scan.ready(103.02, true), Ready::Rests(7.0));
        assert_eq!(scan.ready(110.03, true), Ready::Yes);
        // The game's own menu.
        tell(&mut scan, 200.0, Packet::Sent(Order::Scan));
        scan.scan(205.0);
        assert_eq!((sent(&mut scan), scan.ready(205.0, true)), (vec![], Ready::Rests(5.0)));
        assert_eq!(scan.ready(0.0, true), Ready::Rests(10.0), "a clock that starts again does not block it for long");
    }

    #[test]
    fn results_lie_around_the_place_of_the_scan_until_they_fade() {
        let mut scan = scanned(50.0, &[1, 2]);
        let last = scan.last.as_ref().unwrap();
        assert_eq!(place(last, &scan.found[0]), World { east: 110.0, north: -30.0, height: 3.0 });
        assert_eq!((last.range, last.map), (150.0, MAP));
        for (clock, strength) in [(50.0, 1.0), (60.0, 1.0), (85.0, 0.5), (110.0, 0.0), (1e9, 0.0)] {
            assert_eq!(scan.strength(clock), strength);
        }
        scan.advance(109.0, Some(9));
        assert_eq!(scan.found.len(), 2);
        scan.name(|index| (index == 1).then(|| Name::new("Bat")));
        scan.advance(110.0, None);
        assert!(scan.last.is_none());
        assert_eq!(scan.found.iter().map(|f| f.index).collect::<Vec<_>>(), [1], "with a name, for its live dot");
        // The packet of the zone did not come.
        scan.advance(120.0, Some(9));
        assert_eq!(scan.found.len(), 1);
        scan.advance(121.0, Some(10));
        assert!(scan.found.is_empty());
    }

    #[test]
    fn the_circle_holds_everybody_whom_its_scan_has_found() {
        let far = |index, east, north| {
            Packet::Found(Found { index, kind: Kind::Npc, away: [east, north], ..Default::default() })
        };
        let range = |scan: &Scan| scan.last.as_ref().unwrap().range;
        let mut scan = scanned(0.0, &[1]);
        assert_eq!(range(&scan), 150.0, "whoever is near proves nothing");
        tell(&mut scan, 1.0, far(2, 300.0, 400.0));
        assert_eq!(range(&scan), 150.0, "the list has ended");
        tell(&mut scan, 20.0, Packet::Sent(Order::Scan));
        tell(&mut scan, 20.0, Packet::List(true));
        // It only grows, in whatever order and in however many frames they come. The last one is somebody again who came nearer.
        for (packet, want) in [
            (far(1, 140.0, 0.0), 150.0),
            (far(2, -96.0, 128.0), 160.0),
            (far(3, 10.0, 0.0), 160.0),
            (far(4, 102.0, -136.0), 170.0),
            (far(4, 20.0, 0.0), 170.0),
            (Packet::List(false), 170.0),
        ] {
            tell(&mut scan, 20.5, packet);
            assert_eq!(range(&scan), want, "{packet:?}");
        }
        tell(&mut scan, 40.0, Packet::Sent(Order::Scan));
        assert_eq!(range(&scan), 150.0, "the next scan begins with its own");
    }

    #[test]
    fn only_the_list_of_the_last_scan_counts() {
        let mut scan = Scan::default();
        tell(&mut scan, 0.0, Packet::List(true));
        tell(&mut scan, 0.0, one(1));
        assert!(scan.found.is_empty(), "nobody knows from where");
        let mut scan = scanned(0.0, &[1]);
        tell(&mut scan, 0.0, one(2));
        assert_eq!(scan.found.len(), 1, "the list has ended");
        tell(&mut scan, 5.0, Packet::Sent(Order::Scan));
        assert!(scan.found.is_empty(), "a new one begins");
        // Still from the one before.
        tell(&mut scan, 5.0, one(3));
        tell(&mut scan, 5.0, Packet::List(false));
        assert!(scan.found.is_empty());
        tell(&mut scan, 5.0, Packet::List(true));
        [4, 5, 4].into_iter().for_each(|n| tell(&mut scan, 5.0, one(n)));
        assert_eq!(scan.found.iter().map(|f| f.index).collect::<Vec<_>>(), [5, 4]);
        // An error ends it too, and a scan where no map is shows nothing.
        tell(&mut scan, 5.0, Packet::List(false));
        scan.hear(9.0, &heard(Packet::Sent(Order::Scan)), None);
        tell(&mut scan, 9.0, Packet::List(true));
        tell(&mut scan, 9.0, one(6));
        assert!(scan.found.is_empty());
    }

    #[test]
    fn names_are_asked_for_once() {
        let mut scan = scanned(0.0, &[1, 2]);
        scan.name(|index| (index == 1).then(|| Name::new("Crab")));
        assert_eq!([0, 1].map(|n| scan.found[n].name.text()), ["Crab", ""]);
        scan.name(|_| panic!("not again"));
    }

    #[test]
    fn a_click_tracks_and_another_one_stops() {
        let mut scan = scanned(0.0, &[1, 2]);
        scan.click(1.0, 7);
        assert_eq!(sent(&mut scan), [], "nobody has found that one");
        scan.click(1.0, 1);
        scan.click(1.1, 1);
        scan.click(1.2, 2);
        assert_eq!(sent(&mut scan), [Order::Track(1), Order::Stop, Order::Track(2)]);
        // What we sent comes back late and changes nothing any more.
        for order in [Order::Track(1), Order::Stop, Order::Track(2)] {
            tell(&mut scan, 1.3, Packet::Sent(order));
            assert_eq!(scan.track.as_ref().map(|t| t.index), Some(2));
        }
        // The same from the game's own menu does.
        tell(&mut scan, 2.0, Packet::Sent(Order::Track(1)));
        assert_eq!(scan.track.as_ref().map(|t| t.index), Some(1));
        tell(&mut scan, 2.0, Packet::Lost(2));
        assert!(scan.track.is_some(), "that was another one");
        tell(&mut scan, 3.0, Packet::Sent(Order::Stop));
        assert!(scan.track.is_none() && sent(&mut scan).is_empty());
        // Somebody whom no scan of ours has found, as after a reload of the addon.
        tell(&mut scan, 4.0, Packet::Sent(Order::Track(9)));
        assert!(scan.track.as_ref().is_some_and(|t| t.at(4.0).east.is_nan()));
        tell(&mut scan, 4.4, Packet::Lost(9));
        assert!(scan.track.is_none());
    }

    #[test]
    fn the_tracked_one_moves_with_the_packets() {
        let mut scan = scanned(0.0, &[1]);
        scan.click(1.0, 1);
        let to = |east| Packet::At { index: 1, at: World { east, north: 0.0, height: 9.0 } };
        let east = |scan: &Scan, clock| scan.track.as_ref().unwrap().at(clock).east;
        assert_eq!(east(&scan, 1.0), 110.0, "until then where it was found");
        tell(&mut scan, 2.0, to(200.0));
        assert_eq!(east(&scan, 2.0), 200.0);
        tell(&mut scan, 2.5, to(210.0));
        assert_eq!([2.5, 2.75, 3.0, 9.0].map(|clock| east(&scan, clock)), [200.0, 205.0, 210.0, 210.0]);
        tell(&mut scan, 9.0, Packet::At { index: 2, at: World::default() });
        assert_eq!(east(&scan, 9.0), 210.0, "that was another one");
        tell(&mut scan, 9.5, to(500.0));
        assert_eq!(east(&scan, 9.5), 500.0, "nobody walks that fast");
        assert_eq!(scan.track.as_ref().unwrap().level, 5, "that of the scan");
        // It goes on when the scan has faded.
        scan.advance(100.0, Some(9));
        assert!(scan.last.is_none() && scan.track.is_some());
    }

    #[test]
    fn nothing_stays_after_zoning() {
        for packet in [true, false] {
            let mut scan = scanned(0.0, &[1]);
            scan.click(1.0, 1);
            if packet {
                tell(&mut scan, 2.0, Packet::Zone)
            } else {
                scan.advance(2.0, Some(10))
            }
            assert!(scan.found.is_empty() && scan.track.is_none() && scan.last.is_none());
            assert_eq!(sent(&mut scan), [], "an order for the last zone is not sent in the next");
        }
    }

    /// Whatever the server and the game say, nothing is sent without a click.
    #[test]
    fn nothing_is_sent_by_itself() {
        let mut scan = Scan::default();
        let mut seed = 1_u32;
        for step in 0..20_000 {
            seed = seed.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
            let index = 1 + (seed >> 8) as u16 % 6;
            let packet = match (seed >> 16) % 9 {
                0 => Packet::Sent(Order::Scan),
                1 => Packet::Sent(Order::Track(index)),
                2 => Packet::Sent(Order::Stop),
                3 => Packet::List(true),
                4 => Packet::List(false),
                5 => one(index),
                6 => Packet::At { index, at: World::default() },
                7 => Packet::Lost(index),
                _ => Packet::Zone,
            };
            let clock = f64::from(step) * 0.3;
            tell(&mut scan, clock, packet);
            scan.advance(clock, Some(9 + u16::from(seed >> 30 == 0)));
            scan.name(|_| None);
            assert_eq!(scan.next_order(), None);
        }
    }
}
