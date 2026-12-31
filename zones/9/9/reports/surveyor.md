# Pso'Xja 9/9: trim

## Trim

One trim, `halls`. It now shows only the floor players reach: the north, east and west rooms with their corridors up to the nine portals. It is one floor at about 0 yalms; no floor lies over another.

- `cut` 3 yalms over the floor: takes off the ceilings.
- `notfloor`, 3.7 to 20 yalms: wall mouldings and column tops, thin strips high on the walls.
- New: eight boxes behind the portals, each with a `scenery` (out of the floor count) and a `cut` (off the pictures). They hold the round hall, its three corridors behind the portals, the south corridor and room, and the bends of the three loops.

`scenery` alone left the hall and the bends standing in the pictures, so each box needs both.

Cover: passed, 100% of the target. The target went from 4012 to 2195 square map units. The wall preview has 33 lines, with the default settings, and none across a portal.

## Remarks and findings

- surveyor:only-the-floor-players-reach: done, with the eight boxes as the remark gives them. The picture shows no part of the three groups of rooms lost.
- Findings: none.

## The regeneration ticket

The floor behind the portals is gone from the trim. The fading corridors and the coloured waves are for the later roles. In `handoff.json` the entries about the round hall, the open arch and the south-west wing are gone, as that floor is no longer drawn; `ends-at-portals` is new.

## Unsure

- That nobody gets behind the portals rests on the remark and its test in the game. The data here does not show it: its simulated walker passes the portals and counts the floor behind as reached. What agrees is that each of the nine portals lies on a zone line.
- The cuts shorten four wall lines by about 6 px at three portals. I kept them, since the pictures are then free of floor nobody reaches; the handoff says to draw the walls on.
- The remark's own box covers only the south-west quarter of the place. I followed the places in its text.
