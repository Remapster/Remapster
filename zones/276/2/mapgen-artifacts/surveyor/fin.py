import json
t=json.load(open("out/trim.json"))
for o in t["trims"][0]["ops"]:
    if isinstance(o.get("h"),list): o["h"]=[round(x,2) for x in o["h"]]
json.dump(t,open("out/trim.json","w"),indent=1)
doors=[("7oc",[340,236,343,263],"_7oc"),("7o1",[179,184,219,188],"_7o1"),("7o0",[349,173,353,213],"_7o0"),("7o2",[189,318,193,358],"_7o2"),("7o3",[323,344,363,348],"_7o3")]
H=[{"id":"door-bar-"+a,"for":["cartographer","reviewer"],"text":"The thin bar across the map at door %s is the door's wall and the slots its leaves slide into, not a way: people cross it only at the doorway in its middle. The game map draws no bar. Leave the doorway open and draw neither floor nor walls along the rest of the bar, though the floor data and the wall lines have pieces there. The lintel over it is trimmed away."%d,"applies_to":{"box":b}} for a,b,d in doors]
H+=[
{"id":"pillar-feet","for":["cartographer","reviewer"],"text":"Four small squares of floor round the crossing are the feet of free-standing pillars, outside the way. The game map does not draw them. They are no floor to walk on.","applies_to":{"box":[281,132,293,144]}},
{"id":"central-square","for":["cartographer","decorator","reviewer"],"text":"The game map draws a large thin square here, about (253, 249) to (290, 285). The data of this map has no floor inside it: it is where the passage to map 276/0 goes on. The corridor ends at its east side at x 289. No trim can show it.","applies_to":{"box":[252,248,291,286]}},
{"id":"shaft-wall","for":["cartographer"],"text":"The striped dark shape round the west end of the corridor is the wall of the great central shaft, scenery beside and below the way. Only the corridor is floor.","applies_to":{"box":[288,256,305,276]}},
{"id":"loose-scenery","for":["cartographer"],"text":"Bits of scenery with no floor near them: a square at (410, 255), corner pieces at (282, 181) and specks at (279, 394). Draw nothing there.","applies_to":{"box":[276,176,416,398]}},
{"id":"dark-red-diamonds","for":["cartographer","decorator"],"text":"The dark red diamonds in the small end chambers at (127, 154), (351, 154), (415, 170), (367, 298), (191, 378) and (399, 378) are plain level plates in the floor, not pits. I did not find what they are for in the data.","applies_to":{"box":[120,146,420,386]}},
{"id":"removed","for":["reviewer"],"text":"Removed: roofs and vaults, the lintels and leaves of the five doors (and one loose pair of leaves at (143, 306), where the hall has no door), and the giant blocks and shaft walls around the halls. The game map draws none of them. Marked as no floor: pillar tops, tops of carved stones, door lintels, and closed hollows inside the stone sills 3.4 yalms under the chamber floors. The cover lists the lintel at door _7oc as floor no picture shows: it is 13 yalms and more over the corridor, and no way leads up to it.","applies_to":{"box":[105,113,423,418]}}]
json.dump(H,open("out/handoff.json","w"),indent=1)
json.dump([],open("out/replies.json","w")) if False else None
open("out/report.md","w").write("""# Surveyor's report, 276/2 Ra'Kaznar Inner Court, r0

One trim, `court`. Apart from door frames, pillar tops and the like, no floor of this map lies over another, so one is enough. The trimmed picture has the same halls, chambers and corridors as the game map.

- Cover: passed, 99.1% of the floor shows (98% needed).
- Removed: roofs and vaults, the lintels and leaves of the doors, the giant blocks and shaft walls around the halls.
- Marked as no floor: pillar tops, tops of small carved stones, the lintels of the five doors, and hollows inside the stone sills under the chamber floors. The hollows are closed in (seen in 3D in one chamber; the others have the same shape and size). Without this mark the cover stood at 97.9%.
- Wall lines: previewed with the default settings. They follow the halls and corridors. Stray ones stand along the door bars and round four pillar feet; the handoff names them.
- Feedback and findings: none this round.

## Unsure of

- The gate at door _7oc keeps some of its frame in the picture, as the same object is also its side walls.
- What the dark red plates in six small end chambers are for.
- The large square in the middle of the game map has no floor in this map's data. The cartographer or reviewer must decide how to show it.
""")
