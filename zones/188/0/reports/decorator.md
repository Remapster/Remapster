# Decorator report, 188/0, r0 (regeneration)

No feedback and no findings this round. The files this run began with already hold what changed on master. I compared the composed map with the game map and the textures, and changed nothing in `decor.svg` or `labels.json`.

What I looked at:

- Places 2, 3, 4: no embassy names or leaders; the rooms do not exist here.
- Places 5, 6: no gold for the two rooms beside the hall.
- Places 7, 8: the three stair lines in the open north corridor still fit the floorplan.
- Places 9, 10: no exit labels or arrows. The lift building stays gold.
- Place 1: the palace stays gold and has no name. The last run still had the label Grand Duke Palace; it is not in this run's files, and N-15 agrees with that.
- Quadrangle now stands in the street north of the lower court, one type smaller. It is clear of all lines, by 1.8 px from the top stair line of the court.

`handoff.json` is brought up to date: it still said that the palace label was kept.

Unsure:

- The game map still fills the two rooms beside the hall with gold. The map follows what the event changes (T-04), not the game map (R-06). The 3D view from both sides shows only sky behind their doors.
- The gold of the lift building covers the two lift cages, where people can still step in.
- The game map here prints no names; the two labels come from the original.
- The Upper Auction House leader crosses four lines, both rings among them, and runs along the counter for 19 px. The approved original has the same, so it stays.
- The texture shows bands across the middle of the hall (about y 826 to 870) that could be steps. They are not in the table of differences and the original does not draw them, so I left them out.
