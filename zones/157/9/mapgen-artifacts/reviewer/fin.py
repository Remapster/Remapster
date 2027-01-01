import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The hall, chambers, corridors and stairs follow the data and read like the game map; every way is open and the walls join. The warp pad in the northwest chamber still has no name, though it leads to Upper Delkfutt's Tower. Style rules made since the last run also ask for brown pits in the middles of the three spiral stairs, the pond colour in the pool, and dashes where the stairs go on."
d['new']=[
{"role":"decorator","cell":"F-6/d4","box":[793,793,838,838],"ids":["ledge-2"],"severity":"medium","category":"missing",
 "title":"The warp pad has no name of the zone it leads to",
 "text":"The round platform at (811, 811) leads to another zone: the brief's table of exits has Upper Delkfutt's Tower (158) at (810, 811). labels.json has only Ninth Floor, so a player sees a platform with steps and cannot know that it is the way up. A teleport to another zone has that zone's name beside it, small and pale (N-02). The handoff one-label, which says that the map has no exits, is wrong here. Right: the label \"Upper Delkfutt's Tower\", type door, with no arrow, beside the northwest chamber on the side of the platform. The paper west and northwest of the chamber is free; in two lines, such as Upper / Delkfutt's Tower, it fits there left of x 775 between the grid lines at y 704 and 832. It is not to cross the chamber's wall (wall-9) or the grid lines. If it ends up more than about 40 px from the platform and it is no longer clear what it names, give it a leader (N-10). Correct the handoff one-label too."},
{"role":"cartographer","cell":"J-7/a1","box":[1196,812,1236,852],"ids":["wall-16","wall-20","wall-14"],"severity":"medium","category":"design",
 "title":"The middles of the three spiral stairs are plain floor, not pits",
 "text":"Each ring is an open shaft: the height map has no floor in it, and mg view --of zone from above shows the turns of the stairs going on down inside it. A rim keeps people out: at 129.2 beside chamber floor at 127.6 to 128.0, and at 125.2 beside the flight at 124.0, so 1.2 to 1.6 yalm, over the climb of 1 yalm. Since 2026-12-30 W-12 says that a shaft over floor of a lower map is a pit where a rim keeps people out, and its picture shows just such a spiral stair with a brown middle. This replaces what F001 asked for (no data-pit, because floor lies below); F001 was right only in that it is no hole. Right: put data-pit=\"1\" on wall-16, wall-20 and wall-14 and take the floor inside them out of floor-1 and floor-2; compose fills them. Leave the lines as they are. The handoffs well-ne, well-se and well-sw need the new reason. Also in: I-6, J-6, I-7 (northeast), I-9, J-9, I-10, J-10 (southeast), F-9, G-9, F-10, G-10 (southwest)."},
{"role":"decorator","cell":"I-9/b2","box":[1111,1111,1175,1175],"ids":["water.basin"],"severity":"low","category":"design",
 "title":"The pool has the colour of lakes, not that of ponds",
 "text":"water.basin is rm-f-water. The brief lists this basin under Hollows with water (177 square yalms, deep), and for those W-12 asks for a pond with the fill rm-f-pond (2026-12-31, with S-03). The handoff basin-colour chose the grey-green after the game map, before that rule was made. Right: the class rm-f-pond on water.basin, its shape as it is. Correct the handoff basin-colour too."},
{"role":"decorator","cell":"I-6/d3","box":[1198,777,1250,832],"ids":["ledge-4","ledge-5","ledge-3"],"severity":"low","category":"missing",
 "title":"No dashes show where the three spiral stairs go on",
 "text":"The flights go down clockwise and pass under the chamber floor at ledge-4, ledge-5 and ledge-3; there the treads just stop at a full line. E-03 (Spiral stairs, 2026-12-28) asks for dashes that show which way the steps go on: rm-s-trail on landmarks, an arc of about 60 degrees on from the last step, along the inner rim. Right: one such arc at each of the three stairs, starting at the ledge and going on clockwise over the chamber floor, a few px outside the ring so that the ring's line does not hide it. None along the outer rim, as a wall stands there. The ledges stay: they are the edge of the floor above the flight. Also in: J-6 (northeast), I-9, J-9 (southeast), F-9, F-10 (southwest)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, 157/9, for the regeneration ticket

The ticket is right: the warp pad at (811, 811) leads to Upper Delkfutt's Tower, and the map has no name there. I raised it for the decorator. No role has run since the ticket was opened.

Three more findings come from style rules made after the last run:

- The middles of the three spiral stairs are to be brown pits (W-12, 2026-12-30). In the last run I asked for plain floor there (F001); the new rule overrules that.
- The pool is to have the pond colour (W-12, 2026-12-31).
- Dashes are to show where the spiral stairs go on (E-03, 2026-12-28).

The checks: labels, leaders, reach, doors and decor-check are clean. The two loose ends lint lists are the side rails of the warp pad, and meant. The drop it lists from (818, 806) to (808, 816) lies on the warp pad itself, inside its drawn edge.

## Routes

- Warp pad (F-6) to the north chamber (H-6) and the hall (H-8), by G-6 and H-7: open all the way. Raised: the pad has no name.
- Hall to the southwest stairs (F-10), by G-9: open. Raised: the middle of the stairs, and the dashes.
- Hall to the west chamber (F-8) by G-8, and on to the southwest stairs by F-9: open.
- Northeast stairs (J-7) to the east chamber (J-8) and the southeast stairs (J-10), by J-9: open. This part has no way to the hall on this map, as on the game map; people come up to it by the stairs from 157/8. Raised: as at the southwest stairs.
- Pool (I-9): closed on all sides, and no way to the southeast stairs. Raised: its colour.

## Unsure of

- The dashes: E-03 puts them along the inner rim, but here that rim is a full drawn ring, so I asked for them a few px outside it. An editor may find them needless beside the ledge.
- The pool: the game map's fill is nearer to the grey-green it has now. I followed the newer rule.
- The other maps of the zone are not in my folder. 157/8 and the other floors may have the same stairs and need the same pits and dashes, or the floors will differ.
""")
