//! The DLL for both launchers: Direct3D 8, the hooks, the threads. Empty on anything but 32-bit Windows, so that the tests of
//! the workspace run on Linux; the tests of this crate are the stand-in game in `tests/standin`.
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
mod command;
#[allow(unsafe_code)]
mod d3d8;
mod guard;
#[allow(unsafe_code)]
mod hooks;
// `Core`, `Mouse` and `Worker`. The real ones are being written side by side with this crate; to join them, put
// `mod parts { pub use rm_core::{Core, input::{Hits, Mouse, MouseEvent, MouseKind}}; pub use rm_raster::{Folders, Worker}; }` here
// for every build but the stand-in's, whose tests look for the placeholder's picture.
#[path = "placeholder.rs"]
mod parts;
mod present;
#[cfg(feature = "standin")]
#[allow(unsafe_code)]
mod standin;
mod stats;
mod tiles;
#[allow(unsafe_code)]
mod win;
#[allow(unsafe_code)]
mod windower;
