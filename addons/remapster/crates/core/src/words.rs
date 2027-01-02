//! Everything that is written besides names: `data/words.toml`, and what a player has in a file of their own over that.
use crate::{
    read::{Mistake, Reader},
    state::{Chord, Layer},
    theme::named,
};

const OURS: &str = include_str!("../../../data/words.toml");

named! {
    /// Those of the layers are in the order of `Layer`.
    Word, 125:
    Travel "travel", Shops "shops", Npcs "npcs", Monsters "monsters", Players "players", Party "party", Pins "pins", Route "route",
    Back "back", Pin "pin", Unpin "unpin", Maximize "maximize", Restore "restore", Close "close", Centre "centre", Here "here", NoMap "no-map", Map "map", Zone "zone", HereToo "same-map",
    CentreHere "centre-here", Copy "copy", Open "open", Details "details", HideTravel "hide-travel", HideShops "hide-shops",
    Watch "watch", Unwatch "unwatch", RotateNorth "rotate-north", Rotate "rotate", RotateCamera "rotate-camera", Lock "lock",
    Turning "turning", NorthUp "north-up", WithYou "with-you", WithCamera "with-camera",
    Cone "cone", ConeFrom "cone-from", TheCamera "the-camera", You "you", WindowReset "window-reset",
    Settings "settings", Theme "theme", Minimap "minimap", Mixed "mixed", Shape "shape", Circle "circle", Square "square", Size "size", Over "over",
    Fade "fade", Paper "paper", ZoomIn "zoom-in", ZoomOut "zoom-out", Layers "layers", Full "full", DoLock "do-lock", DoUnlock "do-unlock", North "north",
    Position "position", Clock "clock", Day "day", Weather "weather", Edit "edit", Share "share", Reset "reset",
    EditHelp "edit-help", Done "done", Undo "undo",
    Clear "clear", Sunny "sunny", Clouds "clouds", Fog "fog", Heat "heat", Rain "rain", Dust "dust", Gust "gust", Snow "snow",
    Thunder "thunder", Aurora "aurora", Gloom "gloom", OnMinimap "on-minimap",
    General "general", InterfaceSize "interface-size", Compass "compass", Width "width", Height "height", ByHeight "by-height", ByDistance "by-distance",
    HideCompass "hide-compass", NotAvailable "not-available",
    // What the compass has around it, clockwise from north.
    N "n", NE "ne", E "e", SE "se", S "s", SW "sw", W "w", NW "nw",
    Scan "scan", NoScan "no-scan", Level "level", Continuity "tracking-continuity", Rooms "rooms",
    AddPin "add-pin", EditPin "edit-pin", DeletePin "delete-pin", NoRoom "no-room", NoPins "no-pins", Name "name",
    // In the order of the symbols.
    EasyPrey "easy-prey", DecentChallenge "decent-challenge", EvenMatch "even-match", Tough "tough", VeryTough "very-tough",
    IncrediblyTough "incredibly-tough", Impossible "impossible-to-gauge",
    // In the order of the days.
    Firesday "firesday", Earthsday "earthsday", Watersday "watersday", Windsday "windsday", Iceday "iceday",
    Lightningday "lightningday", Lightsday "lightsday", Darksday "darksday",
}

impl Word {
    pub fn of_layer(layer: Layer) -> Self {
        Self::ALL[layer as usize].1
    }

    pub fn of_day(day: u8) -> Self {
        Self::ALL[Self::Firesday as usize + usize::from(day)].1
    }
}

/// In the order of `Word`, and what `note` adds for the key of the full map.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Words(Vec<String>, String);

impl Words {
    /// Those that we ship.
    pub fn ours() -> Self {
        let mut words = Self(vec![String::new(); Word::ALL.len()], String::new());
        words.read(OURS);
        words
    }

    /// Takes over what is right. Gives the mistakes, and the names of what is not in the file.
    pub fn read(&mut self, text: &str) -> (Vec<Mistake>, Vec<String>) {
        let mut r = Reader::new(text);
        r.top(|s| {
            for ((name, _), word) in Word::ALL.into_iter().zip(&mut self.0) {
                s.text(name, 80, word);
            }
            // Nothing shows them any more, but files of players have them.
            ["number", "on-screen"].into_iter().for_each(|word| s.old(word, |_| ()));
        });
        r.end()
    }

    pub fn get(&self, word: Word) -> &str {
        self.0.get(word as usize).map_or("", |w| w)
    }

    /// The same, with this key for the full map in `note`.
    pub fn with_key(&self, key: Option<Chord>) -> Self {
        Self(self.0.clone(), key.map_or_else(String::new, |key| format!(" ({})", key.shown())))
    }

    /// What stands beside a button while the mouse is on it.
    pub fn note(&self, word: Word) -> String {
        let key = if word == Word::Full { self.1.as_str() } else { "" };
        format!("{}{key}", self.get(word))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_file_of_a_player_goes_over_ours_which_has_all() {
        let mut words = Words(vec![String::new(); Word::ALL.len()], String::new());
        assert_eq!(words.read(OURS), (vec![], vec![]));
        assert_eq!(words, Words::ours());
        let mistakes = words.read("shops = \"L\u{e4}den\"\nshopz = \"x\"\n").0;
        assert_eq!(words.read("number = \"Nr.\"\non-screen = \"An\"").0, vec![], "a word that is not in ours any more");
        assert_eq!([Word::Shops, Word::Npcs].map(|w| words.get(w)), ["L\u{e4}den", "NPCs"]);
        assert!(mistakes.len() == 1 && mistakes[0].says.contains("Did you mean \"shops\"?"), "{mistakes:?}");
    }
}
