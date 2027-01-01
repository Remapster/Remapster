# Review r0, map 37/125 (Temenos), regeneration ticket #1633

All 55 cells were looked at. The remark shut-gates is followed: wall-73 (H-6) and wall-74 (H-11) close the two gates from jamb to jamb, the gate at (1024,1184) in H-9 and the door at (928,1472) in G-12 are open, and the floor on both sides keeps its strength. No new findings. F001 (tone of the levels) is accepted; F002 (ledge ends, compose, low) and F003 (marker map_to_a, data, medium) stay open for the editors.

## Routes

- East portal to the south corridor: I-13, I-12, I-11. Open; the walkway between the rails reads as the way out of the ring.
- West portal to the south corridor: G-13, G-12, G-11. Open through door _11p.
- South corridor, west to east: G-11, H-11, I-11. Shut in the middle by wall-74, as the remark asks; the way round is G-10, G-9, H-9, I-9, I-10. Both outer ends are doors that never open and are drawn as walls.
- North crossings, west to east: G-6, H-6, I-6. Shut in the middle by wall-73, as the remark asks; the way round is the north hall (G-5, H-4, I-5) or the great hall (G-7, H-8, I-7).
- South corridor to the square halls: G-11 to G-9 and I-11 to I-9. Up a ramp and through a doorway; open.
- West square hall to the east one: G-9, H-9, I-9. Open on the low floor. The ramps to the platform and the galleries are open, but the levels are hard to tell apart (F001, accepted).
- Square halls to the great hall: G-9 to G-8 and I-9 to I-8. Open from the north galleries.
- Great hall to the balconies: G-8 to F-8 and I-8 to J-8. Open through the room between the two stepped rooms; the balconies end at their edge, with no way down.
- Great hall to the north crossings: G-8 to G-6 and I-8 to I-6. Down a ramp; open.
- North crossings to the north hall: G-6 to H-4 and I-6 to H-4. Down a ramp; the low middle floor is open at its four corners.
- West side: G-6, F-6, F-7, E-8, F-9, G-9. Open; two ramps lead down in each corner hall.
- East side: I-6, J-6, J-7, K-8, J-9, I-9. Open, the mirror of the west side.

## Cleared up

- The two shut gates: the texture has a dark bar at every doorway of the map, so that bar proves nothing. Only at these two do pale leaves stand on both sides of it, which fits the remark. That they never open rests on Bev's check; the pictures cannot show it.
- With both gates shut, svgq.py reach still finds one island: no hall is cut off.
- The ledge round the middle of the north hall (H-4): the height map has a step of 1.0 yalm there, so the line is right by W-05, although the floor data runs across it and stops.geojson has nothing there.
- Door _j1e is a point in the middle of the west ring, no doorway.
- The gaps lint names at y 1472 are the jambs of the two doors; the finished map joins them.
- The free ends lint names are the ends of ledges at ramps, as in the height map.
- The pillars decor-check names stand on the ledge in the north hall (seen in 3D); in the square halls the texture has them at the platform corners, as drawn.

## Unsure

- There is no game map, so I could compare only with the data. Whether the game shows the low step in the north hall or the pillars, I cannot tell.
- The brown of the portal shafts rests on the dark backdrop in the texture. An editor who knows the place should confirm that nobody walks there.
- The right place for the marker map_to_a is a guess.
- Whether people can leave by the west portal: the data has no exit there, only the door _j1e.
- Whether the levels should differ more in tone: that needs a smaller least span in mapgen, an editors' decision.
