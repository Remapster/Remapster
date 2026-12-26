//! SVG text to pixels, within limits.
use resvg::{
    tiny_skia::{PathSegment, PixmapMut, Point, Transform},
    usvg::{
        FontdbResolver, Group, ImageHrefResolver, Node as Drawn, Options, Resolvers, Tree, fontdb,
        roxmltree::{Document, Node, ParsingOptions},
    },
};
use rm_core::{draw::Pixels, read::Mistake, theme::Theme};
use std::collections::HashMap;

// The sample maps reach 1652 elements, 9 levels, 1.5 KB of style rules and a weight of 4 MB.
const NODES: u32 = 50_000;
const DEPTH: u32 = 16;
const STYLE: usize = 64 << 10;
const WEIGHT: usize = 16 << 20;
/// The same for one picture of a theme, of which ours reach 30 KB.
const PICTURE: usize = 1 << 20;
/// Those that a picture can have of <mask> and <clipPath> together. Each that uses the next takes a picture as large as the whole.
const MASKS: usize = 16;
/// How far beside the picture a shape may be, by the size of the picture. The numbers that tiny-skia counts with run over far out,
/// and it can end the program then instead of telling us.
const BESIDE: f32 = 10.0;
/// No number in it can be larger. Of a long and narrow arc usvg makes the more curves the longer it is, without an end.
const NUMBER: f64 = 1e6;
/// The dashes of all its lines.
const DASHES: f32 = 10_000.0;
const XLINK: &str = "http://www.w3.org/1999/xlink";

/// Our own fonts and never the system's, so that a map looks the same on every PC.
pub fn fonts(mut fonts: fontdb::Database) -> FontdbResolver {
    // For a family that we do not have.
    fonts.set_serif_family("Crimson Pro");
    FontdbResolver::new(move || fonts)
}

/// Looks at a picture of a theme, which can come from anybody: gives back its weight, or what is wrong with it in plain words.
/// `colours`: what its classes can name.
pub fn check(svg: &[u8], css: &str, fonts: &FontdbResolver, colours: &[&str]) -> Result<usize, Mistake> {
    let says = |line: usize, says: String| Err(Mistake { line, says });
    let Ok(text) = std::str::from_utf8(svg) else {
        return says(1, "This is not the text of an SVG. Save the picture as \"Plain SVG\".".into());
    };
    let xml = ParsingOptions { allow_dtd: false, nodes_limit: NODES, ..Default::default() };
    let document = match Document::parse_with_options(text, xml) {
        Ok(document) => document,
        Err(e) => {
            // It ends with the place, which comes before it here.
            let (at, all) = (e.pos(), e.to_string());
            let what = all.strip_suffix(&format!(" at {at}")).unwrap_or(&all);
            if let Some((before, part)) = text.split_once("<!DOCTYPE") {
                let n = 1 + before.matches('\n').count();
                let to = if part.split('>').next().is_some_and(|p| p.contains('[')) { "]>" } else { ">" };
                return says(
                    n,
                    format!("Take out the part from <!DOCTYPE to the next {to}, or save the picture as \"Plain SVG\"."),
                );
            }
            return says(
                at.row as usize,
                format!("The picture is broken here: {what}. Save it again as \"Plain SVG\"."),
            );
        }
    };
    let line = |node: Node| document.text_pos_at(node.range().start).row as usize;
    let mut masks = 0;
    for node in document.descendants().filter(|n| n.is_element()) {
        let name = node.tag_name().name();
        if ["marker", "pattern", "filter", "image"].contains(&name) {
            return says(line(node), format!("The map cannot draw a <{name}>. Use plain shapes instead of it."));
        }
        if name == "text" {
            let what = "The map cannot draw letters in a picture. Turn them into paths in your drawing program.";
            return says(line(node), what.into());
        }
        masks += usize::from(["mask", "clipPath"].contains(&name));
        if masks > MASKS {
            return says(line(node), format!("The picture has more than {MASKS} masks and clips. Use fewer of them."));
        }
        let mut texts =
            node.attributes().map(|a| (a.name() == "href", a.value())).chain(node.text().map(|t| (false, t)));
        if let Some(to) = texts.find_map(|(link, text)| if link { outside(text) } else { address(text) }) {
            let to: String = to.chars().filter(|c| !c.is_control()).take(40).collect();
            let what = "A picture can only use what is in the same file.";
            return says(line(node), format!("This leads out of the picture: \"{to}\". {what}"));
        }
        let numbers = node.attributes().filter(|a| a.namespace().is_none() && !["id", "class"].contains(&a.name()));
        if let Some(number) = numbers.map(|a| a.value()).chain(node.text()).find_map(huge) {
            let number: String = number.chars().take(20).collect();
            return says(line(node), format!("The number {number} is too large. Draw everything inside the picture."));
        }
        let classes = node.attribute("class").unwrap_or_default().split_whitespace();
        for class in classes {
            let colour = class.strip_prefix("fill-").or_else(|| class.strip_prefix("stroke-"));
            if let Some(colour) = colour.filter(|c| !colours.contains(c)) {
                let all = colours.join(", ");
                return says(line(node), format!("There is no colour \"{colour}\". There can be: {all}."));
            }
        }
    }
    let draws = |why: String| {
        let says = format!("The map cannot draw this picture: {why}. Save it again as \"Plain SVG\".");
        Err(Mistake { line: 1, says })
    };
    let weight = match weigh(&document) {
        Ok(weight) if weight <= PICTURE => weight,
        Ok(_) => return draws("too many shapes".into()),
        Err(why) => return draws(why),
    };
    match parse(svg, css, fonts) {
        Ok(tree) if !is_near(&tree) => {
            says(1, "A shape or a line of this picture is much larger than the picture. Make it smaller.".into())
        }
        Ok(tree) if dashes(&tree) > DASHES => {
            says(1, format!("The dashed lines of this picture have more than {DASHES} dashes. Make them longer."))
        }
        Ok(_) => Ok(weight),
        Err(why) => draws(why),
    }
}

