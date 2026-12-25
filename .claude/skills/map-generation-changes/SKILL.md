---
name: map-generation-changes
description: What to do about the finished maps when mapgen itself changes. Use whenever you change something that alters how maps come out - the scripts in tools/mapgen, the shared assets in assets/ (style tokens, stencils, paper), the style guide, or the skill of a role - and before you open the pull request for it. You are then responsible for a regeneration ticket for each finished map that needs one, and for no others. Not for a change to one map's own files or feedback, and not for running maps (remapster-coordinator).
---

# Changes to map generation

A change to mapgen reaches only the maps that are generated after it. **If you make a systematic change, you are responsible for opening a regeneration ticket for each map that needs it.** Nobody else does: no workflow looks at the code or the assets.

Tickets you never open by hand: a map's drawing, labels, title or other files, its feedback, names and levels in `zone.json`, themes in `zones/world.json`, an original's change for its alternates. A workflow opens those when the change reaches `master`. The list is in `tools/mapgen/rendered.py`.

## Which maps

Keep the tickets few. Each one is a run: up to an hour or more of sessions, and a pull request that an editor has to look at. A map that would come out the same gets none. How to find out depends on what you changed.

**What compose draws** (`compose.py` and what it uses, the tokens): measure it. Compose the finished maps with and without your change, and compare. Two checkouts that are only for this, since compose writes into `zones/`:

```
git fetch
git worktree add --detach ../compare-before origin/master
git worktree add --detach ../compare-after <your branch, with origin/master merged in>
```

1. Copy `local.settings.json` into both, each with a `workDir` of its own (an absolute path).
2. `./mg q regen --all --dry-run` lists the finished maps. Run `./mg compose <maps>` in both checkouts with the same maps. It needs no game data, and about half a minute for each map. Take a few maps of each type first, then the rest, in the background, two commands at a time at most.
3. `diff -rq -I '<rm:mapgen ' ../compare-before/zones ../compare-after/zones | grep 'map\.svg'` names the maps that changed. The option leaves out the line with the tokens' hash, which differs in every map.
4. When you changed the CSS or a stencil, all maps may differ, because each file has the same style block. Then look at what the difference is (`diff` on one map), and which maps use that class or stencil: search their `map.svg`.
5. `git worktree remove --force` both, and delete the two work folders.

Never compare with the `map.svg` on `master`: many were composed with an older look, and would all seem to change.

**What setup makes** (the cut, collision, height maps, traced walls): in two such checkouts run `./mg setup <map>`, on a few maps where you expect a difference and a few where you do not, and compare the files. From that, say what a map must have to be affected.

**What a role is told or given** (its skill, the style guide, its tools): this cannot be measured, since no session draws the same twice. Judge it:

- What must be on a map for the change to matter? A rule on waterfalls concerns maps with a waterfall. Search the finished maps' `drawing.svg`, `decor.svg` and `labels.json` for it, and look at `renders/map.webp` of some.
- Is the finished map wrong by the new rule, so that a player or an editor would see it? If it only might have come out a little better, no ticket.
- Is the change about speed, cost, wording or how a role works? No ticket.
- Not sure, or it is a matter of taste: ask an editor, with your list.

Pick with `--type` or `--event` only when the change is about that type or theme as a whole, such as the floor colour of all dungeons, or Abyssea's paper.

## Compose is enough

When only compose's part changes, no role has to work. Compose the maps again in the same pull request (`./mg compose <map>`, `./mg picture <map>`), and put the label on it before it is merged: `./mg q tag <pull request>`. No map needs a ticket then. Many maps in one pull request are fine for this.

## The tickets

1. In the pull request of your change, list the maps you plan to open tickets for, with how you chose them, or say why there are none. An editor sees it there before the merge.
2. After the merge, not before: a run starts from `master`.
3. Look first: `./mg q regen <maps> --why "<what changed, and what it means for the map> (#<pull request>)" --dry-run`. Then the same without `--dry-run`, in the background for many maps, since it takes some seconds for each.
4. If you will not be there for the merge, tell your coordinator or the editor that the tickets are still to be opened, with the command.

- `--why` reaches every role of the run, so say what they should do differently, not only which file changed. With a reason all roles work, from the surveyor on.
- Choose with map names, zones, `--type dungeon,city`, `--event abyssea,dynamis` or `--all`, and take out with `--except 222,9/3`. Alternates of a named map come along only with `--alternates`: an original's own new drawing reaches them later by itself.
- `--fresh` throws the drawing away. Only when the old one cannot be mended, and an editor agrees.
- If the command breaks off, give it again: nothing is opened twice. `./mg q regen -h` has the rest, SPEC 48 how it works.
