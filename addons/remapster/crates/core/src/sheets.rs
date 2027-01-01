//! The sheets of pictures of the widgets, from the wish to the texture: asked for, drawn by the tile thread, handed out one in a frame,
//! in use. A theme is worn when all of its pictures are there, so it changes as a whole.
use crate::{
    draw::{Pixels, Rect, Tex, Upload},
    minimap::Drawn,
    sheet::Sheet,
    widget::{PerWidget, Widget},
    work::{Art, ArtRequest, OnSheet, Worn},
};
use std::sync::Arc;

#[derive(Default)]
pub struct Sheets {
    /// The themes of the pictures in `ready`. Those of the files may be newer, for which `asked` asks.
    pub worn: PerWidget<Worn>,
    /// The size of the interface that they were drawn for, in percent. As with a theme, a new one counts when they are there.
    pub sizes: PerWidget<f32>,
    /// There when all pictures of `asked` are uploaded or about to be.
    pub ready: PerWidget<Option<Sheet>>,
    pub asked: PerWidget<Arc<ArtRequest>>,
    /// The versions of `asked` that are in use.
    used: PerWidget<u32>,
    coming: PerWidget<Coming>,
    /// What each widget needs of the pictures.
    items: PerWidget<Vec<Art>>,
    /// The pictures of the mask and of the frame that `asked` asks for, and those that are in their textures.
    around_asked: [Option<Drawn>; 2],
    around: [Option<Drawn>; 2],
    /// Whether the two that show the maps have one sheet, which is that of the minimap: as `asked` asks for it, and as it is now.
    joined: [bool; 2],
    /// What did not fit on one sheet for both of them. While it is asked for, each has its own.
    too_many: Option<ArtRequest>,
}

/// The pictures of a request that are finished but not uploaded yet, one for each frame, and the sheets of those who use them.
#[derive(Default)]
struct Coming {
    /// The last one goes first.
    uploads: Vec<Upload>,
    sheets: Vec<(Widget, Sheet)>,
}

impl Sheets {
    /// Whose sheet the pictures of a widget are on, as `asked` asks for them.
    pub fn of(&self, widget: Widget) -> Widget {
        if self.joined[0] && Widget::MAPS.contains(&widget) { Widget::Minimap } else { widget }
    }

    /// Where the pictures of the mask and of the frame lie over the minimap's view, once they are in their textures.
    pub fn around(&self, view: Rect) -> Option<[Rect; 2]> {
        let [mask, frame] = self.around;
        Some([mask?.over(view), frame?.over(view)])
    }

    /// None is of any use now: nothing shows until those of these themes are there. `ask` with `lost` comes next.
    pub fn forget(&mut self, worn: PerWidget<Worn>, size: f32) {
        (self.worn, self.sizes) = (worn, PerWidget::new(|_| size));
        (self.ready, self.coming, self.around) = (PerWidget::default(), PerWidget::default(), [None; 2]);
    }

    /// Asks for these pictures, if they are not the ones that were asked for last. One without items is a widget that is off. `around`
    /// is the mask and the frame that the minimap's request has.
    pub fn ask(&mut self, mut all: [ArtRequest; Widget::ALL.len()], around: [Drawn; 2], lost: bool) {
        let off = all.each_ref().map(|art| art.items.is_empty());
        for art in &all {
            self.items[art.widget].clone_from(&art.items);
        }
        // Most players have one theme for both that show the maps, and then nothing is drawn or kept twice.
        let [minimap, full, _] = &mut all;
        let apart = self.too_many.is_some().then(|| (minimap.clone(), full.clone()));
        let mut joined = minimap.join(full);
        if joined
            && let Some(apart) = apart
            && self.too_many.as_ref().is_some_and(|all| minimap.same(all))
        {
            (*minimap, *full, joined) = (apart.0, apart.1, false);
        }
        let flips = std::mem::replace(&mut self.joined[0], joined) != joined;
        if lost {
            self.joined[1] = joined;
        }
        for (mut art, off) in all.into_iter().zip(off) {
            let widget = art.widget;
            art.version = self.asked[widget].version;
            let missing = lost || flips && Widget::MAPS.contains(&widget);
            // One that is off asks for nothing, but once more after it was on, which makes its texture small.
            if if off { !self.asked[widget].items.is_empty() } else { missing || art != *self.asked[widget] } {
                art.version += 1;
                self.asked[widget] = Arc::new(art);
                // Older ones, or those of a sheet that nobody wants any more.
                self.coming[widget] = Coming::default();
                if widget == Widget::Minimap {
                    self.around_asked = around.map(Some);
                }
            }
            // Nothing waits for those pictures.
            if off {
                self.used[widget] = self.asked[widget].version;
            }
        }
    }

