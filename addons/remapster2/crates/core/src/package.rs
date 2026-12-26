//! What a theme package says of itself in its `package.toml`, and a pack about the one that it goes on from.
use crate::{
    read::{Mistake, Reader},
    settings::folder,
    state::Name,
};

/// The kind of package that this version reads.
pub const FORMAT: f32 = 1.0;
/// The first name of our package. Settings that have it mean `paper`, so nobody else can have it.
const OLD: &str = "remapster";

#[derive(Clone, Debug, Default, PartialEq)]
pub struct About {
    pub name: Name,
    pub author: String,
    /// One to three numbers with dots, as it was written.
    pub version: String,
}

/// What a `package.toml` says. With a mistake there is no package.
pub fn about(text: &str) -> Result<About, Mistake> {
    let mut about = About::default();
    let (mut format, mut missing) = (0.0, None);
    let mut r = Reader::new(text);
    r.top(|s| {
        s.value("name", &mut about.name, |value| {
            let name = value.as_str().and_then(folder).filter(|name| !name.is(&Name::new(OLD)));
            name.ok_or_else(|| {
                format!("a name in quotes with at most 24 of these: a-z, A-Z, 0-9, - and _. It cannot be \"{OLD}\"")
            })
        });
        s.text("author", 60, &mut about.author);
        s.value("version", &mut about.version, |value| {
            let found = value.as_str().filter(|v| parts(v).is_some());
            found.map(Into::into).ok_or_else(|| "one to three numbers with dots, in quotes, such as \"1.0\"".into())
        });
        s.number("format", 1.0..=1e6, &mut format);
        missing = ["name", "author", "version", "format"].into_iter().find(|key| !s.has(key));
    });
    let mistake = r.end().0.into_iter().next();
    let missing = missing.map(|key| Mistake {
        line: 1,
        says: format!("There is no \"{key}\" in it. A package needs name, author, version and format = 1."),
    });
    let newer = || {
        let says = "This package is for a newer version of the map. Update the map to use it.".into();
        (format != FORMAT).then_some(Mistake { line: 1, says })
    };
    // One for a newer version may well have more in it than we know.
    if format > FORMAT { newer() } else { mistake.or(missing).or_else(newer) }.map_or(Ok(about), Err)
}

/// The numbers of a version, to compare two.
pub fn parts(version: &str) -> Option<[u32; 3]> {
    let mut all = [0; 3];
    let mut numbers = version.split('.');
    for (n, one) in numbers.by_ref().take(3).enumerate() {
        let plain = (1..=6).contains(&one.len()) && one.bytes().all(|b| b.is_ascii_digit());
        all[n] = one.parse().ok().filter(|_| plain)?;
    }
    numbers.next().is_none().then_some(all)
}

/// A text that nobody can take apart says nothing at all, so there is no theme in it. `None`: that is not so.
pub fn unreadable(text: &str) -> Option<Mistake> {
    let r = Reader::new(text);
    if r.unreadable() { r.end().0.into_iter().next() } else { None }
}

/// The pack that the `theme.toml` in the top folder of another one goes on from. All else in there is read later.
pub fn base(text: &str) -> Result<Option<Name>, Mistake> {
    let mut base = None;
    let mut mistake = None;
    if let Some(mistake) = unreadable(text) {
        return Err(mistake);
    }
    Reader::new(text).top(|s| {
        if let Some((at, value)) = s.take("base") {
            base = value.as_str().and_then(folder);
            if base.is_none() {
                mistake = Some(at);
            }
        }
    });
    let line = |at: usize| 1 + text.bytes().take(at).filter(|b| *b == b'\n').count();
    match mistake {
        Some(at) => {
            Err(Mistake { line: line(at), says: "\"base\" needs the name of another pack of this package.".into() })
        }
        None => Ok(base),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const GOOD: &str = "name = \"Moon_light-2\"\nauthor = \"Sp\u{e4}lose\"\nversion = \"1.10\"\nformat = 1\n";

    #[test]
    fn a_package_says_who_it_is() {
        let good = about(GOOD).unwrap();
        assert_eq!((good.name.as_str(), &good.author[..], &good.version[..]), ("Moon_light-2", "Sp\u{e4}lose", "1.10"));
        for (from, to, line, says) in [
            ("Moon_light-2", "moon light", 1, "at most 24"),
            ("Moon_light-2", "../a", 1, "at most 24"),
            ("Moon_light-2", "nul", 1, "at most 24"),
            ("Moon_light-2", "Remapster", 1, "cannot be"),
            ("\"1.10\"", "1.10", 3, "in quotes"),
            ("1.10", "1.10.2.3", 3, "such as \"1.0\""),
            ("1.10", "1..2", 3, "such as \"1.0\""),
            ("1.10", "../../x", 3, "such as \"1.0\""),
            ("author", "auther", 2, "Did you mean \"author\"?"),
            ("format = 1", "", 1, "no \"format\""),
            ("format = 1", "format = 2\nlicence = 3", 1, "newer version"),
            ("format = 1", "format = 1\n[colours]", 5, "colours"),
            ("name =", "name", 1, ""),
        ] {
            let mistake = about(&GOOD.replace(from, to)).unwrap_err();
            assert!(mistake.line == line && mistake.says.contains(says), "{to}: {mistake:?}");
        }
        assert!(about("").is_err());
    }

    #[test]
    fn versions_are_numbers() {
        assert!(parts("1.10") > parts("1.9") && parts("2") > parts("1.99.99"));
        assert_eq!(parts("1.0"), parts("1"));
        for wrong in ["", ".", "1.", "a", "1.0b", "-1", "+1", "1.0000000"] {
            assert_eq!(parts(wrong), None, "{wrong}");
        }
    }

    #[test]
    fn a_base_is_the_name_of_a_pack() {
        assert_eq!(base("base = \"Moonlight\"\n[colours]\nink = 3"), Ok(Some(Name::new("Moonlight"))));
        assert_eq!(base("[colours]\nbase = 3"), Ok(None));
        assert_eq!(base("[colours]\nink = \"#000000").unwrap_err().line, 2);
        for wrong in ["\n\nbase = 3", "\n\nbase = \"a/b\"", "\n\nbase = \"\""] {
            assert_eq!(base(wrong).unwrap_err().line, 3);
        }
    }
}
