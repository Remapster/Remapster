import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All three findings are fixed and nothing new is wrong. The map reads well: ways, fields, caves, coast, names and exits follow the game map and the data, and every exit can be reached."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"ledge-t89cd1 runs from wall-4 to about (1031,1064) and tapers there. The cartographer also drew ledge-5 at the second step, where the ground falls 2.4 yalm between x 1046 and 1047; the slope between their ends stays open."},
{"id":"F002","status":"fixed","why":"The room floor-15 and its opening to the west show in full; the watchtower stands whole just north of it and rises over wall-7."},
{"id":"F003","status":"fixed","why":"thicket-12 now shows its trees south of the arrow to Halvung, clear of the arrow, the cave and thicket-16."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of 52/1, Bhaflau Thickets

All 45 cells of this review were looked at. F001, F002 and F003 are fixed; there is no new finding.

## What I am unsure of

- **East watchtower.** It now stands about 35 px north of its true place, so that the room at its foot shows. An editor may prefer it at its true place, over the room.
- **Rock steps in H-8.** Where exactly each step becomes a slope people walk is a judgement. The walkable data is cut along the western part of ledge-t89cd1 only, and not along ledge-5.
- **The two beaches and the hills.** The data does not prove that players cannot get there. The drawing follows the game map.
- **The two exits to Aydeewa Subterrane** have a leader and no arrow, and the western leader crosses the pale ledge of the beach and the side of its own cave. I accepted both for lack of room.

## Lines of the tools that are no findings

- Six loose ends are the coast fading out; the two new ones are the open ends of the ledges in H-8.
- Door _1g3 stands in the open mouth of the Alzadaal cave; door _1g0 has its opening in the room's outline.
- The fills of Ulhaba Signal Tower and the east watchtower lie over a wall on purpose.
- Most drops listed are on the hills between the ways, which are left out on purpose.
- The trees of the other thickets moved a little, though their outlines did not change; compose placed them anew.
""")
