//! What the tile thread has of the maps, and how it draws them in the look of a theme.
//!
//! A map is drawn as it is in the pack, in our colours. Each of its shapes has the name of its colour, as tools/mapgen/colour_names.py
//! explains, so another look is a few more style rules for the names that this map has. In our own look there are none.
use crate::{Folders, guarded, pack, paper::Paper, route::Route, svg};
use resvg::usvg::{FontdbResolver, Tree};
use rm_core::{
    draw::Pixels,
    map_look::{MapLook, MapTint, Sheet, Tone},
    read::Colour,
    work::{TILE, TILE_MAP, TileKey},
};
use std::collections::BTreeSet;

pub struct Maps {
    /// The maps have a look of their own, which no font of a theme changes.
    fonts: FontdbResolver,
    /// The map that is being drawn: its file, and the look without its paper, which is not in the tree.
    map: Option<(String, MapLook, Tree)>,
    /// The background that was needed last. `None` when it cannot be read: then its tiles are flat.
    paper: Option<(Sheet, Option<Paper>)>,
    /// The hand-drawn way of the map that is being drawn, once it was needed. `None` inside when it cannot be read.
    route: Option<Option<Route>>,
}

impl Maps {
    pub fn new(fonts: FontdbResolver) -> Self {
        Self { fonts, map: None, paper: None, route: None }
    }

    /// Makes a map the current one, in this look. `tone`: the colours that the pack has it in.
    pub fn load(&mut self, folders: &Folders, file: &str, tone: Tone, look: &MapLook) -> Result<(), String> {
        let look = look.without_sheet();
        if self.map.as_ref().is_some_and(|(of, has, _)| (&**of, has) == (file, &look)) {
            return Ok(());
        }
        // First, so that two maps are never in memory together.
        (self.map, self.route) = (None, None);
        let tree = guarded(|| {
            let map = pack::svg(&folders.maps, file)?;
            let tree = svg::parse(&map, &rules(&map, &look, MapLook::ours(tone)), &self.fonts)?;
            if tree.size().width() != tree.size().height() {
                return Err("not square".into());
            }
            Ok(tree)
        })?;
        self.map = Some((file.into(), look, tree));
        Ok(())
    }

    pub fn forget(&mut self) {
        (self.map, self.route) = (None, None);
    }

    /// Reads the hand-drawn way of the map that was loaded, once.
    pub fn read_route(&mut self, folders: &Folders) -> Result<(), String> {
        let Some((file, ..)) = self.map.as_ref().filter(|_| self.route.is_none()) else { return Ok(()) };
        let read = guarded(|| Route::read(&pack::route(&folders.maps, file)?));
        let (route, why) = match read {
            Ok(route) => (Some(route), Ok(())),
            Err(why) => (None, Err(why)),
        };
        self.route = Some(route);
        why
    }

    /// Reads a background if it is not the last one.
    pub fn read_paper(&mut self, folders: &Folders, sheet: &Sheet) -> Result<(), String> {
        if self.paper.as_ref().is_some_and(|(of, _)| of == sheet) {
            return Ok(());
        }
        // First, so that two are never in memory together.
        self.paper = None;
        let read = guarded(|| Paper::read(folders, sheet));
        let (paper, why) = match read {
            Ok(paper) => (Some(paper), Ok(())),
            Err(why) => (None, Err(why)),
        };
        self.paper = Some((sheet.clone(), paper));
        why
    }

    fn paper(&self, look: &MapLook) -> Option<&Paper> {
        self.paper.as_ref().filter(|(of, _)| Some(of) == look.sheet.as_ref())?.1.as_ref()
    }

    /// For where there is no tile. `None`: it is flat there.
    pub fn paper_part(&self, look: &MapLook, part: u8, data: Vec<u8>) -> Option<Pixels> {
        let [r, g, b, _] = look.colour(MapTint::Paper).0;
        Some(self.paper(look)?.part([r, g, b], part, data))
    }

    /// Of the map that was loaded, on the paper that was read last if the look has that, and under its hand-drawn way if the tile is to have
    /// it.
    pub fn tile(&self, key: TileKey, look: &MapLook, data: Vec<u8>) -> Result<Pixels, String> {
        let (_, _, tree) = self.map.as_ref().ok_or("no map")?;
        guarded(|| {
            let mut pixels = tile(tree, [key.level, key.x, key.y], data);
            self.paper(look).inspect(|paper| paper.lay([key.level, key.x, key.y], &mut pixels));
            if let Some(Some(route)) = self.route.as_ref().filter(|_| key.route) {
                route.lay([key.level, key.x, key.y], &mut pixels);
            }
            Ok(pixels)
        })
    }
}

