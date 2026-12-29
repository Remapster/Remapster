//! SVG text to pixels, within limits.
use resvg::{
    tiny_skia::{PathSegment, PixmapMut, Point, Transform},
    usvg::{
        FontdbResolver, Group, ImageHrefResolver, Node as Drawn, Options, Resolvers, Tree, fontdb,
        roxmltree::{Document, Node, NodeId, ParsingOptions},
    },
};
use rm_core::{draw::Pixels, read::Mistake, theme::Theme, work::TILE_MAP};
use simplecss::{DeclarationTokenizer, StyleSheet};
use std::collections::HashMap;

// The sample maps reach 1652 elements, 9 levels, 1.5 KB of style rules and a weight of 4 MB.
const NODES: u32 = 50_000;
const DEPTH: u32 = 16;
const STYLE: usize = 64 << 10;
const WEIGHT: usize = 16 << 20;
/// What an element weighs without its attributes.
const ELEMENT: usize = 256;
/// The same for one picture of a theme, of which ours reach 5 KB, with what `price` adds.
const PICTURE: usize = 1 << 20;
/// Those that a picture can have of <mask> and <clipPath> together.
const MASKS: usize = 16;
/// How often a style rule may be held against an element, or a part of one against those around it. Each weighs two.
const MATCHES: usize = 500_000;
/// The letters of a rule before its {, and of the names in one class.
const SELECTOR: usize = 200;
/// The letters of an attribute that is no path. usvg reads some again for each shape below, and the lengths of dashes most of all.
const VALUE: usize = 2000;
const DASH_LIST: usize = 400;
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
/// Of all its paths. Ours have up to 300, and a hundred thousand take a second to draw. A pin is drawn
/// once for each look that it has.
const POINTS: usize = 3000;
/// What a point weighs, and painting over the whole picture once. So the pictures of a theme together can have 30,000 points.
const POINT_WEIGHT: usize = 500;
const PAINT_WEIGHT: usize = 25_000;
/// Of a point of the outline of a line.
const OUTLINE_WEIGHT: usize = 50;
/// How far beside the picture a shape may be, by the size of the picture. The numbers that tiny-skia counts with run over far out,
/// and it can end the program then instead of telling us.
const BESIDE: f32 = 10.0;
/// No number in it can be larger. Of a long and narrow arc usvg makes the more curves the longer it is, without an end.
const NUMBER: f64 = 1e5;
/// The points of the outlines of all its lines, for a picture with this side. Ours have up to 600.
/// Many that lie over each other take the square of the time: 90,000 took 60 ms for one small picture.
const OUTLINES: usize = 12_000;
const LARGE: f32 = 512.0;
/// The dashes of all its lines.
const DASHES: f32 = 10_000.0;
const FILTER: &str = "The map cannot draw blur and other filters. Use plain shapes instead of them.";
const SVG: &str = "http://www.w3.org/2000/svg";
const XLINK: &str = "http://www.w3.org/1999/xlink";
const XML: &str = "http://www.w3.org/XML/1998/namespace";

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
    let too_much = || says(1, "The picture is too complicated. Save it as \"Plain SVG\".".into());
    let texts = style_texts(&document);
    if texts.iter().map(|(_, text)| text.len()).sum::<usize>() > STYLE {
        return too_much();
    }
    for (at, text) in &texts {
        if let Some(to) = address(text) {
            return says(document.text_pos_at(*at).row as usize, leads_out(to));
        }
    }
    let mut sheet = StyleSheet::new();
    texts.iter().for_each(|(_, text)| sheet.parse_more(text));
    let Some(matches) = matches(&sheet) else { return too_much() };
    // Rules look at those of any language.
    let mut names = document.descendants().flat_map(|n| n.attributes()).filter(|a| ["class", "id"].contains(&a.name()));
    if names.any(|a| a.value().len() > SELECTOR) {
        return too_much();
    }
    // `matches` counts on no more elements around each other than usvg takes, and a rule goes through all of them.
    if document.descendants().any(|n| n.is_element() && n.ancestors().nth(DEPTH as usize + 2).is_some()) {
        return too_much();
    }
    if document.descendants().filter(Node::is_element).count().saturating_mul(matches) > MATCHES {
        return too_much();
    }
    let mut masks = 0;
    let mut costs = HashMap::new();
    for node in document.descendants().filter(|n| n.is_element() && ours(n.tag_name().namespace())) {
        let name = node.tag_name().name();
        if ["marker", "pattern", "filter", "image"].contains(&name) {
            return says(line(node), format!("The map cannot draw a <{name}>. Use plain shapes instead of it."));
        }
        if name == "text" {
            let what = "The map cannot draw letters in a picture. Turn them into paths in your drawing program.";
            return says(line(node), what.into());
        }
        masks += usize::from(is_mask(&node));
        if masks > MASKS {
            return says(line(node), format!("The picture has more than {MASKS} masks and clips. Use fewer of them."));
        }
        if node.children().filter(|n| n.tag_name().name() == "stop").count() > STOPS {
            return says(line(node), format!("This gradient has more than {STOPS} colours. Use fewer of them."));
        }
        let mut cost = Cost { weight: 256, ..Default::default() };
        for (name, value) in values(node, &sheet) {
            let used = value.trim() != "none";
            // Also seen below, but usvg takes a second to read a list of thousands.
            if name == "filter" && used {
                return says(line(node), FILTER.into());
            }
            let is_path = ["d", "points"].contains(&name);
            if name != "style" && !is_path && value.len() > if name == "stroke-dasharray" { DASH_LIST } else { VALUE } {
                return says(line(node), format!("What is in \"{name}\" is too long."));
            }
            if let Some(to) = if name == "href" { outside(value) } else { address(value) } {
                return says(line(node), leads_out(to));
            }
            let is_name =
                ["id", "class", "style"].contains(&name) || name.starts_with("data-") || name.starts_with("aria-");
            if let Some(number) = if is_name { None } else { huge(value).or_else(|| long(name, value)) } {
                let number: String = number.chars().take(20).collect();
                return says(
                    line(node),
                    format!("The number {number} is too large. Draw everything inside the picture."),
                );
            }
            cost.is_masked |= ["mask", "clip-path"].contains(&name) && used;
            cost.weight += 16 + value.len();
            cost.points += match name {
                "d" => {
                    let (points, curves) = path(value);
                    cost.weight = cost.weight.saturating_add(curves);
                    points
                }
                "points" => svgtypes::PointsParser::from(value).count(),
                "r" | "rx" | "ry" => {
                    cost.weight = cost.weight.saturating_add(round(value));
                    12
                }
                _ => 0,
            };
        }
        costs.insert(node.id(), cost);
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
        // What no other way of saving can help.
        let hint = if why.contains("points") { "Make them simpler." } else { "Save it again as \"Plain SVG\"." };
        let says = format!("The map cannot draw this picture: {why}. {hint}");
        Err(Mistake { line: 1, says })
    };
    let weight = match weigh(&document).and_then(|_| price(&document, &costs, matches)) {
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
        Ok(tree) if outlines(&tree) > OUTLINES => says(
            1,
            "The lines of this picture have too many dashes, round ends or round corners together. Use fewer.".into(),
        ),
        Ok(tree) if painted(tree.root(), &tree, LAYERS) > PAINTED => says(
            1,
            "This picture has too many large shapes over each other, or too many groups that are see-through. Use fewer.".into(),
        ),
        Ok(tree) => {
            let painted = painted(tree.root(), &tree, LAYERS) as usize;
            // Its text too, as other languages and comments are read each time and weigh nothing in `price`.
            let lines = outlines(&tree) * OUTLINE_WEIGHT;
            Ok(weight + text.len() + points(&tree) * POINT_WEIGHT + painted * PAINT_WEIGHT + lines)
        }
        Err(why) => draws(why),
    }
}

