//! Icons, text, the mask and the frame.
use crate::{
    font, guarded,
    look::{Icons, Look},
    marker, skin, svg,
};
use resvg::usvg::{FontdbResolver, Group, Node, Text, Tree};
use rm_core::{
    draw::Pixels,
    sheet::GAME,
    work::{Art, ArtRequest, Done, OnSheet},
};
use std::collections::HashMap;

/// The largest side of a picture. Old graphics cards take no more than this without asking.
const SIDE: u32 = 2048;
/// The points of all letters of a line.
const POINTS: usize = 40_000;

/// What a sheet does not have though it was asked for.
#[derive(Default)]
pub struct Lacks {
    /// The names of the pictures that there are none of.
    pub missing: Vec<String>,
    /// How many had no room on it.
    pub left_out: usize,
}

pub fn draw(request: &ArtRequest, look: &Look) -> (Done, Lacks) {
    let (icons, fonts) = (look.icons(request.tone), &look.fonts);
    let (sheet, places, mut lacks) = sheet(request, icons, fonts);
    let left_out = lacks.left_out;
    let (widget, version) = (request.widget, request.version);
    if request.mask.is_empty() {
        return (Done::Art { widget, version, sheet, places, left_out, around: None }, lacks);
    }
    let whole = |text: &str| guarded(|| document(text, &request.css, fonts)).unwrap_or(empty(1, 1));
    let mut frame = whole(&request.frame);
    if let Some((name, size)) = &request.over_frame {
        let drawn = icons.get(name).and_then(|svg| guarded(|| icon(svg, *size, &request.css, fonts)));
        match drawn {
            Ok((_, picture)) => lay_over(&mut frame, &picture),
            Err(_) => lacks.missing.push(format!("{name}.svg")),
        }
    }
    (Done::Art { widget, version, sheet, places, left_out, around: Some([whole(&request.mask), frame]) }, lacks)
}

pub fn labels(request: &ArtRequest, look: &Look) -> (Done, Lacks) {
    let (sheet, places, lacks) = sheet(request, look.icons(request.tone), &look.fonts);
    (Done::Labels { version: request.version, sheet, places }, lacks)
}

pub fn pins(request: &ArtRequest, look: &Look) -> (Done, Lacks) {
    let (sheet, places, lacks) = sheet(request, look.icons(request.tone), &look.fonts);
    (Done::PinArt { version: request.version, sheet, places }, lacks)
}

pub fn moving(request: &ArtRequest, look: &Look) -> (Done, Lacks) {
    let (sheet, places, lacks) = sheet(request, look.icons(request.tone), &look.fonts);
    (Done::MovingArt { version: request.version, sheet, places }, lacks)
}

fn pin(
    symbol: &[u8],
    number: Option<&[u8]>,
    size: u32,
    [css, own]: [&str; 2],
    fonts: &FontdbResolver,
) -> Result<(OnSheet, Pixels), String> {
    let css = format!("{css}{own}");
    let (place, mut picture) = icon(symbol, size, &css, fonts)?;
    if let Some(number) = number {
        lay_over(&mut picture, &icon(number, size, &css, fonts)?.1);
    }
    Ok((place, picture))
}

/// Both have their colours multiplied by their alpha.
fn lay_over(ground: &mut Pixels, picture: &Pixels) {
    let rows =
        ground.data.chunks_exact_mut(ground.w as usize * 4).zip(picture.data.chunks_exact(picture.w as usize * 4));
    for (to, from) in rows {
        for (to, from) in to.as_chunks_mut::<4>().0.iter_mut().zip(from.as_chunks::<4>().0) {
            let left = 255 - u32::from(from[3]);
            for (to, from) in to.iter_mut().zip(from) {
                *to = from.saturating_add(((u32::from(*to) * left + 127) / 255) as u8);
            }
        }
    }
}

