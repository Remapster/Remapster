//! The markers and exits of a map as the minimap shows them: small pictures from the main sheet, without names.
use crate::{
    draw::Rect,
    pack::{Index, MapData},
    sheet::{EXITS, Pictures},
    state::{Layer, Layers},
    view::View,
    work::MapId,
};

#[derive(Default)]
pub struct Marks {
    /// The names of the pictures of all kinds, in their order on the sheet, where they come after `EXITS`.
    pub pictures: Vec<String>,
    of: Option<MapId>,
    all: Vec<Mark>,
}

struct Mark {
    at: [f32; 2],
    picture: usize,
    anchor: [f32; 2],
    layer: Layer,
}

impl Marks {
    /// The pictures that this pack needs, and no markers yet.
    pub fn new(index: &Index) -> Self {
        let mut pictures: Vec<_> = index.kinds.values().map(|k| k.icon.clone()).collect();
        pictures.sort();
        pictures.dedup();
        Self { pictures, ..Self::default() }
    }

    /// The player is on this map. It is remembered while the full map shows others, so that the minimap has it at once.
    pub fn see(&mut self, map: MapId, data: &MapData, index: &Index) {
        if self.of == Some(map) {
            return;
        }
        let of_kind = |kind: &str| {
            let kind = index.kinds.get(kind)?;
            let n = self.pictures.binary_search(&kind.icon).ok()?;
            Some((n + EXITS.len(), kind.anchor, Layer::from(kind.layer)))
        };
        let exits = data.exits.iter().map(|e| {
            let own = e.kind.as_deref().and_then(of_kind).map(|(picture, anchor, _)| (picture, anchor));
            let (picture, anchor) = own.unwrap_or((usize::from(!e.walks()), [0.5; 2]));
            Mark { at: [e.x, e.y], picture, anchor, layer: Layer::Travel }
        });
        let markers = data.markers.iter().filter_map(|m| {
            let (picture, anchor, layer) = of_kind(&m.kind)?;
            Some(Mark { at: [m.x, m.y], picture, anchor, layer })
        });
        // Shops lie under the rest.
        let mut all: Vec<_> = exits.chain(markers).collect();
        all.sort_by_key(|m| m.layer != Layer::Shops);
        (self.of, self.all) = (Some(map), all);
    }

    /// `holds`: whether something with this half shows whole at a place of the screen. `mask`: what cuts the view.
    pub fn draw(
        &self,
        p: &mut Pictures,
        view: &View,
        map: MapId,
        layers: Layers,
        mask: Rect,
        holds: impl Fn([f32; 2], f32) -> bool,
    ) {
        if self.of == Some(map) {
            for mark in self.all.iter().filter(|m| layers.has(m.layer)) {
                p.mark(mark.picture, view.place(mark.at), mark.anchor, mask, &holds);
            }
        }
    }
}