/// What one element asks of usvg.
#[derive(Default)]
struct Cost {
    weight: usize,
    points: usize,
    /// It is drawn through a mask or a clip.
    is_masked: bool,
}

/// The weight of what each element says, and of what is in a mask or a clip once more for each shape that has one. Those inside
/// each other would multiply, so there can be none.
fn price(document: &Document, costs: &HashMap<NodeId, Cost>, matches: usize) -> Result<usize, String> {
    let (mut elements, mut users, mut copied, mut weight) = (0_usize, 0_usize, 0_usize, 0_usize);
    let (mut points, mut copied_points) = (0_usize, 0_usize);
    let mut nested = false;
    expand(document, |node, inside| {
        elements += 1;
        let Some(cost) = costs.get(&node.id()) else { return };
        let inside = inside || is_mask(&node);
        users += usize::from(cost.is_masked);
        nested |= inside && cost.is_masked;
        copied = copied.saturating_add(if inside { cost.weight } else { 0 });
        weight = weight.saturating_add(cost.weight);
        copied_points += if inside { cost.points } else { 0 };
        points += cost.points;
    })?;
    let masks = document.descendants().filter(is_mask);
    if nested || masks.into_iter().any(|mask| mask.ancestors().skip(1).any(|around| is_mask(&around))) {
        return Err("a mask or a clip lies in another one".into());
    }
    if points.saturating_add(copied_points.saturating_mul(users)) > POINTS {
        return Err(format!("its paths have more than {POINTS} points"));
    }
    let matches = elements.saturating_mul(matches);
    if matches > MATCHES {
        return Err("too many style rules".into());
    }
    Ok(weight.saturating_add(copied.saturating_mul(users)).saturating_add(2 * matches))
}

