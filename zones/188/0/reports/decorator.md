# Decorator report, 188/0, r0 (regeneration)

No feedback and no findings this round. The files this run began with already hold what changed on master. I compared the composed map with the game map, the hall also with its textures and heights, and changed nothing in `decor.svg` or `labels.json`.

What I looked at:

- The hall: the nine stair lines between the two wells are new since the last report, which had left them out. They are right here too: the height map climbs 7 yalm there, up to the gallery, and the texture shows the treads.
- The five brown pits round the Quadrangle (remark `quadrangle-pits-brown`): no label or decoration lies on them.
- Places 2, 3, 4: no embassy names or leaders; the rooms do not exist here.
- Places 5, 6: no gold for the two rooms beside the hall.
- Places 7, 8: the three stair lines in the open north corridor fit the floorplan.
- Places 9, 10: no exit labels or arrows. The lift building stays gold.
- Place 1: the palace stays gold and has no name (N-15).

`handoff.json` has two new entries, for the hall's stairs and the pits.

Unsure:

- The game map still fills the two rooms beside the hall with gold. The map follows what the event changes (T-04), not the game map (R-06).
- The gold of the lift building covers the two lift cages, where people can still step in.
- The game map here prints no names; the two labels come from the original.
- The label Quadrangle is 1.8 px from the top stair line of the court, where N-06 asks for 3. Its place came with the change on master, and the label check passes it, so it stays.
- The Upper Auction House leader crosses four lines, both rings among them, and runs along the counter for 19 px. The approved original has the same, so it stays.
