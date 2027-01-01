//! Reads the files that people write: a theme, the words, the settings. A mistake is told in plain words, with its line and with
//! what to write instead, as whoever reads that is no programmer.
//!
//! A value that is right goes over the one that is there. One that is wrong or missing leaves it.
use crate::draw::Argb;
use std::{fmt::Write, ops::RangeInclusive};
use toml::{Spanned, de::DeTable, de::DeValue};

#[derive(Clone, Debug, PartialEq)]
pub struct Mistake {
    pub line: usize,
    /// A whole sentence, or two.
    pub says: String,
}

pub struct Reader<'a> {
    text: &'a str,
    all: DeTable<'a>,
    known: Vec<&'static str>,
    mistakes: Vec<Mistake>,
    missing: Vec<String>,
}

/// The values below one `[name]`.
pub struct Section<'a, 'r> {
    name: &'static str,
    text: &'a str,
    values: DeTable<'a>,
    known: Vec<&'static str>,
    /// Those that the file has.
    found: Vec<&'static str>,
    mistakes: &'r mut Vec<Mistake>,
    missing: &'r mut Vec<String>,
}

/// So many names that nobody knows are told of one section.
const MOST: usize = 20;

/// A name in the file and what it stands for.
pub type Choices<T> = [(&'static str, T)];

impl<'a> Reader<'a> {
    pub fn new(text: &'a str) -> Self {
        let text = text.strip_prefix('\u{feff}').unwrap_or(text);
        let new = |all, mistakes| Self { text, all, known: Vec::new(), mistakes, missing: Vec::new() };
        match DeTable::parse(text) {
            Ok(all) => new(all.into_inner(), Vec::new()),
            Err(e) => new(DeTable::new(), vec![unreadable(text, e.span().map_or(0, |s| s.start), e.message())]),
        }
    }

    /// The text could not even be taken apart.
    pub fn unreadable(&self) -> bool {
        self.all.is_empty() && !self.mistakes.is_empty()
    }

    /// Whether the file has anything with this name.
    pub fn has(&self, name: &str) -> bool {
        self.all.contains_key(name)
    }

    /// Takes out what this file must not have. `why` says it of a section, whose key is empty, or of a value; the section of those above
    /// the first one is empty.
    pub fn leave_out(&mut self, why: impl Fn(&str, &str) -> Option<String>) {
        let mut found = Vec::new();
        let mut not_here = |table: &mut DeTable, section: Option<&str>| {
            let mut gone = Vec::new();
            for (key, value) in table.iter() {
                let name = key.get_ref().as_ref();
                let says = match (section, value.get_ref()) {
                    (Some(section), _) => why(section, name),
                    (None, DeValue::Table(_)) => why(name, ""),
                    (None, _) => why("", name),
                };
                if let Some(says) = says {
                    found.push((key.span().start, says));
                    gone.push(name.to_string());
                }
            }
            gone.iter().for_each(|name| drop(table.remove(name.as_str())));
        };
        not_here(&mut self.all, None);
        for (name, value) in self.all.iter_mut() {
            if let DeValue::Table(values) = value.get_mut() {
                not_here(values, Some(name.get_ref().as_ref()));
            }
        }
        found.sort_by_key(|(at, _)| *at);
        self.mistakes
            .extend(found.into_iter().take(MOST).map(|(at, says)| Mistake { line: line(self.text, at), says }));
    }

    pub fn section(&mut self, name: &'static str, read: impl FnOnce(&mut Section)) {
        self.known.push(name);
        let values = match take(&mut self.all, name) {
            Some((_, DeValue::Table(values))) => values,
            Some((at, _)) => {
                let says = format!("\"{name}\" is the name of a section. Write it in a line of its own as [{name}].");
                self.mistakes.push(Mistake { line: line(self.text, at), says });
                return;
            }
            None => {
                if !self.unreadable() {
                    self.missing.push(name.into());
                }
                return;
            }
        };
        let (mistakes, missing) = (&mut self.mistakes, &mut self.missing);
        let mut section =
            Section { name, text: self.text, values, known: Vec::new(), found: Vec::new(), mistakes, missing };
        read(&mut section);
        section.end(&format!("in [{name}]"));
    }

    /// A list of values in { } above the first section. Each is read for itself, with where it starts, so that a mistake in one
    /// leaves the others. False when something else is there.
    pub fn list<T>(&mut self, name: &'static str, read: impl Fn(&mut Section, usize) -> Option<T>) -> (Vec<T>, bool) {
        self.known.push(name);
        let all = match take(&mut self.all, name) {
            Some((_, DeValue::Array(all))) => all,
            None => return (Vec::new(), true),
            Some((at, _)) => {
                let says = format!("\"{name}\" needs a list in [ ].");
                self.mistakes.push(Mistake { line: line(self.text, at), says });
                return (Vec::new(), false);
            }
        };
        let mut out = Vec::new();
        for one in all {
            let start = one.span().start;
            let DeValue::Table(values) = one.into_inner() else {
                let says = format!("In \"{name}\" can only be values in {{ }}, with a comma between two.");
                self.mistakes.push(Mistake { line: line(self.text, start), says });
                continue;
            };
            let (mistakes, missing) = (&mut self.mistakes, &mut self.missing);
            let mut section =
                Section { name, text: self.text, values, known: Vec::new(), found: Vec::new(), mistakes, missing };
            out.extend(read(&mut section, start));
            section.end("here");
        }
        (out, true)
    }

    /// The sections `[name."something"]`, at most so many. `read` gets the something and says what that needs, if it is wrong.
    pub fn tables(
        &mut self,
        name: &'static str,
        most: usize,
        mut read: impl FnMut(&str, &mut Section) -> Result<(), &'static str>,
    ) {
        self.known.push(name);
        let all = match take(&mut self.all, name) {
            Some((_, DeValue::Table(all))) => all,
            Some((at, _)) => {
                let says = format!("\"{name}\" is the name of a section. Write it in a line of its own as [{name}].");
                self.mistakes.push(Mistake { line: line(self.text, at), says });
                return;
            }
            None => return,
        };
        let mut all: Vec<_> = all.into_iter().collect();
        all.sort_by_key(|(key, _)| key.span().start);
        for (key, value) in all.into_iter().take(most) {
            let (at, of) = (key.span().start, key.into_inner());
            let values = match value.into_inner() {
                DeValue::Table(values) => values,
                _ => DeTable::new(),
            };
            let (mistakes, missing) = (&mut self.mistakes, &mut self.missing);
            let mut section =
                Section { name, text: self.text, values, known: Vec::new(), found: Vec::new(), mistakes, missing };
            if let Err(needs) = read(&of, &mut section) {
                let short: String = of.chars().take(40).collect();
                let says = format!("[{name}.\"{short}\"] needs {needs}.");
                mistakes.push(Mistake { line: line(self.text, at), says });
                continue;
            }
            section.end(&format!("in [{name}.\"{of}\"]"));
        }
    }

    /// Values above the first section.
    pub fn top(&mut self, read: impl FnOnce(&mut Section)) {
        let mut values = DeTable::new();
        std::mem::swap(&mut values, &mut self.all);
        let (mistakes, missing) = (&mut self.mistakes, &mut self.missing);
        let mut section =
            Section { name: "", text: self.text, values, known: Vec::new(), found: Vec::new(), mistakes, missing };
        read(&mut section);
        self.known.append(&mut section.known);
        self.all = section.values;
    }

    /// The mistakes, in the order of their lines, and the names of what the file does not have.
    pub fn end(mut self) -> (Vec<Mistake>, Vec<String>) {
        let mut unknowns: Vec<_> = self.all.iter().collect();
        unknowns.sort_by_key(|(key, _)| key.span().start);
        for (key, value) in unknowns.into_iter().take(MOST) {
            let name = key.get_ref();
            let kind = if value.get_ref().is_table() { "section" } else { "value" };
            let says = unknown(name, kind, "in this file", &self.known);
            self.mistakes.push(Mistake { line: line(self.text, key.span().start), says });
        }
        self.mistakes.sort_by_key(|m| m.line);
        (self.mistakes, self.missing)
    }
}

impl Section<'_, '_> {
    fn end(self, place: &str) {
        // The first ones are enough: a file can have thousands.
        let mut unknowns: Vec<_> = self.values.iter().map(|(key, _)| key).collect();
        unknowns.sort_by_key(|key| key.span().start);
        for key in unknowns.into_iter().take(MOST) {
            let says = unknown(key.get_ref(), "value", place, &self.known);
            self.mistakes.push(Mistake { line: line(self.text, key.span().start), says });
        }
    }

    /// A value, with where it is in the text.
    pub fn take(&mut self, key: &'static str) -> Option<(usize, DeValue<'_>)> {
        self.known.push(key);
        let found = take(&mut self.values, key);
        if found.is_some() {
            self.found.push(key);
        } else {
            self.missing.push(if self.name.is_empty() { key.into() } else { format!("{}.{key}", self.name) });
        }
        found
    }

    pub fn mistakes(&self) -> usize {
        self.mistakes.len()
    }

    /// Whether the file has this one. After it was read.
    pub fn has(&self, key: &str) -> bool {
        self.found.contains(&key)
    }

    /// Something that no single value is to blame for: told at the head of the section.
    pub fn wrong_as_whole(&mut self, says: &str) {
        let line = 1 + self.text.lines().position(|l| l.trim().starts_with(&format!("[{}]", self.name))).unwrap_or(0);
        self.mistakes.push(Mistake { line, says: format!("In [{}], {says}.", self.name) });
    }

    /// `needs`: goes on after "needs".
    pub fn wrong(&mut self, at: usize, key: &str, needs: &str) {
        let line = line(self.text, at);
        self.mistakes.push(Mistake { line, says: format!("\"{key}\" needs {needs}.") });
    }

    /// Reads one value. `read` says what is wrong with it: what it needs instead.
    pub fn value<T>(&mut self, key: &'static str, to: &mut T, read: impl FnOnce(&DeValue) -> Result<T, String>) {
        let Some((at, value)) = self.take(key) else { return };
        match read(&value) {
            Ok(value) => *to = value,
            Err(needs) => {
                let there = shown(&value);
                self.wrong(at, key, &format!("{needs}. Now it is {there}"));
            }
        }
    }

    /// Something that files of older versions have: it is no mistake, whatever it says, and nobody hears that it is missing.
    pub fn old(&mut self, key: &'static str, read: impl FnOnce(&DeValue)) {
        if let Some((_, value)) = take(&mut self.values, key) {
            read(&value);
        }
    }

    /// A number that may not be there. `such`: an example.
    pub fn maybe(&mut self, key: &'static str, range: RangeInclusive<f32>, such: f32, to: &mut Option<f32>) {
        let (mut number, before) = (to.unwrap_or(such), self.mistakes());
        self.number(key, range, &mut number);
        if self.has(key) && self.mistakes() == before {
            *to = Some(number);
        }
    }

    /// `to` is what it was, which is a good example.
    pub fn number(&mut self, key: &'static str, range: RangeInclusive<f32>, to: &mut f32) {
        let now = if range.contains(to) { *to } else { *range.start() };
        self.value(key, to, |value| {
            number(value).filter(|v| range.contains(v)).ok_or_else(|| number_needs(key, &range, now))
        });
    }

    pub fn flag(&mut self, key: &'static str, to: &mut bool) {
        self.value(key, to, |value| value.as_bool().ok_or_else(|| "true or false, without quotes".into()));
    }

    pub fn pair(&mut self, key: &'static str, range: RangeInclusive<f32>, to: &mut [f32; 2]) {
        self.value(key, to, |value| {
            let two = value.as_array().and_then(|all| {
                let mut all = all.iter().map(|v| number(v.get_ref()).filter(|v| range.contains(v)));
                let two = [all.next()??, all.next()??];
                all.next().is_none().then_some(two)
            });
            two.ok_or_else(|| {
                let (least, most) = (range.start(), range.end());
                format!("two numbers from {least} to {most} in brackets, such as {key} = [10, 20]")
            })
        });
    }

    pub fn one<T: Copy>(&mut self, key: &'static str, names: &Choices<T>, to: &mut T) {
        self.value(key, to, |value| {
            let found = value.as_str().and_then(|s| find(names, s));
            found.ok_or_else(|| format!("one of these, in quotes: {}", listed(names)))
        });
    }

    /// Each at most once.
    pub fn many<T: Copy + PartialEq>(&mut self, key: &'static str, names: &Choices<T>, to: &mut Vec<T>) {
        self.value(key, to, |value| {
            let first = names.first().map_or("", |n| n.0);
            let wrong = || format!("a list such as {key} = [\"{first}\"]. In it can be {}", listed(names));
            let mut all = Vec::new();
            for one in value.as_array().ok_or_else(wrong)? {
                let one = one.get_ref().as_str().and_then(|s| find(names, s)).ok_or_else(wrong)?;
                if all.contains(&one) {
                    return Err("each name only once".into());
                }
                all.push(one);
            }
            Ok(all)
        });
    }

    /// A text of one line with at most this many letters.
    pub fn text(&mut self, key: &'static str, most: usize, to: &mut String) {
        self.value(key, to, |value| {
            let fits = |s: &&str| s.chars().count() <= most && !s.chars().any(char::is_control);
            let needs = || format!("a text in quotes with at most {most} letters, such as {key} = \"text\"");
            value.as_str().filter(fits).map(Into::into).ok_or_else(needs)
        });
    }

    /// One without a strength.
    pub fn whole_colour(&mut self, key: &'static str, to: &mut Colour) {
        let now = *to;
        self.value(key, to, |value| {
            let found = value.as_str().and_then(Colour::new).filter(|c| c.0[3] == 0xFF);
            let needs = || {
                format!(
                    "a colour in quotes: # and six of 0-9 and a-f, such as {key} = \"{now}\", without a strength behind it"
                )
            };
            found.ok_or_else(needs)
        });
    }

    /// `least`: how much of it there has to be, of 255.
    pub fn colour(&mut self, key: &'static str, least: u8, to: &mut Colour) {
        let now = *to;
        self.value(key, to, |value| {
            let found = value.as_str().and_then(Colour::new);
            if found.is_some_and(|c| c.0[3] < least) {
                return Err(format!(
                    "a colour that can be seen, such as \"{now}\", or with {least:02x} or more behind it"
                ));
            }
            let needs = || format!("a colour in quotes: # and six of 0-9 and a-f, such as {key} = \"{now}\"");
            found.ok_or_else(needs)
        });
    }
}

/// Red, green, blue, alpha.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Colour(pub [u8; 4]);

impl Colour {
    /// "#rrggbb" or "#rrggbbaa".
    pub fn new(text: &str) -> Option<Self> {
        let hex = text.trim().strip_prefix('#')?;
        let hex = Some(hex).filter(|h| matches!(h.len(), 6 | 8) && h.bytes().all(|b| b.is_ascii_hexdigit()))?;
        let n = u32::from_str_radix(hex, 16).ok()?;
        Some(Self(if hex.len() == 6 { n << 8 | 0xFF } else { n }.to_be_bytes()))
    }

    pub fn premultiplied(self) -> Argb {
        let [r, g, b, a] = self.0;
        let by_alpha = |c: u8| ((u32::from(c) * u32::from(a) + 127) / 255) as u8;
        Argb::from_be_bytes([a, by_alpha(r), by_alpha(g), by_alpha(b)])
    }

    /// How well it can be told from `ground` when it lies over it, as WCAG counts it: 1 for the same colour, 21 for black on white.
    pub fn contrast(self, ground: Self) -> f32 {
        let strength = f32::from(self.0[3]) / 255.0;
        let light = |of: &dyn Fn(usize) -> f32| {
            let linear = [0, 1, 2].map(|n| {
                let v = of(n) / 255.0;
                if v <= 0.04045 { v / 12.92 } else { ((v + 0.055) / 1.055).powf(2.4) }
            });
            0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2] + 0.05
        };
        let below = |n: usize| f32::from(ground.0[n]);
        let (a, b) = (light(&|n| below(n) + (f32::from(self.0[n]) - below(n)) * strength), light(&below));
        a.max(b) / a.min(b)
    }
}

impl std::fmt::Display for Colour {
    fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result {
        let [r, g, b, a] = self.0;
        write!(f, "#{r:02x}{g:02x}{b:02x}")?;
        if a < 0xFF { write!(f, "{a:02x}") } else { Ok(()) }
    }
}

fn take<'a>(table: &mut DeTable<'a>, name: &str) -> Option<(usize, DeValue<'a>)> {
    let value: Spanned<DeValue> = table.remove(name)?;
    Some((value.span().start, value.into_inner()))
}

