# Valkurm Dunes (103/0), surveyor, round r0

One trim, `dunes`, shows the whole zone. No floor people use lies over other floor, so it needs no second one.

## What is removed, and why

- **Trees and shrubs** (every `_kin_*` object): their crowns hid sand.
- **Tunnel roofs**: five boxes, each cut 3 yalms over the tunnel floor. Two tunnels join parts of the zone, one leads to the Gustav Tunnel exit, two are short and end blind.
- **Hilltops over six tunnel mouths** are marked as no floor. The data counts them as walkable, but they lie on top of cliffs. Without this the hill stayed over the mouths and cut each tunnel off from the sand.

A single cut over the whole map also passed the cover, but it removed the outpost's guard house and the cliffs east of Siren Sands. So the cuts are held to the tunnels.

## Result

The cover passes: 99.99 % of the target is visible. Two patches nobody reaches are listed as not shown: see below. The tracing settings are the defaults.

## This run (regeneration ticket on water names and the sea)

- `trim.json` is unchanged: nothing hides the sea or the floor. The cover and the wall preview were run again, and the cover passes.
- New in the handoff: `sea-data-end-south` and `sea-data-end-west`. They say where the sea bed stops in the data, so that its straight ends are not taken for a shore. The names and the drawn sea belong to other roles.
- The cover now lists two patches no picture shows, 43.6 square map units at about 332,249 and 333,254. Nobody reaches them. They are parts of the cliff blocks that lie under the grass hill, and the game map draws nothing there, so they stay hidden.

## Remarks and findings

None on this map.

## Unsure

- Whether the hilltops really cannot be reached. I judged by the 3D view, not by a path. About 94 square map units are marked as no floor. The other hilltops still count as floor.
- What the two short tunnels are for: the data lists no exit in them.
- The cliff east of Siren Sands has no line in the wall preview. I did not try other tracing settings for it.
- The strips of sand behind the cliffs are taken for leftovers of the terrain, again by eye.
- How far the sea off the west beach goes on past the data: the game map leaves the whole beach out.
