# Leujaoam Sanctum, map 69/4, round r0

This run is for a regeneration ticket about one place. The rest of the drawing is as the run of 2026-12-28 left it; the sections from "Drawn" on are from that run.

## Remarks and findings
- ticket-2026-12-31 and F001: done. The south dead end in G-12 no longer comes to a point. It is blunt and about 10 px wide, by (870,1562), (869,1567), (865,1570), (859,1569), (858,1562), in wall-tdb1c2 and in the edge of floor-1. The texture and the walkable floor show the same end.

## Drawn
- One floor, natural ground, with natural walls all round. The walls follow the traced lines, with fewer points. The loop in the south has its island of rock.
- Eight ways to other maps of the zone are open and run on a short piece of about 35 px. The traced lines closed most of them, and the game map draws them closed. The three real dead ends stay closed.
- Two ledges the traced lines and the game map do not have: at (918, 737) and at (1057, 1065). Each is a rock face about 4 yalms high across the whole way. People can drop down it and not climb back.
- The rock pillar in the large chamber, (1138, 967), as a small ring.

## Left out on purpose
- The ice frames, the icicles and the low rocks: people walk through or round them.
- The level 1 pieces, P72 too, as the surveyor says.
- The slopes of rock along the tunnel sides. `svgq.py finish` still lists drops there, and at the ice frames. I looked at the tallest and at those well inside the floor, not at each one.
- `svgq.py doors` names six doors as "wall through". Those are the side walls of the tunnel inside the door's box; the way is open.

## Unsure
- The two ledges: the height map and the 3D view show a steep face, but `walkable.geojson` has the floor on both sides as one piece. Nobody has tried it in the game.
- `data-covered="no"` on all eight passages: compose dashed two of them and not the others, though the tunnels are alike.
- The rippled slopes at five bends: uneven rock or steps. I left plain floor.
- The pillar is about 15 square yalms with its foot, 11 without. It is close to the 9 under which it would be left out.