/// What a link leads to, unless that is in the picture itself.
fn outside(link: &str) -> Option<&str> {
    let link = link.trim();
    (!link.starts_with('#')).then_some(link)
}

/// The first address in a style rule or an attribute that leads out of the picture.
fn address(text: &str) -> Option<&str> {
    let lower = text.to_ascii_lowercase();
    let import = lower.find("@import").map(|at| &text[at..]);
    let mut links = lower.match_indices("url").filter_map(|(at, _)| text[at + 3..].trim_start().strip_prefix('('));
    links.find_map(|link| outside(link.split(')').next()?.trim().trim_matches(['"', '\'']))).or(import)
}

/// The first number that is too large. What follows a # is a colour or a name.
fn huge(text: &str) -> Option<&str> {
    let run = |from: usize, of: fn(&u8) -> bool| from + text.as_bytes()[from..].iter().take_while(|b| of(b)).count();
    let next = |at: usize, of: &[u8]| text.as_bytes().get(at).is_some_and(|b| of.contains(b));
    let mut at = 0;
    while at < text.len() {
        let start = at;
        if next(at, b"#") {
            at = run(at + 1, |b| b.is_ascii_alphanumeric() || b"-_".contains(b));
            continue;
        }
        at = run(at, u8::is_ascii_digit);
        if next(at, b".") {
            at = run(at + 1, u8::is_ascii_digit);
        }
        if at == start {
            at += 1;
            continue;
        }
        if next(at, b"eE") {
            let power = at + 1 + usize::from(next(at + 1, b"+-"));
            let end = run(power, u8::is_ascii_digit);
            at = if end > power { end } else { at };
        }
        if text[start..at].parse().is_ok_and(|number: f64| number > NUMBER) {
            return Some(&text[start..at]);
        }
    }
    None
}

/// Whether nothing is far beside the picture, with the width of its lines.
fn is_near(tree: &Tree) -> bool {
    fn all(group: &Group, far: f32) -> bool {
        group.children().iter().all(|node| match node {
            Drawn::Group(group) => all(group, far),
            Drawn::Text(text) => all(text.flattened(), far),
            Drawn::Image(_) => true,
            Drawn::Path(path) => {
                // The handles of its curves too, which can be farther out than the curve.
                let place = path.abs_transform();
                let mut handles = path.data().points().to_vec();
                place.map_points(&mut handles);
                let near = |at: f32| at.abs() <= far;
                handles.iter().all(|at| near(at.x) && near(at.y))
                    && path
                        .abs_stroke_bounding_box()
                        .is_some_and(|b| near(b.left()) && near(b.top()) && near(b.right()) && near(b.bottom()))
            }
        })
    }
    let far = tree.size().width().max(tree.size().height()) * BESIDE;
    all(tree.root(), far)
        && tree.clip_paths().iter().all(|clip| all(clip.root(), far))
        && tree.masks().iter().all(|mask| all(mask.root(), far))
}

