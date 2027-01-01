//! The DLL for both launchers: Direct3D 8, the hooks, the threads. Empty on anything but 32-bit Windows, so that the tests of
//! the workspace run on Linux. The tests of this crate are the stand-in game in `tests/standin`, and `tests/pure.rs` for the
//! modules that need no Windows.
//!
//! Unsafe code is allowed in the modules marked here and nowhere else.
#![cfg(all(windows, target_arch = "x86"))]
#![deny(unsafe_code)]

mod addon;
#[allow(unsafe_code)]
mod ashita;
mod chat;
#[allow(unsafe_code)]
mod client;
#[allow(unsafe_code)]
mod clipboard;
mod command;
#[allow(unsafe_code)]
mod crowd;
mod cursor;
#[allow(unsafe_code)]
mod d3d8;
mod error_text;
mod guard;
#[allow(unsafe_code)]
mod hide_compass;
#[allow(unsafe_code)]
mod hooks;
#[allow(unsafe_code)]
mod keys;
mod movers;
/// What the DLL runs.
#[cfg(not(feature = "standin"))]
mod parts {
    pub use rm_core::Core;
    pub use rm_raster::{Folders, Worker};
}
// The stand-in's tests know the picture of these.
#[cfg(feature = "standin")]
#[path = "standin/core.rs"]
mod parts;
mod people;
mod present;
mod report;
mod search;
#[cfg(feature = "standin")]
#[allow(unsafe_code)]
mod standin;
mod stats;
mod tiles;
mod view;
#[allow(unsafe_code)]
mod win;
#[allow(unsafe_code)]
mod windower;
mod windows;
