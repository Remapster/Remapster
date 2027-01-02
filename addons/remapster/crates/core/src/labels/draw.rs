//! Draws what shows at a zoom, and says what is under the mouse.
use super::{Found, Item, Labels, Leader, Sprite, Start, faded, place::crosses};
use crate::{
    draw::{Argb, DrawList, Rect, Tex, WHITE, length},
    input::{Area, Button},
    paint::{Paint, quad},
    sheet::{Icon, Pictures, Sheet},
    view::View,
    work::Art,
};

/// How much brighter something is with the mouse on it. The picture of a marker has more colours than the theme's ink and paper, and
/// they would run into white.
const LIGHT: f32 = 0.6;
const LIGHT_ON_PICTURE: f32 = 0.25;

impl Labels {
    /// Puts what fits at this zoom on the list, cut at `clip`, and the exits that can be clicked in `buttons`. The one under the
    /// mouse is drawn brighter. The map is not turned.
    pub fn draw(
        &self,
        list: &mut DrawList,
        view: &View,
        clip: Rect,
        mouse: Option<[f32; 2]>,
        buttons: &mut Vec<Button>,
    ) {
        let shown = || self.items.iter().filter(|i| i.from <= view.pixels_per_unit);
        // First, so that no line lies over a name.
        shown().for_each(|i| i.draw_leader(list, view, clip, self.line));
        for item in shown() {
            let at = item.origin(view);
            let area = item.covers.moved(at).and(clip);
            // The glow and what is only just outside need no care: `quad` cuts them.
            for s in &item.sprites {
                s.draw(list, at, clip, s.color);
            }
            if mouse.is_some_and(|m| item.lit(view, clip, m)) {
                // No alpha: its light is added to what is there.
                let light = if item.stands.is_some() { LIGHT_ON_PICTURE } else { LIGHT };
                item.sprites.iter().for_each(|s| s.draw(list, at, clip, faded(WHITE, light) & 0x00FF_FFFF));
            }
            if let Some(exit) = &item.exit
                && area.w > 0.0
                && area.h > 0.0
            {
                buttons.push(Button { does: exit.does, area: to_area(area) });
            }
        }
    }

    /// Says what the icon under the mouse is, or where it leads. Apart from `draw`, as it lies over what the
    /// window puts on the map. `main`: the sheet of the window, for one like those of the game.
    pub fn draw_tip(&self, list: &mut DrawList, main: Option<&Sheet>, view: &View, clip: Rect, mouse: [f32; 2]) {
        let under = self.items.iter().rfind(|i| i.from <= view.pixels_per_unit && i.lit(view, clip, mouse));
        if let Some((item, tip)) = under.and_then(|i| Some((i, i.tip.as_ref()?))) {
            let at = item.origin(view);
            let r = tip.covers.moved(at);
            // Into the window, where there is room for it.
            let into = |v: f32, size: f32, from: f32, room: f32| v.min(from + room - size).max(from).round() - v;
            let shift = [into(r.x, r.w, clip.x, clip.w), into(r.y, r.h, clip.y, clip.h)];
            let main = main.filter(|sheet| sheet.game.is_some());
            if let Some(sheet) = main {
                Pictures { list, clip, sheet }.window(Icon::Tip, r.moved(shift), WHITE);
            }
            // The text is the last one, after its plate.
            let from = if main.is_some() { tip.sprites.len().saturating_sub(1) } else { 0 };
            tip.sprites[from..].iter().for_each(|s| s.draw(list, [at[0] + shift[0], at[1] + shift[1]], clip, s.color));
        }
    }

    /// The exit or the marker under the mouse, the one on top.
    pub fn at(&self, view: &View, clip: Rect, mouse: [f32; 2]) -> Option<Found> {
        let item = self.items.iter().rfind(|i| i.from <= view.pixels_per_unit && i.lit(view, clip, mouse))?;
        let of = |n: usize| match &self.art[n] {
            Art::Text { text, .. } => text.as_str(),
            _ => "",
        };
        let title = match &item.tip {
            Some(tip) => of(tip.text).to_string(),
            None => item.lines.iter().map(|l| of(l.text)).collect::<Vec<_>>().join(" "),
        };
        let (does, layer) = (item.exit.as_ref().map(|e| e.does), item.layer);
        Some(Found { at: item.place, covers: item.covers.moved(item.origin(view)).and(clip), title, does, layer })
    }

