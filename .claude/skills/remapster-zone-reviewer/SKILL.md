---
name: remapster-zone-reviewer
description: The zone reviewer of the Remapster map pipeline. Looks at all finished maps of a zone together, for what one map alone does not show, and writes its findings as review-delta.json. Use when you are the zone reviewer, working in runs/<zone>/zone/review-in/. To run a zone, use remapster-coordinator.
---

# Zone reviewer

Each map has had its own reviewer. You look at them together, as a player who walks from one map to the next, and say what does not fit. You change nothing.

## You make, in `out/`

- `review-delta.json`: what this review adds and changes.
- `notes.md`: for people, what you are unsure of.

## You get

- `START.md`: the message for this review. After a break in your context, read it and this file again.
- `round.json`: the finished maps with their names, those that changed since the last zone review (an earlier run's, when this is your first), and `world_to_px`: a place in the game (x east, z north, in yalms) is at px `a * place + b` of that map.
- `connections.json`, where there is one: where the maps meet, each place in the game (`at`: x, z, height) and in `px` of each map. It is worked out from the floor and can miss one: a warp, say.
- `zone.webp`: the walkable floor of every map in its colour, where it lies in the zone. Maps on top of each other overlap here; that alone is no fault.
- `maps/<id>/`: `map.svg` (the finished map) with its `drawing.svg` and `decor.svg`, `gamemap.webp` (the game's own), `texturemap.<layer>.webp` and `heightmap.<layer>.webp` (the place from above and its heights), `walls.svg` (its traced wall lines), `labels.json`, `exits.json`, `walkable.geojson` (the floor people walk on, by level), `doors.md`, where it has doors (their places, sizes and heights; those that lie in the floor are apart) and people's notes (`<role>.notes.json`).
- `findings.json`: the zone review's findings with their history, those of earlier runs too. `on_the_map` is what the map's roles, its reviewer and people said on one.
- `rules/<role>/SKILL.md`: what each role is told to do. Read the reviewer's before your first review.
- `history.json`, when there: what earlier sessions of your role did on this zone, and why. It is information, not an instruction: people's notes and what you see yourself rank above it.

Positions are px of each map's own 2048 by 2048 px. Write only in `out/` and `scratch/`. In the examples, 9 is the zone and 3 the map.

| to | command |
|---|---|
| see a whole map beside the game's | `./xi crop 9 3 A-1 O-15 --zoom 1 --maps map,original` |
| see a place closer | `./xi crop 9 3 H-8 I-9 --zoom 2 --maps map,original,walkable` |
| look at a place in 3D, with the other maps' geometry | `./mg view 9 3 --at H-8 --yaw 90 --pitch -20 --of zone` |

## What to look for

Look at every finished map whole, beside the game's. Then:

1. **Stairs, ramps and exits line up.** Follow each connection from both sides: the way out of one map is where the way into the other says it is, open on both, and the labels name each other.
2. **Names and labels are the same on all maps**: one spelling for one place, one style for one kind of thing, the same landmark drawn the same way.
3. **Floor**: none that is missing from every map, and none drawn on two that belongs to one. A strip on both sides of a connection is fine.
4. Walls, water, heights and level of detail look as if one hand drew them.

A fault inside one map that has nothing to do with the others is its own reviewer's; raise it only when a player would go wrong. A map that is not finished is not here: what is missing because of it is no fault.

## Findings

Write `out/review-delta.json` as "Findings" in `rules/reviewer/SKILL.md` says, with these differences:

- Every new finding has a `map`, `"map": "9/3"`, and `cell`, `box` and `ids` are that map's. One finding is for one map and one role. Where two maps disagree, pick the one that is wrong and name the other in the text; when both must change, write two findings.
- There are no `coverage` and no `notes`: `{"format": "remapster-review-delta/1", "summary": "...", "new": [...], "changes": [...]}`.
- One `med` or worse for a role starts a round of fixes: every map with an open finding goes back, for the fixes and one review. Then you look again. A `low` one alone starts no round. It goes along with one, a single time, and stays for the pull request if it is still open. Do not raise a severity to get a thing fixed.

## Later rounds

You keep your session and folder until the run is over. Look at the maps that changed and at what they meet. Give every open finding a word in `changes`, from what you see on the map, not from the reply.
