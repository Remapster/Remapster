//! What is written for one map: its labels, and in the header the names of its zone and of the map itself. They have a sheet of
//! their own, so another map costs one small sheet, and the pictures of every view stay as they are.
use crate::{
    draw::{DrawList, Pixels, Rect, Tex, Upload, WHITE},
    labels::Labels,
    pack::{Index, MapData},
    sheet::{Pictures, Sheet, faint},
    work::{Art, ArtRequest, MapId, Place},
};
use std::sync::Arc;

/// Sizes on a screen 1080 high.
const ZONE_SIZE: f32 = 34.0;
const MAP_SIZE: f32 = 22.0;
const BETWEEN: f32 = 16.0;

/// A zone and, if there is one to show, a map of it.
pub type Subject = (u16, Option<u8>);

#[derive(Default)]
pub struct Names {
    /// What `request` is for.
    subject: Option<Subject>,
    /// The data of the last map whose labels were asked for, and whether `request` has them.
    data: Option<(MapId, Arc<MapData>)>,
    labelled: bool,
    pub labels: Labels,
    pub request: Arc<ArtRequest>,
    /// Finished, but not uploaded yet.
    waiting: Option<(Pixels, Vec<Place>)>,
    /// What is in the texture: the header's texts, the zone first, and what they are for. It stays until the next one is
    /// there, as another map of the same zone needs the same first text.
    title: Option<(Subject, Sheet)>,
}

impl Names {
    /// Asks for all of it anew: another size, other names, or the texture is lost.
    pub fn forget(&mut self) {
        (self.subject, self.title, self.waiting, self.labelled) = (None, None, None, false);
    }

    /// What is wanted now. The names are drawn before the full map opens, so that they are there when it does; the labels are
    /// only drawn once their map was shown there, so `full` says whether it shows.
    pub fn want(&mut self, subject: Subject, full: bool, index: &Index, scale: f32, css: &str) {
        let id = subject.1.map(|map| MapId { zone: subject.0, map });
        let data = self.data.as_ref().filter(|(of, _)| full && Some(*of) == id);
        if self.subject == Some(subject) && (self.labelled || data.is_none()) {
            return;
        }
        let version = self.request.version + 1;
        let mut request = match data {
            Some((map, data)) => {
                self.labels = Labels::new(*map, data, index, scale);
                self.labels.request(version, css)
            }
            None => {
                self.labels = Default::default();
                ArtRequest { version, css: css.into(), ..Default::default() }
            }
        };
        (self.subject, self.labelled, self.waiting) = (Some(subject), data.is_some(), None);
        let text = |text: String, size: f32, weight: u32| Art::Text {
            text,
            size: (size * scale).max(1.0),
            style: format!(r#"class="fill-text" font-weight="{weight}""#),
        };
        let name = index.names.get(&subject.0).cloned().unwrap_or_else(|| format!("Zone {}", subject.0));
        let map = text(id.and_then(|id| map_name(index, id)).unwrap_or_default(), MAP_SIZE, 500);
        // First, as a sheet that is full leaves out the last ones.
        request.items.splice(0..0, [text(name, ZONE_SIZE, 500), map]);
        self.request = Arc::new(request);
    }

    /// The map whose data is missing.
    pub fn missing(&self) -> Option<MapId> {
        let (zone, map) = self.subject?;
        let id = map.map(|map| MapId { zone, map });
        id.filter(|id| self.data.as_ref().is_none_or(|(of, _)| of != id))
    }

    pub fn data_of(&self, map: MapId) -> Option<&MapData> {
        self.data.as_ref().filter(|(of, _)| *of == map).map(|(_, data)| &**data)
    }

    /// Also one that nobody waits for any more: the tile thread sends each only once for each time it is asked.
    pub fn data(&mut self, map: MapId, data: Arc<MapData>) {
        self.data = Some((map, data));
    }

    pub fn drawn(&mut self, version: u32, sheet: Pixels, places: Vec<Place>) {
        if version == self.request.version && places.len() == self.request.items.len() {
            self.waiting = Some((sheet, places));
        }
    }

    /// Puts a finished sheet on the list, in a frame that has no other upload.
    pub fn upload(&mut self, uploads: &mut Vec<Upload>) {
        if let Some((pixels, mut places)) = self.waiting.take_if(|_| uploads.is_empty())
            && let Some(subject) = self.subject
        {
            let size = [pixels.w as f32, pixels.h as f32];
            self.labels.drawn(size, places.split_off(2));
            self.title = Some((subject, Sheet { tex: Tex::Labels, size, places }));
            uploads.push(Upload { to: Tex::Labels, pixels });
        }
    }

    /// Writes the names in the header.
    pub fn draw(&self, list: &mut DrawList, subject: Subject, start: [f32; 2], clip: Rect, scale: f32) {
        let Some((of, sheet)) = &self.title else { return };
        if of.0 == subject.0 {
            let mut p = Pictures { list, clip, sheet };
            let end = p.text(0, start, WHITE);
            if of.1 == subject.1 {
                p.text(1, [end + BETWEEN * scale, start[1]], faint(WHITE, 0.65));
            }
        }
    }
}

/// `None` for the only map of a zone, which needs no name besides the zone's.
fn map_name(index: &Index, id: MapId) -> Option<String> {
    let maps = &index.zones.get(&id.zone)?.maps;
    let own = maps.get(&id.map)?.name.clone();
    own.or_else(|| (maps.len() > 1).then(|| format!("Map {}", id.map)))
}
