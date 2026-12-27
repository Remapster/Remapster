//! What is written for one map: its labels, and in the header the names of its zone and of the map itself. They have a sheet of
//! their own, so another map costs one small sheet, and the pictures of every view stay as they are.
use crate::{
    draw::{DrawList, Pixels, Rect, Tex, Upload, WHITE},
    labels::Labels,
    map_look::Tone,
    pack::{Index, MapData},
    sheet::{Pictures, Sheet, faint},
    state::Layers,
    theme::{Theme, Tint},
    widget::Widget,
    words::{Word, Words},
    work::{Art, ArtRequest, MapId, OnSheet},
};
use std::sync::Arc;

/// Between the two names in the header, on a screen 1080 high.
const BETWEEN: f32 = 16.0;

/// So many names get their places in one frame. All of a town would take a millisecond.
const EACH: usize = 5;

/// A zone and, if there is one to show, a map of it.
pub type Subject = (u16, Option<u8>);

#[derive(Default)]
pub struct Names {
    /// What `asked` is for.
    subject: Option<Subject>,
    /// The data of the last map whose labels were asked for, and whether `asked` has them.
    data: Option<(MapId, Arc<MapData>)>,
    labelled: bool,
    /// `asked` is for a look that is not the newest one any more.
    old: bool,
    pub labels: Labels,
    /// The same labels in a new look. The old ones stay until the pictures of these are there.
    next: Option<Labels>,
    pub asked: Arc<ArtRequest>,
    /// Finished, but not uploaded yet.
    coming: Option<(Pixels, Vec<OnSheet>)>,
    /// The labels in `next` are those of `coming` and get their places, `EACH` in a frame.
    placing: bool,
    /// What is in the texture: the header's texts, the zone first, and what they are for. It stays until the next one is
    /// there, as another map of the same zone needs the same first text.
    title: Option<(Subject, Sheet)>,
}

impl Names {
    /// Asks for all of it anew: another size, other names, or the texture is lost.
    pub fn forget(&mut self) {
        (self.subject, self.title, self.coming, self.labelled) = (None, None, None, false);
        (self.next, self.placing) = (None, false);
    }

    /// Asks for all of it anew, in another look. What is there stays until then.
    pub fn draw_again(&mut self) {
        self.old |= self.subject.is_some();
    }

    /// What is wanted now. The names are drawn before the full map opens, so that they are there when it does; the labels are
    /// only drawn once their map was shown there, so `full` says whether it shows.
    /// `tone`: whose pictures the theme uses on this map.
    #[expect(clippy::too_many_arguments)]
    pub fn want(
        &mut self,
        subject: Subject,
        full: bool,
        index: &Index,
        scale: f32,
        theme: &Theme,
        tone: Tone,
        words: &Words,
    ) {
        let id = subject.1.map(|map| MapId { zone: subject.0, map });
        let data = self.data.as_ref().filter(|(of, _)| full && Some(*of) == id);
        let same = self.subject == Some(subject) && (self.labelled || data.is_none());
        if same && !self.old {
            return;
        }
        self.old = false;
        let (css, map_css) = (theme.css(), theme.map_css());
        let version = self.asked.version + 1;
        let mut request = match data {
            Some((map, data)) => {
                let labels = Labels::new(*map, data, index, scale, theme, words);
                let request = labels.request(version, Widget::Fullmap, &css, &map_css);
                if same && self.labels.count() > 0 {
                    self.next = Some(labels);
                } else {
                    (self.labels, self.next) = (labels, None);
                }
                request
            }
            None => {
                (self.labels, self.next) = Default::default();
                ArtRequest { version, widget: Widget::Fullmap, css, ..Default::default() }
            }
        };
        (self.subject, self.labelled, self.coming) = (Some(subject), data.is_some(), None);
        self.placing = false;
        let (sizes, style) = (&theme.text.size, theme.style(theme.text.size.weight, Tint::Text));
        let text = |text: String, size: f32| Art::Text { text, size: (size * scale).max(1.0), style: style.clone() };
        let name =
            index.names.get(&subject.0).cloned().unwrap_or_else(|| format!("{} {}", words.get(Word::Zone), subject.0));
        let map = text(id.and_then(|id| map_name(index, id, words.get(Word::Map))).unwrap_or_default(), sizes.map);
        request.tone = tone;
        // First, as a sheet that is full leaves out the last ones.
        request.items.splice(0..0, [text(name, sizes.title), map]);
        self.asked = Arc::new(request);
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

    pub fn drawn(&mut self, version: u32, sheet: Pixels, places: Vec<OnSheet>) {
        if version == self.asked.version && places.len() == self.asked.items.len() {
            self.coming = Some((sheet, places));
        }
    }

    /// Puts a finished sheet on the list, in a frame that has no other upload, once its labels have their places. `layers`: those
    /// that the full map shows.
    pub fn upload(&mut self, uploads: &mut Vec<Upload>, layers: Layers) {
        let (Some((pixels, places)), Some(subject)) = (&mut self.coming, self.subject) else { return };
        let size = [pixels.w as f32, pixels.h as f32];
        let next = self.next.get_or_insert_with(|| std::mem::take(&mut self.labels));
        if !std::mem::replace(&mut self.placing, true) {
            next.begin(size, places.split_off(2), layers);
        }
        if next.place_some(EACH)
            && uploads.is_empty()
            && let Some((pixels, places)) = self.coming.take()
        {
            self.labels = self.next.take().unwrap_or_default();
            self.placing = false;
            self.title = Some((subject, Sheet::new(Tex::Labels, size, places, &[], &Default::default())));
            uploads.push(Upload { to: Tex::Labels, pixels });
        }
    }

    /// Writes the names in the header.
    pub fn draw(&self, list: &mut DrawList, subject: Subject, start: [f32; 2], clip: Rect, [scale, second]: [f32; 2]) {
        let Some((of, sheet)) = &self.title else { return };
        if of.0 == subject.0 {
            let mut p = Pictures { list, clip, sheet };
            let end = p.text(0, start, WHITE);
            if of.1 == subject.1 {
                p.text(1, [end + BETWEEN * scale, start[1]], faint(WHITE, second));
            }
        }
    }
}

/// `None` for the only map of a zone, which needs no name besides the zone's.
fn map_name(index: &Index, id: MapId, map: &str) -> Option<String> {
    let maps = &index.zones.get(&id.zone)?.maps;
    let own = maps.get(&id.map)?.name.clone();
    own.or_else(|| (maps.len() > 1).then(|| format!("{map} {}", id.map)))
}
