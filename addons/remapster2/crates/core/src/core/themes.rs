//! Choosing a theme, and what chat says about them.
use super::Core;
use crate::{
    state::Name,
    widget::{PerWidget, Widget},
    work::Pack,
};

impl Core {
    pub(super) fn next_theme(&mut self, widget: Option<Widget>, on: bool) {
        let Some(files) = &self.files else { return };
        let packs: Vec<_> = files.packs.iter().filter(|p| widget.is_none_or(|w| p.has[w])).copied().collect();
        // The one that was chosen may not be there yet, so that two fast clicks go two on.
        let of = widget.unwrap_or_default();
        let now = PerWidget::new(|w| self.own.themes[w].or(self.shared.themes[w]).unwrap_or_default());
        // For everything it is one that all of its widgets wear. When several are, as each is for another widget, the last one.
        let is_now = |p: &Pack| p.has.iter().all(|(w, has)| !has || now[w] == p.choice());
        let last = packs.iter().position(|p| widget.is_none() && Some(p.choice()) == self.last && is_now(p));
        let all = || packs.iter().position(|p| widget.is_none() && is_now(p));
        let at = last.or_else(all).or_else(|| packs.iter().position(|p| p.choice() == now[of])).unwrap_or(0);
        if let Some(next) = packs.get((at + if on { 1 } else { packs.len().max(1) - 1 }) % packs.len().max(1)) {
            self.wear(widget, next);
        }
    }

    /// For each widget that the pack has. The others keep what they have.
    fn wear(&mut self, widget: Option<Widget>, pack: &Pack) {
        if widget.is_none() {
            self.last = Some(pack.choice());
        }
        self.change(|own, _| {
            for (_, theme) in own.themes.iter_mut().filter(|(w, _)| pack.has[*w] && widget.is_none_or(|of| of == *w)) {
                *theme = Some(pack.choice());
            }
        });
    }

    pub(super) fn use_theme(&mut self, widget: Option<Widget>, package: Option<Name>, name: Name) {
        let Some(files) = &self.files else { return };
        let packs = files.packs.clone();
        let named = |p: &&Pack| p.name.is(&name) && package.is_none_or(|package| p.package.is(&package));
        let found: Vec<_> = packs.iter().filter(named).collect();
        let whole = package.map_or(name.text(), |package| format!("{}/{}", package.text(), name.text()));
        self.says = Some(match (&found[..], widget) {
            ([], _) => format!("There is no theme \"{whole}\". There can be: {}.", listed(&packs)),
            ([one], Some(widget)) if !one.has[widget] => {
                format!("The theme \"{whole}\" has nothing for the {}.", widget.called())
            }
            ([one], _) => return self.wear(widget, one),
            (several, _) => {
                let all: Vec<_> = several.iter().map(|p| format!("{}/{}", p.package.text(), p.name.text())).collect();
                format!("There is more than one theme \"{whole}\". Write which: {}.", all.join(" or "))
            }
        });
    }

    pub(super) fn about_themes(&self) -> String {
        let Some(files) = &self.files else { return String::new() };
        let now: Vec<_> = files.worn.iter().map(|(w, _)| format!("{}: {}", w.name(), self.name_of(w))).collect();
        format!("The themes now: {}. There can be: {}.", now.join(", "), listed(&files.packs))
    }

    /// What the theme of a widget is called.
    pub(super) fn name_of(&self, widget: Widget) -> String {
        let Some(files) = &self.files else { return String::new() };
        let of = files.worn[widget].of;
        files.packs.iter().find(|p| p.choice() == of).map_or_else(|| of.pack.text(), |p| shown_name(p, &files.packs))
    }
}

/// The name of a pack, with that of its package only when another one has the same.
fn shown_name(pack: &Pack, all: &[Pack]) -> String {
    let twice = all.iter().filter(|p| p.name.is(&pack.name)).count() > 1;
    if twice { format!("{}/{}", pack.package.text(), pack.name.text()) } else { pack.name.text() }
}

fn listed(packs: &[Pack]) -> String {
    packs.iter().map(|p| shown_name(p, packs)).collect::<Vec<_>>().join(", ")
}
