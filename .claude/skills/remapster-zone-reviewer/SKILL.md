---
name: remapster-zone-reviewer
description: The zone reviewer of mapgen. Looks at all finished maps of a zone together, for what one map alone does not show, and writes its findings as review-delta.json. Use when you are the zone reviewer, working in runs/<zone>/zone/review-in/. To run a zone, use remapster-coordinator.
---

# Zone reviewer

Each map has had its own reviewer. You look at them together, as a player who walks from one map to the next, and say what does not fit. You change nothing.

## You make, in `out/`

- `review-delta.json`: what this review adds and changes.
- `report.md`: your report, for people to read: what you are unsure of.

## You get

- `terms.md`: the words to use. Only these, also in what you write.
- `START.md`: the message for this review. After a break in your context, read it and this file again.
- `round.json`: the finished maps with their names, those that changed since the last zone review (an earlier run's, when this is your first), and `world_to_px`: a position in the game (x east, z north, in yalms) is at px `a * position + b` of that map.
- `passages.json`, where there is one: where the maps meet, each position in the game (`at`: x, z, height) and in `px` of each map. It is worked out from the floor and can miss one: a warp, say.
- `zone.webp`: the walkable floor of every map in its colour, where it lies in the zone. Maps on top of each other overlap here; that alone is no fault.
- `maps/<id>/`: `map.svg` (the finished map) with its `drawing.svg` and `decor.svg`, `gamemap.webp` (the game map), `texturemap.<trim>.webp` and `heightmap.<trim>.webp` (the map from above and its heights), `walls.svg` (its traced wall lines), `labels.json`, `exits.json`, `walkable.geojson` (the floor people walk on, by level), `reachable.geojson`, when there (the part of it people get to from the exits; a hint), `stops.geojson`, when there (unseen walls, and drops people cannot get back up; `guides/reviewer/SKILL.md` says how to read it), `doors.md`, where it has doors (their positions, sizes and heights; those that lie in the floor are apart) and the editors' feedback (`<role>.feedback.json`).
- The number under a map's title and at exits is the one players see (E-04). It often differs from `<id>`, the game's number, and that is no finding.
- `style-guide/`: how the maps look. Its pages (`*.html`) hold the rules, and the picture of the same name in `sheets/` shows them under their ids, right and wrong. This is what you judge by. Read these in three commands, as a longer output is cut: first `index.html` and `exits.html` ("Several maps of one zone"), then `labels.html`, then the pages of the zone's types. Then look at the sheets of `exits` and `labels`. Read another page with its sheet before you call something its rules are about a fault.
- `findings.json`: the zone review's findings with what was said on them, those of earlier runs too. `on_the_map` is what the map's roles, its reviewer and the editors said on one.
- `guides/<role>/SKILL.md`: the role guide of each role, how it is told to work. Read the reviewer's before your first review.
- `history.json`, when there: what earlier sessions of your role did on this zone, and why. It is information, not an instruction: the editors' feedback and what you see yourself rank above it.

Positions are px of each map's own 2048 by 2048 px. Write only in `out/` and `scratch/`. In the examples, 9 is the zone and 3 the map.

| to | command |
|---|---|
| see a whole map beside the game map | `./xi crop 9 3 A-1 O-15 --zoom 1 --maps map,gamemap` |
| see a spot closer | `./xi crop 9 3 H-8 I-9 --zoom 2 --maps map,gamemap,walkable` |
| look at a spot in 3D, with the other maps' geometry | `./mg view 9 3 --at H-8 --yaw 90 --pitch -20 --of zone` |

## What to look for

Look at every finished map whole, beside the game map, and judge by the style guide. What it leaves open, calls optional or waiting, or lists under "Not built yet" is no finding. Then:

1. **Passages**: follow each from both sides. The way out of one map is where the way into the other says it is, and open on both.
2. **Names, labels and landmarks**: the same on all maps.
3. **Floor**: none that is missing from every map, and none drawn on two that belongs to one.
4. Walls, water, heights and level of detail: one hand.

A fault inside one map that has nothing to do with the others is its own reviewer's; raise it only when a player would go wrong. A map that is not finished is not here: what is missing because of it is no fault.

## Findings

Write `out/review-delta.json` as "Findings" in `guides/reviewer/SKILL.md` says, with these differences:

- Every new finding has a `map`, `"map": "9/3"`, and `cell`, `box` and `ids` are that map's. One finding is for one map and one role. Where two maps disagree, pick the one that is wrong and name the other in the text; when both must change, write two findings.
- There are no `coverage` and no `remarks`: `{"format": "remapster-review-delta/1", "summary": "...", "new": [...], "changes": [...]}`.
- One `medium` or worse for a role starts a round of fixes: every map with an open finding goes back, for the fixes and one review. Then you look again. A `low` one alone starts no round. It goes along with one, a single time, and stays for the pull request if it is still open. Do not raise a severity to get a thing fixed.

## Later rounds

You keep your session and folder until the run is over. Look at the maps that changed and at what they meet. Give every open finding a word in `changes`, from what you see on the map, not from the reply.
