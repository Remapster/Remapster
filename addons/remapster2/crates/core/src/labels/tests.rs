use super::{
    build::{TEXT, leads_to},
    place::{NEAR, crosses},
    *,
};
use crate::pack::{Leader as Line, LeaderStart, MapData};
use crate::widget::Widget;
use crate::{
    draw::{DrawList, WHITE},
    input::Button,
    pack::{self, Index},
    sheet,
    theme::Theme,
    view::View,
    words::Words,
    work::{ArtRequest, MapId, OnSheet},
};

/// As it is on a screen 1080 high.
const FULL: Scale = Scale { screen: 1.0, size: 1.0 };
const HERE: MapId = MapId { zone: 1, map: 0 };
const CLIP: Rect = Rect { x: 100.0, y: 50.0, w: 800.0, h: 600.0 };

fn name(id: &str, priority: u8, at: [f32; 2]) -> pack::Label {
    pack::Label {
        id: id.into(),
        class: "rm-mt-area".into(),
        anchor: "middle".into(),
        rotate: 0.0,
        opacity: 1.0,
        style: [("font-size".to_string(), "10px".to_string())].into(),
        colour: "name".into(),
        lines: vec![pack::Line { text: "0123456789".into(), x: at[0], y: at[1], font_size: None }],
        priority,
    }
}

fn way(label: Option<&str>, at: [f32; 2], zone: u16, map: Option<u8>) -> pack::Exit {
    pack::Exit { label: label.map(Into::into), kind: None, x: at[0], y: at[1], zone, map, arrow: None }
}

fn line(label: &str, points: &[[f32; 2]]) -> Line {
    let start = LeaderStart { r: Some(0.6), points: None, opacity: 1.0 };
    let points = points.to_vec();
    Line { label: label.into(), points, opacity: 1.0, width: 0.5, start: Some(start) }
}

