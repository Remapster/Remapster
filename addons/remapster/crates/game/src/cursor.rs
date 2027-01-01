//! The game's own mouse cursor, as the game hands it to `DrawPrimitiveUP`. Windows draws none for the game unless the player has set
//! "hardware mouse"; that one lies over everything anyway.

/// A corner of the pictures in the game's interface.
#[repr(C)]
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Corner {
    /// Pixels of the picture that the game draws to, with the depth and 1 / w behind them.
    pub at: [f32; 4],
    pub colour: u32,
    pub uv: [f32; 2],
}

/// The four corners of a strip of two triangles.
pub type Quad = [Corner; 4];

/// The cursor is one of the six pictures of the pointer in the game's menus, each half as wide as their texture and 20 of its 64
/// parts high. In a menu it lies level, and as the mouse's cursor it is turned by 45 degrees. Nothing else in the interface is both.
pub fn is_cursor([first, along, down, last]: &Quad) -> bool {
    let near = |a: f32, b: f32| (a - b).abs() < 0.01;
    let side = |to: &Corner| [to.at[0] - first.at[0], to.at[1] - first.at[1]];
    let ([ax, ay], [dx, dy]) = (side(along), side(down));
    near(last.uv[0] - first.uv[0], 0.5)
        && near(last.uv[1] - first.uv[1], 20.0 / 64.0)
        && (ax < 0.0 && near(ax, ay))
        && (dx > 0.0 && near(dx, -dy))
}

/// The same on a picture of another size, to which the first one is stretched. A pixel's middle is at a whole number in both.
pub fn stretched(quad: &Quad, from: [u32; 2], to: [u32; 2]) -> Quad {
    let mut quad = *quad;
    for corner in &mut quad {
        for i in [0, 1] {
            corner.at[i] = (corner.at[i] + 0.5) * to[i] as f32 / from[i].max(1) as f32 - 0.5;
        }
    }
    quad
}

#[cfg(test)]
mod tests {
    use super::*;

    fn quad(at: [[f32; 2]; 4], [u, v]: [f32; 2], [du, dv]: [f32; 2]) -> Quad {
        let uv = [[u, v], [u + du, v], [u, v + dv], [u + du, v + dv]];
        std::array::from_fn(|i| Corner { at: [at[i][0], at[i][1], 0.0, 1.0], colour: 0xC080_8080, uv: uv[i] })
    }

    const POINTER: [f32; 2] = [0.5, 0.3125];
    // All as the game gave them.
    const TURNED: [[f32; 2]; 4] = [[706.5, 413.5], [695.5, 402.5], [713.5, 406.5], [702.5, 395.5]];
    const LEVEL: [[f32; 2]; 4] = [[1775.5, 51.5], [1807.5, 51.5], [1775.5, 71.5], [1807.5, 71.5]];

    #[test]
    fn the_cursor_is_known_by_its_picture_and_its_turn() {
        for u in [0.0, 0.5] {
            for v in [0.015625, 0.34375, 0.671875] {
                assert!(is_cursor(&quad(TURNED, [u, v], POINTER)));
                assert!(!is_cursor(&quad(LEVEL, [u, v], POINTER)), "the pointer of a menu");
            }
        }
        assert!(!is_cursor(&quad(TURNED, [0.0, 0.0], [1.0, 1.0])), "the game's compass, turned by 45 degrees");
        assert!(!is_cursor(&quad(TURNED, [0.0, 0.0], [0.5, 0.5])));
        assert!(!is_cursor(&quad([[f32::NAN; 2]; 4], [0.0, 0.34375], POINTER)));
    }

    #[test]
    fn it_grows_with_the_picture_of_the_interface() {
        let cursor = quad(TURNED, [0.0, 0.34375], POINTER);
        assert_eq!(stretched(&cursor, [1920, 1080], [1920, 1080]), cursor);
        let large = stretched(&cursor, [1280, 720], [1920, 1080]);
        assert_eq!([large[0].at, large[1].at], [[1060.0, 620.5, 0.0, 1.0], [1043.5, 604.0, 0.0, 1.0]]);
        assert_eq!((large[3].uv, large[3].colour), (cursor[3].uv, cursor[3].colour));
    }
}