/// What cannot be drawn is left empty, so that one bad icon does not take the others with it. So is what the largest sheet has
/// no room for: the last ones of the request go without.
fn sheet(request: &ArtRequest, icons: &Icons, fonts: &FontdbResolver) -> (Pixels, Vec<OnSheet>, Lacks) {
    let (css, map_css) = (&request.css, &request.map_css);
    let (mut area, mut missing, mut left_out) = (0, Vec::new(), 0);
    // Many are the same: a word in a note and in the menu, or an icon that is there in two places.
    let mut first = HashMap::new();
    let same: Vec<usize> = request
        .items
        .iter()
        .enumerate()
        .map(|(n, item)| {
            let key = match item {
                Art::None => return n,
                Art::Icon { name, size, on_map } => (name, format!("{size} {on_map}"), ""),
                Art::Moving { name, size } => (name, format!("{size} moving"), ""),
                Art::Marker { name, size, whole, scale, .. } => (name, format!("{size} {whole} {scale}"), ""),
                Art::Text { text, size, style } => (text, format!("{size} text"), style.as_str()),
                Art::Pin { symbol, css, number, size } => (symbol, format!("{size} pin {number}"), css.as_str()),
            };
            *first.entry(key).or_insert(n)
        })
        .collect();
    let items = request.items.iter().enumerate().map(|(n, item)| {
        // Stops before the pictures, which are all in memory together, take more of it than the largest sheet.
        if same[n] != n {
            return Default::default();
        }
        if area > SIDE * SIDE {
            left_out += usize::from(*item != Art::None);
            return Default::default();
        }
        let drawn = match item {
            Art::None => Err(String::new()),
            Art::Icon { name, size, .. } if let Some(n) = GAME.iter().position(|of| of == name) => {
                let game = icons.game.as_ref().map(|game| [&game.pattern, &game.frame][n]);
                let picture = game.map(|picture| skin::scaled(picture, *size, n == 0));
                let place = OnSheet { w: *size, h: *size, ..Default::default() };
                picture.map(|picture| (place, picture)).ok_or_else(|| {
                    missing.push(name.clone());
                    String::new()
                })
            }
            Art::Icon { name, size, on_map } => file(icons, name, &mut missing)
                .and_then(|svg| guarded(|| icon(svg, *size, if *on_map { map_css } else { css }, fonts))),
            Art::Moving { name, size } => {
                file(icons, name, &mut missing).and_then(|svg| guarded(|| cut(svg, *size, map_css, fonts)))
            }
            Art::Marker { name, size, whole, scale, plate } => {
                let drawn = match icons.marker(name) {
                    Ok(png) if marker::is_png(png) => guarded(|| marker::draw(png, *whole, *scale)).map(|picture| {
                        let (w, h) = (picture.w, picture.h);
                        (OnSheet { w, h, ..Default::default() }, picture)
                    }),
                    Ok(svg) => guarded(|| icon(svg, *size, map_css, fonts)),
                    Err(e) => {
                        missing.extend((!e.is_empty()).then(|| format!("{name}.png")));
                        Err(e)
                    }
                };
                // Without its plate it is there all the same.
                let under =
                    plate.as_ref().and_then(|(name, by)| file(icons, name, &mut missing).ok().map(|svg| (svg, *by)));
                match (drawn, under) {
                    (Ok(marker), Some((svg, by))) => {
                        Ok(guarded(|| on_plate(&marker, svg, by, map_css, fonts)).unwrap_or(marker))
                    }
                    (drawn, _) => drawn,
                }
            }
            Art::Text { text, size, style } => guarded(|| line(text, *size, style, css, fonts)),
            Art::Pin { symbol, css: own, number, size } => {
                let mut find = |name: String| file(icons, &name, &mut missing).ok();
                // Without the picture of its number it is there all the same.
                let number = (*number > 0).then(|| find(format!("pin-number-{number}"))).flatten();
                let symbol = find(format!("pin-{symbol}")).ok_or_else(String::new);
                symbol.and_then(|svg| guarded(|| pin(svg, number, *size, [map_css, own], fonts)))
            }
        };
        let (place, picture) = drawn.unwrap_or_default();
        area += place.w * place.h;
        (place, picture)
    });
    let (mut places, pictures): (Vec<_>, Vec<_>) = items.unzip();
    let sheet = pack_sheet(&mut places, &pictures, &mut left_out);
    (0..places.len()).for_each(|n| places[n] = places[same[n]]);
    (sheet, places, Lacks { missing, left_out })
}

fn empty(w: u32, h: u32) -> Pixels {
    Pixels { w, h, data: vec![0; (w * h * 4) as usize] }
}

/// The file of an icon. `missing`: gets its name if there is none.
fn file<'a>(icons: &'a Icons, name: &str, missing: &mut Vec<String>) -> Result<&'a [u8], String> {
    icons.get(name).inspect_err(|e| missing.extend((!e.is_empty()).then(|| format!("{name}.svg"))))
}