fn tile(tree: &Tree, [level, x, y]: [u8; 3], data: Vec<u8>) -> Pixels {
    let scale = (TILE_MAP << level) as f32 / tree.size().width();
    let from = [x, y].map(|n| i32::from(n) * TILE_MAP as i32 - 1);
    svg::draw(tree, [scale; 2], from, TILE, TILE, data)
}

/// The style rules that change a map from the colours of `ours` into those of `look`.
fn rules(map: &[u8], look: &MapLook, ours: &MapLook) -> String {
    if look.is_drawn_as(ours) {
        return String::new();
    }
    let map = String::from_utf8_lossy(map);
    let classes: BTreeSet<_> =
        map.split("class=\"").skip(1).flat_map(|rest| rest.split('"').next().unwrap_or_default().split(' ')).collect();
    let mut css = String::new();
    for class in classes {
        let rule = if class == "shading" {
            (look.shading != ours.shading).then(|| format!("opacity:{}", look.shading))
        } else if let Some(kinds) = class.strip_prefix("is-") {
            let shows = |kind| match kind {
                "tree" => look.show.trees,
                "rock" => look.show.rocks,
                "mountain" => look.show.mountains,
                _ => true,
            };
            (!kinds.split('-').any(shows)).then(|| "display:none".to_string())
        } else {
            let paint =
                ["fill", "stroke"].into_iter().find_map(|k| Some((k, class.strip_prefix(k)?.strip_prefix('-')?)));
            paint.and_then(|(paint, name)| {
                // What is seen of the grid goes with the paper too.
                let is_other = |name| look.named(name) != ours.named(name);
                let is_shaded =
                    look.shading != ours.shading && parts(name).skip(1).any(is_shade) && !name.starts_with("white");
                if !(parts(name).any(is_other) || is_shaded || name == "grid" && is_other("paper")) {
                    return None;
                }
                let new = if name != "grid" {
                    mixed(name, look)?
                } else {
                    let (lines, lighter) = lines_of_the_grid(look);
                    if lighter {
                        css += "#grid{mix-blend-mode:screen!important}\n";
                    }
                    lines
                };
                Some(format!("{paint}:{new}"))
            })
        };
        // The map's own rules and what stands in a shape would win over one that is not important.
        if let Some(rule) = rule {
            css += &format!(".{class}{{{rule}!important}}\n");
        }
    }
    css
}

/// Whether a part of a mix is light or shade on the ground.
fn is_shade(part: &str) -> bool {
    matches!(part, "light" | "shadow")
}

/// The names of the colours in one such as `floor-ground_edge-40-light-10`.
fn parts(name: &str) -> impl Iterator<Item = &str> {
    name.split('-').enumerate().filter(|(n, _)| *n == 0 || n % 2 == 1).map(|(_, part)| part)
}

/// `None`: it has a colour that this version does not know.
fn mixed(name: &str, look: &MapLook) -> Option<Colour> {
    let mut parts = name.split('-');
    let of = |name: &str| {
        let colour = if name == "white" { Colour([0xFF; 4]) } else { look.named(name)? };
        Some([0, 1, 2].map(|n| f32::from(colour.0[n])))
    };
    let first = parts.next()?;
    let mut now = of(first)?;
    while let Some(next) = parts.next() {
        let (to, share) = (of(next)?, parts.next()?.parse::<f32>().ok()? / 100.0);
        // What begins with white is in `shading`, whose strength is changed as a whole.
        let share = if is_shade(next) && first != "white" { share * look.shading } else { share };
        for (now, to) in now.iter_mut().zip(to) {
            let to = if next == "shadow" { *now * to / 255.0 } else { to };
            *now += (to - *now) * share;
        }
    }
    let [r, g, b] = now.map(|c| c.round() as u8);
    Some(Colour([r, g, b, 0xFF]))
}

/// What the lines of the grid are drawn with, so that they look like `grid` on the paper. They lie over everything else on a map and must
/// not cut through the walls: darker ones are multiplied, as the maps have them, and lighter ones go the other way round, which is `true`.
fn lines_of_the_grid(look: &MapLook) -> (Colour, bool) {
    let (Colour(line), Colour(paper)) = (look.colour(MapTint::Grid), look.colour(MapTint::Paper));
    let sum = |c: [u8; 4]| c[..3].iter().map(|v| u32::from(*v)).sum::<u32>();
    let lighter = sum(line) > sum(paper);
    // Where both are 0, too, the line changes nothing.
    let share = |line: u8, paper: u8| {
        if line >= paper { 255 } else { (f32::from(line) / f32::from(paper) * 255.0).round() as u8 }
    };
    let [r, g, b] =
        [0, 1, 2].map(|n| if lighter { 255 - share(255 - line[n], 255 - paper[n]) } else { share(line[n], paper[n]) });
    (Colour([r, g, b, 0xFF]), lighter)
}

#[cfg(test)]
mod tests {
    use super::*;

