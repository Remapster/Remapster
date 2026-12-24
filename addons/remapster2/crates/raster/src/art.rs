//! Icons, text, the mask and the frame.
use crate::{guarded, pack, svg};
use resvg::usvg::{FontdbResolver, Group, Node, Text, Tree};
use rm_core::{
    draw::Pixels,
    work::{Art, ArtRequest, Done, Place},
};
use std::path::Path;

/// The largest side of a picture. Old graphics cards take no more than this without asking.
const SIDE: u32 = 2048;

/// What cannot be drawn is left empty, so that one bad icon does not take the others with it.
pub fn draw(request: &ArtRequest, data: &Path, fonts: &FontdbResolver) -> Done {
    let css = &request.css;
    let items = request.items.iter().map(|item| {
        guarded(|| match item {
            Art::Icon { name, size } => icon(&data.join("icons").join(format!("{name}.svg")), *size, css, fonts),
            Art::Text { text, size, style } => line(text, *size, style, css, fonts),
        })
    });
    let (mut places, pictures): (Vec<_>, Vec<_>) = items.map(Result::unwrap_or_default).unzip();
    let sheet = pack_sheet(&mut places, &pictures);
    let whole = |text: &str| guarded(|| document(text, css, fonts)).unwrap_or(empty(1, 1));
    Done::Art { version: request.version, sheet, places, mask: whole(&request.mask), frame: whole(&request.frame) }
}

fn empty(w: u32, h: u32) -> Pixels {
    Pixels { w, h, data: vec![0; (w * h * 4) as usize] }
}

fn icon(file: &Path, size: u32, css: &str, fonts: &FontdbResolver) -> Result<(Place, Pixels), String> {
    check(size as f32, size as f32)?;
    let tree = svg::parse(&pack::read(file)?, css, fonts)?;
    let scale = [size as f32 / tree.size().width(), size as f32 / tree.size().height()];
    let pixels = svg::draw(&tree, scale, [0, 0], size, size, Vec::new());
    Ok((Place { w: size, h: size, ..Default::default() }, pixels))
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
fn line(text: &str, size: f32, style: &str, css: &str, fonts: &FontdbResolver) -> Result<(Place, Pixels), String> {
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
        return Ok((Place { advance: advance.0 - advance.1, ..Default::default() }, Pixels::default()));
    };
    // With outlines and glow.
    let ink = tree.root().abs_layer_bounding_box().ok_or("nothing to see")?;
    let (left, top) = (ink.left().floor(), ink.top().floor());
    let (w, h) = (ink.right().ceil() - left, ink.bottom().ceil() - top);
    check(w, h)?;
    let (w, h) = (w as u32, h as u32);
    let pixels = svg::draw(&tree, [1.0, 1.0], [left as i32, top as i32], w, h, Vec::new());
    Ok((Place { w, h, dx: left, dy: top, advance, ..Default::default() }, pixels))
}

/// How far the next text on the line is, from the font's own widths and not from the drawn shapes.
fn advance(tree: &Tree) -> Option<f32> {
    Some(find_text(tree.root())?.bounding_box().width())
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
fn pack_sheet(places: &mut [Place], pictures: &[Pixels]) -> Pixels {
    let mut order: Vec<usize> = (0..places.len()).filter(|i| places[*i].w > 0).collect();
    order.sort_by_key(|i| std::cmp::Reverse(places[*i].h));
    let (mut w, mut h) = (64, 64);
    while !arrange(places, &order, w, h) && h < SIDE {
        if w == h { w *= 2 } else { h *= 2 }
    }
    let mut sheet = empty(w, h);
    for i in order {
        let (place, picture) = (&mut places[i], &pictures[i]);
        if place.y + place.h > h {
            // The largest sheet is full.
            (place.w, place.h) = (0, 0);
            continue;
        }
        for (y, row) in picture.data.chunks_exact(place.w as usize * 4).enumerate() {
            let at = ((place.y as usize + y) * w as usize + place.x as usize) * 4;
            sheet.data[at..at + row.len()].copy_from_slice(row);
        }
    }
    sheet
}

/// False when they do not all fit.
fn arrange(places: &mut [Place], order: &[usize], w: u32, h: u32) -> bool {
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
