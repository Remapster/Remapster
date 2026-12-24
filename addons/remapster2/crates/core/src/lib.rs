//! What the addon does, without the game: no unsafe code, no Windows, no files, no threads.
//!
//! Contracts between the parts: `state` (launcher to core), `draw` (core to renderer), `work` (core to the tile thread and
//! back), `pack` (the map pack) and `swap` (how values cross threads).
#![forbid(unsafe_code)]

pub mod draw;
pub mod pack;
pub mod state;
pub mod swap;
pub mod work;
