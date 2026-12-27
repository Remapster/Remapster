//! The box with the name of somebody.
use crate::{
    draw::{Rect, WHITE},
    input::Area,
    panel::written,
    scan::Tip,
    sheet::{Icon, Pictures, faint},
    theme::{Theme, Tint},
    words::Word,
};

/// The one that is nearest to the mouse, as with a click. Of two that are as near the first.
pub fn nearest(tips: [Option<Tip>; 3], mouse: Option<[f32; 2]>) -> Option<Tip> {
    let far = |t: &Tip| mouse.map_or(0.0, |m| (t.at[0] - m[0]).hypot(t.at[1] - m[1]));
    tips.into_iter().flatten().min_by(|a, b| far(a).total_cmp(&far(b)))
}

/// The name and the level of one that a scan has found, above the dot.
pub fn say_who(p: &mut Pictures, theme: &Theme, scale: f32, dot: f32, tip: Tip) {
    let (name, mut digits) = (tip.name.as_str(), [0; 10]);
    let level = if tip.level > 0 { written(tip.level.into(), &mut digits) } else { "" };
    let gap = |a: &str, b: &str| if a.is_empty() || b.is_empty() { 0.0 } else { 7.0 * scale };
    let word = if level.is_empty() { 0.0 } else { p.entry_width(Word::Level) + 3.0 * scale };
    let (named, all) = (p.written(name), p.written(name) + gap(name, level) + word + p.written(level));
    if all <= 0.0 {
        return;
    }
    let ([start, base], quiet) = (say_box(p, theme, scale, dot, tip.at, all), faint(WHITE, 0.8));
    let ink = theme.colour(Tint::Text).premultiplied();
    p.write(name, [start, base], ink);
    if !level.is_empty() {
        let start = start + named + gap(name, level);
        p.entry(Word::Level, [start, base], quiet);
        p.write(level, [start + word, base], faint(ink, 0.8));
    }
}

/// The box for a text this wide, above something at `at` whose edge is `from` there. Returns where the text starts.
pub fn say_box(p: &mut Pictures, theme: &Theme, scale: f32, from: f32, at: [f32; 2], width: f32) -> [f32; 2] {
    let half = [width / 2.0 + 11.0 * scale, 15.0 * scale].map(f32::round);
    let away = from + half[1];
    let (clip, edge) = (p.clip, half[0] + 4.0 * scale);
    let x = at[0].min(clip.x + clip.w - edge).max(clip.x + edge);
    let y = at[1] + if at[1] - away - half[1] > clip.y { -away } else { away };
    let [x, y] = [x, y].map(f32::round);
    p.stretch(Icon::Tip, Rect { x: x - half[0], y: y - half[1], w: 2.0 * half[0], h: 2.0 * half[1] }, false, WHITE);
    [x - width / 2.0, y + theme.text.size.menu * scale * 0.35]
}

/// Half the width and height of a note with this word.
pub fn note_half(p: &Pictures, word: Word, scale: f32) -> [f32; 2] {
    [p.width(word) / 2.0 + 11.0 * scale, 15.0 * scale].map(f32::round)
}

/// What a button does, beside it.
pub fn note(p: &mut Pictures, word: Word, middle: [f32; 2], half: [f32; 2], size: f32) {
    let area = Area { middle, half, round: false };
    p.stretch(Icon::Tip, area.rect(), false, WHITE);
    p.word(word, middle, size, WHITE);
}
