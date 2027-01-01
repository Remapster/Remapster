import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The warp pad now has the name Upper Delkfutt's Tower, which the ticket asked for. The spiral stairs have brown pits and dashes, and the pool has the pond colour. Every way is open and the walls join; nothing new to raise."
d['changes']=[
{"id":"F007","status":"fixed","why":"Upper / Delkfutt's Tower stands west of the northwest chamber, type door, small and pale, with no arrow. It ends about 21 px from the platform, between the grid lines at y 704 and 832, and crosses no line. It is the only name near, so it needs no leader. No duplicate: F005 was about the place of the tower's outline, F006 about a ring on the platform."},
{"id":"F008","status":"fixed","why":"All three rings have the brown fill right up to their lines, and the lines are as before. No duplicate: F001 was about the mark of a hole; this is about the pit that W-12 asks for since 2026-12-30."},
{"id":"F009","status":"fixed","why":"The pool has the greener colour of ponds, up to its walls, in the same shape. No duplicate: F005 was about the place of the tower's outline."},
{"id":"F010","status":"fixed","why":"Each of the three stairs has a dashed arc of about 60 degrees from the ledge on, clockwise, clear of the ring. The ledges stay. No duplicate: F005 was about the place of the tower's outline."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, 157/9, for the regeneration ticket

What the ticket asked for is there: Upper Delkfutt's Tower stands beside the warp pad, small and pale, with no arrow. My other three findings are fixed too, and there is nothing new.

mg asked whether F007 to F010 are duplicates of F001, F005 and F006. None is: they lie at the same places, but are about other things.

The checks: labels, leaders, reach, doors and decor-check are clean. The two loose ends lint lists are the side rails of the warp pad, and meant. The drop it lists from (818, 806) to (808, 816) lies on the warp pad itself, inside its drawn edge.

## Routes

- Warp pad (F-6) to the north chamber (H-6) and the hall (H-8), by G-6 and H-7: open all the way. The name now says where the pad leads.
- Hall to the southwest stairs (F-10), by G-9: open. The pit reads as no way down, the treads and dashes as the way.
- Hall to the west chamber (F-8) by G-8, and on to the southwest stairs by F-9: open.
- Northeast stairs (J-7) to the east chamber (J-8) and the southeast stairs (J-10), by J-9: open. This part has no way to the hall on this map, as on the game map; people come up to it by the stairs from 157/8.
- Pool (I-9): closed on all sides, and no way to the southeast stairs.

## Unsure of

- The dashes at the stairs are small and lie beside the full ring, as E-03 does not say where they go when the inner rim is a drawn wall. An editor may want them elsewhere.
- The pool: the game map's fill is nearer to the grey-green it had before. The newer rule (W-12) goes before that.
- The other maps of the zone are not in my folder. If 157/8 and the other floors have the same stairs or pools, they need the same pits, dashes and colour, or the floors will differ.
""")
