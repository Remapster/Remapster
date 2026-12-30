# Report: 18/0 Promyvion - Dem, round r0 (regeneration)

## This round
- large-openings-are-pits: done. The two largest openings, at K-6 (wall-t500c8) and H-12 (wall-tc9ea4), are marked as pits. Their lines have not moved.
- no-tiny-openings: done. wall-101 to wall-104 are gone and the floor is closed there. The larger openings beside them are unchanged.
- F008: fixed. The gate at the exit to the Spire has two short built walls at y 992 with a 10 px opening, like the three doors.
- Nothing else in the drawing changed.

## What the drawing holds
- Five separate parts of natural floor, each with one uneven outline.
- The neck and island of the Spire of Dem past the exit, drawn by hand from the texture.
- Nine pits, 16 lines for the longer broken walls, and gates at the three doors and the exit.

## Left as it was, on purpose
- svgq.py finish still lists the free ends of the broken walls, 11 trap doors in the floor and 136 short drops. The broken walls end in the open and trap doors are plain floor. The drops were judged in the last run to be rocks, posts, mounds and short walls; I did not look at each again.
- stops.geojson has 635 unseen walls. On its overview picture they lie along the outlines and pit edges already drawn, and round the three small rings in the round places. I looked at the picture, not at every line.

## Unsure
- The four tiny openings: the remark says that the ground is closed there. In the 3D views it has a small ragged gap at all four, with empty air below at three and ground some way below at (747,1264). I followed the remark; an editor may want to check in the game (handoff tiny-openings-closed).
- That the two large openings look black in the game rests on the remark. The 3D view shows grey plates of ground below, but its light blue background says nothing about black or sky.
- Broken walls: the game map has none. If they clutter the map, they can go.
- The Spire island shows as far as compose fades it; the game map's stem goes on a little farther south.