    /// How many names of exits lie on their own arrow at this zoom.
    pub fn on_arrows(&self, view: &View) -> usize {
        let on = |i: &&Item| {
            let Some(arrow) = i.arrow.filter(|_| i.from <= view.pixels_per_unit) else { return false };
            crosses(arrow.map(|p| view.place(p)), i.covers.moved(i.origin(view)))
        };
        self.items.iter().filter(on).count()
    }

    /// Those that show at this zoom, by their number, and what they cover: on the screen, or beside it.
    pub fn shown(&self, view: &View) -> impl Iterator<Item = (usize, Rect)> {
        let all = self.items.iter().enumerate().filter(|(_, i)| i.from <= view.pixels_per_unit);
        all.map(|(n, i)| (n, i.covers.moved(i.origin(view))))
    }
}

impl Item {
    /// Its place on the screen: a whole pixel, so that its text is as sharp as it was drawn.
    fn origin(&self, view: &View) -> [f32; 2] {
        self.place(view, self.away).map(f32::round)
    }

    /// Where something is that is `away` from its place on the composed map.
    pub(super) fn place(&self, view: &View, away: [f32; 2]) -> [f32; 2] {
        let (of, reach) = (view.place(self.of), self.reach.at(view.pixels_per_unit));
        [of[0] + away[0] * reach, of[1] + away[1] * reach]
    }

    /// Whether it is an exit or an icon, and the mouse is on what can be seen of it.
    fn lit(&self, view: &View, clip: Rect, mouse: [f32; 2]) -> bool {
        let area = self.covers.moved(self.origin(view)).and(clip);
        (self.exit.is_some() || self.tip.is_some()) && area.w > 0.0 && to_area(area).has(mouse)
    }

    fn draw_leader(&self, list: &mut DrawList, view: &View, clip: Rect, line: Rect) {
        if let Some(leader) = &self.leader {
            leader.draw(list, |p| self.place(view, p), clip, line);
        }
    }
}

impl Leader {
    /// `place` puts its points on the screen. `line`: a white disc in the middle of a picture twice as wide as itself. Its middle
    /// column, stretched, is a line with soft edges.
    fn draw(&self, list: &mut DrawList, place: impl Fn([f32; 2]) -> [f32; 2], clip: Rect, line: Rect) {
        let paint = |part, color| Paint { tex: Tex::Labels, part, color, mask: None };
        let [u, v] = line.middle();
        let across = Rect { x: u, y: line.y, w: 0.0, h: line.h };
        for s in self.points.windows(2) {
            let [a, b] = [place(s[0]), place(s[1])];
            let along = [b[0] - a[0], b[1] - a[1]];
            let length = length(along[0], along[1]);
            if length > 0.0 {
                let [x, y] = [-along[1], along[0]].map(|v| v / length * 2.0 * self.half);
                let corners = [[a[0] - x, a[1] - y], [b[0] - x, b[1] - y], [b[0] + x, b[1] + y], [a[0] + x, a[1] + y]];
                quad(list, clip, corners, paint(across, self.color));
            }
        }
        let at = place(self.points[0]);
        match &self.start {
            Some((Start::Dot(r), color)) => {
                let around = Rect { x: at[0] - 2.0 * r, y: at[1] - 2.0 * r, w: 4.0 * r, h: 4.0 * r };
                quad(list, clip, around.corners(), paint(line, *color));
            }
            // A fan from the first corner, which for the head of an arrow is its tip.
            Some((Start::Shape(corners), color)) if corners.len() > 2 => {
                for i in 1..corners.len() - 1 {
                    let [a, b, c] = [0, i, i + 1].map(|n| [at[0] + corners[n][0], at[1] + corners[n][1]]);
                    quad(list, clip, [a, b, c, c], paint(Rect { x: u, y: v, w: 0.0, h: 0.0 }, *color));
                }
            }
            _ => {}
        }
    }
}

impl Sprite {
    fn draw(&self, list: &mut DrawList, at: [f32; 2], clip: Rect, color: Argb) {
        quad(list, clip, self.at.moved(at).corners(), Paint { tex: Tex::Labels, part: self.part, color, mask: None });
    }
}

fn to_area(r: Rect) -> Area {
    Area { middle: r.middle(), half: [r.w / 2.0, r.h / 2.0], round: false }
}