    const MAP: &str = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 4 1'><style>.rm-wall{fill:#432206}#grid{mix-blend-mode:multiply}</style>\
        <path class=\"fill-paper\" fill='#edd08e' d='M0 0H4V1H0Z'/><path class=\"rm-wall fill-wall\" d='M0 0H1V1H0Z'/>\
        <path class=\"fill-floor-wall-50\" style='fill:#9a7e55' d='M1 0H2V1H1Z'/><g id='grid'><path class=\"fill-grid\" fill='#d8d0bb' d='M2 0H3V1H2Z'/></g>\
        <path class=\"is-tree\" fill='#00ff00' d='M3 0H4V1H3Z'/></svg>";

    /// The colours of the four fields of `MAP`.
    fn fields(text: &str) -> [[u8; 3]; 4] {
        drawn(MAP, text)
    }

    fn drawn(map: &str, text: &str) -> [[u8; 3]; 4] {
        let ours = MapLook::ours(Tone::Normal);
        let mut look = ours.clone();
        assert_eq!(look.read(text), []);
        let tree = svg::parse(map.as_bytes(), &rules(map.as_bytes(), &look, ours), &FontdbResolver::default()).unwrap();
        let drawn = svg::draw(&tree, [1.0; 2], [0; 2], 4, 1, Vec::new()).data;
        [0, 1, 2, 3].map(|n| [drawn[4 * n + 2], drawn[4 * n + 1], drawn[4 * n]])
    }

    #[test]
    fn a_look_changes_what_has_its_name_and_nothing_else() {
        let ours = fields("");
        assert_eq!((ours[0], ours[1], ours[3]), ([0x43, 0x22, 0x06], [0x9a, 0x7e, 0x55], [0, 0xFF, 0]));
        // It wins over the map's own rules, and over what stands in the shape itself. A mix goes with each of its parts.
        let red = fields("[colours]\nwall = \"#ff0000\"");
        assert_eq!(red, [[0xFF, 0, 0], [0xF8, 0x6D, 0x52], ours[2], ours[3]]);
        assert_eq!(fields("[colours]\nwater = \"#ff0000\""), ours);
        assert_eq!(fields("[show]\nrocks = false"), ours);
        assert_eq!(fields("[show]\ntrees = false")[3], [0xED, 0xD0, 0x8E]);
    }

    /// Whether they are darker or lighter than the paper.
    #[test]
    fn the_lines_of_the_grid_have_their_colour() {
        for (paper, grid) in
            [("#ffffff", [0x80, 0x90, 0xA0]), ("#102030", [0x40, 0x50, 0x60]), ("#102030", [0x08, 0x10, 0x18])]
        {
            let [r, g, b] = grid;
            let got = fields(&format!("[colours]\npaper = \"{paper}\"\ngrid = \"#{r:02x}{g:02x}{b:02x}\""))[2];
            assert!((0..3).all(|n| got[n].abs_diff(grid[n]) <= 1), "{got:?} is not {grid:?}");
        }
    }

    /// They are over everything, so what is much lighter or darker than the paper has to stay as it is.
    #[test]
    fn the_grid_does_not_cut_through_the_walls() {
        let map = MAP.replace(
            "<path class=\"fill-grid\" fill='#d8d0bb' d='M2 0H3V1H2Z'/>",
            "<path class=\"fill-grid\" fill='#d8d0bb' d='M0 0H4V1H0Z'/>",
        );
        for (paper, wall, grid) in
            [("#101828", 0xFF, "#304060"), ("#f0f0f0", 0, "#a0a0a0"), ("#205080", 0xF0, "#306090")]
        {
            let look = format!(
                "[colours]\npaper = \"{paper}\"\nwall = \"#{wall:02x}{wall:02x}{wall:02x}\"\ngrid = \"{grid}\""
            );
            let got = drawn(&map, &look)[0];
            assert!(got.iter().all(|c| c.abs_diff(wall) <= 8), "{got:?} on {paper}");
        }
        // In the colour of the paper it is not there at all.
        for (paper, grid, want) in [
            ("#000000", "#000000", [0x80; 3]),
            ("#ffffff", "#ffffff", [0x80; 3]),
            ("#ff0000", "#ff2020", [0x80, 0x90, 0x90]),
        ] {
            let look = format!("[colours]\npaper = \"{paper}\"\nwall = \"#808080\"\ngrid = \"{grid}\"");
            let got = drawn(&map, &look)[0];
            assert!((0..3).all(|n| got[n].abs_diff(want[n]) <= 1), "{got:?} with {grid} on {paper}");
        }
    }