    /// The tile thread finished a request. An older one is for another screen size or another look, or for textures that are gone. `left_out`:
    /// so many pictures had no room. False: both maps had one sheet, and now each has to get its own, so `ask` comes next.
    pub fn drawn(
        &mut self,
        widget: Widget,
        version: u32,
        sheet: Pixels,
        places: &[OnSheet],
        left_out: usize,
        around: Option<[Pixels; 2]>,
    ) -> bool {
        let asked = &self.asked[widget];
        if version != asked.version {
            return true;
        }
        if left_out > 0 && asked.joined {
            self.too_many = Some((**asked).clone());
            return false;
        }
        let size = [sheet.w as f32, sheet.h as f32];
        let of = |w: Widget| {
            (w, Sheet::new(Tex::Sheet(widget), size, places.to_vec(), &self.items[w], &self.worn[w].theme.game))
        };
        let sheets = Widget::ALL.into_iter().filter(|w| self.of(*w) == widget).map(of).collect();
        // The sheet comes last: until then the old one is used, whose pictures are elsewhere on it.
        let around = around.into_iter().flat_map(|a| [Tex::Mask, Tex::Frame].into_iter().zip(a));
        let all = std::iter::once((Tex::Sheet(widget), sheet)).chain(around);
        let uploads = all.map(|(to, pixels)| Upload { to, pixels }).collect();
        self.coming[widget] = Coming { uploads, sheets };
        true
    }

    /// Hands out one picture for each frame, those of `front` first. True when a widget wears another one of the `newest` themes since
    /// then, or has the newest `size` of the interface.
    pub fn upload(&mut self, front: Widget, newest: &PerWidget<Worn>, size: f32, to: &mut Vec<Upload>) -> bool {
        let front = self.of(front);
        let order = [front].into_iter().chain(Widget::ALL.into_iter().filter(|w| *w != front));
        let [asked, now] = self.joined;
        if asked == now {
            let next = order.into_iter().find_map(|w| self.coming[w].uploads.pop().map(|upload| (w, upload)));
            next.into_iter().for_each(|(widget, upload)| self.hand_out(widget, upload, to));
        } else if Widget::MAPS.into_iter().all(|w| !self.coming[w].uploads.is_empty()) {
            // One sheet becomes two or the other way round, so both of them change in the same frame.
            let order = order.filter(|w| Widget::MAPS.contains(w));
            let around = order.clone().find(|w| self.coming[*w].uploads.len() > 1);
            for widget in order.filter(|w| around.is_none_or(|around| around == *w)) {
                let upload = self.coming[widget].uploads.pop();
                upload.into_iter().for_each(|upload| self.hand_out(widget, upload, to));
            }
            if around.is_none() {
                self.joined[1] = asked;
            }
        } else if let Some(upload) = self.coming[Widget::Compass].uploads.pop() {
            self.hand_out(Widget::Compass, upload, to);
        }
        let mut changed = false;
        for widget in Widget::ALL {
            let of = self.of(widget);
            // Also when it needed no other pictures.
            if self.used[of] == self.asked[of].version
                && (self.worn[widget] != newest[widget] || self.sizes[widget] != size)
            {
                self.sizes[widget] = size;
                self.worn[widget] = newest[widget].clone();
                self.ready[widget].iter_mut().for_each(|sheet| sheet.wear(&newest[widget].theme.game));
                changed = true;
            }
        }
        changed
    }

    fn hand_out(&mut self, widget: Widget, upload: Upload, to: &mut Vec<Upload>) {
        for (n, tex) in [Tex::Mask, Tex::Frame].into_iter().enumerate() {
            if upload.to == tex {
                self.around[n] = self.around_asked[n];
            }
        }
        to.push(upload);
        if self.coming[widget].uploads.is_empty() {
            for (user, sheet) in self.coming[widget].sheets.drain(..) {
                self.ready[user] = Some(sheet);
            }
            self.used[widget] = self.asked[widget].version;
        }
    }
}
