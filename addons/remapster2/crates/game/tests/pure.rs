//! The modules of the DLL that ask nothing of Windows, so that their tests run everywhere. The crate itself is empty on Linux.
#![allow(dead_code, reason = "the DLL uses the rest")]
#[path = "../src/command.rs"]
mod command;
#[path = "../src/error_text.rs"]
mod error_text;
#[path = "../src/people.rs"]
mod people;
#[path = "../src/view.rs"]
mod view;