fn is_mask(node: &Node) -> bool {
    ["mask", "clipPath"].contains(&node.tag_name().name())
}

/// The points of a path, and what its curves weigh. While it reads a picture usvg makes the outline of each line, in steps of the
/// same length whatever a `transform` makes of it: a curve of 100,000 has 160 KB then.
fn path(path: &str) -> (usize, usize) {
    use svgtypes::SimplePathSegment::*;
    // One that is long and narrow makes curves without an end. With a side that is nothing it is a line.
    let is_narrow = |part: svgtypes::PathSegment| {
        let svgtypes::PathSegment::EllipticalArc { rx, ry, .. } = part else { return false };
        let (short, long) = (rx.abs().min(ry.abs()), rx.abs().max(ry.abs()));
        short > 0.0 && long > short * NARROW
    };
    if svgtypes::PathParser::from(path).map_while(Result::ok).any(is_narrow) {
        return (0, PICTURE);
    }
    let (mut points, mut weight, mut from) = (0_usize, 0_usize, [0.0; 2]);
    for part in svgtypes::SimplifyingPathParser::from(path).map_while(Result::ok) {
        let mut curve = |handles: &[[f64; 2]]| {
            let far = handles
                .iter()
                .flat_map(|to| [to[0] - from[0], to[1] - from[1]])
                .fold(0.0, |far: f64, d| far.max(d.abs()));
            (points, weight) = (points + handles.len(), weight.saturating_add(far as usize));
            from = handles[handles.len() - 1];
        };
        match part {
            MoveTo { x, y } | LineTo { x, y } => (points, from) = (points + 1, [x, y]),
            CurveTo { x1, y1, x2, y2, x, y } => curve(&[[x1, y1], [x2, y2], [x, y]]),
            Quadratic { x1, y1, x, y } => curve(&[[x1, y1], [x, y]]),
            ClosePath => points += 1,
        }
    }
    (points, weight)
}

/// What the curves of a circle or a round corner weigh, from its radius.
fn round(radius: &str) -> usize {
    use svgtypes::LengthUnit::*;
    let Ok(length) = radius.trim().parse::<svgtypes::Length>() else { return 0 };
    let most = match length.unit {
        // Of something that has up to 100,000.
        Percent => 1000.0,
        Em | Ex => 1000.0,
        In | Cm | Mm | Pt | Pc => 96.0,
        None | Px => 1.0,
    };
    (4.0 * most * length.number.abs()) as usize
}

