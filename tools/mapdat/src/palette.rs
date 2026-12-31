//! The palette kind: 256 colours as blue, green, red, alpha, then a byte for each px, the bottom row first.
use std::collections::HashMap;

/// Bytes of the table of colours.
pub const TABLE: usize = 1024;
const COLOURS: usize = TABLE / 4;
const ROUNDS: usize = 8;

type Colour = [f32; 4];

/// The game counts alpha to 0x80, and takes more than that as opaque too.
fn shown(alpha: u8) -> u8 {
    alpha.min(128).saturating_mul(2)
}

pub fn decode(data: &[u8], size: usize) -> Vec<u8> {
    let (table, px) = data.split_at(TABLE);
    let row = |r: &[u8]| -> Vec<u8> {
        r.iter()
            .flat_map(|&i| {
                let c = &table[i as usize * 4..][..4];
                [c[2], c[1], c[0], shown(c[3])]
            })
            .collect()
    };
    px[..size * size].chunks_exact(size).rev().flat_map(row).collect()
}

pub fn encode(rgba: &[u8], size: usize) -> Vec<u8> {
    let px = |p: &[u8]| if p[3] == 0 { 0 } else { u32::from_le_bytes([p[0], p[1], p[2], p[3]]) }; // all that is unseen is one colour
    let mut count: HashMap<u32, u32> = HashMap::new();
    rgba.as_chunks::<4>().0.iter().for_each(|p| *count.entry(px(p)).or_default() += 1);
    let table = choose(&count);
    let mut near: HashMap<u32, u8> = HashMap::new();
    let mut out: Vec<u8> = table.iter().flat_map(|c| [c[2], c[1], c[0], c[3].div_ceil(2)]).collect();
    out.resize(TABLE, 0);
    for row in rgba.chunks_exact(size * 4).rev() {
        out.extend(row.as_chunks::<4>().0.iter().map(|p| {
            let c = px(p);
            *near.entry(c).or_insert_with(|| nearest(&table, &c.to_le_bytes()))
        }));
    }
    out
}

fn nearest(table: &[[u8; 4]], c: &[u8; 4]) -> u8 {
    let far = |t: &[u8; 4]| (0..4).map(|k| (i32::from(t[k]) - i32::from(c[k])).pow(2)).sum::<i32>();
    (0..table.len()).min_by_key(|&i| far(&table[i])).unwrap_or(0) as u8
}

/// The 256 colours. A map is nearly all paper: chosen by how often each colour occurs, they would all be shades of it, and blue
/// or green would turn brown. So a colour counts by the root of how often it occurs.
fn choose(count: &HashMap<u32, u32>) -> Vec<[u8; 4]> {
    if count.len() <= COLOURS {
        let mut all: Vec<_> = count.keys().map(|c| c.to_le_bytes()).collect();
        all.sort();
        return all;
    }
    // near ones as one, for the time it takes: 5 bits of each channel
    let mut bins: HashMap<u32, (Colour, f32)> = HashMap::new();
    for (&c, &n) in count {
        let (sum, all) = bins.entry(c & 0xF8F8F8F8).or_default();
        c.to_le_bytes().iter().zip(sum.iter_mut()).for_each(|(v, s)| *s += f32::from(*v) * n as f32);
        *all += n as f32;
    }
    let mut bins: Vec<(u32, Colour, f32)> =
        bins.into_iter().map(|(k, (s, n))| (k, s.map(|v| v / n), n.sqrt())).collect();
    bins.sort_by_key(|b| b.0); // the same picture gives the same file
    let points: Vec<(Colour, f32)> = bins.into_iter().map(|b| (b.1, b.2)).collect();

    // cut the box with the most error in two, until there are enough
    let mut boxes = vec![spread(points.clone())];
    while boxes.len() < COLOURS {
        let Some((i, _)) =
            boxes.iter().enumerate().filter(|b| b.1.error > 0.).max_by(|a, b| a.1.error.total_cmp(&b.1.error))
        else {
            break;
        };
        let b = boxes.swap_remove(i);
        let (low, high): (Vec<_>, Vec<_>) = b.points.into_iter().partition(|p| p.0[b.axis] <= b.mean[b.axis]);
        boxes.extend([spread(low), spread(high)]);
    }
    let mut table: Vec<Colour> = boxes.iter().map(|b| b.mean).collect();

    // then let each colour move to the middle of those that it is nearest to
    for _ in 0..ROUNDS {
        let mut sums = vec![([0.; 4], 0.); table.len()];
        for (c, w) in &points {
            let far = |t: &Colour| (0..4).map(|k| (t[k] - c[k]).powi(2)).sum::<f32>();
            let i = (0..table.len()).min_by(|&a, &b| far(&table[a]).total_cmp(&far(&table[b]))).unwrap_or(0);
            (0..4).for_each(|k| sums[i].0[k] += c[k] * w);
            sums[i].1 += w;
        }
        for (t, (s, w)) in table.iter_mut().zip(sums).filter(|(_, s)| s.1 > 0.) {
            *t = s.map(|v| v / w);
        }
    }
    table.iter().map(|c| c.map(|v| v.round() as u8)).collect()
}

struct Box {
    points: Vec<(Colour, f32)>,
    mean: Colour,
    axis: usize, // the channel with the most error
    error: f32,
}

fn spread(points: Vec<(Colour, f32)>) -> Box {
    let all: f32 = points.iter().map(|p| p.1).sum();
    let mean: Colour = std::array::from_fn(|k| points.iter().map(|p| p.0[k] * p.1).sum::<f32>() / all);
    let error: Colour = std::array::from_fn(|k| points.iter().map(|p| (p.0[k] - mean[k]).powi(2) * p.1).sum());
    let axis = (0..4).max_by(|&a, &b| error[a].total_cmp(&error[b])).unwrap_or(0);
    let error = if points.len() > 1 { error[axis] } else { 0. };
    Box { points, mean, axis, error }
}
