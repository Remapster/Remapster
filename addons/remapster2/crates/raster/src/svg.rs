//! SVG text to pixels, within limits.
use resvg::{
    tiny_skia::{PixmapMut, Transform},
    usvg::{
        FontdbResolver, ImageHrefResolver, Options, Resolvers, Tree, fontdb,
        roxmltree::{Document, Node, ParsingOptions},
    },
};
use rm_core::{draw::Pixels, read::Mistake, skin::Skin};
use std::collections::HashMap;

// The sample maps reach 1652 elements, 9 levels, 1.5 KB of style rules and a weight of 4 MB.
const NODES: u32 = 50_000;
const DEPTH: u32 = 16;
const STYLE: usize = 64 << 10;
const WEIGHT: usize = 16 << 20;
const XLINK: &str = "http://www.w3.org/1999/xlink";

/// Our own fonts and never the system's, so that a map looks the same on every PC.
pub fn fonts(mut fonts: fontdb::Database) -> FontdbResolver {
    // For a family that we do not have.
    fonts.set_serif_family("Crimson Pro");
    FontdbResolver::new(move || fonts)
}

/// What is wrong with a picture of a skin, in plain words, if anything is. `colours`: what its classes can name.
pub fn mistake(svg: &[u8], css: &str, fonts: &FontdbResolver, colours: &[&str]) -> Option<Mistake> {
    let says = |line: usize, says: String| Some(Mistake { line, says });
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
    for node in document.descendants().filter(|n| n.is_element()) {
        let name = node.tag_name().name();
        if ["marker", "pattern", "filter", "image"].contains(&name) {
            return says(line(node), format!("The map cannot draw a <{name}>. Use plain shapes instead of it."));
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
    let error = parse(svg, css, fonts).err()?;
    says(1, format!("The map cannot draw this picture: {error}. Save it again as \"Plain SVG\"."))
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
    let seen = picture.data.as_chunks::<4>().0.iter().filter(|p| p[3] >= Skin::LEAST_ALPHA).count();
    Ok(seen >= (SIZE * SIZE / 20) as usize)
}

/// Roughly the memory of the document in bytes once every <use> is replaced by what it shows. A few hundred bytes of nested
/// ones are enough for millions of shapes, and running out of memory would end the game.
fn weigh(document: &Document) -> Result<(), String> {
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
    if style > STYLE { Err("too many style rules".into()) } else { Ok(()) }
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
}