/// Whether usvg reads elements and attributes of this language. It takes an attribute by its name alone, so there can be two of
/// one name, and all of them have to be looked at.
fn ours(namespace: Option<&str>) -> bool {
    matches!(namespace, None | Some(SVG | XLINK | XML))
}

/// Every style of the document and where it is. A comment cuts its text into pieces.
fn style_texts(document: &Document) -> Vec<(usize, String)> {
    let styles = document.descendants().filter(|n| n.is_element() && n.tag_name().name() == "style");
    let text = |n: Node| n.children().filter(|c| c.is_text()).filter_map(|c| c.text()).collect();
    styles.map(|n| (n.range().start, text(n))).collect()
}

/// All that usvg can read of an element: its attributes, what the rules say, and its own style. A name can come more than once.
fn values<'a>(node: Node<'a, 'a>, sheet: &'a StyleSheet) -> Vec<(&'a str, &'a str)> {
    let mut all: Vec<_> = node.attributes().filter(|a| ours(a.namespace())).map(|a| (a.name(), a.value())).collect();
    let rules = sheet.rules.iter().filter(|rule| rule.selector.matches(&Element(node)));
    all.extend(rules.flat_map(|rule| &rule.declarations).map(|d| (d.name, d.value)));
    let styles = node.attributes().filter(|a| a.name() == "style");
    all.extend(styles.flat_map(|a| DeclarationTokenizer::from(a.value())).map(|d| (d.name, d.value)));
    all
}

/// How much work it is to hold all rules against one element. Each part of a rule such as "g g path" can be any of the elements
/// around, so that one of many parts takes minutes. `None`: some rule is too long, or looks at more than names. What stands
/// before an element is no name, and there can be thousands of comments.
fn matches(sheet: &StyleSheet) -> Option<usize> {
    let one = |rule: &simplecss::Rule| {
        let text = rule.selector.to_string();
        let mut names = text.match_indices('[');
        let is_plain = !text.contains([':', '+'])
            && names.all(|(at, _)| ["[class", "[id"].iter().any(|n| text[at..].starts_with(n)));
        let parts = text.split_whitespace().filter(|part| *part != ">").count();
        let ways = if is_plain && text.len() <= SELECTOR { [1, 1, 16, 120, 560].get(parts) } else { None };
        ways.map(|ways| ways * text.matches('[').count().max(1))
    };
    sheet.rules.iter().map(one).sum()
}

/// As usvg holds a rule against an element.
struct Element<'a, 'b>(Node<'a, 'b>);

impl simplecss::Element for Element<'_, '_> {
    fn parent_element(&self) -> Option<Self> {
        self.0.parent_element().map(Self)
    }

    fn prev_sibling_element(&self) -> Option<Self> {
        self.0.prev_sibling_element().map(Self)
    }

    fn has_local_name(&self, name: &str) -> bool {
        self.0.tag_name().name() == name
    }

    fn attribute_matches(&self, name: &str, operator: simplecss::AttributeOperator) -> bool {
        self.0.attribute(name).is_some_and(|value| operator.matches(value))
    }

    fn pseudo_class_matches(&self, class: simplecss::PseudoClass) -> bool {
        matches!(class, simplecss::PseudoClass::FirstChild) && self.prev_sibling_element().is_none()
    }
}

