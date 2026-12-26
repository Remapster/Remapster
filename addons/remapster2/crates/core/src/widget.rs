//! What the addon puts on the screen. Each has a theme of its own, a sheet of pictures and settings of its own.
//!
//! A new one needs its line here, its marks in the two tables that say who needs what (`theme::ONLY` and `sheet::Icon::ALL`), a folder
//! in the built-in theme and its drawing.
use std::ops::{Index, IndexMut};

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum Widget {
    #[default]
    Minimap,
    Fullmap,
}

/// Folders of a theme pack that belong to a widget, also to one that comes later. No pack can have such a name.
pub const FOLDERS: [&str; 3] = ["minimap", "compass", "fullmap"];

impl Widget {
    pub const ALL: [Self; 2] = [Self::Minimap, Self::Fullmap];

    /// In files, folders and commands.
    pub fn name(self) -> &'static str {
        ["minimap", "fullmap"][self as usize]
    }

    /// In a sentence.
    pub fn called(self) -> &'static str {
        ["minimap", "full map"][self as usize]
    }

    pub fn from_name(name: &str) -> Option<Self> {
        Self::ALL.into_iter().find(|w| w.name().eq_ignore_ascii_case(name))
    }

    /// Whether players move it and make it larger, for which its section in the settings has a place and a size.
    pub fn moves(self) -> bool {
        self == Self::Minimap
    }
}

/// One of something for each widget.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct PerWidget<T>([T; Widget::ALL.len()]);

impl<T> PerWidget<T> {
    pub fn new(one: impl FnMut(Widget) -> T) -> Self {
        Self(Widget::ALL.map(one))
    }

    pub fn iter(&self) -> impl Iterator<Item = (Widget, &T)> {
        Widget::ALL.into_iter().zip(&self.0)
    }

    pub fn iter_mut(&mut self) -> impl Iterator<Item = (Widget, &mut T)> {
        Widget::ALL.into_iter().zip(&mut self.0)
    }
}

impl<T> Index<Widget> for PerWidget<T> {
    type Output = T;

    fn index(&self, widget: Widget) -> &T {
        &self.0[widget as usize]
    }
}

impl<T> IndexMut<Widget> for PerWidget<T> {
    fn index_mut(&mut self, widget: Widget) -> &mut T {
        &mut self.0[widget as usize]
    }
}