pub fn find<T: Copy>(names: &Choices<T>, name: &str) -> Option<T> {
    names.iter().find(|(n, _)| n.eq_ignore_ascii_case(name.trim())).map(|(_, value)| *value)
}

pub fn listed<T>(names: &Choices<T>) -> String {
    let mut all = String::new();
    for (n, (name, _)) in names.iter().enumerate() {
        let _ = write!(all, "{}{name}", if n == 0 { "" } else { ", " });
    }
    all
}

pub fn number(value: &DeValue) -> Option<f32> {
    let number = match value {
        DeValue::Integer(n) if n.radix() == 10 => n.as_str().parse().ok(),
        DeValue::Float(n) => n.as_str().parse().ok(),
        _ => None,
    };
    number.filter(|n: &f32| n.is_finite())
}

fn number_needs(key: &str, range: &RangeInclusive<f32>, now: f32) -> String {
    format!("a number from {} to {}, such as {key} = {now}", range.start(), range.end())
}

/// A value as somebody would write it, cut when it is long.
fn shown(value: &DeValue) -> String {
    match value {
        DeValue::String(s) => {
            let short: String = s.chars().filter(|c| !c.is_control()).take(40).collect();
            format!("\"{short}\"")
        }
        DeValue::Integer(n) => n.as_str().chars().take(40).collect(),
        DeValue::Float(n) => n.as_str().chars().take(40).collect(),
        DeValue::Boolean(b) => b.to_string(),
        DeValue::Array(all) => {
            let each: Vec<_> = all.iter().take(8).map(|v| shown(v.get_ref())).collect();
            format!("[{}{}]", each.join(", "), if all.len() > 8 { ", ..." } else { "" })
        }
        DeValue::Table(_) => "a section or a value in { }".into(),
        DeValue::Datetime(_) => "a date".into(),
    }
}

