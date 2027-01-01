//! What the log of errors says. Players send us that file, so it has nothing that could tell who they are or what they do.

/// The top of a new file.
pub const HEAD: &str = "\
Errors of the Remapster map, for whoever helps you with it. There are no names of characters and no chat in here.
";

/// The first part of the reason that a panic gives. Whatever Rust quotes there comes from the data, such as the name that was cut
/// at a wrong place, so all from the first quote on goes. The place in the code says the rest.
pub fn clean(reason: &str) -> String {
    let end = reason.find(['"', '\'', '`', '\n']).unwrap_or(reason.len());
    reason[..end].chars().filter(|c| c.is_ascii() && !c.is_ascii_control()).take(300).collect::<String>().trim().into()
}

/// The version of the code with the number of the maps behind it, once a pack has said that: 0.7.0+commit is 0.7.0.1+commit.
pub fn version(code: &str, maps: u32) -> String {
    let (numbers, commit) = code.split_at(code.find('+').unwrap_or(code.len()));
    if maps == 0 { code.into() } else { format!("{numbers}.{maps}{commit}") }
}

/// How things were when it happened.
pub struct About {
    /// Year, month, day, hour, minute and second, of UTC.
    pub time: [u16; 6],
    pub version: String,
    pub launcher: &'static str,
    /// Since the DLL was loaded.
    pub seconds: u64,
    pub screen: [u32; 2],
    pub zone: u32,
    /// Of the game's memory, in MB: how much is in use, and the largest free piece.
    pub memory: [usize; 2],
}

pub fn entry(what: &str, about: &About) -> String {
    let [year, month, day, hour, minute, second] = about.time;
    let ([w, h], [used, free]) = (about.screen, about.memory);
    format!(
        "\n{year}-{month:02}-{day:02} {hour:02}:{minute:02}:{second:02} UTC, Remapster {}, {}\n  {what}\n  after {} s, picture \
         {w}x{h}, zone {}, memory {used} MB used, largest free piece {free} MB\n",
        about.version, about.launcher, about.seconds, about.zone
    )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn nothing_that_was_quoted_is_kept() {
        // As Rust said it for years.
        assert_eq!(
            clean("byte index 5 is not a char boundary; it is inside 'é' (bytes 4..6) of `Testét`"),
            "byte index 5 is not a char boundary; it is inside"
        );
        assert_eq!(clean("called `Result::unwrap()` on an `Err` value: Bad(\"Testeter\")"), "called");
        assert_eq!(clean("no floor for 'Testeter'"), "no floor for");
        assert_eq!(clean("two\nlines"), "two");
        assert_eq!(
            clean("index out of bounds: the len is 4 but the index is 4"),
            "index out of bounds: the len is 4 but the index is 4"
        );
        assert_eq!(clean(&"x".repeat(1000)).len(), 300);
    }

    #[test]
    fn the_maps_have_the_fourth_number() {
        assert_eq!(version("0.7.0+abc", 12), "0.7.0.12+abc");
        assert_eq!(version("0.7.0", 1), "0.7.0.1");
        assert_eq!(version("0.7.0+abc", 0), "0.7.0+abc");
    }

    #[test]
    fn an_entry() {
        let about = About {
            time: [2026, 12, 24, 9, 5, 0],
            version: version("0.1.0+abc", 7),
            launcher: "Windower 4",
            seconds: 61,
            screen: [1920, 1080],
            zone: 231,
            memory: [900, 400],
        };
        assert_eq!(
            entry("error in Draw", &about),
            "\n2026-12-24 09:05:00 UTC, Remapster 0.1.0.7+abc, Windower 4\n  error in Draw\n  after 61 s, picture 1920x1080, zone \
             231, memory 900 MB used, largest free piece 400 MB\n"
        );
    }
}
