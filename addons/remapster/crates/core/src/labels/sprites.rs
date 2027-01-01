//! Puts the pictures of a name, an icon or a tooltip together, around the place that it belongs to.
use super::{EXIT_ART, Item, Labels, NEARBY, Sizes, Sprite, Tip, faded, place::CLEAR};
use crate::{
    draw::{Rect, WHITE},
    sheet,
    state::Layers,
    view::View,
    work::OnSheet,
};

const LINE_ART: usize = 0;
const PLATE_ART: usize = 1;

impl Labels {
    /// The pictures are there: `size` is the sheet's. A name with a line that could not be drawn is never shown.
    pub fn drawn(&mut self, size: [f32; 2], places: Vec<OnSheet>) {
        self.begin(size, places, self.layers);
        self.place_some(usize::MAX);
    }

    /// The same, but the names get their places only with `place_some`, and are for these layers.
    pub fn begin(&mut self, size: [f32; 2], places: Vec<OnSheet>, layers: Layers) {
        self.layers = layers;
        let sheet = LabelSheet { size, places };
        self.line = sheet.part(LINE_ART);
        for item in &mut self.items {
            item.sprites.clear();
            item.drawn = item.lay_out(&sheet, self.scale.ui(), &self.look).is_some();
            if let Some(arrow) = item.arrow {
                item.clear = item.clear_of(arrow, self.opening, CLEAR * self.scale.ui());
            }
            // The plate of an exit hides what is under it.
            let looks = item.leader.is_some() && item.exit.is_none();
            item.on_walls = [if looks { None } else { Some(0) }; NEARBY];
        }
        self.start_over();
    }
}

impl Item {
    /// Puts its pictures around its place. `None` when one that it cannot do without is missing.
    fn lay_out(&mut self, sheet: &LabelSheet, scale: f32, look: &Sizes) -> Option<()> {
        if self.lines.is_empty() {
            let icon = [self.icon, EXIT_ART].into_iter().find(|n| sheet.drawn(*n).is_some())?;
            let place = sheet.drawn(icon)?;
            self.covers = match self.stands.filter(|_| icon == self.icon) {
                Some(anchor) => {
                    let [x, y] = sheet::corner(place, anchor);
                    Rect { x, y, w: place.w as f32, h: place.h as f32 }
                }
                None => place.around([0.0; 2]),
            };
            self.sprites.push(sheet.sprite(icon, self.covers));
        }
        let [x, y] = look.pad.map(|v| (v * scale).round());
        // What a plate adds on each side. It is the plate that is anchored, not the text on it.
        let beside = if self.exit.is_some() { x } else { 0.0 };
        let (mut glows, mut texts) = (Vec::new(), Vec::new()); // `arrange` colours the first
        // The letters, and for a plate the lines whether or not their letters go up and down.
        let (mut ink, mut block) = (None, None);
        for line in &self.lines {
            let text = sheet.places.get(line.text).filter(|p| p.advance > 0.0)?;
            let left = line.at[0] - self.anchor * (text.advance + 2.0 * beside) + beside;
            let put = |to: &mut Vec<Sprite>, n: usize| {
                let p = sheet.drawn(n)?;
                let at = [(left + p.dx).round(), (line.at[1] + p.dy).round()];
                to.push(sheet.sprite(n, Rect { x: at[0], y: at[1], w: p.w as f32, h: p.h as f32 }));
                to.last().map(|s| s.at)
            };
            ink = both(ink, put(&mut texts, line.text));
            line.glow.and_then(|n| put(&mut glows, n));
            let capitals = line.size * 0.66;
            block = both(block, Some(Rect { x: left, y: line.at[1] - capitals, w: text.advance, h: capitals }));
        }
        if let Some(ink) = ink {
            self.covers = ink;
        }
        if let Some(block) = block.filter(|_| self.exit.is_some()) {
            let (left, top) = (block.x.round() - x, block.y.round() - y);
            let (right, bottom) = ((block.x + block.w).round() + x, (block.y + block.h).round() + y);
            self.covers = Rect { x: left, y: top, w: right - left, h: bottom - top };
            sheet.plate(self.covers, &mut self.sprites);
        }
        // An icon is too small to be pale.
        if !self.lines.is_empty() && self.exit.as_ref().is_some_and(|e| !e.known) {
            for (sprites, share) in
                [&mut self.sprites, &mut texts].into_iter().zip([look.sizes.quiet, look.sizes.quiet_text])
            {
                sprites.iter_mut().for_each(|s| s.color = faded(s.color, share));
            }
        }
        if let Some(tip) = &mut self.tip {
            tip.lay_out(sheet, self.covers, scale, look);
        }
        self.glows = glows.len(); // a name without a plate has nothing before them
        self.sprites.extend(glows.into_iter().chain(texts));
        if self.turned != 0.0
            && let Some(first) = self.lines.first()
        {
            let middle = self.covers.middle();
            let turned = View::new(first.at, first.at, 1.0, self.turned).place(middle);
            let by = [turned[0] - middle[0], turned[1] - middle[1]].map(f32::round);
            self.covers = self.covers.moved(by);
            self.sprites.iter_mut().for_each(|s| s.at = s.at.moved(by));
        }
        Some(())
    }
}

