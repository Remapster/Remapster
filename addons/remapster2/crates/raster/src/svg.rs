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
/// The same for one picture of a theme, of which ours reach 5 KB, with what `price` adds.
const PICTURE: usize = 1 << 20;
/// Those that a picture can have of <mask> and <clipPath> together, and of them when a style rule says which shape has one.
const MASKS: usize = 16;
const MASKS_BY_RULE: usize = 2;
/// Of the colours of a gradient.
const STOPS: usize = 64;
/// Names of other languages in the file, such as those of a drawing program. Each element can have a copy of all.
const SPACES: usize = 50;
/// The long side of a picture by the short one.
const LONG: f32 = 10.0;
/// So often may the whole picture be painted over, and so many layers lie in each other. Each layer is a picture as large as all of
/// it, and a border on a large screen takes 16 MB.
const PAINTED: f32 = 60.0;
const LAYERS: usize = 3;
/// How much longer than wide an arc can be.
const NARROW: f64 = 1000.0;
/// Of all its paths. Ours have up to 300, and a hundred thousand take a second to draw.
const POINTS: usize = 10_000;
/// How far beside the picture a shape may be, by the size of the picture. The numbers that tiny-skia counts with run over far out,
/// and it can end the program then instead of telling us.
const BESIDE: f32 = 10.0;
/// No number in it can be larger. Of a long and narrow arc usvg makes the more curves the longer it is, without an end.
const NUMBER: f64 = 1e5;
/// The dashes of all its lines.
const DASHES: f32 = 10_000.0;
const FILTER: &str = "The map cannot draw blur and other filters. Use plain shapes instead of them.";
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
    // Before anything reads it, as reading so much takes seconds.
    if text.len() > PICTURE || text.matches("xmlns").count() > SPACES {
        return says(1, "The picture is too complicated. Save it as \"Plain SVG\".".into());
    }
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
        if node.children().filter(|n| n.has_tag_name((n.tag_name().namespace().unwrap_or(""), "stop"))).count() > STOPS
        {
            return says(line(node), format!("This gradient has more than {STOPS} colours. Use fewer of them."));
        }
        let mut texts =
            node.attributes().map(|a| (a.name() == "href", a.value())).chain(node.text().map(|t| (false, t)));
        if let Some(to) = texts.find_map(|(link, text)| if link { outside(text) } else { address(text) }) {
            let to: String = to.chars().filter(|c| !c.is_control()).take(40).collect();
            let what = "A picture can only use what is in the same file.";
            return says(line(node), format!("This leads out of the picture: \"{to}\". {what}"));
        }
        // Also seen below, but usvg takes a second to read a list of thousands.
        let styles = node.attributes().filter(|a| a.name() == "style").map(|a| a.value()).chain(node.text());
        if node.attribute("filter").is_some_and(|f| f.trim() != "none") || styles.into_iter().any(filters) {
            return says(line(node), FILTER.into());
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
    let weight = match weigh(&document).and_then(|weight| Ok(weight + price(&document)?)) {
        Ok(weight) if weight <= PICTURE => weight,
        Ok(_) => return draws("too many shapes".into()),
        Err(why) => return draws(why),
    };
    match parse(svg, css, fonts) {
        Ok(tree) if !is_square(&tree) => {
            says(1, format!("The picture is more than {LONG} times as long as wide. Draw it on a square."))
        }
        Ok(tree) if has_filter(tree.root()) => {
            says(1, FILTER.into())
        }
        Ok(tree) if !is_near(&tree) => {
            says(1, "A shape or a line of this picture is much larger than the picture. Make it smaller.".into())
        }
        Ok(tree) if points(&tree) > POINTS => {
            says(1, format!("The paths of this picture have more than {POINTS} points. Make them simpler."))
        }
        Ok(tree) if dashes(&tree) > DASHES => {
            says(1, format!("The dashed lines of this picture have more than {DASHES} dashes. Make them longer."))
        }
        Ok(tree) if painted(tree.root(), &tree, LAYERS) > PAINTED => says(
            1,
            "This picture has too many large shapes over each other, or too many groups that are see-through. Use fewer.".into(),
        ),
        Ok(_) => Ok(weight),
        Err(why) => draws(why),
    }
}