    /// The ways out have the shade of the floor in their colours, and no layer for it.
    #[test]
    fn without_shades_a_way_out_is_as_the_floor() {
        let mut look = MapLook::ours(Tone::Normal).clone();
        assert_eq!(mixed("white-shadow-20", &look), mixed("white-shadow-20", MapLook::ours(Tone::Normal)));
        look.read("[shading]\nstrength = 0");
        assert_eq!(mixed("ground-shadow-20", &look), Some(look.colour(MapTint::Ground)));
        assert_eq!(mixed("white-shadow-20", &look), mixed("white-shadow-20", MapLook::ours(Tone::Normal)));
        let map = "<svg><path class=\"fill-ground-light-10 fill-white-shadow-20 fill-ground\"/></svg>";
        let ground = look.colour(MapTint::Ground);
        assert_eq!(
            rules(map.as_bytes(), &look, MapLook::ours(Tone::Normal)),
            format!(".fill-ground-light-10{{fill:{ground}!important}}\n")
        );
    }

    #[test]
    fn a_name_that_we_do_not_know_keeps_the_colour_of_the_map() {
        let look = MapLook::ours(Tone::Normal);
        for name in ["swamp", "floor-swamp-20", "floor-wall", "floor-wall-x", ""] {
            assert_eq!(mixed(name, look), None, "{name}");
        }
        assert_eq!(mixed("white-shadow-100", look), Some(look.colour(MapTint::Shadow)));
        let map = "<svg><path class=\"fill-swamp stroke-floor-swamp-20 is- fill- is-swamp-tree shading\"/></svg>";
        let mut other = look.clone();
        other.read("[colours]\nfloor = \"#010203\"\n[show]\ntrees = false\n[shading]\nstrength = 0.5");
        assert_eq!(rules(map.as_bytes(), &other, look), ".shading{opacity:0.5!important}\n");
        assert_eq!(rules(map.as_bytes(), look, look), "");
    }

    /// How two pictures differ: the largest step of a colour, and the share of pixels with a step above 4 of 255.
    fn compare(a: impl Iterator<Item = u8>, b: impl Iterator<Item = u8>) -> (u8, f64) {
        let steps: Vec<u8> = a.zip(b).map(|(a, b)| a.abs_diff(b)).collect();
        let (pixels, _) = steps.as_chunks::<4>();
        let off = pixels.iter().filter(|p| p.iter().any(|d| *d > 4)).count();
        (steps.iter().copied().max().unwrap(), off as f64 / pixels.len() as f64)
    }

    /// The four tiles around the middle of the map against one picture of the same place, borders included. Tiles that all
    /// look like the one picture agree with each other, so filtering shows no seam.
    fn seams(tree: &Tree, level: u8) -> (u8, f64) {
        let (side, middle) = (2 * TILE_MAP + 2, 1u8 << (level - 1));
        let scale = (TILE_MAP << level) as f32 / tree.size().width();
        let from = (i32::from(middle) - 1) * TILE_MAP as i32 - 1;
        let whole = svg::draw(tree, [scale; 2], [from; 2], side, side, Vec::new());
        [(0, 0), (1, 0), (0, 1), (1, 1)]
            .map(|(x, y)| {
                let one = tile(tree, [level, middle - 1 + x, middle - 1 + y], Vec::new());
                let row = |i: u32| {
                    let start = (((u32::from(y) * TILE_MAP + i) * side + u32::from(x) * TILE_MAP) * 4) as usize;
                    &whole.data[start..start + (TILE * 4) as usize]
                };
                compare(one.data.iter().copied(), (0..TILE).flat_map(row).copied())
            })
            .into_iter()
            .fold((0, 0.0), |worst, one| (worst.0.max(one.0), worst.1.max(one.1)))
    }

    #[test]
    fn tiles_look_like_one_large_picture() {
        let wave = |a: f32| {
            (0..=64).map(|i| format!("L{},{} ", i * 8, 256.0 + a * (i as f32 * 0.7).sin())).collect::<String>()
        };
        let svg = format!(
            "<svg xmlns='http://www.w3.org/2000/svg' width='2048' height='2048' viewBox='0 0 512 512'>\
             <clipPath id='c'><path d='M0,512 {0} L512,512 Z'/></clipPath><rect width='512' height='512' fill='#edd08e'/>\
             <path shape-rendering='crispEdges' opacity='.8' clip-path='url(#c)' fill='#8f8c62' d='M0,512 {1} L512,512 Z'/>\
             <g fill='none' stroke='#432206' stroke-width='.75'><path d='M0,256 {0}'/>\
             <path stroke-dasharray='1.25 .75' d='M0,250 {1}'/><path d='M10,10 C500,20 20,500 500,500'/></g></svg>",
            wave(60.0),
            wave(90.0)
        );
        let tree = svg::parse(svg.as_bytes(), "", &FontdbResolver::default()).unwrap();
        for level in [1, 3, 5] {
            let (step, share) = seams(&tree, level);
            assert!(share < 0.0005, "level {level}: {:.3}% differ, by up to {step}", share * 100.0);
        }
    }
}
