# Pso'Xja 9/5, run of 2026-12-27, round r0

No remarks and no open findings. The ticket asks for the style guide of today; the places and shapes of the walls are kept.

Changed
- Holes (W-11): the three open areas beside the galleries and the small drop hole are closed lines with `data-hole`. In 3D walked floor of 9/6 lies under the three areas. The drop hole's floor is taken out.
- Pit (W-12): the shaft round the lift is one closed line with `data-pit`. Landing, bridge, ring and platform stay floor.
- Rooms (R-01, R-03): the north-east, east and south-east rooms are room outlines, open at their doors.
- The lines of the stand and stair in the north-east room are gone, as ledges are drawn outside rooms only (W-05).
- Head of the stairs from 9/6 on the east gallery (F002, F004): still open. Its floor is now this map's floor and reaches the west wall, where the landing is. Before, it was faint and ended in the open.
- North corridor: the way past the edge is 32 px long (E-02).
- Round lines are smooth curves; before, compose drew them with corners.
- The style block of the drawing has the values of today.

Left as it was
- The stand in the north-west room keeps its lines: that room is a hall without a door.
- `reach` names a wall top at (1068, 1095) and `doors` a small object, _i9y: neither is a way or a door. `drops` names the stand in the north-east room.

For the others
- The decorator: stairs in the north corridor and at the gallery, and the lift's label (E-10).

Unsure
- Hole or pit for the three areas beside the galleries: a low parapet, about 0.5 yalm, runs along them. The data lets people step over it; nobody has tried it in the game.
- Whether the three rooms should be rooms: they have doors, but the game map draws them open to the galleries.

# Round r1

- F005, fixed: the stairs' floor on the east gallery turns south at the landing and shows the second flight down to its foot at y 1003. No line crosses it at the head or at the foot.
- For that the outline of the east hole is open for 13 px at the foot. compose warns about it; the preview shows the fill whole. W-11 asks for a closed outline, so this is a departure on purpose. With a closed one the way would be shut at its foot.
- The curve of the east gallery's balcony is drawn in two parts, as compose gives an open outline corners there. Its shape is the same within 1 px.
- `lint` names the end of the flight's parapet at (1108, 1003): it ends there.

Unsure
- The foot at y 1003 is measured from the 3D views, not from the data of this map.
- Both flights need their treads to read as a way down.