/// What usvg copies besides the shapes themselves, by the weight of that: the style rules for each shape, and what is in a mask or a
/// clip for each shape that has one. Those inside each other would multiply, so there can be none.
fn price(document: &Document) -> Result<usize, String> {
    let masks = |node: &Node| ["mask", "clipPath"].contains(&node.tag_name().name());
    let names = |text: &str| {
        let text = text.to_ascii_lowercase();
        text.contains("mask") || text.contains("clip")
    };
    let has_one = |node: &Node| {
        ["mask", "clip-path"].iter().any(|name| node.attribute(*name).is_some_and(|to| to.trim() != "none"))
            || node.attribute("style").is_some_and(names)
    };
    let (mut elements, mut users, mut copied, mut arcs) = (0, 0, 0, 0);
    let mut nested = false;
    expand(document, |node, inside| {
        elements += 1;
        users += usize::from(has_one(&node));
        nested |= inside && (masks(&node) || has_one(&node)) || masks(&node) && has_one(&node);
        copied += if inside || masks(&node) { own_weight(&node) } else { 0 };
        for part in svgtypes::PathParser::from(node.attribute("d").unwrap_or_default()).map_while(Result::ok) {
            if let svgtypes::PathSegment::EllipticalArc { rx, ry, .. } = part {
                let (short, long) = (rx.abs().min(ry.abs()), rx.abs().max(ry.abs()));
                // With one that is nothing it is a line.
                arcs += if short > 0.0 && long > short * NARROW { PICTURE } else { 256 };
            }
        }
    })?;
    if nested {
        return Err("a mask or a clip lies in another one".into());
    }
    let style = |n: &Node| n.tag_name().name() == "style";
    let rules: Vec<_> = document.descendants().filter(style).filter_map(|n| n.text()).collect();
    let by_rule = rules.iter().any(|rule| names(rule));
    let all = document.descendants().filter(masks).count();
    if by_rule && all > MASKS_BY_RULE {
        return Err(format!("more than {MASKS_BY_RULE} masks or clips with style rules"));
    }
    // By a rule one can lie in the other after all.
    let copies = if by_rule { elements * (1 + copied / 256) } else { users };
    let rules = rules.iter().map(|rule| rule.len()).sum::<usize>();
    Ok(copied.saturating_mul(copies).saturating_add(elements.saturating_mul(rules) / 4).saturating_add(arcs))
}

/// Whether a style has a filter.
fn filters(style: &str) -> bool {
    let style = style.to_ascii_lowercase();
    let after = style.match_indices("filter").map(|(at, name)| style[at + name.len()..].trim_start());
    after.filter_map(|rest| rest.strip_prefix(':')).any(|value| !value.trim_start().starts_with("none"))
}

fn is_square(tree: &Tree) -> bool {
    let (w, h) = (tree.size().width(), tree.size().height());
    w.min(h) >= 0.1 && w.max(h) <= w.min(h) * LONG
}

fn has_filter(group: &Group) -> bool {
    group.children().iter().any(|node| match node {
        Drawn::Group(group) => !group.filters().is_empty() || has_filter(group),
        _ => false,
    })
}

