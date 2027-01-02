//! The size of the interface: everything on the screen follows it but the maps, and nothing else has to.
mod helpers;
use helpers::*;
use rm_core::{
    draw::{Rect, Tex},
    input::{Area, Hits},
    pins::{Look, Pin},
    state::*,
    widget::Widget,
    work::{Art, MapId, Wanted},
};

/// So large that no screen has a say in the smallest size, and that rounding does not count for much.
const LARGE: [u32; 2] = [3840, 2160];

struct Player {
    g: Game,
    now: Snapshot,
    hits: Hits,
}

impl Player {
    /// In the middle of a map, among a few characters.
    fn new(look: &str, screen: [u32; 2], percent: f32, zone: u16) -> Self {
        let look = look.replace("interface-size = 100", &format!("interface-size = {percent}"));
        // Away from the edges, which would cut what lies on them.
        let look = look.replace("offset = [28, 88]", "offset = [200, 200]").replace("[40, 60]", "[200, 200]");
        let mut g = Game::new(&look);
        g.screen = screen;
        let (map, at) = (MapId { zone: 9, map: 0 }, Pin::place([-60.0, 40.0]).unwrap());
        g.worker.start = vec![Pin { map, at, look: Look::default(), name: "Here".into() }];
        let mut p = Self { g, now: Snapshot { zone, ..snapshot(1, 0.0, 0.0, 0.0) }, hits: Hits::default() };
        p.settle();
        p
    }

    fn frame(&mut self) -> bool {
        self.now.number += 1;
        let mut who = crowd(12, 0.0);
        // So close that all are on the smallest minimap.
        who.iter_mut().for_each(|s| (s.at.east, s.at.north) = (s.at.east * 0.3, s.at.north * 0.3));
        self.g.core.crowd(&Crowd { number: 1, zone: self.now.zone, who, fallen: vec![] });
        let more = self.g.frame(&self.now);
        self.g.core.hits(&mut self.hits);
        more
    }

    fn settle(&mut self) {
        let mut still = 0;
        for _ in 0..2000 {
            let before = self.g.list.vertices.clone();
            still = if self.frame() || self.g.list.vertices != before { 0 } else { still + 1 };
            if still == 40 {
                return;
            }
        }
        panic!("never still");
    }

    fn after(mut self, actions: &[Action]) -> Self {
        for action in actions {
            self.g.core.act(match action {
                // In the middle of the window, which is always the middle of the map.
                Action::OpenMenu(_) => Action::OpenMenu(self.hits.holds[0].1.middle),
                other => *other,
            });
            self.settle();
        }
        self
    }

    fn all_hits(&self) -> impl Iterator<Item = (String, Area)> {
        let h = &self.hits;
        let buttons = h.buttons.iter().chain(&h.choices).map(|b| (format!("{:?}", b.does), b.area));
        buttons.chain(h.holds.iter().map(|(hold, area)| (format!("{hold:?}"), *area)))
    }

    /// All that is drawn but what is a part of the map, in its order, and the view of the map as one. The picture of the frame is larger
    /// than the frame and ends at the edge of the screen, so it says nothing.
    fn drawn(&self) -> Vec<(String, Rect)> {
        let list = &self.g.list;
        let mut all = Vec::new();
        let (mut least, mut most) = ([f32::INFINITY; 2], [f32::NEG_INFINITY; 2]);
        for b in &list.batches {
            let corners = &list.vertices[b.first as usize..(b.first + b.count) as usize];
            match b.tex {
                Tex::Tile(_) => {
                    for v in corners {
                        least = [least[0].min(v.x), least[1].min(v.y)];
                        most = [most[0].max(v.x), most[1].max(v.y)];
                    }
                    continue;
                }
                Tex::Paper(_) | Tex::Moving | Tex::Labels | Tex::Frame => continue,
                _ => {}
            }
            for fan in corners.as_chunks::<3>().0.chunk_by(|a, b| a[0] == b[0] && a[2] == b[1]) {
                let (mut from, mut to) = ([f32::INFINITY; 2], [f32::NEG_INFINITY; 2]);
                for v in fan.iter().flatten() {
                    from = [from[0].min(v.x), from[1].min(v.y)];
                    to = [to[0].max(v.x), to[1].max(v.y)];
                }
                let at = Rect { x: from[0], y: from[1], w: to[0] - from[0], h: to[1] - from[1] };
                all.push((format!("{:?}", b.tex), at));
            }
        }
        let view = Rect { x: least[0], y: least[1], w: most[0] - least[0], h: most[1] - least[1] };
        all.push(("the map".into(), view));
        all
    }
}

