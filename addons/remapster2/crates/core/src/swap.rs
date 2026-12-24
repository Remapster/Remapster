//! How values cross threads: nobody ever waits. Every lock here is only tried. If the other side holds it at that moment, the
//! caller goes on with what it has and comes back next time. Memory goes back the way it came, so the drawing thread neither
//! allocates nor frees.
//!
//! A plain channel is not enough: its receiver may spin until a sender that was stopped half way goes on, and our sender is the
//! thread with the lowest priority in the game.
use std::sync::{
    Arc, Mutex, TryLockError,
    atomic::{AtomicU64, Ordering::Relaxed},
};

fn attempt<T, R>(m: &Mutex<T>, f: impl FnOnce(&mut T) -> R) -> Option<R> {
    match m.try_lock() {
        Ok(mut g) => Some(f(&mut g)),
        Err(TryLockError::Poisoned(e)) => Some(f(&mut e.into_inner())),
        Err(TryLockError::WouldBlock) => None,
    }
}

/// The newest value wins; older ones are overwritten. One thread writes, one reads.
pub struct Latest<T> {
    /// Number of the value, then the value. Two places: while the reader holds one, the writer takes the other.
    places: [Mutex<(u64, T)>; 2],
    count: AtomicU64,
}

impl<T: Default> Default for Latest<T> {
    fn default() -> Self {
        Self { places: Default::default(), count: AtomicU64::new(1) }
    }
}

impl<T> Latest<T> {
    /// Hands over `value` and leaves an old one in its place, to be filled again. False when it could not: try next time.
    pub fn put(&self, value: &mut T) -> bool {
        let n = self.count.fetch_add(1, Relaxed);
        // The older place first, so that the newest value stays readable for as long as possible.
        let older = |i: usize| attempt(&self.places[i], |p| p.0).unwrap_or(u64::MAX);
        let first = usize::from(older(1) < older(0));
        [first, 1 - first].into_iter().any(|i| {
            attempt(&self.places[i], |p| {
                p.0 = n;
                std::mem::swap(&mut p.1, value);
            })
            .is_some()
        })
    }

    /// Swaps the newest value into `value` when there is one newer than number `seen`.
    pub fn take(&self, seen: &mut u64, value: &mut T) -> bool {
        let number = |i: usize| attempt(&self.places[i], |p| p.0).unwrap_or(0);
        let newest = usize::from(number(1) > number(0));
        attempt(&self.places[newest], |p| {
            let new = p.0 > *seen;
            if new {
                *seen = p.0;
                std::mem::swap(&mut p.1, value);
            }
            new
        })
        .unwrap_or(false)
    }
}

/// A line of fixed length: everything arrives, in order. One end each for two threads.
pub fn queue<T>(length: usize) -> (Sender<T>, Receiver<T>) {
    let places: Arc<[_]> = (0..length).map(|_| Mutex::new(None)).collect();
    (Sender { places: places.clone(), at: 0 }, Receiver { places, at: 0 })
}

pub struct Sender<T> {
    places: Arc<[Mutex<Option<T>>]>,
    at: usize,
}

pub struct Receiver<T> {
    places: Arc<[Mutex<Option<T>>]>,
    at: usize,
}

impl<T> Sender<T> {
    /// Gives the value back when the line is full or its end is in use.
    pub fn send(&mut self, value: T) -> Result<(), T> {
        let mut value = Some(value);
        let _ = attempt(&self.places[self.at], |p| {
            if p.is_none() {
                *p = value.take();
            }
        });
        match value {
            None => {
                self.at = (self.at + 1) % self.places.len();
                Ok(())
            }
            Some(v) => Err(v),
        }
    }
}

impl<T> Receiver<T> {
    pub fn receive(&mut self) -> Option<T> {
        let v = attempt(&self.places[self.at], Option::take).flatten()?;
        self.at = (self.at + 1) % self.places.len();
        Some(v)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_queue_keeps_everything_in_order_across_threads() {
        let (mut s, mut r) = queue(3);
        let t = std::thread::spawn(move || {
            for i in 0..50_000 {
                let mut v = i;
                while let Err(back) = s.send(v) {
                    v = back;
                    std::hint::spin_loop();
                }
            }
        });
        for want in 0..50_000 {
            let got = loop {
                if let Some(v) = r.receive() {
                    break v;
                }
                std::hint::spin_loop();
            };
            assert_eq!(got, want);
        }
        t.join().unwrap();
        assert_eq!(r.receive(), None);
    }

    #[test]
    fn the_latest_value_never_goes_back_and_the_last_one_arrives() {
        let slot = Arc::new(Latest::<[u64; 8]>::default());
        let w = slot.clone();
        let t = std::thread::spawn(move || {
            for i in 1..=50_000 {
                while !w.put(&mut [i; 8]) {}
            }
        });
        let (mut seen, mut v, mut last) = (0, [0; 8], 0);
        while last < 50_000 {
            if slot.take(&mut seen, &mut v) {
                assert!(v.iter().all(|x| *x == v[0]), "half a value: {v:?}");
                assert!(v[0] > last, "{} after {last}", v[0]);
                last = v[0];
            }
        }
        t.join().unwrap();
    }
}