/// How many dashes all lines have, or a few more.
fn dashes(tree: &Tree) -> f32 {
    fn of(group: &Group) -> f32 {
        let one = |node: &Drawn| match node {
            Drawn::Group(group) => of(group),
            Drawn::Text(text) => of(text.flattened()),
            Drawn::Path(path) => {
                let Some(dashes) = path.stroke().and_then(|s| s.dasharray()) else { return 0.0 };
                let (mut from, mut start, mut length) = (Point::zero(), Point::zero(), 0.0);
                for part in path.data().segments() {
                    // A curve is no longer than the way along its handles.
                    let points: &[Point] = match &part {
                        PathSegment::MoveTo(to) => {
                            (from, start) = (*to, *to);
                            continue;
                        }
                        PathSegment::LineTo(to) => &[*to],
                        PathSegment::QuadTo(a, to) => &[*a, *to],
                        PathSegment::CubicTo(a, b, to) => &[*a, *b, *to],
                        PathSegment::Close => &[start],
                    };
                    for to in points {
                        length += from.distance(*to);
                        from = *to;
                    }
                }
                let all = length / dashes.iter().sum::<f32>() * dashes.len() as f32;
                if all.is_nan() { f32::INFINITY } else { all }
            }
            Drawn::Image(_) => 0.0,
        };
        group.children().iter().map(one).sum()
    }
    let clips = tree.clip_paths().iter().map(|clip| of(clip.root())).sum::<f32>();
    of(tree.root()) + clips + tree.masks().iter().map(|mask| of(mask.root())).sum::<f32>()
}

/// `css` wins over the attributes of the document's elements.
pub fn parse(svg: &[u8], css: &str, fonts: &FontdbResolver) -> Result<Tree, String> {
    let text = std::str::from_utf8(svg).map_err(|e| e.to_string())?;
    // No DTD: its entities can make a small file huge.
    let xml = ParsingOptions { allow_dtd: false, nodes_limit: NODES, ..Default::default() };
    let document = Document::parse_with_options(text, xml).map_err(|e| e.to_string())?;
    weigh(&document)?;
    let options = Options {
        font_family: "Crimson Pro".into(),
        style_sheet: (!css.is_empty()).then(|| css.into()),
        max_depth: DEPTH,
        ..Default::default()
    };
    // The default would open any file that an <image> names.
    let image_href =
        ImageHrefResolver { resolve_data: Box::new(|_, _, _, _| None), resolve_string: Box::new(|_, _, _| None) };
    Tree::from_xmltree(&document, &options, &Resolvers { image_href, font: fonts }).map_err(|e| e.to_string())
}

/// Whether there is enough to see in a picture as small as a dot: a twentieth of it, no more see-through than the colours of the
/// dots may be.
pub fn shows(svg: &[u8], css: &str, fonts: &FontdbResolver) -> Result<bool, String> {
    const SIZE: u32 = 24;
    let tree = parse(svg, css, fonts)?;
    let scale = [SIZE as f32 / tree.size().width(), SIZE as f32 / tree.size().height()];
    let picture = draw(&tree, scale, [0, 0], SIZE, SIZE, Vec::new());
    let seen = picture.data.as_chunks::<4>().0.iter().filter(|p| p[3] >= Theme::LEAST_ALPHA).count();
    Ok(seen >= (SIZE * SIZE / 20) as usize)
}

/// Roughly the memory of the document in bytes once every <use> is replaced by what it shows. A few hundred bytes of nested
/// ones are enough for millions of shapes, and running out of memory would end the game.
fn weigh(document: &Document) -> Result<usize, String> {
    // Of two elements with the same id usvg takes the first, and of two hrefs the one without a namespace.
    let mut ids = HashMap::new();
    for node in document.descendants() {
        if let Some(id) = node.attribute("id") {
            ids.entry(id).or_insert(node);
        }
    }
    let (mut weight, mut style) = (0, 0);
    let mut left = vec![document.root_element()];
    while let Some(node) = left.pop() {
        weight += 256 + node.attributes().map(|a| a.value().len()).sum::<usize>();
        // Also ends a <use> that shows itself.
        if weight > WEIGHT {
            return Err("too many shapes".into());
        }
        left.extend(node.children().filter(|c| c.is_element()));
        match node.tag_name().name() {
            "use" => {
                // `attribute("href")` would take the first of any namespace.
                let href = |space| node.attributes().find(|a| a.name() == "href" && a.namespace() == space);
                let target = href(None).or_else(|| href(Some(XLINK))).and_then(|a| a.value().strip_prefix('#'));
                left.extend(target.and_then(|id| ids.get(id)));
            }
            "style" => style += node.text().map_or(0, str::len),
            // A marker is drawn once per point of a path, the others make pictures of their own as large as they like. Nothing
            // here counts either, and no map has any.
            name @ ("marker" | "pattern" | "filter") => return Err(format!("a {name}")),
            _ => {}
        }
    }
    if style > STYLE { Err("too many style rules".into()) } else { Ok(weight) }
}

