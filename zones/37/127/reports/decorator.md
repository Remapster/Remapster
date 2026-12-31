# Decorator, map 37/127 (Temenos), r1

No feedback and no game map. Shapes come from the texture and height maps, the floor data and the 3D views.

## Findings of r1
- F001: fixed. The two lines round the dais are out; the stair lines stay.
- F002: fixed. The arrow starts at the end of the drawn floor, and the name moved up with it.

## Drawn
- North chamber: the ring's inner edge and the three arms that hold the ring over the pit.
- Great hall: 12 free pillars, 8 half pillars on the side walls, and 8 round pillars against the end walls and in the side arms.
- The steps of the dais before the north archway: four stair lines. The dais itself is plain floor.
- Label: the exit to Al'Taieu, 26 px above its given place, with its arrow from the end of the drawn floor; it is clear of all lines.

No water: the brief lists none. No red arrows: `stops.geojson` has no drop, only the two unseen walls along the rails.

## Unsure
- Whether people can stand on the middle of the ring. The floor data says so, the pictures show the pit there.
- Where the exit is: the map ends at the zone line (y 1359), though the corridor runs on to an archway at y 1642. The label and arrow follow the zone line.
- The round pillars by the walls are drawn as half rounds 12 px wide; their backs were not measured, only the fronts.
- The white lines inlaid in the floor are left out. An editor may want them.
