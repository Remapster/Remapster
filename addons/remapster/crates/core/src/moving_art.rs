//! The pictures of what moves on a map: ships, the platforms of lifts and their arrows, gates, gas. They are as sharp as the tiles beside
//! them, so they are drawn anew when those have another level, and have a small sheet of their own. Until that is there, the ones
//! from before show in the new size.
use crate::{
    draw::{Argb, Pixels, Tex, Upload},
    map_look::Tone,
    moving::On,
    sheet::{Pictures, Sheet},
    theme::Theme,
    view::View,
    widget::Widget,
    work::{Art, ArtRequest, OnSheet},
};
use std::sync::Arc;

/// The largest side of a picture: with an empty pixel around it, what `rm_raster::art` allows. At the closest zoom a screen
/// more than about 1350 high could have use for more.
const SIDE: f32 = 2046.0;

#[derive(Clone, Copy)]
pub enum Part {
    Airship,
    Ferry,
    Manaclipper,
    Platform,
    RoundPlatform,
    LiftArrow,
    Gate,
    GateUnknown,
    GateFar,
    GateUnknownFar,
    GateUnknownRooms,
    Gas,
    GasUnknown,
    GasFar,
    GasUnknownFar,
}

/// The files, in the order of `Part`.
const FILES: [&str; 15] = [
    "ship-airship",
    "ship-ferry",
    "ship-manaclipper",
    "platform",
    "platform-round",
    "lift-arrow",
    "gate",
    "gate-unknown",
    "gate-far",
    "gate-unknown-far",
    "gate-unknown-rooms",
    "gas",
    "gas-unknown",
    "gas-far",
    "gas-unknown-far",
];

/// The ends of a picture that a bar is made of are this share of it. What is between them can be stretched or come again.
const END: f32 = 0.25;

/// How many pixels a side of each picture has. 0: this map has no use for it.
pub type Sizes = [u32; FILES.len()];

/// What the sheet has, and whose it is: `ArtRequest::widget`, `files` and `tone`.
type Key = (Sizes, (Widget, u32, Tone));

#[derive(Default)]
pub struct MovingArt {
    /// What `asked` is for. `None`: it has to be asked for anew.
    key: Option<Key>,
    pub asked: Arc<ArtRequest>,
    /// Finished, but not uploaded yet.
    coming: Option<(Key, Pixels, Vec<OnSheet>)>,
    ready: Option<(Key, Sheet)>,
}

/// Makes the picture at least so large.
pub fn enlarge(sizes: &mut Sizes, part: Part, side: f32) {
    let size = &mut sizes[part as usize];
    *size = (*size).max(side.round().clamp(1.0, SIDE) as u32);
}

impl MovingArt {
    /// Asks for the pictures if others are there.
    pub fn want(&mut self, sizes: Sizes, of: (Widget, u32, Tone), theme: &Theme) {
        if self.key == Some((sizes, of)) {
            return;
        }
        (self.key, self.coming) = (Some((sizes, of)), None);
        let item = |(name, size): (&&str, u32)| match size {
            0 => Art::None,
            _ => Art::Moving { name: name.to_string(), size },
        };
        self.asked = Arc::new(ArtRequest {
            version: self.asked.version + 1,
            widget: of.0,
            files: of.1,
            tone: of.2,
            map_css: theme.map_css(),
            items: FILES.iter().zip(sizes).map(item).collect(),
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
            self.ready = Some((key, Sheet::new(Tex::Moving, size, places, &[], &Default::default())));
            uploads.push(Upload { to: Tex::Moving, pixels });
        }
    }

    /// `size`: how wide and high the whole picture is on the screen.
    pub fn draw(&self, on: &mut On, part: Part, middle: [f32; 2], size: [f32; 2], turn: f32, color: Argb) {
        let n = part as usize;
        if let Some(((sizes, _), sheet)) = &self.ready
            && sizes[n] > 0
        {
            let by = size.map(|v| v / sizes[n] as f32);
            Pictures { list: on.list, clip: on.clip, sheet }.cut(n, middle, by, turn, color, on.mask);
        }
    }

    /// A bar `size` long and thick on the screen, of a square picture: the two ends of that, and between them the rest `times`
    /// times. A bar shorter than the ends has the outer part of each.
    pub fn bar(&self, on: &mut On, part: Part, [long, thick]: [f32; 2], times: usize, view: &View, color: Argb) {
        let n = part as usize;
        let Some(((sizes, _), sheet)) = &self.ready else { return };
        if sizes[n] == 0 {
            return;
        }
        let (side, by) = (sizes[n] as f32, thick / sizes[n] as f32);
        let (mask, mut pictures) = (on.mask, Pictures { list: on.list, clip: on.clip, sheet });
        let mut slice = |from, onto| pictures.slice(n, from, onto, by, view, color, mask);
        // An end is a pixel longer than it is, for its soft edge.
        let (out, end) = (side / 2.0 + 1.0, (END * side).min(long / by / 2.0));
        let (edge, inner) = (long / 2.0 + by, long / 2.0 - end * by);
        slice([-out, end + 1.0 - out], [-edge, -inner]);
        let (rest, each) = (side * (0.5 - END), 2.0 * inner / times as f32);
        for i in 0..if inner > 0.0 { times } else { 0 } {
            let start = i as f32 * each - inner;
            slice([-rest, rest], [start, start + each]);
        }
        slice([out - end - 1.0, out], [inner, edge]);
    }
}
