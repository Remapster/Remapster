//! What the addon does, without the game: no unsafe code, no Windows, no files, no threads.
//!
//! Contracts between the parts: `state` (launcher to core), `draw` (core to renderer), `work` (core to the tile thread and
//! back), `pack` (the map pack) and `swap` (how values cross threads). `input` runs on the launcher's thread, the rest on the
//! game's drawing thread, behind `Core`.
#![forbid(unsafe_code)]

pub mod behaviour;
mod board;
mod compass;
mod cone;
mod core;
mod dots;
pub mod draw;
mod edit;
mod frame;
mod full;
pub mod input;
pub mod labels;
mod list;
pub mod map_look;
mod marks;
mod menu;
mod minimap;
mod moving;
mod moving_art;
mod names;
mod open;
pub mod pack;
pub mod package;
pub mod packets;
mod paint;
mod panel;
mod paper;
pub mod parts;
mod pin_window;
pub mod pins;
pub mod read;
mod rooms;
mod ruler;
pub mod scale;
pub mod scan;
pub mod settings;
pub mod sheet;
mod sheets;
pub mod state;
pub mod swap;
pub mod theme;
mod tiles;
mod tip;
mod title;
pub mod view;
pub mod widget;
mod window;
pub mod words;
pub mod work;
mod zones;

pub use core::Core;
