# Wajaom Woodlands, map 51/0, round r1

## Changed in r1

- **F024**: fixed. The plans of the three watchtowers (wall-t65229, wall-329, floor-33) are out, and the floor runs on under the towers. The opening for the door _1f0 went with them; the upright towers show the places.

## Changed in r0

- **cartographer:wood-edge-walls**: done at all 13 places, with the points of the remark. Each line joins the old wall at both ends, and the floor behind it is gone.
  - Place 10 (E-13) has two lines. Ended on the nearest wall each, they would have shut the tunnel z1fu off from its clearing. They meet at the wood's corner instead, (654, 1733) to (644, 1743), and wall-405 opposite moved up to 8 px out, onto the bank the height map shows. The way runs between them.
  - At D-12 and H-10 the way beside the new line was under 7 px wide. The wall on its other side moved out by 1 to 3 px.
  - Place 6 (J-13) ends 10 px short of the wall in the remark. The line runs on to it at (1333, 1674).
- **cartographer:hollow-g9**: the hollow is floor (floor-35), closed by wall-420 in the west and wall-421 in the east. It shares the top of wall-418 with the pocket, and wall-415 with the way north-east of it. That way stays open.
- **F018**: fixed at all four ponds. On the far side the wall is the pond's edge.
- **cartographer:broad-ways**: holds as drawn in the last run.

Coast, tunnels and tone are as before.

## Left to the other roles

Bushes, the signal tower, map numbers under exit names, entrance signs and the banner are not walls or floors. The names in the preview are the starting ones and still lie over walls. The two drops of the hollow each need a red arrow; the handoff says where.

## Left out on purpose

- The wooded high ground and the land behind the new lines, though walkable.geojson counts them as floor.
- The tops of the ruin arches.
- The outline of the eastern watchtower and its door _1f0, though the brief lists its floor as a room (F024).
- Openings for the doors _1f1 and _1f2, which stand at rocks.

## Checks

- `svgq.py reach`: 14 of 16 exits are joined. z1fg and z1fu are reached from their tunnels, and people leave their pockets only over a drop. The other islands it names are the hollow and the islet, both meant.
- `svgq.py lint`: 8 loose ends, all on the far shores and meant.
- `svgq.py doors`: no line at any of the three doors, all meant.
- `measure.py drops` lists about 1600 drops with no line, as the closed land has none. They were not gone through one by one.

## Unsure

- Place 10: the join of the two lines, and the bank opposite, are read from the heights and a 3D view. Nobody tried that way in the game for this.
- Other edges on level ground that the remark does not name still rest on the hedges of the 3D: south of Giwahb Watchtower, west of (530, 1450) and at (1030, 1580).
