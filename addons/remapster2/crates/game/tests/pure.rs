//! The modules of the DLL that ask nothing of Windows, so that their tests run everywhere. The crate itself is empty on Linux.
#![allow(dead_code, reason = "the DLL uses the rest")]
#[path = "../src/command.rs"]
mod command;
#[path = "../src/people.rs"]
mod people;
