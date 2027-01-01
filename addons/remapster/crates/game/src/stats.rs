//! How long we hold up the game's drawing thread, for `rmap stats`. The drawing thread writes plain numbers over the oldest
//! ones, the launcher's thread reads them; a number read while it changes is the old or the new one, and either is fine.
use std::{
    sync::atomic::{AtomicU32, AtomicUsize, Ordering::Relaxed},
    time::Duration,
};

struct Times<const N: usize> {
    count: AtomicUsize,
    ns: [AtomicU32; N],
}

/// The last ten seconds at 30 frames a second, five at 60.
static QUIET: Times<300> = Times::new();
/// Frames with uploads, which are rare: the last ones, however long ago.
static UPLOAD: Times<60> = Times::new();

/// Of the first, the time that it took to look at the characters.
static CROWD: Times<300> = Times::new();

/// Our time in one frame.
pub fn frame(time: Duration, uploads: bool) {
    if uploads { UPLOAD.push(time) } else { QUIET.push(time) }
}

pub fn crowd(time: Duration) {
    CROWD.push(time);
}

pub fn report() -> [String; 2] {
    [
        format!("Time on the drawing thread: {}; frames with uploads: {}", QUIET.text(), UPLOAD.text()),
        format!("Of that, reading the characters: {}", CROWD.text()),
    ]
}

impl<const N: usize> Times<N> {
    const fn new() -> Self {
        Self { count: AtomicUsize::new(0), ns: [const { AtomicU32::new(0) }; N] }
    }

    fn push(&self, time: Duration) {
        let n = self.count.load(Relaxed);
        self.ns[n % N].store(u32::try_from(time.as_nanos()).unwrap_or(u32::MAX), Relaxed);
        self.count.store(n.wrapping_add(1), Relaxed);
    }

    fn text(&self) -> String {
        let mut v: Vec<u32> = self.ns.iter().take(self.count.load(Relaxed)).map(|n| n.load(Relaxed)).collect();
        if v.is_empty() {
            return "none yet".into();
        }
        v.sort_unstable();
        let at = |percent: usize| f64::from(v[(v.len() - 1) * percent / 100]) / 1000.0;
        format!("median {:.1} us, 99% under {:.1} us, most {:.1} us, {} frames", at(50), at(99), at(100), v.len())
    }
}