fn leads_out(to: &str) -> String {
    let to: String = to.chars().filter(|c| !c.is_control()).take(40).collect();
    format!("This leads out of the picture: \"{to}\". A picture can only use what is in the same file.")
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

/// A length that is too large once it is counted in pixels. Those by the size of the letters multiply from element to element.
fn long<'a>(name: &str, value: &'a str) -> Option<&'a str> {
    use svgtypes::LengthUnit::*;
    let is_by_letters = || ["em", "ex", "%"].iter().any(|unit| value.to_ascii_lowercase().contains(unit));
    let length = value.trim().parse::<svgtypes::Length>().ok();
    let most = match length.map(|length| length.unit) {
        _ if ["font", "font-size"].contains(&name) && is_by_letters() => return Some(value),
        Some(Em | Ex) => 100.0,
        Some(Percent) => 200.0,
        Some(In | Cm | Mm | Pt | Pc) => 1000.0,
        Some(None | Px) if name == "font-size" => 1000.0,
        _ => NUMBER,
    };
    length.is_some_and(|length| length.number.abs() > most).then_some(value)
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
                // Lines are measured in steps by the larger scale. One made small across and large down has millions of them.
                let size = path.data().bounds();
                let scale = f32::max(place.sx.hypot(place.ky), place.kx.hypot(place.sy));
                if path.stroke().is_some() && !near(size.width().max(size.height()) * scale / 10.0) {
                    return false;
                }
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

/// The points of the outlines that are drawn for all lines. A dash with round ends has twenty, and each is as much work as one of a
/// path. `dashes` comes first, as this makes them all.
fn outlines(tree: &Tree) -> usize {
    fn of(group: &Group, scale: f32) -> usize {
        let one = |node: &Drawn| match node {
            Drawn::Group(group) => of(group, scale),
            Drawn::Text(text) => of(text.flattened(), scale),
            Drawn::Path(path) => {
                let Some(stroke) = path.stroke() else { return 0 };
                let (stroke, place) = (stroke.to_tiny_skia(), path.abs_transform());
                let scale = scale * f32::max(place.sx.hypot(place.ky), place.kx.hypot(place.sy));
                let dashed = stroke.dash.as_ref().map(|dash| path.data().dash(dash, scale));
                let line = dashed.as_ref().map_or(Some(path.data()), Option::as_ref);
                line.and_then(|line| line.stroke(&stroke, scale)).map_or(0, |outline| outline.points().len())
            }
            Drawn::Image(_) => 0,
        };
        group.children().iter().map(one).sum()
    }
    let scale = LARGE / tree.size().width().max(tree.size().height());
    let clips = tree.clip_paths().iter().map(|clip| of(clip.root(), scale)).sum::<usize>();
    of(tree.root(), scale) + clips + tree.masks().iter().map(|mask| of(mask.root(), scale)).sum::<usize>()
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
    let css = named(css, &document);
    let options = Options {
        font_family: "Crimson Pro".into(),
        style_sheet: (!css.is_empty()).then_some(css),
        max_depth: DEPTH,
        ..Default::default()
    };
    // The default would open any file that an <image> names.
    let image_href =
        ImageHrefResolver { resolve_data: Box::new(|_, _, _, _| None), resolve_string: Box::new(|_, _, _| None) };
    Tree::from_xmltree(&document, &options, &Resolvers { image_href, font: fonts }).map_err(|e| e.to_string())
}

/// The rules of a theme, one a line, without those for classes that the picture does not have. usvg reads what it gets again for each
/// picture, and a sheet has hundreds.
fn named(css: &str, document: &Document) -> String {
    let classes: Vec<_> = document.descendants().filter_map(|node| node.attribute("class")).collect();
    let has = |rule: &&str| {
        let name = rule.strip_prefix('.').and_then(|rule| rule.split_once('{'));
        name.is_none_or(|(name, _)| classes.iter().any(|class| class.contains(name)))
    };
    css.split_inclusive('\n').filter(has).collect()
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
        // Also ends a <use> that shows itself. Those that wait count too, or it could pile up gigabytes of them first.
        if weight.saturating_add(left.len() * ELEMENT) > WEIGHT {
            return Err("too many shapes".into());
        }
        each(node, inside);
        let name = node.tag_name().name();
        let inside = inside || ["mask", "clipPath"].contains(&name);
        left.extend(node.children().filter(|c| c.is_element()).map(|c| (c, inside)));
        if name == "use" {
            // `attribute("href")` would take the first of any namespace, and usvg takes some spaces away and others not.
            let href = |space| node.attributes().find(|a| a.name() == "href" && a.namespace() == space);
            let link = href(None).or_else(|| href(Some(XLINK))).and_then(|a| svgtypes::IRI::from_str(a.value()).ok());
            left.extend(link.and_then(|link| ids.get(link.0)).map(|target| (*target, inside)));
        }
    }
    Ok(weight)
}

