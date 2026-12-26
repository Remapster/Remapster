//! Where the game's camera looks, from the view of Direct3D. Nothing here asks the game, so its tests run everywhere, as those of
//! `people`.

/// How far off a rotation may be: the game's numbers have rounding in them.
const NEARLY: f32 = 0.01;

/// Radians, 0 is north, growing clockwise. In the game's world x is east, y is down and z is north, and its camera looks along its own
/// -z. `None` for what is no such camera, as Direct3D has before the game drew a world, and for one that looks straight up or down.
pub fn direction(view: &[[f32; 4]; 4]) -> Option<f32> {
    // Its axes in the world: to its right, up, and behind it.
    let [right, up, behind] = [0, 1, 2].map(|n| [view[0][n], view[1][n], view[2][n]]);
    let dot = |a: [f32; 3], b: [f32; 3]| a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    // Written so that not a number is wrong too.
    let is = |value: f32, want: f32| (value - want).abs() < NEARLY;
    let turned = is(dot(right, right), 1.0) && is(dot(up, up), 1.0) && is(dot(behind, behind), 1.0);
    let square = is(dot(right, up), 0.0) && is(dot(up, behind), 0.0) && is(dot(behind, right), 0.0);
    let plain = [view[0][3], view[1][3], view[2][3]].iter().all(|v| is(*v, 0.0)) && is(view[3][3], 1.0);
    // Never upside down, which also leaves out the view that changes nothing.
    let upright = up[1] < 0.0;
    let level = behind[0].hypot(behind[2]) > 0.02;
    (turned && square && plain && upright && level).then(|| (-behind[0]).atan2(-behind[2]))
}

#[cfg(test)]
mod tests {
    use super::*;

    /// A camera at some place that looks this way and this far down.
    fn view(direction: f32, down: f32) -> [[f32; 4]; 4] {
        let ((s, c), (sd, cd)) = (direction.sin_cos(), down.sin_cos());
        let axes = [[c, 0.0, -s], [s * sd, -cd, c * sd], [-s * cd, -sd, -c * cd]];
        let mut view = [[0.0; 4]; 4];
        for (n, axis) in axes.iter().enumerate() {
            (0..3).for_each(|i| view[i][n] = axis[i]);
            view[3][n] = 100.0 * n as f32 - 70.0;
        }
        view[3][3] = 1.0;
        view
    }

    #[test]
    fn every_way_that_a_camera_looks() {
        for down in [-1.4, -0.3, 0.0, 0.2, 1.4] {
            for n in -31..=31 {
                let to = n as f32 * 0.1;
                let seen = direction(&view(to, down)).unwrap();
                assert!((seen - to).abs() < 1e-4, "{to} {down}: {seen}");
            }
        }
    }

    #[test]
    fn what_is_no_camera_of_the_world() {
        let good = view(1.0, 0.2);
        let changed = |change: fn(&mut [[f32; 4]; 4])| {
            let mut view = good;
            change(&mut view);
            view
        };
        let one = [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]];
        for (what, view) in [
            ("nothing", [[0.0; 4]; 4]),
            ("no change", one),
            ("not a number", changed(|v| v[1][2] = f32::NAN)),
            ("endless", changed(|v| v[0][0] = f32::INFINITY)),
            ("larger", changed(|v| v.iter_mut().take(3).flatten().for_each(|n| *n *= 2.0))),
            ("slanted", changed(|v| v[0][0] += 0.3)),
            ("with depth", changed(|v| v[2][3] = 1.0)),
            ("upside down", view(1.0, 3.0)),
            ("straight down", view(1.0, 1.5705)),
        ] {
            assert_eq!(direction(&view), None, "{what}");
        }
    }
}
