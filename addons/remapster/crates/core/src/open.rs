//! The settings and the edit mode. Only one of them can be open, and whatever is open ends with what it is for, so nothing keeps the
//! mouse that nobody can see.
use crate::{edit::Edit, panel::Panel};

enum One {
    Panel(Panel),
    Edit(Box<Edit>),
}

#[derive(Default)]
pub struct Open {
    one: Option<One>,
    /// The game had no menu open since it opened. The command for it is typed in one.
    free: bool,
}

impl Open {
    pub fn show_panel(&mut self) {
        (self.one, self.free) = (Some(One::Panel(Panel::default())), false);
    }

    pub fn begin_edit(&mut self, edit: Edit) {
        (self.one, self.free) = (Some(One::Edit(Box::new(edit))), false);
    }

    pub fn close(&mut self) {
        self.one = None;
    }

    pub fn is_none(&self) -> bool {
        self.one.is_none()
    }

    pub fn panel(&self) -> Option<&Panel> {
        if let Some(One::Panel(panel)) = &self.one { Some(panel) } else { None }
    }

    pub fn panel_mut(&mut self) -> Option<&mut Panel> {
        if let Some(One::Panel(panel)) = &mut self.one { Some(panel) } else { None }
    }

    pub fn edit(&self) -> Option<&Edit> {
        if let Some(One::Edit(edit)) = &self.one { Some(edit) } else { None }
    }

    pub fn edit_mut(&mut self) -> Option<&mut Edit> {
        if let Some(One::Edit(edit)) = &mut self.one { Some(edit) } else { None }
    }

    /// Before each frame. `shows`: the addon does. `full`: the full map lies over the widgets, which cannot be moved then.
    pub fn close_what_ended(&mut self, shows: bool, full: bool, menu_open: bool) {
        self.free |= !menu_open;
        if !shows || menu_open && self.free || full && self.edit().is_some() {
            self.close();
        }
    }
}
