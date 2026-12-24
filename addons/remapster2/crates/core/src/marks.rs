//! The markers and exits of a map as the minimap shows them: small pictures from the main sheet, without names.
use crate::{
    pack::{Index, MapData},
    sheet::Pictures,
    state::{Layer, Layers},
    view::View,
    work::MapId,
};

/// The first pictures; those of the kinds come after them.
const EXITS: [&str; 2] = ["exit", "portal"];

#[derive(Default)]
pub struct Marks {
    /// The names of all pictures, in their order on the sheet.
    pub pictures: Vec<String>,
    of: Option<MapId>,
    all: Vec<Mark>,
}

struct Mark {
    at: [f32; 2],
    picture: usize,
    layer: Layer,
}

impl Marks {
    /// The pictures that this pack needs, and no markers yet.
    pub fn new(index: &Index) -> Self {
        let mut pictures: Vec<_> = index.kinds.values().map(|k| k.icon.clone()).collect();
        pictures.sort();
        pictures.dedup();
        pictures.splice(0..0, EXITS.map(String::from));
        Self { pictures, ..Self::default() }
    }

    /// The player is on this map. It is remembered while the full map shows others, so that the minimap has it at once.
    pub fn see(&mut self, map: MapId, data: &MapData, index: &Index) {
        if self.of == Some(map) {
            return;
        }
        let of_kind = |kind: &str| {
            let kind = index.kinds.get(kind)?;
            // Behind the first two, as one of these may be named like them.
            let n = self.pictures[EXITS.len()..].binary_search(&kind.icon).ok()?;
            Some((n + EXITS.len(), Layer::from(kind.layer)))
        };
        let exits = data.exits.iter().map(|e| {
            let own = e.kind.as_deref().and_then(of_kind).map(|(picture, _)| picture);
            let picture = own.unwrap_or(usize::from(!e.walks()));
            Mark { at: [e.x, e.y], picture, layer: Layer::Travel }
        });
        let markers = data.markers.iter().filter_map(|m| {
            let (picture, layer) = of_kind(&m.kind)?;
            Some(Mark { at: [m.x, m.y], picture, layer })
        });
        // Shops lie under the rest.
        let mut all: Vec<_> = exits.chain(markers).collect();
        all.sort_by_key(|m| m.layer != Layer::Shops);
        (self.of, self.all) = (Some(map), all);
    }

    pub fn draw(&self, p: &mut Pictures, view: &View, map: MapId, layers: Layers, holds: impl Fn([f32; 2]) -> bool) {
        if self.of == Some(map) {
            for mark in self.all.iter().filter(|m| layers.has(m.layer)) {
                let at = view.place(mark.at);
                if holds(at) {
                    p.mark(mark.picture, at);
                }
            }
        }
    }
}