fn own_weight(node: &Node) -> usize {
    ELEMENT + node.attributes().map(|a| a.value().len()).sum::<usize>()
}

/// Roughly the memory of the document in bytes.
fn weigh(document: &Document) -> Result<usize, String> {
    let mut other = None;
    // A marker is drawn once per point of a path, the others make pictures of their own as large as they like. Nothing here counts
    // either, and no map has any.
    let weight = expand(document, |node, _| {
        let name = node.tag_name().name();
        if ["marker", "pattern", "filter"].contains(&name) {
            other = Some(format!("a {name}"));
        }
    })?;
    if let Some(other) = other {
        return Err(other);
    }
    let style = style_texts(document).iter().map(|(_, text)| text.len()).sum::<usize>();
    if style > STYLE { Err("too many style rules".into()) } else { Ok(weight) }
}

/// The scale of a drawing of a whole map, which is square, and the pixel where one of its tiles begins, with the border.
pub fn place(tree: &Tree, [level, x, y]: [u8; 3]) -> ([f32; 2], [i32; 2]) {
    let scale = (TILE_MAP << level) as f32 / tree.size().width();
    ([scale; 2], [x, y].map(|n| i32::from(n) * TILE_MAP as i32 - 1))
}

/// A picture of `w` by `h` pixels: the document `scale` times its size, with its pixel `from` in the top left corner.
pub fn draw(tree: &Tree, scale: [f32; 2], from: [i32; 2], w: u32, h: u32, mut data: Vec<u8>) -> Pixels {
    data.clear();
    data.resize((w * h * 4) as usize, 0);
    let mut picture = Pixels { w, h, data };
    render(tree, scale, from, &mut picture);
    swap(&mut picture);
    picture
}

/// The same over a picture that is there.
pub fn draw_over(tree: &Tree, scale: [f32; 2], from: [i32; 2], picture: &mut Pixels) {
    swap(picture);
    render(tree, scale, from, picture);
    swap(picture);
}

fn render(tree: &Tree, scale: [f32; 2], from: [i32; 2], Pixels { w, h, data }: &mut Pixels) {
    let mut picture = PixmapMut::from_bytes(data, *w, *h).expect("a picture has a size");
    let place = Transform::from_row(scale[0], 0.0, 0.0, scale[1], -from[0] as f32, -from[1] as f32);
    resvg::render(tree, place, &mut picture);
}