fn sizes(what: Vec<(String, Rect)>) -> Vec<(String, [f32; 2])> {
    what.into_iter().map(|(name, r)| (name, [r.w, r.h])).collect()
}

#[track_caller]
fn follows(scene: &str, by: f32, before: &[(String, [f32; 2])], after: &[(String, [f32; 2])]) {
    let names = |all: &[(String, [f32; 2])]| all.iter().map(|a| a.0.clone()).collect::<Vec<_>>();
    let (one, two) = (names(before), names(after));
    let other = one.iter().zip(&two).position(|(a, b)| a != b).unwrap_or(one.len().min(two.len()));
    assert!(one == two, "{scene}: {:?} became {:?}", one.get(other), two.get(other));
    assert!(before.len() > 3, "{scene}: {}", before.len());
    for (i, ((name, a), (_, b))) in before.iter().zip(after).enumerate() {
        // What is as long as the window of the full map goes by the screen. What does not show has no size.
        for n in (0..2).filter(|n| (0.0..1000.0).contains(&a[*n].min(b[*n]))) {
            // Each may be a pixel off, as things begin and end at whole ones.
            assert!((a[n] * by - b[n]).abs() < by + 1.1, "{scene}, {i} {name} x {by}: {a:?} became {b:?}");
        }
    }
}

fn sizes_of(a: Area) -> [f32; 2] {
    a.half.map(|h| 2.0 * h)
}

type Scene = (&'static str, &'static [Action]);

const FULL_MAP: Action = Action::ToggleFull;

#[test]
fn all_that_shows_and_all_that_can_be_clicked_follows_the_size() {
    // Without the full map all of the picture follows, with the frame of the minimap and its mask.
    let without: [Scene; 6] = [
        ("minimap", &[]),
        ("compass", &[Action::ToggleWidget(Widget::Compass)]),
        ("settings", &[Action::Settings]),
        ("settings of the compass", &[Action::Settings, Action::Tab(Tab::Compass)]),
        ("edit mode", &[Action::Edit]),
        ("layers", &[Action::OpenLayers]),
    ];
    // The window of the full map is as large as the screen lets it be: what is on it follows.
    let with: [Scene; 4] = [
        ("full map", &[FULL_MAP]),
        ("list", &[FULL_MAP, Action::List(Choose::Region)]),
        ("menu", &[FULL_MAP, Action::OpenMenu([0.0; 2])]),
        ("settings over the full map", &[FULL_MAP, Action::Settings]),
    ];
    for look in [PAPER, CHALK] {
        let scenes = without.iter().map(|s| (s, 10)).chain(with.iter().map(|s| (s, 9)));
        for ((scene, actions), zone) in scenes {
            let of = |size| Player::new(look, LARGE, size, zone).after(actions);
            let hits = |p: &Player| {
                // Without the place, which goes by the map.
                let kind = |name: String| name.split('(').next().unwrap().to_string();
                p.all_hits().map(|(name, a)| (kind(name), sizes_of(a))).collect::<Vec<_>>()
            };
            let drawn = |p: &Player| {
                if zone == 10 {
                    return sizes(p.drawn());
                }
                let shapes = shapes(&p.g.list, &p.g.wanted, of_widget(p)).into_iter();
                // Lines, grounds and shades go by the window or by the grid of the map.
                shapes
                    .filter(|s| !["", "dot", "shade"].contains(&s.0.as_str()))
                    .map(|(name, r, _)| (number(name), [r.w, r.h]))
                    .collect()
            };
            // Two with as many digits, as the settings show them. At the largest one the track of the zoom gets shorter, as it always
            // does where the tools have no room, and the rows of the settings get lower, as the page of the minimap has so many.
            let most = if zone == 9 || scene.starts_with("settings") { 110.0 } else { 150.0 };
            for [one, two] in [[50.0, 90.0], [100.0, most]] {
                let (before, after, by) = (of(one), of(two), two / one);
                follows(scene, by, &hits(&before), &hits(&after));
                follows(scene, by, &drawn(&before), &drawn(&after));
                follows(scene, by, &pictures(&before.g.wanted), &pictures(&after.g.wanted));
            }
        }
    }
}

/// How large each picture was asked for: at the size that it is drawn at, so that it is sharp.
fn pictures(wanted: &Wanted) -> Vec<(String, [f32; 2])> {
    let all = wanted.art.iter().map(|(_, art)| art).chain([&wanted.labels, &wanted.pin_art]);
    let one = |art: &Art| match art {
        Art::None => None,
        // One colour, for whatever is filled with it.
        Art::Icon { name, .. } if name == "dot" => None,
        Art::Icon { name, size, .. } | Art::Marker { name, size, .. } => Some((name.clone(), *size as f32)),
        Art::Pin { symbol, size, .. } => Some((symbol.clone(), *size as f32)),
        Art::Text { text, size, .. } => Some((text.clone(), *size)),
        Art::Moving { .. } => panic!("on a sheet of its own"),
    };
    all.flat_map(|art| &art.items).filter_map(one).map(|(name, size)| (name, [size; 2])).collect()
}

