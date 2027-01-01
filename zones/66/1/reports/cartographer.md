# Cartographer's report, 66/1 Mamool Ja Training Grounds, regeneration ticket, r0

## This round

- ticket-2026-12-31 and F005, fixed: the seven trunk rings (wall-101 to wall-107) are out and their holes in floor-1 are closed. Nothing else in the drawing changed; the trees are the decorator's and stay.
- F003, a question, nothing changed: the way to 66/3 (floor-3) has solid sides, the way to 66/4 (floor-4) dashed ones. My last run set both to dashed, and somebody set floor-3 to solid since. I left it, because this run is to take back no change made on master. An editor or the reviewer has to say which look is right for both.
- Handoff: the entries on the trunks and the passages are brought up to date.

## Last run, round r1

- F002, fixed: the 28 footbridges are drawn as planks on level 1, with the gully's sides under them.
- F001, fixed then: the seven tree trunks got small closed outlines. They are out again now (F005).
- F003, fixed then: the sides of the ways past both passages were dashed. See this round.
- Some outer wall pieces were joined into longer lines, because compose pulled the gully lines onto wall ends beside the bridges. No wall moved. The joined lines keep one traced id each.
- The change in the brief was only the handoff of round r0 repeated: nothing to do.

## Drawn

- Outer walls of the three arenas, the caves and the tunnels, on the game map's outline and the data's shapes. All ground is grass, so walls and ledges are natural lines. Only the plank platform and the footbridges are laid floor.
- In each arena, the ledge walk along the walls with its ramp down to the middle, and the terraces in the corners. The game map draws none of these. The arenas are one shape turned, moved and mirrored, so their ledges are one drawing repeated.
- The platform and its ramp in the middle arena, on level 1.
- Two mounds in the middle arena (drops of about 1.7 yalms) and two ledges beside the slopes in the north-west caves.
- Passages to 66/3 (north) and 66/4 (east), open, with a short way past each. All five doors are open.

## Left out on purpose

- Three humps, 6 px deep, against the ledges, and the rock steps at the backs of three caves.
- The edge of each footbridge towards the wall, and the end of the gully behind it.
- Hilltops and the water tank: not floor.

## Checks

- `reach` passes, and all doors are open.
- The loose ends in `lint` are ledges that run out beside a ramp or a slope.

## Unsure

- Whether the footbridges match those of 66/4 exactly: that drawing is not in this folder.
- Whether the corner terraces make the arenas too busy beside the game map, which draws only the outer wall.
- The passages are open here and closed on the game map.
- Whether the solid sides of the way to 66/3 are meant (F003).
- How the crowns look without the rings: the preview here has no trees.