fn icon(svg: &[u8], size: u32, css: &str, fonts: &FontdbResolver) -> Result<(OnSheet, Pixels), String> {
    check(size as f32, size as f32)?;
    let tree = svg::parse(svg, css, fonts)?;
    let scale = [size as f32 / tree.size().width(), size as f32 / tree.size().height()];
    let pixels = svg::draw(&tree, scale, [0, 0], size, size, Vec::new());
    Ok((OnSheet { w: size, h: size, ..Default::default() }, pixels))
}

/// An icon without what is empty around it, but for one pixel on each side, where filtering makes its edge soft.
fn cut(svg: &[u8], size: u32, css: &str, fonts: &FontdbResolver) -> Result<(OnSheet, Pixels), String> {
    let side = size as f32;
    check(side, side)?;
    let tree = svg::parse(svg, css, fonts)?;
    let scale = [side / tree.size().width(), side / tree.size().height()];
    let ink = tree.root().abs_layer_bounding_box().ok_or("nothing to see")?;
    let inside = |from: f32, to: f32, by: f32| {
        [(from * by).floor() - 1.0, (to * by).ceil() + 1.0].map(|v| v.clamp(-1.0, side + 1.0))
    };
    let [[left, right], [top, bottom]] =
        [inside(ink.left(), ink.right(), scale[0]), inside(ink.top(), ink.bottom(), scale[1])];
    let (w, h) = (right - left, bottom - top);
    check(w, h)?;
    let (w, h) = (w as u32, h as u32);
    let pixels = svg::draw(&tree, scale, [left as i32, top as i32], w, h, Vec::new());
    Ok((OnSheet { w, h, dx: left - side / 2.0, dy: top - side / 2.0, ..Default::default() }, pixels))
}

/// A marker in the middle of its plate, which is `by` times as large as the longer side of it.
fn on_plate(
    (_, picture): &(OnSheet, Pixels),
    plate: &[u8],
    by: f32,
    css: &str,
    fonts: &FontdbResolver,
) -> Result<(OnSheet, Pixels), String> {
    let side = picture.w.max(picture.h) as f32 * by;
    // As much on each side, so that the marker stays on whole pixels.
    let [left, top] = [picture.w, picture.h].map(|v| ((side - v as f32) / 2.0).round().max(0.0) as u32);
    let (w, h) = (picture.w + 2 * left, picture.h + 2 * top);
    check(w as f32, h as f32)?;
    let tree = svg::parse(plate, css, fonts)?;
    let scale = [w as f32 / tree.size().width(), h as f32 / tree.size().height()];
    let mut whole = svg::draw(&tree, scale, [0, 0], w, h, Vec::new());
    let mut middle = empty(w, h);
    for (y, row) in picture.data.chunks_exact(picture.w as usize * 4).enumerate() {
        let at = ((top as usize + y) * w as usize + left as usize) * 4;
        middle.data[at..at + row.len()].copy_from_slice(row);
    }
    lay_over(&mut whole, &middle);
    Ok((OnSheet { w, h, dx: left as f32, dy: top as f32, ..Default::default() }, whole))
}

fn document(text: &str, css: &str, fonts: &FontdbResolver) -> Result<Pixels, String> {
    let tree = svg::parse(text.as_bytes(), css, fonts)?;
    let (w, h) = (tree.size().width().ceil(), tree.size().height().ceil());
    check(w, h)?;
    let (w, h) = ((w as u32).next_power_of_two(), (h as u32).next_power_of_two());
    Ok(svg::draw(&tree, [1.0, 1.0], [0, 0], w, h, Vec::new()))
}

fn check(w: f32, h: f32) -> Result<(), String> {
    let good = 1.0..=SIDE as f32;
    if good.contains(&w) && good.contains(&h) { Ok(()) } else { Err(format!("{w} by {h} pixels")) }
}

