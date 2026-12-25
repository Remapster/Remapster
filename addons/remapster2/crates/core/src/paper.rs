//! The old paper where there is no tile: beyond the edges of a map, and until its first tile is there. The tiles have the same
//! paper in them, so nobody sees where they begin.
use crate::{
    draw::{Argb, DrawList, Pixels, Rect, Tex, Upload, WHITE},
    pack::{Theme, UNITS},
    paint::{Paint, quad},
    sheet::faint,
    state::Name,
    view::View,
    work::PaperRequest,
};

/// Farther from the map than so many of its widths nobody gets.
const FAR: f32 = 8.0;

#[derive(Default)]
pub struct Paper {
    theme: Option<(Name, Theme)>,
    pub request: PaperRequest,
    /// Finished, but not uploaded yet.
    waiting: Option<Pixels>,
    /// What `request` asks for is in the texture.
    there: bool,
}

impl Paper {
    pub fn theme(&self) -> Option<Theme> {
        self.theme.map(|(_, theme)| theme)
    }

    /// Says whether this is another theme.
    pub fn turn_to(&mut self, theme: Option<(Name, Theme)>) -> bool {
        let new = self.theme != theme;
        self.theme = theme;
        new
    }

    /// Whether the paper of the theme is needed.
    pub fn ask(&mut self, needed: bool) {
        let theme = self.theme.filter(|_| needed).map(|(name, _)| name);
        if theme != self.request.theme {
            self.request.theme = theme;
            self.lose();
        }
    }

    /// The texture is gone, or it is another paper.
    pub fn lose(&mut self) {
        self.request.version += 1;
        (self.waiting, self.there) = (None, false);
    }

    /// Another pack: the theme may be another one of the same name.
    pub fn forget(&mut self) {
        self.request.theme = None;
        self.lose();
    }

    pub fn drawn(&mut self, version: u32, pixels: Pixels) {
        if version == self.request.version {
            self.waiting = Some(pixels);
        }
    }

    /// In a frame that has no other upload.
    pub fn upload(&mut self, uploads: &mut Vec<Upload>) {
        if uploads.is_empty()
            && let Some(pixels) = self.waiting.take()
        {
            uploads.push(Upload { to: Tex::Paper, pixels });
            self.there = true;
        }
    }

    /// Covers `clip` with the sheet of the map and, around it, with mirrored ones, whose edges fit. `under`: how strong the one is
    /// that lies under the tiles. False when it is not there: then there is only its colour.
    pub fn draw(&self, list: &mut DrawList, clip: Rect, view: &View, mask: Option<Rect>, under: f32) -> bool {
        let sheets = clip.corners().map(|corner| view.units(corner).map(|v| (v / UNITS).floor()));
        let [left, top] = [0, 1].map(|n| sheets.iter().map(|s| s[n]).fold(f32::INFINITY, f32::min));
        let [right, bottom] = [0, 1].map(|n| sheets.iter().map(|s| s[n]).fold(f32::NEG_INFINITY, f32::max));
        if !self.there || !(left > -FAR && top > -FAR && right < FAR && bottom < FAR) {
            return false;
        }
        for y in top as i32..=bottom as i32 {
            for x in left as i32..=right as i32 {
                let at = [x, y].map(|n| n as f32 * UNITS);
                let corners = Rect { x: at[0], y: at[1], w: UNITS, h: UNITS }.corners().map(|c| view.place(c));
                let [(u, w), (v, h)] = [x, y].map(|n| if n % 2 == 0 { (0.0, 1.0) } else { (1.0, -1.0) });
                let color = if (x, y) == (0, 0) { faint(WHITE, under) } else { WHITE };
                quad(list, clip, corners, Paint { tex: Tex::Paper, part: Rect { x: u, y: v, w, h }, color, mask });
            }
        }
        true
    }
}

/// A colour that, laid over `paper`, gives `over`, and lets most of the paper's stains through.
pub fn darkens(paper: Argb, over: Argb) -> Argb {
    let ([_, r, g, b], [_, r2, g2, b2]) = (paper.to_be_bytes(), over.to_be_bytes());
    let shares = [(r2, r), (g2, g), (b2, b)].map(|(over, paper)| f32::from(over) / f32::from(paper.max(1)));
    let through = shares.into_iter().fold(1.0, f32::min);
    if paper >> 24 < 0xFF || over >> 24 < 0xFF || shares.iter().any(|s| *s > 1.0) {
        return over;
    }
    let rest = |over: u8, paper: u8| (f32::from(over) - through * f32::from(paper)).round().max(0.0) as u8;
    Argb::from_be_bytes([255 - (through * 255.0).round() as u8, rest(r2, r), rest(g2, g), rest(b2, b)])
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_line_over_the_paper_has_its_colour_and_the_stains() {
        let (paper, line) = (0xFFED_D08E, 0xFFC9_A968);
        let color = darkens(paper, line).to_be_bytes();
        let over = |ground: Argb| {
            let ground = ground.to_be_bytes();
            [1, 2, 3].map(|n| f32::from(color[n]) + f32::from(ground[n]) * (1.0 - f32::from(color[0]) / 255.0))
        };
        assert!(over(paper).iter().zip([0xC9, 0xA9, 0x68]).all(|(a, b)| (a - b as f32).abs() < 1.5));
        assert!(over(0xFF80_7040)[0] < over(paper)[0] - 60.0);
        // Lighter than the paper, or see-through: as it is.
        assert_eq!([0xFFFF_FFFF, 0x8010_1010].map(|line| darkens(paper, line)), [0xFFFF_FFFF, 0x8010_1010]);
    }
}