impl Tip {
    /// Above the middle of its icon, which covers `icon`.
    fn lay_out(&mut self, sheet: &LabelSheet, icon: Rect, scale: f32, look: &Sizes) {
        self.sprites.clear();
        let Some(text) = sheet.drawn(self.text) else { return };
        let [x, y] = look.pad.map(|v| (v * scale).round());
        let (w, capitals) = (text.advance.round() + 2.0 * x, (look.tip * 0.66 * scale).round());
        let bottom = icon.y - (4.0 * scale).round();
        self.covers =
            Rect { x: (icon.middle()[0] - w / 2.0).round(), y: bottom - capitals - 2.0 * y, w, h: capitals + 2.0 * y };
        sheet.plate(self.covers, &mut self.sprites);
        let at = [self.covers.x + x + text.dx.round(), bottom - y + text.dy.round()];
        self.sprites.push(sheet.sprite(self.text, Rect { x: at[0], y: at[1], w: text.w as f32, h: text.h as f32 }));
    }
}

struct LabelSheet {
    size: [f32; 2],
    places: Vec<OnSheet>,
}

impl LabelSheet {
    /// `None`: there is nothing to see of it.
    fn drawn(&self, n: usize) -> Option<&OnSheet> {
        self.places.get(n).filter(|p| p.w > 0)
    }

    /// Of the whole sheet, 0 to 1.
    fn part(&self, n: usize) -> Rect {
        self.drawn(n).map_or(Rect::default(), |p| self.share([p.x, p.y, p.w, p.h].map(|v| v as f32)))
    }

    fn share(&self, [x, y, w, h]: [f32; 4]) -> Rect {
        Rect { x: x / self.size[0], y: y / self.size[1], w: w / self.size[0], h: h / self.size[1] }
    }

    fn sprite(&self, n: usize, at: Rect) -> Sprite {
        Sprite { at, part: self.part(n), color: WHITE }
    }

    /// The plate's picture in nine pieces: its corners keep their size, the rest is stretched.
    fn plate(&self, over: Rect, to: &mut Vec<Sprite>) {
        let Some(p) = self.drawn(PLATE_ART) else { return };
        let side = p.w as f32;
        let corner = (side * 0.4).round().min(over.w / 2.0).min(over.h / 2.0).floor();
        let cuts = |size: f32| [(0.0, corner), (corner, size - 2.0 * corner), (size - corner, corner)];
        for ((y, h), (v, down)) in cuts(over.h).into_iter().zip(cuts(side)) {
            for ((x, w), (u, right)) in cuts(over.w).into_iter().zip(cuts(side)) {
                if w > 0.0 && h > 0.0 {
                    let part = self.share([p.x as f32 + u, p.y as f32 + v, right, down]);
                    to.push(Sprite { at: Rect { x: over.x + x, y: over.y + y, w, h }, part, color: WHITE });
                }
            }
        }
    }
}

impl OnSheet {
    fn around(&self, [x, y]: [f32; 2]) -> Rect {
        let (w, h) = (self.w as f32, self.h as f32);
        Rect { x: (x - w / 2.0).round(), y: (y - h / 2.0).round(), w, h }
    }
}

/// The smallest that holds both.
fn both(a: Option<Rect>, b: Option<Rect>) -> Option<Rect> {
    let (Some(a), Some(b)) = (a, b) else { return a.or(b) };
    let (x, y) = (a.x.min(b.x), a.y.min(b.y));
    let (right, bottom) = ((a.x + a.w).max(b.x + b.w), (a.y + a.h).max(b.y + b.h));
    Some(Rect { x, y, w: right - x, h: bottom - y })
}
