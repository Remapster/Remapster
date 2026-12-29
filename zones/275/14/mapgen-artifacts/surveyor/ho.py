import json
C=["cartographer","reviewer"]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("middle-hall-wall",C,"The game map draws the middle hall as one rectangle. In the data a full-height wall crosses it from side wall to side wall at y 294.5 to 295.5, x 269.4 to 288.6, with one door in it, _7m1, at x 277.6 to 280.4. The cut takes the wall's upper part away, and the traced lines show only its middle (x 272.5 to 278 and 280 to 286): run them on to both side walls and leave the door open.",[269,293.5,289,296.5]),
e("benches-behind-walls",C,"Eight grey spurs stick out of the middle hall. They are ends of low stone benches (1 yalm high) that run on behind the walls, where nobody gets. They are marked as not floor but still show in the picture: draw no floor and no walls there, and cut the short traced lines at y 293 and 297 outside x 269.4 to 288.6.",[257,265,301,325]),
e("corridor-ends",C,"The traced lines close three corridor ends that are passages in brief.md: north end at (223, 249.5) and west end at (242, 231), both to 275/0, and east end at (312, 279) to 275/16. The south door of the middle hall at (287, 317) to 275/15 is closed by a traced line too. Open them.",[241,230,313,318]),
e("ends-to-map-0",C,"At the two ends to 275/0 a closed door panel (me3_dr_evdr, perhaps a lift door) stands across the corridor and nothing is drawn right behind it. brief.md measures floor of 275/0 there, so I take both as passages; check against map 275/0.",[219,226,246,254]),
e("dark-cross",C,"The dark red cross in the middle of each diamond hall is a sunken pattern, 2 to 8 yalms deep, under floor that people walk over at -110. It is plain floor, no pit: no wall lines round it. The other one is at (287, 231).",[218,290,228,300]),
e("hanging-things",["reviewer"],"Removed by the cut and not on the game map: ceilings, door heads and the lamps under the ceilings of the diamond halls. Marked as not floor: the roof rim of the middle hall (-74) and the flat strips behind the end walls of the diamond halls (-90), all 20 yalms or more above the floor with no way up. Pieces P1, P2, P15, P16 in brief.md are these: they are no bridges. No shape the game map draws is removed.",[202,210,312,318]),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 275/14, Outer Ra'Kaznar [U1], round r0

One trim, `halls`: the two diamond halls, the middle hall and their corridors, everything more than 3 yalms over the floor cut away. No floor people walk on lies over other floor, so one trim is enough.

Cover: passes. 99.9% of the trim's floor and 99.1% of the whole floor show.

## Marked as not floor
- The roof rim of the middle hall at -74, 26 yalms up, and tops of wall and door ornaments.
- In the diamond halls: tops of door frames, the lamp under the ceiling, and the flat strips behind the end walls at -90.
- Two crumbs over the doors to maps 12 and 13.
- Eight ends of low benches that run on behind the walls of the middle hall. The benches inside the hall stay.

Without these marks the whole-floor share was 90%, so the pass rests on them. I judged them from the 3D views and the heights; the data calls them reachable.

## Floor no picture shows
Six places are listed. Four are the marked strips above. The other two are the dark crosses in the diamond halls: their floor at -110 has nothing drawn on it, and the picture shows the sunken pattern below.

## Remarks and findings
None this round.

## Unsure
- The wall across the middle hall, with door _7m1. The game map does not draw it. The data has it at full height; it is in the handoff.
- The two corridor ends to 275/0: a closed door panel stands there, perhaps a lift.
- The game map has no measured shift. By eye its corridors lie about 1 map unit off the data.
""")
json.dump([],open("scratch/none.json","w"))
