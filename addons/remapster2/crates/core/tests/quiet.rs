//! A frame in which nothing new is needed asks for no memory and gives none back. Counting that needs an allocator of its own,
//! which is unsafe code and so not part of the library.
mod stand_in;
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

#[test]
fn a_quiet_frame_allocates_nothing() {
    let mut g = Game::new(SKIN);
    let turned = |i: usize| snapshot(1, 40.0, 30.0, i as f32 * 0.05);
    for i in 0..200 {
        g.settle(&turned(i));
    }
    g.core.hits();
    // Standing still, then turning on the spot.
    for i in (0..100).map(|_| 0).chain(0..200) {
        let now = turned(i);
        let before = COUNT.get();
        g.core.frame(g.clock, g.screen, &now, &mut g.list);
        let nothing_new = g.core.wanted().is_none() && g.core.hits().is_none();
        assert_eq!(COUNT.get() - before, 0, "in frame {i}");
        assert!(nothing_new && !g.list.vertices.is_empty());
    }
}