/// Zone 1 has the maps 0 and 3, zone 2 has a name and no map.
fn index() -> Index {
    let map = r#"{"file":"","name":null,"scale":1,"off_x":0,"off_y":0}"#;
    let zones = format!(r#"{{"1":{{"type":"city","maps":{{"0":{map},"3":{map}}}}}}}"#);
    serde_json::from_str(&format!(r#"{{"format":2,"names":{{"1":"Here","2":"There"}},"zones":{zones}}}"#)).unwrap()
}

/// Every letter is half as wide as high. All pictures are at the sheet's corner.
fn places(request: &ArtRequest) -> Vec<OnSheet> {
    let place = |art: &Art| match art {
        Art::None => OnSheet::default(),
        Art::Icon { size, .. } | Art::Moving { size, .. } | Art::Marker { size, .. } | Art::Pin { size, .. } => {
            OnSheet { w: *size, h: *size, ..Default::default() }
        }
        Art::Text { text, size, .. } => {
            let w = text.len() as f32 * size / 2.0;
            OnSheet { w: w as u32, h: *size as u32, dy: -0.7 * size, advance: w, ..Default::default() }
        }
    };
    request.items.iter().map(place).collect()
}

#[test]
fn a_marker_stands_on_its_anchor_with_its_tooltip_above_its_middle() {
    let mut index = index();
    let home = r#"{"icon":"pin","layer":"travel","name":"Home","anchor":[0.3636,0.7907]}"#;
    index.kinds.insert("home".into(), serde_json::from_str(home).unwrap());
    let data: MapData = serde_json::from_str(
        r#"{"format":2,"labels":[],"leaders":[],"exits":[],"markers":[{"kind":"home","x":100,"y":100}],"walls":[]}"#,
    )
    .unwrap();
    let mut labels = Labels::new(HERE, &data, &index, FULL, &Theme::ours(Widget::Fullmap), &Words::ours());
    let mut places = places(&labels.request(1, Widget::Fullmap, "", ""));
    let pin = labels.items[0].icon;
    assert_eq!(labels.art[pin], sheet::marker("pin", 22.0, FULL, &Theme::ours(Widget::Fullmap).markers));
    (places[pin].w, places[pin].h) = (33, 43);
    labels.drawn([1024.0; 2], places.clone());
    let item = &labels.items[0];
    assert_eq!(item.covers, Rect { x: -12.0, y: -34.0, w: 33.0, h: 43.0 });
    let tip = item.tip.as_ref().unwrap().covers;
    assert!((tip.middle()[0] - 4.5).abs() <= 1.0 && tip.y + tip.h == -38.0, "{tip:?}");
    // Without its picture it is an exit's, with its middle on the place.
    places[pin] = OnSheet::default();
    labels.drawn([1024.0; 2], places);
    assert_eq!(labels.items[0].covers.middle(), [0.0; 2]);
}

fn labels(data: &MapData) -> Labels {
    let mut labels = Labels::new(HERE, data, &index(), FULL, &Theme::ours(Widget::Fullmap), &Words::ours());
    labels.drawn([1024.0; 2], places(&labels.request(1, Widget::Fullmap, "", "")));
    labels
}

fn labels_of(names: Vec<pack::Label>) -> Labels {
    labels(&MapData { labels: names, ..Default::default() })
}

fn view(zoom: f32) -> View {
    View::new([256.0; 2], CLIP.middle(), zoom, 0.0)
}

fn shown(labels: &Labels, zoom: f32) -> Vec<usize> {
    labels.shown(&view(zoom)).map(|(n, _)| n).collect()
}

fn draw(labels: &Labels, zoom: f32, mouse: Option<[f32; 2]>) -> (DrawList, Vec<Button>) {
    let (mut list, mut buttons) = (DrawList::default(), Vec::new());
    labels.draw(&mut list, &view(zoom), CLIP, mouse, &mut buttons);
    mouse.into_iter().for_each(|m| labels.draw_tip(&mut list, None, &view(zoom), CLIP, m));
    (list, buttons)
}

#[test]
fn of_two_that_overlap_the_more_important_one_stays_and_then_the_first() {
    // 10 letters are 90 pixels wide, so names 30 units apart have room from 3.1 pixels per unit on, with the gap.
    let two = |a, b| labels_of(vec![name("a", a, [240.0, 256.0]), name("b", b, [270.0, 256.0])]);
    for (labels, first) in [(two(3, 3), 240.0), (two(2, 3), 270.0), (two(3, 2), 240.0)] {
        assert_eq!(labels.items[0].of[0], first);
        assert_eq!([2.0, 3.0, 3.2].map(|z| shown(&labels, z)), [vec![0], vec![0], vec![0, 1]]);
        // On whole pixels, or the letters would be blurred.
        assert!(labels.shown(&view(3.23)).all(|(_, r)| r.x.fract() == 0.0 && r.y.fract() == 0.0));
    }
}

/// c is in the way of b, which is in the way of a. While b is hidden behind c there would be room for a, but a would have
/// to go again once b shows.
#[test]
fn what_shows_stays_when_the_map_gets_larger() {
    let labels = |b| {
        let labels = vec![name("a", 1, [280.0, 256.0]), name("b", 2, [b, 256.0]), name("c", 3, [220.0, 256.0])];
        labels_of(labels)
    };
    let at = |b, zooms: [f32; 3]| zooms.map(|z| shown(&labels(b), z));
    assert_eq!(at(260.0, [2.0, 4.0, 4.7]), [vec![0], vec![0, 1], vec![0, 1, 2]]);
    // Here a has room long before b shows.
    assert_eq!(at(240.0, [1.4, 2.0, 4.7]), [vec![0], vec![0, 2], vec![0, 1, 2]]);
}

#[test]
fn a_name_waits_until_the_leader_of_another_is_past_it() {
    // The leader goes down 8 units beside the middle of b, and half of b is 45 pixels.
    let mut data = MapData {
        labels: vec![name("a", 2, [208.0, 100.0]), name("b", 1, [216.0, 256.0])],
        leaders: vec![line("a", &[[208.0, 380.0], [208.0, 104.0]])],
        ..Default::default()
    };
    assert_eq!([2.0, 3.0].map(|z| shown(&labels(&data), z)), [vec![0], vec![0, 1]]);
    // The same when the line is that of the less important one.
    (data.labels[0].priority, data.labels[1].priority) = (1, 2);
    assert_eq!([2.0, 3.0].map(|z| shown(&labels(&data), z)), [vec![0], vec![0, 1]]);
    // Under an icon it may go.
    let exits = vec![way(None, [208.0, 256.0], 2, None)];
    let icon =
        MapData { labels: vec![name("a", 1, [208.0, 100.0])], leaders: data.leaders.clone(), exits, ..data.clone() };
    assert_eq!(shown(&labels(&icon), 1.0), [0, 1]);
    // The hidden name's line is hidden too.
    let count = |zoom| draw(&labels(&data), zoom, None).0.vertices.len();
    assert_eq!(count(2.0), 12, "b and its glow");
    assert_eq!(count(3.0), 30, "a and its line have come in");
}

/// How far a name is from its place on the screen, by the zoom.
#[test]
fn a_name_comes_in_along_its_leader_when_the_map_is_drawn_much_larger() {
    // The map opens at 1.6: the sheet is 512 units high, and there is room for 820 pixels.
    let far = |zoom: f32| {
        let leader = line("a", &[[256.0, 256.0], [256.0, 156.0], [356.0, 156.0]]);
        let labels = labels(&MapData {
            labels: vec![name("a", 1, [356.0, 156.0])],
            leaders: vec![leader],
            ..Default::default()
        });
        let ends = labels.items[0].place(&view(zoom), [100.0, -100.0]);
        [ends[0] - CLIP.middle()[0], CLIP.middle()[1] - ends[1]]
    };
    assert_eq!([1.0, 1.6].map(far), [[100.0; 2], [160.0; 2]]);
    let near = NEAR / 2.0_f32.sqrt();
    for v in [3.3, 8.0, 16.0].map(far) {
        assert!((v[0] - near).abs() < 0.01 && (v[1] - near).abs() < 0.01, "{v:?}");
    }
    // On the way there it never jumps.
    let zooms = (0..2000).map(|n| far(1.0 + n as f32 / 100.0)[0]).collect::<Vec<_>>();
    assert!(zooms.windows(2).all(|w| (w[0] - w[1]).abs() < 1.1), "{zooms:?}");
}

#[test]
fn a_name_that_comes_in_keeps_clear_of_walls_or_glows() {
    let wall = |x: f32| vec![[x, 0.0], [x, 512.0]];
    let one = |walls| {
        let leader = line("a", &[[256.0, 256.0], [356.0, 256.0]]);
        let mut name = name("a", 1, [356.0, 258.25]);
        name.anchor = "start".into();
        labels(&MapData { labels: vec![name], leaders: vec![leader], walls, ..Default::default() })
    };
    let look = |l: &Labels| (l.items[0].reach.near * 100.0, l.items[0].sprites[0].color);
    let (thin, whole) = (faded(WHITE, 0.5), WHITE);
    assert_eq!(look(&one(vec![])), (NEAR, thin));
    assert_eq!(look(&one(vec![wall(200.0)])), (NEAR, thin), "a wall on the other side");
    // 90 pixels away it would lie on this one at the largest zooms.
    assert_eq!(look(&one(vec![wall(262.0)])), (NEAR * 1.25, thin));
    // And on this one at some zoom wherever it is.
    let labels_270 = one(vec![wall(270.0)]);
    assert!(labels_270.items[0].on_walls.iter().all(|n| n.is_some_and(|n| n > 0)));
    assert_eq!(look(&labels_270).1, whole);
    // What an exit is written on hides the wall.
    let mut data =
        MapData { labels: vec![name("a", 1, [356.0, 256.0])], walls: vec![wall(270.0)], ..Default::default() };
    data.leaders = vec![line("a", &[[256.0, 256.0], [356.0, 256.0]])];
    data.exits = vec![way(Some("a"), [256.0, 256.0], 1, Some(3))];
    assert_eq!(labels(&data).items[0].on_walls, [Some(0); NEARBY]);
}

#[test]
fn a_line_and_a_box() {
    let r = Rect { x: 10.0, y: 10.0, w: 10.0, h: 5.0 };
    for (line, yes) in [
        ([[0.0, 12.0], [30.0, 12.0]], true),
        ([[12.0, 12.0], [13.0, 13.0]], true),
        ([[15.0, 0.0], [15.0, 11.0]], true),
        ([[15.0, 0.0], [15.0, 9.0]], false),
        ([[0.0, 9.0], [30.0, 9.0]], false),
        ([[0.0, 14.0], [12.0, 26.0]], false),
        ([[12.0, 12.0], [12.0, 12.0]], true),
    ] {
        assert_eq!(crosses(line, r), yes, "{line:?}");
    }
}

#[test]
fn two_names_with_leaders_never_touch_while_they_come_in() {
    // Their places are close, and each name is on its own side at first.
    let at = |labels: &Labels, zoom: f32| labels.shown(&view(zoom)).map(|(_, r)| r).collect::<Vec<_>>();
    for (dx, dy) in [(5.0, 0.0), (0.0, 5.0), (3.0, -4.0), (20.0, 1.0)] {
        let labels = labels(&MapData {
            labels: vec![name("a", 1, [190.0, 200.0]), name("b", 1, [330.0, 215.0])],
            leaders: vec![
                line("a", &[[256.0, 256.0], [190.0, 200.0]]),
                line("b", &[[256.0 + dx, 256.0 + dy], [330.0, 215.0]]),
            ],
            ..Default::default()
        });
        assert_eq!(at(&labels, 1.7).len(), 2, "as on the composed map");
        for zoom in (100..4000).map(|n| n as f32 / 100.0) {
            if let [a, b] = at(&labels, zoom)[..] {
                let both = a.and(b);
                assert!(both.w <= 0.0 || both.h <= 0.0, "{dx} {dy} at {zoom}: {a:?} {b:?}");
            }
        }
    }
}

/// At the scale of the composed map a name that is turned there has its middle where it has it there.
#[test]
fn a_turned_name_is_upright_around_the_same_middle() {
    let mut turned = name("a", 1, [256.0, 256.0]);
    (turned.anchor, turned.rotate) = ("start".into(), -90.0);
    let labels = labels_of(vec![turned]);
    let (_, r) = labels.shown(&view(TEXT)).next().unwrap();
    let [x, y] = r.middle();
    // The text went up from its place, and is 90 long.
    assert!((x - 500.0).abs() < 6.0 && (y - (350.0 - 45.0)).abs() < 2.0 && r.w == 90.0, "{r:?}");
}

#[test]
fn a_name_that_could_not_be_drawn_leaves_its_place_to_others() {
    let mut long = name("a", 2, [256.0, 256.0]);
    long.lines.push(pack::Line { text: "missing".into(), x: 256.0, y: 266.0, font_size: None });
    let data = MapData { labels: vec![long, name("b", 1, [256.0, 261.0])], ..Default::default() };
    let mut labels = Labels::new(HERE, &data, &index(), FULL, &Theme::ours(Widget::Fullmap), &Words::ours());
    let request = labels.request(1, Widget::Fullmap, "", "");
    let mut places = places(&request);
    assert!(draw(&labels, 2.0, None).0.vertices.is_empty(), "no pictures yet");
    labels.drawn([1024.0; 2], places.clone());
    assert_eq!(shown(&labels, 100.0), [0], "b is in the very same place");
    let missing = |a: &Art| matches!(a, Art::Text { text, .. } if text == "missing");
    places[request.items.iter().position(missing).unwrap()] = OnSheet::default();
    labels.drawn([1024.0; 2], places);
    assert_eq!(shown(&labels, 1.0), [1]);
    labels.drawn([1.0; 2], Vec::new());
    assert!(shown(&labels, 1.0).is_empty());
}

#[test]
fn exits_can_be_clicked_where_they_can_be_seen() {
    let labels = labels(&MapData {
        labels: vec![name("plain", 6, [256.0, 100.0]), name("way", 1, [256.0, 256.0])],
        exits: vec![
            way(Some("way"), [256.0, 200.0], 1, Some(3)),
            way(None, [60.0, 256.0], 2, None),
            // Its name is not on the map.
            way(Some("gone"), [356.0, 256.0], 1, Some(3)),
        ],
        ..Default::default()
    });
    // The exits come first, those with names before the others.
    let does: Vec<_> = labels.items.iter().map(|i| i.exit.as_ref().map(|e| (e.does, e.known))).collect();
    let to_3 = Action::Go(MapId { zone: 1, map: 3 });
    assert_eq!(does, [Some((to_3, true)), Some((Action::GoZone(2), false)), Some((to_3, true)), None]);

    // At zoom 2 the window goes from 56 to 456 units, so the second one is cut at its left edge.
    let (_, buttons) = draw(&labels, 2.0, None);
    assert_eq!(buttons.iter().map(|b| b.does).collect::<Vec<_>>(), [to_3, Action::GoZone(2), to_3]);
    let cut = buttons[1].area;
    assert_eq!((cut.middle[0] - cut.half[0], cut.half[1]), (100.0, 11.0));
    assert!(cut.half[0] < 11.0);
    let (_, buttons) = draw(&labels, 3.0, None);
    assert_eq!(buttons.len(), 2, "the second one is outside");
}

#[test]
fn the_exit_under_the_mouse_is_brighter_and_an_icon_says_where_it_leads() {
    let exits = vec![way(Some("way"), [0.0; 2], 1, Some(3)), way(None, [256.0, 60.0], 2, None)];
    let labels = labels(&MapData { labels: vec![name("way", 6, [256.0; 2])], exits, ..Default::default() });
    let size = |mouse| draw(&labels, 1.0, mouse).0.vertices.len();
    let tips = [(1, Some(3)), (1, Some(0)), (1, None), (2, Some(3)), (9, None)];
    let tips = tips.map(|(zone, map)| leads_to(HERE, &index(), &way(None, [0.0; 2], zone, map), &Words::ours()));
    assert_eq!(tips, ["Map 3", "On this map", "Here", "There", "Zone 9"]);
    let still = size(Some([110.0, 60.0]));
    assert!(size(Some(CLIP.middle())) > still);
    let (list, buttons) = draw(&labels, 1.55, None);
    let icon = buttons[1].area.middle;
    let (lit, _) = draw(&labels, 1.55, Some(icon));
    // The tooltip has no room above the icon, which is at the window's upper edge.
    assert!(lit.vertices.len() > list.vertices.len() + 6 * 9);
    assert!(lit.vertices.iter().all(|v| v.y >= CLIP.y));
    let tips = |a: &Art| matches!(a, Art::Text { text, .. } if text == "There");
    assert!(labels.request(1, Widget::Fullmap, "", "").items.iter().any(tips));
}

#[test]
fn a_number_at_a_way_says_where_it_leads_and_a_name_does_not() {
    let number = |id: &str, at| pack::Label {
        lines: vec![pack::Line { text: "1".into(), x: at, y: 256.0, font_size: None }],
        ..name(id, 6, [at, 256.0])
    };
    // Two ways to the same map have the same number.
    let ids = ["sign.exit.zone_line:a.number", "sign.exit.zone_line:b.number", "exit.zone_line:c"];
    let places = [200.0, 256.0, 312.0];
    let labels = labels(&MapData {
        labels: ids.into_iter().zip(places).map(|(id, at)| number(id, at)).collect(),
        exits: ids.into_iter().zip(places).map(|(id, at)| way(Some(id), [at, 256.0], 2, Some(3))).collect(),
        ..Default::default()
    });
    let there = |a: &&Art| matches!(a, Art::Text { text, .. } if text == "There");
    assert_eq!(labels.art.iter().filter(there).count(), 1, "one picture for all of them");
    let titles = [0, 1, 2].map(|n| {
        // All of the plate that can be clicked, and nothing beside it.
        let (without, buttons) = draw(&labels, 2.0, None);
        let area = buttons[n].area;
        let corner = [area.middle[0] - area.half[0] + 1.0, area.middle[1] - area.half[1] + 1.0];
        let more = |mouse| draw(&labels, 2.0, Some(mouse)).0.vertices.len() - without.vertices.len();
        assert_eq!(more([corner[0] - 3.0, corner[1]]), 0);
        // The light on its plate and its text, and for a number the plate of the tooltip and its text.
        let light = labels.items[n].sprites.len() * 6;
        assert_eq!(more(corner) > light, n < 2, "{} and {light}", more(corner));
        labels.at(&view(2.0), CLIP, corner).unwrap().title
    });
    assert_eq!(titles, ["There", "There", "1"]);
}

#[test]
fn a_name_has_the_colour_that_the_map_gives_it() {
    for (colour, class) in [
        ("way_home", "way-home"),
        ("way_out", "way-out"),
        ("name_water", "name-water"),
        ("name", "name"),
        ("\"/>", "name"),
    ] {
        let label = pack::Label { colour: colour.into(), ..name("a", 1, [0.0; 2]) };
        let map = MapData { labels: vec![label], ..Default::default() };
        let labels = Labels::new(HERE, &map, &index(), FULL, &Theme::ours(Widget::Fullmap), &Words::ours());
        let request = labels.request(1, Widget::Fullmap, "", "");
        let start = format!("class=\"fill-{class}\"");
        assert!(
            matches!(&request.items[ICONS.len()], Art::Text { style, .. } if style.starts_with(&start)),
            "{colour}"
        );
    }
}

#[test]
fn what_a_file_says_cannot_leave_its_attribute() {
    let mut bad = name("a", 1, [0.0; 2]);
    bad.class = "x\"><use href='#a'/><g a=\"".into();
    bad.style.insert("fill".into(), "red".into());
    bad.style.insert("font-weight".into(), "\"&<".into());
    let labels = Labels::new(
        HERE,
        &MapData { labels: vec![bad], ..Default::default() },
        &index(),
        FULL,
        &Theme::ours(Widget::Fullmap),
        &Words::ours(),
    );
    let request = labels.request(1, Widget::Fullmap, "", "");
    let Some(Art::Text { style, .. }) = request.items.get(ICONS.len()) else { panic!("{request:?}") };
    // The colour is one of the look of the map, so neither the class nor the colour of the file is in it.
    assert!(style.starts_with("class=\"fill-name\"") && style.contains("font-weight=\"&quot;&amp;&lt;\""), "{style}");
    assert!(!style.contains('<'));
}

/// Like the windows of the game, the tip at an icon is one of those: its ground lies under the text, where the plate would be.
#[test]
fn a_tip_can_be_a_window_of_the_game() {
    let mut index = index();
    let home = r#"{"icon":"pin","layer":"travel","name":"Home","anchor":[0.5,0.5]}"#;
    index.kinds.insert("home".into(), serde_json::from_str(home).unwrap());
    let markers =
        r#"{"format":2,"labels":[],"leaders":[],"exits":[],"markers":[{"kind":"home","x":256,"y":256}],"walls":[]}"#;
    let data: MapData = serde_json::from_str(markers).unwrap();
    let mut labels = Labels::new(HERE, &data, &index, FULL, &Theme::ours(Widget::Fullmap), &Words::ours());
    labels.drawn([1024.0; 2], places(&labels.request(1, Widget::Fullmap, "", "")));
    let drawn = |game: Option<crate::theme::Game>| {
        let tex = crate::draw::Tex::Sheet(Widget::Fullmap);
        let places = vec![OnSheet { w: 40, h: 40, ..Default::default() }; sheet::MARKS];
        let sheet = sheet::Sheet { tex, size: [1024.0; 2], places, game };
        let mut list = DrawList::default();
        labels.draw_tip(&mut list, Some(&sheet), &view(2.0), CLIP, CLIP.middle());
        let of_window = list.batches.iter().filter(|b| b.tex == tex).map(|b| b.count).sum::<u32>();
        (of_window, list.vertices.len() as u32 - of_window)
    };
    let (none, plate) = drawn(None);
    assert!(none == 0 && plate > 6, "{plate}");
    let (window, text) = drawn(Some(crate::theme::Game { window: 1.0, ..Default::default() }));
    assert!(window > 0 && text == 6, "{window} {text}");
}