/// The line that a place in the text is on, from 1.
fn line(text: &str, at: usize) -> usize {
    1 + text.bytes().take(at).filter(|b| *b == b'\n').count()
}

fn unknown(name: &str, kind: &str, place: &str, known: &[&'static str]) -> String {
    let short: String = name.chars().take(40).collect();
    let near = known.iter().map(|k| (apart(name, k), *k)).min().filter(|(far, k)| *far <= 1 + k.len() / 4);
    match near {
        Some((_, right)) => format!("There is no {kind} \"{short}\" {place}. Did you mean \"{right}\"?"),
        None if known.is_empty() => format!("There is no {kind} \"{short}\" {place}. Take the line out."),
        None => format!("There is no {kind} \"{short}\" {place}. There can be: {}.", known.join(", ")),
    }
}

/// How many letters have to change to make one word of the other.
fn apart(a: &str, b: &str) -> usize {
    let (a, b) = (a.to_ascii_lowercase(), b.to_ascii_lowercase());
    let mut row: Vec<usize> = (0..=b.chars().count()).collect();
    for (i, x) in a.chars().take(60).enumerate() {
        let mut before = std::mem::replace(&mut row[0], i + 1);
        for (j, y) in b.chars().enumerate() {
            let same = before + usize::from(x != y);
            before = row[j + 1];
            row[j + 1] = same.min(before + 1).min(row[j] + 1);
        }
    }
    row.last().copied().unwrap_or(0)
}

/// What is wrong with a text that the TOML reader cannot take apart. Its own words are for programmers, so what people really
/// write wrong is looked for in the line itself.
fn unreadable(text: &str, at: usize, message: &str) -> Mistake {
    let mut n = line(text, at.min(text.len()));
    let of = |n: usize| text.lines().nth(n - 1).unwrap_or_default().trim();
    // A list or a text that never ends is only noticed far below.
    while n > 1 && of(n).is_empty() {
        n -= 1;
    }
    let there = of(n);
    let (name, value) = there.split_once('=').map_or((there, None), |(n, v)| (n.trim(), Some(v.trim())));
    let quotes = |s: &str| s.bytes().filter(|b| *b == b'"').count();
    let says = if message.contains("duplicate key") {
        format!("\"{}\" is there twice. Take one of the two out.", name.trim_matches(['[', ']']))
    } else if there.contains(['\u{201c}', '\u{201d}', '\u{201e}', '\u{2018}', '\u{2019}']) {
        "This line has curly quotes. Use the straight ones: \"".into()
    } else if there.starts_with('[') && value.is_none() && !there.contains(']') {
        format!("The name of a section needs both brackets: {there}]")
    } else if let Some(value) = value {
        let hash = value.strip_prefix('#').filter(|v| v.starts_with(|c: char| c.is_ascii_hexdigit()));
        if name.is_empty() {
            "There is no name before the = sign. Write name = value.".into()
        } else if let Some(colour) = hash {
            let colour: String = colour.chars().take_while(char::is_ascii_hexdigit).collect();
            format!("A colour needs quotes: {name} = \"#{colour}\"")
        } else if value.is_empty() || value.starts_with('#') {
            format!("There is no value after \"{name} =\". Write one, or take the line out.")
        } else if quotes(value) % 2 == 1 {
            format!("A text needs a quote at both ends, such as {name} = \"text\".")
        } else if value.starts_with('[') && !value.contains(']') {
            format!("The list has no end. Write {name} = [ ... ] with both brackets.")
        } else if value.starts_with(|c: char| c.is_ascii_digit() || c == '-') && value.contains(',') {
            format!("A number has a point and no comma, such as {name} = {}.", value.split(',').next().unwrap_or("1"))
        } else if value.starts_with(|c: char| c.is_ascii_alphabetic()) {
            let word: String = value.chars().take_while(|c| !c.is_whitespace() && *c != '#').take(40).collect();
            format!("A word needs quotes: {name} = \"{word}\". Only true and false have none.")
        } else {
            format!(
                "The value of \"{name}\" cannot be read. A number stands alone, a text is in \"quotes\", a list in [brackets]."
            )
        }
    } else {
        "This line cannot be read. Write name = value, or [name] for a section, or put a # before a note.".into()
    };
    Mistake { line: n, says }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn contrast_is_as_wcag_counts_it() {
        let of = |a, b| Colour::new(a).unwrap().contrast(Colour::new(b).unwrap());
        assert!((of("#000000", "#ffffff") - 21.0).abs() < 0.01 && of("#123456", "#123456") == 1.0);
        assert!((of("#777777", "#ffffff") - 4.48).abs() < 0.01);
        assert!(of("#00000000", "#ffffff") == 1.0 && of("#00000080", "#ffffff") < 5.0);
    }

    fn read(text: &str) -> Vec<Mistake> {
        let mut r = Reader::new(text);
        let (mut size, mut on, mut colour, mut pair) = (10.0, false, Colour::default(), [0.0; 2]);
        let (mut one, mut many, mut words) = (0, vec![], String::new());
        r.section("look", |s| {
            s.number("size", 1.0..=20.0, &mut size);
            s.flag("on", &mut on);
            s.colour("ink", 0, &mut colour);
            s.pair("offset", -5.0..=5.0, &mut pair);
            s.one("shape", &[("circle", 1), ("square", 2)], &mut one);
            s.many("list", &[("a", 1), ("b", 2)], &mut many);
            s.text("title", 5, &mut words);
        });
        r.end().0
    }

    #[test]
    fn mistakes_are_told_in_plain_words_with_their_line() {
        assert_eq!(
            read("[look]\nsize = 5\non = true\nink = \"#010203\"\noffset = [1, -2.5]\nlist = [\"b\", \"a\"]"),
            []
        );
        for (line, says) in [
            ("size = 50", "\"size\" needs a number from 1 to 20, such as size = 10. Now it is 50."),
            ("size = \"5\"", "Now it is \"5\"."),
            ("size = nan", "\"size\" needs a number from 1 to 20"),
            ("size = 0x5", "\"size\" needs a number from 1 to 20"),
            ("size = 1,5", "A number has a point and no comma, such as size = 1."),
            ("size =", "There is no value after \"size =\"."),
            ("size = # five", "There is no value after \"size =\"."),
            ("= 5", "There is no name before the = sign."),
            ("size", "This line cannot be read."),
            ("sise = 5", "There is no value \"sise\" in [look]. Did you mean \"size\"?"),
            ("banana = 5", "There can be: size, on, ink, offset, shape, list, title."),
            ("on = yes", "A word needs quotes: on = \"yes\". Only true and false have none."),
            ("on = \"true\"", "\"on\" needs true or false, without quotes."),
            ("ink = #332211", "A colour needs quotes: ink = \"#332211\""),
            (
                "ink = \"brown\"",
                "\"ink\" needs a colour in quotes: # and six of 0-9 and a-f, such as ink = \"#00000000\".",
            ),
            ("ink = \"#12345\"", "Now it is \"#12345\"."),
            ("ink = \u{201c}#332211\u{201d}", "This line has curly quotes."),
            ("offset = [1]", "\"offset\" needs two numbers from -5 to 5 in brackets"),
            ("offset = [1, 9]", "\"offset\" needs two numbers from -5 to 5 in brackets"),
            ("offset = [1, 2, 3]", "\"offset\" needs two numbers"),
            ("shape = \"star\"", "\"shape\" needs one of these, in quotes: circle, square. Now it is \"star\"."),
            ("shape = \"star", "A text needs a quote at both ends"),
            ("list = [\"a\", \"c\"]", "In it can be a, b. Now it is [\"a\", \"c\"]."),
            ("list = [\"a\", \"a\"]", "\"list\" needs each name only once."),
            ("title = \"far too long\"", "at most 5 letters"),
            ("on = true\non = true", "\"on\" is there twice."),
            ("[look", "The name of a section needs both brackets: [look]"),
            ("[lok]", "There is no section \"lok\" in this file. Did you mean \"look\"?"),
        ] {
            let found = read(&format!("# a note\n[look]\n{line}\n"));
            let n = 3 + line.matches('\n').count();
            assert_eq!((found.len(), found[0].line), (1, n), "{line}: {found:?}");
            assert!(found[0].says.contains(says), "{line}: {}", found[0].says);
        }
        // A list that never ends is told where it begins, or at least at a line that is there.
        let open = read("[look]\nlist = [\"a\",\n\n\n");
        assert!(open.len() == 1 && open[0].line == 2, "{open:?}");
    }

    #[test]
    fn any_text_at_all_gives_mistakes_and_no_panic() {
        let good =
            "[look]\nsize = 5\nink = \"#010203\"\noffset = [1, -2.5]\nshape = \"circle\"\ntitle = \"\u{e4}\u{201c}\"\n";
        for i in 0..good.len() {
            for with in ["", "\"", "=", "[", "#", "\n", "\u{0}", "\u{feff}", ",", "{", "'''"] {
                if good.is_char_boundary(i) && good.is_char_boundary(i + 1) {
                    let text = format!("{}{with}{}", &good[..i], &good[i + 1..]);
                    let lines = text.lines().count();
                    assert!(read(&text).iter().all(|m| (1..=lines + 1).contains(&m.line) && !m.says.contains('\n')));
                }
            }
        }
    }

    #[test]
    fn colours_are_premultiplied_for_the_renderer() {
        let c = |s: &str| Colour::new(s).unwrap().premultiplied();
        assert_eq!(c("#ff8000"), 0xFFFF_8000);
        assert_eq!(c("#ff800080"), 0x8080_4000);
        assert_eq!(c("#ffffff00"), 0);
        assert_eq!((Colour::new("#33261"), Colour::new("#+3261b")), (None, None));
    }
}