/// How often the whole picture is painted over, about. More than all with too many layers in each other.
fn painted(group: &Group, tree: &Tree, layers: usize) -> f32 {
    let all = tree.size().width() * tree.size().height();
    let one = |node: &Drawn| match node {
        Drawn::Group(group) => {
            let under = [group.clip_path().map(|c| c.root()), group.mask().map(|m| m.root())];
            if !group.should_isolate() {
                return painted(group, tree, layers);
            }
            let Some(layers) = layers.checked_sub(1) else { return f32::INFINITY };
            // A layer is laid over the rest, and so are a mask and a clip.
            let under = under.into_iter().flatten().map(|under| 1.0 + painted(under, tree, layers)).sum::<f32>();
            1.0 + under + painted(group, tree, layers)
        }
        Drawn::Path(path) => {
            let Some(shape) = path.abs_stroke_bounding_box() else { return 0.0 };
            let side = |from: f32, to: f32, most: f32| (to.min(most) - from.max(0.0)).max(0.0);
            let (w, h) = (tree.size().width(), tree.size().height());
            let area = side(shape.left(), shape.right(), w) * side(shape.top(), shape.bottom(), h);
            let times = u8::from(path.fill().is_some()) + u8::from(path.stroke().is_some());
            area / all * f32::from(times)
        }
        Drawn::Text(text) => painted(text.flattened(), tree, layers),
        Drawn::Image(_) => 0.0,
    };
    group.children().iter().map(one).sum()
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

fn points(tree: &Tree) -> usize {
    let clips = tree.clip_paths().iter().map(|clip| crate::font::points(clip.root())).sum::<usize>();
    crate::font::points(tree.root()) + clips + tree.masks().iter().map(|m| crate::font::points(m.root())).sum::<usize>()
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

/// Goes through the document as it is once every <use> is replaced by what it shows. `inside`: in a mask or a clip. A few hundred
/// bytes of nested ones are enough for millions of shapes, and running out of memory would end the game, so it stops at a weight.
fn expand<'a>(document: &'a Document<'a>, mut each: impl FnMut(Node<'a, 'a>, bool)) -> Result<usize, String> {
    // Of two elements with the same id usvg takes the first, and of two hrefs the one without a namespace.
    let mut ids = HashMap::new();
    for node in document.descendants() {
        if let Some(id) = node.attribute("id") {
            ids.entry(id).or_insert(node);
        }
    }
    let mut weight = 0;
    let mut left = vec![(document.root_element(), false)];
    while let Some((node, inside)) = left.pop() {
        weight += own_weight(&node);
        // Also ends a <use> that shows itself.
        if weight > WEIGHT {
            return Err("too many shapes".into());
        }
        each(node, inside);
        let name = node.tag_name().name();
        let inside = inside || ["mask", "clipPath"].contains(&name);
        left.extend(node.children().filter(|c| c.is_element()).map(|c| (c, inside)));
        if name == "use" {
            // `attribute("href")` would take the first of any namespace. A space before the # is no harm to usvg.
            let href = |space| node.attributes().find(|a| a.name() == "href" && a.namespace() == space);
            let target = href(None).or_else(|| href(Some(XLINK))).and_then(|a| a.value().trim().strip_prefix('#'));
            left.extend(target.and_then(|id| ids.get(id)).map(|target| (*target, inside)));
        }
    }
    Ok(weight)
}

fn own_weight(node: &Node) -> usize {
    256 + node.attributes().map(|a| a.value().len()).sum::<usize>()
}

/// Roughly the memory of the document in bytes.
fn weigh(document: &Document) -> Result<usize, String> {
    let (mut style, mut other) = (0, None);
    let weight = expand(document, |node, _| match node.tag_name().name() {
        "style" => style += node.text().map_or(0, str::len),
        // A marker is drawn once per point of a path, the others make pictures of their own as large as they like. Nothing here
        // counts either, and no map has any.
        name @ ("marker" | "pattern" | "filter") => other = Some(format!("a {name}")),
        _ => {}
    })?;
    if let Some(other) = other {
        return Err(other);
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

    /// Pictures that somebody made to stop the map for minutes, or to take all of the memory.
    #[test]
    fn what_was_made_to_do_harm_is_refused_at_once() {
        let rect = "<rect width='64' height='64'/>";
        let many = |piece: &str, times: usize| piece.repeat(times);
        let shapes = |n: usize, of: &str| format!("<rect width='64' height='64' {of}/>").repeat(n);
        // Each shape of a mask has the next mask.
        let chain = |kind: &str, name: &str| {
            let one = |n: usize| {
                let users = shapes(4, &format!("{name}='url(#m{})'", n + 1));
                format!("<{kind} id='m{n}'>{users}</{kind}>")
            };
            (0..15).map(one).collect::<String>() + &shapes(1, &format!("{name}='url(#m0)'"))
        };
        let spaces: String = (0..30_000).map(|n| format!("xmlns:a{n}='{n}' ")).collect();
        let stops = many("<stop/>", STOPS + 1);
        let mut links = "<rect id='u0' width='9' height='9'/>".to_string();
        for n in 1..5 {
            links += &format!("<g id='u{n}'>{}</g>", format!("<use href=' #u{}'/>", n - 1).repeat(30));
        }
        let start = std::time::Instant::now();
        for (body, why) in [
            (chain("mask", "mask"), "lies in another one"),
            (chain("clipPath", "clip-path"), "lies in another one"),
            (format!("<mask id='m'>{}</mask>{}", many(rect, 900), shapes(900, "mask='url(#m)'")), "too many shapes"),
            (format!("<style>rect{{mask:url(#m)}}</style>{}", many("<mask id='m'/>", 3)), "with style rules"),
            (links, "too many shapes"),
            (shapes(1, &format!("filter='{}'", many("blur(9) ", 100_000))), "cannot draw blur"),
            (shapes(1, &format!("style='Filter : {}'", many("blur(9) ", 100_000))), "cannot draw blur"),
            (format!("<style>* {{ filter: blur(9) }}</style>{rect}"), "cannot draw blur"),
            (
                format!("<style>*{{stroke-dasharray:{}}}</style>{}", many("1 ", 30_000), shapes(900, "")),
                "too many shapes",
            ),
            (format!("<style>*{{font-family:{}}}</style>{}", many("a", 60_000), shapes(900, "")), "too many shapes"),
            (format!("<linearGradient id='g'>{stops}</linearGradient>"), "64 colours"),
            (format!("<g {spaces}/>"), "too complicated"),
            (many("<!-- -->", 200_000), "too complicated"),
            (format!("<path d='M0 0{}'/>", many("a2e-5 9e4 0 1 1 9 0", 20)), "too many shapes"),
            (format!("<path stroke='red' d='M0 0{}'/>", many("V64h.001V0h.001", 9000)), "more than 10000 points"),
            (many(rect, 100), "large shapes over each other"),
            (format!("{}{rect}{rect}{}", many("<g opacity='.9'>", 5), many("</g>", 5)), "see-through"),
        ] {
            let told = checked(&body).expect_err(why);
            assert!(told.contains(why), "{why}: {told}");
        }
        let taken = start.elapsed().as_secs_f32();
        assert!(taken < if cfg!(debug_assertions) { 20.0 } else { 1.0 }, "{taken} s");
        for size in ["width='1' height='1000'", "width='.001' height='.001'"] {
            let svg = format!("<svg xmlns='http://www.w3.org/2000/svg' {size}><path d='M0 0h9v9z'/></svg>");
            assert!(check(svg.as_bytes(), "", &FontdbResolver::default(), &[]).is_err(), "{size}");
        }
        // What drawing programs write all the time.
        for body in [
            "<g style='filter:none;mask:none' mask='none'/>".to_string() + rect,
            format!("<clipPath id='c'>{rect}</clipPath><g clip-path='url(#c)'>{rect}</g>"),
            format!("<clipPath id='c'>{rect}</clipPath><style>.a{{clip-path:url(#c)}}</style><g class='a'>{rect}</g>"),
        ] {
            assert!(checked(&body).is_ok(), "{body}: {:?}", checked(&body));
        }
    }

    #[test]
    fn a_picture_that_takes_too_long_or_too_much_is_refused() {
        let clips = |n: usize| {
            let one = |n: usize| format!("<clipPath id='c{n}'><path d='M0 0h9v9z'/></clipPath>");
            let users: String = (0..n).map(|n| format!("<path clip-path='url(#c{n})' d='M0 0h9v9z'/>")).collect();
            (0..n).map(one).collect::<String>() + &users
        };
        assert!(checked(&clips(MASKS)).is_ok(), "{:?}", checked(&clips(MASKS)));
        assert!(checked(&clips(MASKS + 1)).unwrap_err().contains("more than 16 masks and clips"));
        // One inside the other is drawn again for each user: sixteen of them never end.
        let nested = "<clipPath id='a' clip-path='url(#b)'><path d='M0 0h9v9z'/></clipPath>\
                      <clipPath id='b'><path d='M0 0h9v9z'/></clipPath><path clip-path='url(#a)' d='M0 0h9v9z'/>";
        assert!(checked(nested).is_err());
        let shapes = |n: usize| format!("<rect id='r'/>{}", "<use href='#r'/>".repeat(n));
        assert!(checked(&shapes(1500)).is_ok());
        assert!(checked(&shapes(3000)).unwrap_err().contains("too many shapes"));
        let line = |more: &str| format!("<path fill='none' stroke='#fff' d='M0 0H600z' stroke-dasharray='{more}'/>");
        assert!(checked(&line("1 1")).is_ok());
        assert!(checked(&line("0.1 0.09")).unwrap_err().contains("10000 dashes"));
        for far in [
            "<path d='M0 0H9e4V9z'/>",
            "<path stroke='#fff' stroke-width='99999' d='M0 0H9'/>",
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
