# Port Jeuno (246/0), cartographer, round r0 (regeneration ticket)

Only the outlines of the two shops under Harbor Bridge changed. The rest of the drawing is as the last run left it.

## Remarks

- **dutyfree-dashed**: followed. The outline of the Duty-Free Shop (469) is now `wall-31` on `walls-hidden`, class `rm-s-wall_built`, in place of `floor-9` on `interiors`. Same points, same door opening (x 1032, y 1033 to 1041).
- **stables-dashed**: followed. The outline of the Chocobo Stables (468) is now `wall-30` on `walls-hidden`, in place of `floor-8`. Same points, same door opening (x 1163, y 1007 to 1015).
- **terminal-rooms**: kept. The eight rooms are filled floor with real walls, open at all 16 doors.
- **airship-decks**: kept. No cabins, no decks; the dock pits are open.

## Checked

- Preview: both shops are dashed like the passage, and both doors are open.
- All four exits can be reached. Nothing else differs from the drawing the run started with, so the earlier fixes (F001 to F003, F006, F008 to F010, F012, F013, F017 to F019, F024) stand as they were.
- The checks still name loose ends, islands, four shut `_ou5` doors and a few small drops. None is at the changed lines. The loose ends are ends of stair walls and the fading end at the exit; the islands are the dock wall tops, whose way below is dashed, and the raised strips; the `_ou5` doors stand in niches (handoff: dock-tops, raised-strips, qufim-gates). I left the drops, 1.5 yalm at most, as they were.

## Unsure

- Both remarks give as their reason that `rm-s-room_below` comes out solid here. That no longer holds: with the old drawing, this run's preview was dashed there too. So the visible change is small (3 px in place of 2.5 px, a little darker), and the two outlines lose their `data-sub-area`. An editor may prefer the old class; the drawing follows the remarks.
- From the last run, still open: the dock wall tops are marked as unreached on the surveyor's check by eye, and the strip south of the bridge is drawn through a gap in the data at x 1092 to 1143, under the winged monument.
