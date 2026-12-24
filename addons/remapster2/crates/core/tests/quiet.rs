//! A frame in which nothing new is needed asks for no memory and gives none back. Counting that needs an allocator of its own,
//! which is unsafe code and so not part of the library.
mod stand_in;
use rm_core::state::{Action, Snapshot};
use stand_in::*;
use std::{
    alloc::{GlobalAlloc, Layout, System},
    cell::Cell,
};

struct Counting;
thread_local! {
    static COUNT: Cell<u32> = const { Cell::new(0) };
}
fn count() {
    COUNT.with(|c| c.set(c.get() + 1));
}

// SAFETY: hands everything on to the system's allocator; the counter is a plain number of this thread.
unsafe impl GlobalAlloc for Counting {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        count();
        unsafe { System.alloc(l) }
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) {
        count();
        unsafe { System.dealloc(p, l) }
    }
    unsafe fn realloc(&self, p: *mut u8, l: Layout, size: usize) -> *mut u8 {
        count();
        unsafe { System.realloc(p, l, size) }
    }
}
#[global_allocator]
static ALLOCATOR: Counting = Counting;

/// Every one of these frames has been seen before, so nothing new is needed.
fn quiet(g: &mut Game, frames: impl Iterator<Item = Snapshot> + Clone) {
    for now in frames.clone() {
        g.settle(&now);
    }
    g.core.hits();
    for (i, now) in frames.enumerate() {
        g.clock += 1.0 / 60.0;
        let before = COUNT.get();
        g.core.frame(g.clock, g.screen, &now, &mut g.list);
        let nothing_new = g.core.wanted().is_none() && g.core.hits().is_none();
        assert_eq!(COUNT.get() - before, 0, "in frame {i}");
        assert!(nothing_new && !g.list.vertices.is_empty());
    }
}

#[test]
fn a_quiet_frame_allocates_nothing() {
    // Standing still, then turning on the spot.
    let turned = |i: usize| snapshot(1, 40.0, 30.0, i as f32 * 0.05);
    quiet(&mut Game::new(SKIN), (0..100).map(|_| 0).chain(0..200).map(turned));
}

#[test]
fn nor_does_one_of_the_full_map() {
    let mut g = Game::new(SKIN);
    let still = snapshot(1, 40.0, 30.0, 0.0);
    g.settle(&still);
    g.core.act(Action::ToggleFull);
    // At rest, with the mouse on the map and on a button that says what it does.
    let mouse = [None, Some([800.0, 500.0]), Some([1785.0, 69.0])];
    quiet(&mut g, (0..300).map(move |i| Snapshot { mouse: mouse[i / 100], ..still }));
    // Following a player who walks in circles.
    for _ in 0..4 {
        g.core.act(Action::ZoomIn);
    }
    for _ in 0..60 {
        g.frame(&still);
    }
    let walked = |i: usize| {
        let (sin, cos) = (i as f32 * 0.05).sin_cos();
        snapshot(i as u32, 40.0 + 60.0 * sin, 30.0 + 60.0 * cos, i as f32 * 0.05)
    };
    quiet(&mut g, (0..400).map(walked));
}