/// Any number for each: that of the size is one of them.
fn number(name: String) -> String {
    name.replace(|c: char| c.is_ascii_digit(), "0")
}

/// The one whose sheet the full map has.
fn of_widget(p: &Player) -> Widget {
    let Tex::Sheet(widget) = of_full(&p.g.wanted).1 else { panic!() };
    widget
}

#[test]
fn the_map_and_its_place_do_not_go_by_the_size() {
    let of = |percent: f32| {
        let mut p = Player::new(PAPER, LARGE, percent, 9);
        let (_, _, zoom) = p.g.renderer.view(&p.g.list).unwrap();
        p = p.after(&[Action::Edit]);
        let place = p.hits.holds.iter().find(|h| h.0 == Hold::Move(Widget::Minimap)).unwrap().1.rect();
        (zoom, [LARGE[0] as f32 - place.x - place.w, place.y])
    };
    let full = of(100.0);
    for percent in [50.0, 75.0, 150.0] {
        assert_eq!(of(percent), full, "{percent}");
    }
}

#[test]
fn a_large_minimap_stays_on_the_screen() {
    // As far from its corner as a player can bring it at the smallest size.
    let look = PAPER.replace("size = 260", "size = 480");
    for screen in [[1024, 768], [1920, 1080], [3840, 1080], LARGE] {
        for percent in [50.0, 100.0, 150.0] {
            let look = look.replace("offset = [28, 88]", "offset = [1200, 700]");
            let p = Player::new(&look, screen, percent, 9).after(&[Action::Edit]);
            let place = p.hits.holds.iter().find(|h| h.0 == Hold::Move(Widget::Minimap)).unwrap().1.rect();
            let [w, h] = screen.map(|v| v as f32);
            assert!(place.x >= 0.0 && place.y >= 0.0 && place.x + place.w <= w && place.y + place.h <= h, "{place:?}");
        }
    }
}

#[test]
fn the_arrows_change_everything_at_once_and_stay_under_the_mouse() {
    let mut p = Player::new(PAPER, [1920, 1080], 100.0, 9).after(&[Action::Settings]);
    p.g.slow = 3;
    let smaller = Action::Interface(false);
    let button = |p: &Player| p.hits.buttons.iter().find(|b| b.does == smaller).unwrap().area;
    let at = button(&p).middle;
    p.now.mouse = Some(at);
    for step in 1..=6 {
        let before = p.g.list.vertices.len();
        p.g.core.act(smaller);
        // The renderer looks in every frame that nothing is drawn before its picture is there.
        for _ in 0..80 {
            p.frame();
            assert!(p.g.list.vertices.len() * 2 > before, "nothing goes away meanwhile");
            assert!(button(&p).has(at), "step {step}");
        }
        assert_eq!(p.g.wanted.keep.own.interface, Some(100.0 - 5.0 * step as f32));
        let old = button(&Player::new(PAPER, [1920, 1080], 100.0 - 5.0 * step as f32, 9).after(&[Action::Settings]));
        assert_eq!(button(&p).half, old.half, "the same as after a start with that size");
    }
    // Nobody could read less on this screen.
    p.g.core.act(smaller);
    p.settle();
    assert_eq!(p.g.wanted.keep.own.interface, Some(70.0));
}

#[test]
fn a_size_in_chat_counts_at_once_and_says_what_is_wrong_with_it() {
    let mut p = Player::new(PAPER, [1920, 1080], 100.0, 9);
    let mut say = |size: Option<u16>| {
        p.g.core.act(Action::InterfaceTo(size));
        p.settle();
        (p.g.core.chat(), p.g.wanted.keep.own.interface)
    };
    _ = say(Some(100));
    assert_eq!(say(Some(80)), (None, Some(80.0)));
    let (says, size) = say(None);
    assert!(says.unwrap().contains("80%") && size == Some(80.0));
    for wrong in [0, 49, 151, u16::MAX] {
        let (says, size) = say(Some(wrong));
        assert!(says.unwrap().contains("50 to 150") && size == Some(80.0), "{wrong}");
    }
    // It is kept for another screen.
    let (says, size) = say(Some(50));
    assert!(says.unwrap().contains("70%") && size == Some(50.0));
}
