//! Where the game's camera is, where it looks and what it sees, from the matrices of Direct3D. Nothing here asks the game, so its
//! tests run everywhere, as those of `people`.

use rm_core::draw::length;
use rm_core::state::{Eye, World};

/// How far off a rotation may be: the game's numbers have rounding in them.
const NEARLY: f32 = 0.01;

pub type Matrix = [[f32; 4]; 4];

/// Radians, 0 is north, growing clockwise. In the game's world x is east, y is down and z is north, and its camera looks along its own
/// -z. `None` for what is no such camera, as Direct3D has before the game drew a world, and for one that looks straight up or down.
pub fn direction(view: &Matrix) -> Option<f32> {
    let [right, up, behind] = axes(view);
    let dot = |a: [f32; 3], b: [f32; 3]| a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    // Written so that not a number is wrong too.
    let is = |value: f32, want: f32| (value - want).abs() < NEARLY;
    let turned = is(dot(right, right), 1.0) && is(dot(up, up), 1.0) && is(dot(behind, behind), 1.0);
    let square = is(dot(right, up), 0.0) && is(dot(up, behind), 0.0) && is(dot(behind, right), 0.0);
    let plain = [view[0][3], view[1][3], view[2][3]].iter().all(|v| is(*v, 0.0)) && is(view[3][3], 1.0);
    // Never upside down, which also leaves out the view that changes nothing.
    let upright = up[1] < 0.0;
    let level = length(behind[0], behind[2]) > 0.02;
    (turned && square && plain && upright && level).then(|| (-behind[0]).atan2(-behind[2]))
}

/// Its axes in the world: to its right, up, and behind it.
fn axes(view: &Matrix) -> [[f32; 3]; 3] {
    [0, 1, 2].map(|n| [view[0][n], view[1][n], view[2][n]])
}

/// Where the camera is and how far it sees to each side, from a view that has a `direction`. `None` for a projection that is not one
/// of the world.
pub fn eye(view: &Matrix, projection: &Matrix) -> Option<Eye> {
    let axes = axes(view);
    let at = [0, 1, 2].map(|i| -(0..3).map(|n| view[3][n] * axes[n][i]).sum::<f32>());
    let p = projection;
    // What is farther away gets smaller, in front of the camera, and its middle is that of the picture.
    let deep = (p[2][3] + 1.0).abs() < NEARLY && p[3][3].abs() < NEARLY;
    let straight = [p[0][1], p[0][2], p[0][3], p[1][0], p[2][0], p[3][0]].iter().all(|v| v.abs() < NEARLY);
    // From the middle of the picture to its side, one yalm away: from 3 to 87 degrees.
    let side = 1.0 / p[0][0];
    if !(deep && straight && (0.05..20.0).contains(&side) && at.iter().all(|v| v.abs() < 1e5)) {
        return None;
    }
    // Seen from above, a camera that looks down has what is in front of it nearer, and what is beside it as far away as before.
    let level = length(axes[2][0], axes[2][2]);
    Some(Eye { at: World { east: at[0], north: at[2], height: -at[1] }, half: (side / level).atan() })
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

    /// So wide and so high, one yalm away.
    fn projection(side: f32, up: f32) -> Matrix {
        [[1.0 / side, 0.0, 0.0, 0.0], [0.0, 1.0 / up, 0.0, 0.0], [0.0, 0.0, -1.0, -1.0], [0.0, 0.0, -0.1, 0.0]]
    }

    /// The matrices as the game has them put a place on the picture as Direct3D does it, and what is on its edge is on that of the cone.
    #[test]
    fn who_is_at_the_side_of_the_picture_is_at_the_side_of_the_cone() {
        for (to, down, side) in [(0.0, 0.0, 0.9), (2.0, 0.3, 0.9), (-1.2, 1.0, 1.3), (3.0, -0.4, 0.4), (0.7, 1.4, 2.4)]
        {
            let (view, projection) = (view(to, down), projection(side, 0.6));
            let seen = eye(&view, &projection).unwrap();
            for edge in [-1.0f32, 1.0] {
                let angle = to + edge * seen.half;
                // In the middle row of the picture, 20 yalms away as seen from above.
                let level = 20.0 * seen.half.cos();
                let world = [
                    seen.at.east + 20.0 * angle.sin(),
                    level * down.tan() - seen.at.height,
                    seen.at.north + 20.0 * angle.cos(),
                    1.0,
                ];
                let by = |v: [f32; 4], m: &Matrix| [0, 1, 2, 3].map(|n| (0..4).map(|i| v[i] * m[i][n]).sum::<f32>());
                let on = by(by(world, &view), &projection);
                assert!(
                    on[3] > 0.0 && (on[0] / on[3] - edge).abs() < 1e-3 && (on[1] / on[3]).abs() < 1e-3,
                    "{to} {down}: {on:?}"
                );
            }
        }
    }

    #[test]
    fn what_is_no_picture_of_the_world() {
        let changed = |change: fn(&mut Matrix)| {
            let mut p = projection(0.9, 0.6);
            change(&mut p);
            p
        };
        assert!(eye(&view(1.0, 0.2), &changed(|_| ())).is_some());
        for (what, p) in [
            ("nothing", [[0.0; 4]; 4]),
            ("flat, as for an interface", changed(|p| (p[2][3], p[3][3]) = (0.0, 1.0))),
            ("not a number", changed(|p| p[0][0] = f32::NAN)),
            ("endless", changed(|p| p[0][0] = f32::INFINITY)),
            ("mirrored", changed(|p| p[0][0] = -1.0)),
            ("a needle", changed(|p| p[0][0] = 100.0)),
            ("to one side", changed(|p| p[2][0] = 0.4)),
        ] {
            assert_eq!(eye(&view(1.0, 0.2), &p), None, "{what}");
        }
        let mut far = view(1.0, 0.2);
        far[3][0] = f32::NAN;
        assert_eq!(eye(&far, &projection(0.9, 0.6)), None);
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
