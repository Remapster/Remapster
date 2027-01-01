# Decorator, map 116/0

## This run (regeneration ticket: changed feedback on the towers)
There were no findings to answer. Decor and labels already follow all four remarks, so neither file was changed. I compared the preview with the game map.

Remarks:
- **horutoto-towers-on-their-place**: holds. The three towers are the stencil in its own size, 40 by 53 px, with the middle of the foot at (976,440), (1328,952) and (1232,1400). No stairs and no wall seen from above.
- **horutoto-towers-leaders**: holds. The three names have a leader and no arrow, with the dots at (976,434), (1328,946) and (1232,1394) and the courses the remark describes.
- **lake-name-beside-lake**: holds. The name stands at (612,1152), two centred lines, no leader.
- **banner-windurst**: holds. The banner stands at (120,983), at 80 % of its size; the search still finds no place for the full size. There is no small label windurst.

The label check, the leader check and the decor check are clean. In handoff.json only the wording of one-way-arrows-new changed, as the arrows are no longer new.

Unsure:
- The six one-way arrows rest on the simulated walker and the height map, not on a test in the game.
- The banner is about 660 px from the Windurst exit; the lake's name has its given place between them.

# Earlier run of 2026-12-30
## Ticket (regeneration ticket: the map numbers under exit names, #92)
There were no findings to answer.

Remarks:
- **lake-name-beside-lake**: done. Lake Tepokalipuka stands at (612,1152), two centred lines, no leader.
- **banner-windurst**: done. The banner stands at (120,983) to (504,1274), at 80 % of its size, as the full size fits nowhere. The label windurst is gone. It covers neither lake nor coast.

Ticket:
- **Outer Horutoto Ruins, Map #3** (south): moved up 24 px and 4 px east. Its number stands above the grid line, the name clear of the headland. Its arrow is shorter.
- **Outer Horutoto Ruins, Map #2** (north): moved down 18 px, so that name and number lie between two grid lines. Its arrow is shorter.
- No other exit here has a number.

Also changed:
- **West Sarutabaruta** (north): arrow and name follow the way, which now ends at x 667.
- **Six red one-way arrows** at the terrace ledges (G-6, H-5, I-6, J-8, I-10, J-10), for E-09. The ticket did not ask for them.

The label check, the leader check and the decor check are clean.

Unsure:
- The one-way arrows: they rest on the simulated walker's drops and the height map, not on a test in the game. Those at G-6 and J-8 are very small (0.3), as the river is close.
- The banner is far from the Windurst exit (about 660 px), because the lake's name has its given place between them.
- The number Map #2 has only about 3 px to the grid line under it.

# Earlier run of 2026-12-27
There were no remarks and no findings to answer.
- **Names of waters**: Pamtam Straits, Zanbibi River, Nompipi River and Lake Tepokalipuka stand at the positions of `water-names.json`, with its line breaks.
- **Windurst Woods**: the exit's name moved under its arrow. It stood 5 px below the new place of the lake's name.
- **Sea**: its west end now follows the shore line the cartographer drew on to (64,1841); before, the water lay over a strip of land there. It goes on under its name to the west, south and east edge of the map; compose fades it.
- Towers, hills, roads, rivers and ponds are as they were.

Unsure:
- Lake Tepokalipuka is about 135 px from its lake and has no leader, though the game map has one. N-08 wants none.
- The label check still reports the grid line y 1344 at that name. It runs between the two lines of the name and touches no letter, so the given position stays.

# Earlier run of 2026-12-23, rounds r0 and r1

There were no remarks and no findings to answer.

## Drawn
- **Water**: the rivers, the lake with its arm, the two small ponds behind the gates, and the sea out to the edge of the map.
- **Towers**: the three towers of the game map, as round walls with four buttresses seen from above, in the paper colour. Each has stair lines in the room and in the way beyond it.
- **Hills**: the four ranges, with hill stencils at or near the peaks of the game map, and the hill on the lake island. Three rock stencils stand where the game map has a hill mark and the drawing has no outline.
- **Roads**: all roads of the game map, placed from the texture. They stop at the bridges.
- **Labels**: seven exits, both rivers, Lake Tepokalipuka, Pamtam Straits and The Federation of Windurst.

## Unsure
- The two ponds: the game map shows no water there, the data and the texture do.
- The roads are 5 px wide; one straight piece measured about 4 px in the texture. With their soft edges they are faint, most of all on the light ground in the north.
- The Federation of Windurst breaks after "Federation"; the game map breaks after "of". It may belong to the nation header, which is not built yet (P-01).
- The mountain stencil fits none of the ranges, so they are all hill stencils.
- East of (1596,1852) the sea has no shore line, as on the game map.
- `skill/labels.md` names a field `pre` for a smaller line above. It did not show in the preview, so I did not use it.

## Round r1
There were no findings for this role. The drawing changed, and the water follows it:
- The sea lies on the retraced shore lines (F001).
- The river fits the moved north and middle bridges (F002). The roads needed no change: they now meet both bridges in their middle.
- The south pond needed no change beside the joined line between the ponds (F003).
- The faint northern road (F004) is with compose. Its shape was left as it is.