/// From red first to blue first, and back.
fn swap(picture: &mut Pixels) {
    for pixel in picture.data.as_chunks_mut::<4>().0 {
        pixel.swap(0, 2);
    }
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
    fn a_picture_gets_the_rules_that_it_names_and_no_others() {
        let css = Theme::ours(rm_core::widget::Widget::Fullmap).css();
        let svg = |body: &str| format!("<svg xmlns='http://www.w3.org/2000/svg' width='32' height='32'>{body}</svg>");
        let rules = |svg: &str| named(&css, &Document::parse(svg).unwrap());
        assert_eq!(rules(&svg("<path class='fill-gold'/>")).lines().count(), 1);
        assert_eq!(rules(&svg("<path/>")), "");
        let shape = |class: &str| format!("<path {class} stroke-width='4' d='M4 4H28V28H4z'/>");
        let every = css.lines().filter_map(|rule| rule.strip_prefix('.')?.split_once('{')).map(|(name, _)| name);
        let mut bodies: Vec<_> = every.map(|name| shape(&format!("class='{name}'"))).collect();
        assert!(bodies.len() > 20);
        bodies.extend(
            [
                "class='\n\t fill-ink   stroke-gold\n'",
                "class = \"fill-ink\"",
                "class='fill-ink-2 xfill-ink'",
                "class='FILL-INK'",
                // As a program may write the same letters.
                "class='fill&#45;ink'",
                "class='&#x66;ill-ink&#32;stroke-gold'",
            ]
            .map(shape),
        );
        bodies.extend([
            format!("<g class='fill-gold'>{}</g>", shape("")),
            format!("<style>.fill-ink{{fill:#f00}}</style>{}", shape("class='fill-ink'")),
            format!("<style>[class^=fill]{{stroke:#0f0}}</style>{}", shape("class='fill-gold'")),
            "<defs><path id='a' class='fill-gold' d='M4 4h9v9z'/></defs><use href='#a' class='stroke-ink'/>".into(),
        ]);
        // A rule that does not begin with its class is never left out.
        let all: String = css.lines().map(|rule| format!(" {rule}\n")).collect();
        for body in bodies {
            let picture = |css: &str| {
                let tree = parse(svg(&body).as_bytes(), css, &FontdbResolver::default()).unwrap();
                draw(&tree, [1.0; 2], [0; 2], 32, 32, vec![]).data
            };
            assert!(picture(&css) == picture(&all), "{body}");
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
        let space = format!("xmlns='http://www.w3.org/2000/svg' xmlns:x='{XLINK}' xmlns:y='y'");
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
            // usvg takes attributes of some other languages, and the text of a style on both sides of a comment.
            (
                format!("<mask id='m'>{}</mask>{}", many(rect, 900), shapes(900, "y:mask='none' mask='url(#m)'")),
                "too many shapes",
            ),
            (
                format!(
                    "<style><!-- -->rect{{mask:url(#m)}}</style><mask id='m'>{}</mask>{}",
                    many(rect, 900),
                    many(rect, 900)
                ),
                "another one",
            ),
            (
                "<g id='u\u{a0}'>".to_string()
                    + &many(rect, 900)
                    + "</g><g id='u'/>"
                    + &many("<use href='#u\u{a0}'/>", 20),
                "too many shapes",
            ),
            (many("<g font-size='99999em'>", 6) + "<ellipse rx='99em' ry='.1em'/>" + &many("</g>", 6), "is too large"),
            ("<g style='font:9999% a'/>".into(), "is too large"),
            ("<ellipse rx='999em' ry='.1em'/>".into(), "is too large"),
            (format!("<style>g{} path{{fill:red}}</style>", many(":first-child", 5000)), "too complicated"),
            (format!("<style>{}{{fill:red}}</style>", many(".a", 500)), "too complicated"),
            (format!("<g y:class='{}'/>", many("a ", 5000)), "too complicated"),
            (
                "<g transform='scale(.00001)' fill='none' stroke='red'>".to_string()
                    + &many("<path d='M0 0c99999 99999-99999 99999 0 9'/>", 100) + "</g>",
                "too many shapes",
            ),
            ("<g transform='scale(.00001)' stroke='red'>".to_string() + &many("<circle r='99999'/>", 100) + "</g>", "too many shapes"),
            (
                "<path transform='scale(.0001 9999)' stroke='red' stroke-dasharray='1' pathLength='1' d='M0 0c9999 0 9999 0 0 .0001'/>".into(),
                "much larger",
            ),
            ("<path x:d='M0 0A1 1e38 0 0 1 9 9'/>".into(), "is too large"),
            (format!("<style><!-- -->{}</style>", many("g{fill:red}", 9000)), "too complicated"),
            (format!("<g stroke-dasharray='{}'>{}</g>", many("1 ", 9000), many(rect, 9)), "is too long"),
            (format!("<style>{}</style>{}", many("* * * * * * *{fill:red}", 9), many(rect, 9)), "too complicated"),
            (format!("<style>{}</style>{}", many("g g g g{fill:red}", 90), many(rect, 200)), "too complicated"),
            // Each of the four can be any of the hundreds around it.
            (format!("<style>x g g g{{fill:red}}</style>{}{}", many("<g>", 880), many("</g>", 880)), "too complicated"),
            (format!("<g id='a'>{}<use href='#a'/></g>", many("<g/>", 3000)), "too many shapes"),
            (links, "too many shapes"),
            (shapes(1, &format!("filter='{}'", many("blur(9) ", 100_000))), "cannot draw blur"),
            (shapes(1, &format!("style='filter : {}'", many("blur(9) ", 100_000))), "cannot draw blur"),
            (format!("<style>* {{ filter: blur(9) }}</style>{rect}"), "cannot draw blur"),
            (format!("<style>*{{stroke-dasharray:{}}}</style>{}", many("1 ", 30_000), shapes(900, "")), "is too long"),
            (format!("<style>*{{font-family:{}}}</style>{}", many("a", 60_000), shapes(900, "")), "is too long"),
            (format!("<linearGradient id='g'>{stops}</linearGradient>"), "64 colours"),
            (format!("<g {spaces}/>"), "too complicated"),
            (many("<!-- -->", 200_000), "too complicated"),
            (format!("<path d='M0 0{}'/>", many("a2e-5 9e4 0 1 1 9 0", 20)), "too many shapes"),
            (format!("<path stroke='red' d='M0 0{}'/>", many("V64h.001V0h.001", 9000)), "more than 3000 points"),
            (many(rect, 100), "large shapes over each other"),
            (format!("{}{rect}{rect}{}", many("<g opacity='.9'>", 5), many("</g>", 5)), "see-through"),
        ] {
            let told = checked(&body).expect_err(why);
            assert!(told.contains(why), "{why}: {told}");
        }
        let taken = start.elapsed().as_secs_f32();
        assert!(taken < if cfg!(debug_assertions) { 20.0 } else { 10.0 }, "{taken} s");
        for size in ["width='1' height='1000'", "width='.001' height='.001'"] {
            let svg = format!("<svg xmlns='http://www.w3.org/2000/svg' {size}><path d='M0 0h9v9z'/></svg>");
            assert!(check(svg.as_bytes(), "", &FontdbResolver::default(), &[]).is_err(), "{size}");
        }
        // What drawing programs write all the time.
        for body in [
            "<svg width='1em' height='1em' viewBox='0 0 24 24' font-size='16px'><path d='M0 0h9v9z'/></svg>".to_string(),
            "<rect width='100%' height='100%'/>".into(),
            "<g style='filter:none;mask:none' mask='none'/>".to_string() + rect,
            format!("<clipPath id='c'>{rect}</clipPath><g clip-path='url(#c)'>{rect}</g>"),
            // By rules, as Illustrator does.
            (0..5).map(|n| format!("<clipPath id='c{n}'>{rect}</clipPath><style>.a{n}{{clip-path:url(#c{n})}}</style><g class='a{n}'>{rect}</g>")).collect(),
            // Of Figma and of Inkscape.
            format!("<mask id='c' style='mask-type:luminance'>{rect}</mask><g mask='url(#c)'>{rect}</g>"),
            format!("<clipPath id='c'><path style='clip-rule:nonzero' d='M0 0h9v9z'/></clipPath><g clip-path='url(#c)'>{rect}</g>"),
            format!("<title>icon 20261226</title><g data-name='Asset 1234567'>{rect}</g>"),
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
            ("<style>path { stroke-width: 1e9px }</style><path/>", "1e9"),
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
        // Round ends and corners of wide lines, which are many more points than the path has.
        let wide = "fill='none' stroke='#fff' stroke-width='30' stroke-linecap='round' stroke-linejoin='round'";
        for path in [
            "stroke-dasharray='.0066' d='M0 32H64'".to_string(),
            format!("d='M0 0{}'", "L60 9 9 60".repeat(1400)),
            format!("d='{}'", "M32 32h.01".repeat(1400)),
        ] {
            let why = checked(&format!("<path {wide} {path}/>")).unwrap_err();
            assert!(why.contains("round ends"), "{path}: {why}");
        }
        assert!(checked(&format!("<circle {wide} stroke-dasharray='1 1' cx='32' cy='32' r='30'/>")).is_ok());
    }
}
