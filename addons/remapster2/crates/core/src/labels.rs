//! The names on the full map, their leader lines and the exits that can be clicked.
use crate::{
    draw::{DrawList, Rect},
    input::Button,
    pack::{Index, MapData},
    view::View,
    work::{ArtRequest, MapId, Place},
};

/// What is written on one map.
#[derive(Default)]
pub struct Labels;

impl Labels {
    /// `scale`: screen pixels per pixel of a screen 1080 high. `css` is the skin's, for the pictures.
    pub fn new(_map: MapId, _data: &MapData, _index: &Index, _scale: f32) -> Self {
        Self
    }

    /// The pictures of all texts, and of what lies under and beside them. `version` 0 is given for no labels.
    pub fn request(&self, version: u32, css: &str) -> ArtRequest {
        ArtRequest { version, css: css.into(), ..Default::default() }
    }

    /// The pictures are there: `size` is the sheet's.
    pub fn drawn(&mut self, _size: [f32; 2], _places: Vec<Place>) {}

    /// Puts what fits at this zoom on the list, cut at `clip`, and the exits that can be clicked in `buttons`. The one under the
    /// mouse is drawn brighter and says where it leads.
    pub fn draw(
        &mut self,
        _list: &mut DrawList,
        _view: &View,
        _clip: Rect,
        _mouse: Option<[f32; 2]>,
        _buttons: &mut Vec<Button>,
    ) {
    }
}
