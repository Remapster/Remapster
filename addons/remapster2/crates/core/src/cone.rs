//! The view cone: what the camera sees, seen from above, on a map. As wide as the picture of the game, whatever its shape or an addon
//! makes of that, and as long in yalms at every zoom.
use crate::{
    behaviour::{Behaviour, ConeFrom},
    dots::Scene,
    draw::Rect,
    sheet::{Pictures, faint},
    state::Snapshot,
    theme::{Theme, Tint},
};
use std::f32::consts::FRAC_PI_2;

/// How strong it still is on the way from its start to its end, in equal steps.
const FADES: [f32; 5] = [1.0, 0.85, 0.58, 0.27, 0.0];
/// Around its start, in radians: how far each piece of it goes at most. Nobody sees the corners, as it has faded where they are far apart.
const PIECE: f32 = 0.2;

/// Only for the map that the player is on. `mask`: what cuts the view, if anything does.
pub fn draw(
    p: &mut Pictures,
    theme: &Theme,
    scale: f32,
    b: &Behaviour,
    now: &Snapshot,
    scene: &Scene,
    mask: Option<Rect>,
) {
    let (Some(to), Some(eye)) = (now.camera.filter(|_| b.cone), now.eye) else { return };
    if !(to.is_finite() && eye.half > 0.0 && eye.half < FRAC_PI_2) {
        return;
    }
    let from = if b.cone_from == ConeFrom::Camera { eye.at } else { now.at };
    let Some([x, y]) = scene.map.place(from) else { return };
    let (look, length, pixel) = (&theme.cone, theme.cone.length * scene.map.scale, 1.0 / scene.view.pixels_per_unit);
    // So far along a line from the start, by its share of the length, and so many pixels to the right of it.
    let place = |angle: f32, along: f32, beside: f32| {
        let ((sin, cos), along, beside) = (angle.sin_cos(), along * length, beside * pixel);
        scene.view.place([x + along * sin + beside * cos, y - along * cos + beside * sin])
    };
    let steps = (FADES.len() - 1) as f32;
    let mut strip = |[left, right]: [(f32, f32, f32); 2], color| {
        for (n, fades) in FADES.windows(2).enumerate() {
            let [near, far] = [n as f32 / steps, (n + 1) as f32 / steps];
            let corner = |(angle, beside, _): (f32, f32, f32), along| place(angle, along, beside);
            let corners = [corner(left, near), corner(left, far), corner(right, far), corner(right, near)];
            let strong = [left.2 * fades[0], left.2 * fades[1], right.2 * fades[1], right.2 * fades[0]];
            p.shaded(corners, strong, color, mask);
        }
    };

    let color = faint(theme.colour(Tint::Cone).premultiplied(), look.strength);
    let (first, last) = (to - eye.half, to + eye.half);
    let pieces = (2.0 * eye.half / PIECE).ceil();
    let angle = |n: f32| first + 2.0 * eye.half * n / pieces;
    for n in 0..pieces as u8 {
        let n = f32::from(n);
        strip([(angle(n), 0.0, 1.0), (angle(n + 1.0), 0.0, 1.0)], color);
    }
    // Its sides end within a pixel, or they would have steps.
    strip([(first, -1.0, 0.0), (first, 0.0, 1.0)], color);
    strip([(last, 0.0, 1.0), (last, 1.0, 0.0)], color);

    let width = look.line * scale;
    let color = faint(theme.colour(Tint::ConeEdge).premultiplied(), look.edge * width.min(1.0));
    if color != 0 {
        // A line thinner than a pixel is a paler one of a pixel.
        let (inner, outer) = (width.max(1.0) / 2.0 - 0.5, width.max(1.0) / 2.0 + 0.5);
        for side in [first, last] {
            strip([(side, -outer, 0.0), (side, -inner, 1.0)], color);
            if inner > 0.0 {
                strip([(side, -inner, 1.0), (side, inner, 1.0)], color);
            }
            strip([(side, inner, 1.0), (side, outer, 0.0)], color);
        }
    }
}
