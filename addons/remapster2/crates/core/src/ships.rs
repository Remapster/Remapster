//! The picture of the ships that come to a map. It is as sharp as the tiles beside it, so it is drawn anew when they have another
//! level, and has a small sheet of its own. Until that is there, the one from before shows in the new size.
use crate::{
    draw::{Pixels, Tex, Upload},
    map_look::Tone,
    moving::On,
    pack::ShipKind,
    sheet::{Pictures, Sheet},
    state::Ship,
    theme::Theme,
    widget::Widget,
    work::{Art, ArtRequest, OnSheet},
};
use std::sync::Arc;

/// The largest side of a picture: with an empty pixel around it, what `rm_raster::art` allows. At the closest zoom a screen
/// more than about 2700 high could have use for more.
const SIDE: f32 = 2046.0;

/// What a picture shows, how large, and whose it is: `ArtRequest::widget`, `files` and `tone`.
type Key = (ShipKind, u32, (Widget, u32, Tone));

#[derive(Default)]
pub struct Ships {
    /// What `asked` is for. `None`: it has to be asked for anew.
    key: Option<Key>,
    pub asked: Arc<ArtRequest>,
    /// Finished, but not uploaded yet.
    coming: Option<(Key, Pixels, Vec<OnSheet>)>,
    ready: Option<(Key, Sheet)>,
}

impl ShipKind {
    /// The file, and how many yalms one side of the picture is.
    pub fn picture(self) -> (&'static str, f32) {
        match self {
            Self::Airship => ("ship-airship", 64.0),
            Self::Ferry => ("ship-ferry", 62.0),
            Self::Manaclipper => ("ship-manaclipper", 48.0),
        }
    }
}

impl Ships {
    /// Asks for the picture if another one is there. `yalm`: how many pixels one is on the tiles that show.
    pub fn want(&mut self, kind: ShipKind, yalm: f32, of: (Widget, u32, Tone), theme: &Theme) {
        let (name, long) = kind.picture();
        let size = (long * yalm).round().clamp(1.0, SIDE) as u32;
        let key = (kind, size, of);
        if self.key == Some(key) {
            return;
        }
        (self.key, self.coming) = (Some(key), None);
        self.asked = Arc::new(ArtRequest {
            version: self.asked.version + 1,
            widget: of.0,
            files: of.1,
            tone: of.2,
            map_css: theme.map_css(),
            items: vec![Art::Ship { name: name.into(), size }],
            ..Default::default()
        });
    }

    /// Another look, or another size of the screen. `lost`: the texture is gone.
    pub fn draw_again(&mut self, lost: bool) {
        self.key = None;
        if lost {
            (self.ready, self.coming) = (None, None);
        }
    }

    pub fn drawn(&mut self, version: u32, sheet: Pixels, places: Vec<OnSheet>) {
        if version == self.asked.version
            && let Some(key) = self.key
        {
            self.coming = Some((key, sheet, places));
        }
    }

    /// In a frame that has no other upload.
    pub fn upload(&mut self, uploads: &mut Vec<Upload>) {
        if uploads.is_empty()
            && let Some((key, pixels, places)) = self.coming.take()
        {
            let size = [pixels.w as f32, pixels.h as f32];
            self.ready = Some((key, Sheet::new(Tex::Ship, size, places, &[], &Default::default())));
            uploads.push(Upload { to: Tex::Ship, pixels });
        }
    }

    pub fn draw(&self, on: &mut On, kind: ShipKind, ships: &[Ship]) {
        let Some(((of, size, _), sheet)) = self.ready.as_ref().filter(|((of, ..), _)| *of == kind) else { return };
        let by = of.picture().1 * on.map.scale * on.view.pixels_per_unit / *size as f32;
        let mut p = Pictures { list: on.list, clip: on.clip, sheet };
        for ship in ships {
            if let Some(at) = on.map.place(ship.at) {
                p.ship(on.view.place(at), by, ship.heading + on.view.turn(), on.mask);
            }
        }
    }
}