/// The picture is cut at whole pixels around the start of the line, so that text put on a whole pixel is as sharp as drawn.
fn line(text: &str, size: f32, style: &str, css: &str, fonts: &FontdbResolver) -> Result<(OnSheet, Pixels), String> {
    let read = |text: &str| {
        let text = text.replace('&', "&amp;").replace('<', "&lt;");
        let svg = format!(
            "<svg xmlns='http://www.w3.org/2000/svg' width='1' height='1'>\
             <text xml:space='preserve' font-size='{size}' {style}>{text}</text></svg>"
        );
        svg::parse(svg.as_bytes(), css, fonts)
    };
    let tree = read(text)?;
    let Some(advance) = advance(&tree) else {
        // usvg leaves out text that shows nothing, so a space is measured between two letters.
        let [with, without] = [format!("x{text}x"), "xx".into()].map(|t| read(&t).ok().and_then(|t| advance(&t)));
        let advance = with.zip(without).ok_or("no font")?;
        return Ok((OnSheet { advance: advance.0 - advance.1, ..Default::default() }, Pixels::default()));
    };
    // The file of the font was looked at, but not each letter that there is, nor as thick and wide as here.
    let tall = find_text(tree.root()).and_then(|t| t.flattened().abs_bounding_box()).map_or(0.0, |ink| ink.height());
    let points = font::points(tree.root());
    if advance > SIDE as f32 || tall > font::WIDE * size || points > POINTS.min(font::POINTS * text.chars().count()) {
        return Err("its letters are too large".into());
    }
    // With outlines and glow.
    let ink = tree.root().abs_layer_bounding_box().ok_or("nothing to see")?;
    let (left, top) = (ink.left().floor(), ink.top().floor());
    let (w, h) = (ink.right().ceil() - left, ink.bottom().ceil() - top);
    check(w, h)?;
    let (w, h) = (w as u32, h as u32);
    let pixels = svg::draw(&tree, [1.0, 1.0], [left as i32, top as i32], w, h, Vec::new());
    Ok((OnSheet { w, h, dx: left, dy: top, advance, ..Default::default() }, pixels))
}

/// How far the next text on the line is, from the font's own widths and not from the drawn shapes. A `transform` in the style counts.
fn advance(tree: &Tree) -> Option<f32> {
    Some(find_text(tree.root())?.abs_bounding_box().width())
}

fn find_text(group: &Group) -> Option<&Text> {
    group.children().iter().find_map(|node| match node {
        Node::Text(text) => Some(&**text),
        Node::Group(group) => find_text(group),
        _ => None,
    })
}

/// Puts the pictures side by side in rows, on the smallest sheet that holds them all. An empty pixel between them keeps
/// filtering from mixing them.
/// `left_out`: counts those that it has no room for.
fn pack_sheet(places: &mut [OnSheet], pictures: &[Pixels], left_out: &mut usize) -> Pixels {
    let mut order: Vec<usize> = (0..places.len()).filter(|i| places[*i].w > 0).collect();
    order.sort_by_key(|i| std::cmp::Reverse(places[*i].h));
    // Not smaller than the widest and the highest one.
    let least = |side: fn(&OnSheet) -> u32| places.iter().map(side).max().unwrap_or(0).next_power_of_two().max(64);
    let (mut w, mut h) = (least(|p| p.w), least(|p| p.h));
    while !arrange(places, &order, w, h) {
        if w.min(h) < SIDE {
            if w <= h {
                w *= 2
            } else {
                h *= 2
            }
            continue;
        }
        // The largest sheet is full.
        let last = order.iter().copied().max().expect("nothing always fits");
        let keep = last - last / 16;
        let before = order.len();
        order.retain(|i| *i < keep);
        *left_out += before - order.len();
        places[keep..].fill(OnSheet::default());
    }
    let mut sheet = empty(w, h);
    for i in order {
        let (place, picture) = (places[i], &pictures[i]);
        for (y, row) in picture.data.chunks_exact(place.w as usize * 4).enumerate() {
            let at = ((place.y as usize + y) * w as usize + place.x as usize) * 4;
            sheet.data[at..at + row.len()].copy_from_slice(row);
        }
    }
    sheet
}

/// False when they do not all fit.
fn arrange(places: &mut [OnSheet], order: &[usize], w: u32, h: u32) -> bool {
    let (mut x, mut y, mut row) = (0, 0, 0);
    let mut fits = true;
    for i in order {
        let place = &mut places[*i];
        if x + place.w > w {
            (x, y, row) = (0, y + row, 0);
        }
        (place.x, place.y) = (x, y);
        x += place.w + 1;
        row = row.max(place.h + 1);
        fits &= place.w <= w && place.y + place.h <= h;
    }
    fits
}