/// A picture of `w` by `h` pixels: the document `scale` times its size, with its pixel `from` in the top left corner.
pub fn draw(tree: &Tree, scale: [f32; 2], from: [i32; 2], w: u32, h: u32, mut data: Vec<u8>) -> Pixels {
    data.clear();
    data.resize((w * h * 4) as usize, 0);
    let mut picture = PixmapMut::from_bytes(&mut data, w, h).expect("a picture has a size");
    let place = Transform::from_row(scale[0], 0.0, 0.0, scale[1], -from[0] as f32, -from[1] as f32);
    resvg::render(tree, place, &mut picture);
    for pixel in data.as_chunks_mut::<4>().0 {
        pixel.swap(0, 2);
    }
    Pixels { w, h, data }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn refused(body: &str) -> String {
        let svg = format!("<svg xmlns='http://www.w3.org/2000/svg' width='64' height='64'>{body}</svg>");
        parse(svg.as_bytes(), "", &FontdbResolver::default()).unwrap_err()
    }

    #[test]
    fn a_document_that_would_grow_too_large_is_refused() {
        assert!(refused(&format!("{}{}", "<g>".repeat(100_000), "</g>".repeat(100_000))).contains("nodes limit"));
        assert!(refused(&format!("{}{}", "<g>".repeat(100), "</g>".repeat(100))).contains("nodes limit"));
        assert_eq!(refused("<g id='a'><use href='#a'/></g>"), "too many shapes");
        let mut billion = "<rect id='u0' width='1' height='1'/>".to_string();
        for i in 1..10 {
            billion += &format!("<g id='u{i}'>{}</g>", format!("<use href='#u{}'/>", i - 1).repeat(10));
        }
        assert_eq!(refused(&billion), "too many shapes");
        assert_eq!(refused(&format!("<style>{}</style>", "a{fill:red}".repeat(6000))), "too many style rules");
        // The first of two with one id counts, and the href without a namespace.
        assert_eq!(refused(&format!("{}<rect id='u9'/>", billion)), "too many shapes");
        let twice = format!("<g xmlns:x='{XLINK}'><rect id='r'/><use x:href='#r' href='#a'/></g>");
        assert_eq!(refused(&format!("<g id='a'>{twice}</g>")), "too many shapes");
        for name in ["marker", "pattern", "filter"] {
            assert_eq!(refused(&format!("<{name} id='m'/>")), format!("a {name}"));
        }
    }

    #[test]
    fn entities_are_refused() {
        let svg = "<!DOCTYPE svg [<!ENTITY a 'b'>]><svg xmlns='http://www.w3.org/2000/svg' width='1' height='1'/>";
        assert!(parse(svg.as_bytes(), "", &FontdbResolver::default()).unwrap_err().contains("DTD"));
    }

    #[test]
    fn no_picture_is_loaded() {
        // A red pixel as data, and the same file by name.
        let png = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8DwHwAFBQIAX8jx0gAAAABJRU5ErkJggg==";
        let file = std::env::temp_dir().join(format!("remapster2-{}.svg", std::process::id()));
        std::fs::write(
            &file,
            "<svg xmlns='http://www.w3.org/2000/svg' width='9' height='9'><path d='M0 0h9v9z'/></svg>",
        )
        .unwrap();
        let svg = format!(
            "<svg xmlns='http://www.w3.org/2000/svg' width='8' height='8'>\
             <image width='8' height='8' href='data:image/png;base64,{png}'/><image width='8' height='8' href='{}'/></svg>",
            file.display()
        );
        let tree = parse(svg.as_bytes(), "", &FontdbResolver::default());
        std::fs::remove_file(&file).unwrap();
        assert!(!tree.unwrap().root().has_children());
    }

    fn checked(body: &str) -> Result<usize, String> {
        let space = format!("xmlns='http://www.w3.org/2000/svg' xmlns:x='{XLINK}'");
        let svg = format!("<svg {space} width='64' height='64'>\n{body}</svg>");
        check(svg.as_bytes(), "", &FontdbResolver::default(), &["ink"]).map_err(|m| format!("{}: {}", m.line, m.says))
    }

    #[test]
    fn a_picture_leads_nowhere() {
        for body in [
            "<use href='#a'/><rect id='a' fill='url(#b)' width='9' height='9'/>",
            "<g style='fill: url( \"#b\" )'/><use x:href=' #a'/>",
            "<g id='curl'/><title>an url</title>",
        ] {
            assert!(checked(body).is_ok(), "{body}: {:?}", checked(body));
        }
        for body in [
            "<use href='other.svg#a'/>",
            "<use x:href='file:///C:/a'/>",
            "<use href='#a' x:href='\\\\host\\a'/>",
            "<a href='http://example.com'/>",
            "<g fill='url(http://example.com/a)'/>",
            "<g fill='url(#a) url(b.svg)'/>",
            "<g style='fill:URL(\"a.svg\")'/>",
            "<g clip-path='url (a.svg#b)'/>",
            "<style>g { mask: url('a.svg#b') }</style>",
            "<style>@IMPORT 'a.css';</style>",
        ] {
            assert!(checked(body).is_err_and(|e| e.starts_with("2: This leads out")), "{body}: {:?}", checked(body));
        }
    }

    #[test]
    fn a_picture_that_takes_too_long_or_too_much_is_refused() {
        let clips = |n: usize| {
            let one =
                |n: usize| format!("<clipPath id='c{n}' clip-path='url(#c{})'><path d='M0 0h9v9z'/></clipPath>", n + 1);
            (0..n).map(one).collect::<String>() + "<path clip-path='url(#c0)' d='M0 0h9v9z'/>"
        };
        assert!(checked(&clips(MASKS)).is_ok());
        assert!(checked(&clips(MASKS + 1)).unwrap_err().contains("more than 16 masks and clips"));
        let shapes = |n: usize| format!("<rect id='r'/>{}", "<use href='#r'/>".repeat(n));
        assert!(checked(&shapes(1500)).is_ok());
        assert!(checked(&shapes(3000)).unwrap_err().contains("too many shapes"));
        let line = |more: &str| format!("<path fill='none' stroke='#fff' d='M0 0H600z' stroke-dasharray='{more}'/>");
        assert!(checked(&line("1 1")).is_ok());
        assert!(checked(&line("0.1 0.09")).unwrap_err().contains("10000 dashes"));
        for far in [
            "<path d='M0 0H9e5V9z'/>",
            "<path stroke='#fff' stroke-width='999999' d='M0 0H9'/>",
            "<rect x='-900' width='9' height='9'/>",
        ] {
            assert!(checked(far).unwrap_err().contains("much larger"), "{far}");
        }
        // The first of these would never end.
        for (body, number) in [
            ("<path d='M0 0A1 1e300 0 0 1 9 9'/>", "1e300"),
            ("<path d='M0 0a1-1e30 0 0 1 9 9'/>", "1e30"),
            ("<path d='M0 0A1.5.5e+99 0 0 1 9 9'/>", ".5e+99"),
            ("<rect rx='1E30' ry='1' width='9' height='9'/>", "1E30"),
            ("<path style='stroke-width:1000001' d='M0 0H9'/>", "1000001"),
            ("<style>path { stroke-width: 1e9px }</style>", "1e9"),
        ] {
            let why = checked(body).unwrap_err();
            assert!(why.contains(&format!("The number {number} is too large")), "{body}: {why}");
        }
        let fine = "<path id='p1e99' fill='#9e9999' stroke='url(#a-1e99)' d='M0 0L1e1.5e1L1e-9 9z'/>";
        assert_eq!(checked(fine).err(), None);
        assert!(checked("<rect x='-90' width='200' height='99'/>").is_ok());
        assert!(checked("<text>A</text>").unwrap_err().contains("Turn them into paths"));
        let mask = |body: &str| format!("<mask id='m'>{body}</mask><path mask='url(#m)' d='M0 0h9v9z'/>");
        assert!(checked(&mask(&line("0.1 0.09"))).unwrap_err().contains("10000 dashes"));
        assert!(checked(&line("1e-30")).unwrap_err().contains("10000 dashes"));
    }
}
