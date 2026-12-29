import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='mamook-drop':
        e['applies_to']['box']=[690,1634,722,1670]
        e['meant']=True
        e['text']=("The drop at ledge-1 is meant: people drop north from the clearing over ledge-1 into the hollow and cannot get back up. "
         "It was tried in the game client on 2026-12-29: the drop of about 3.5 yalms worked in 3 of 3 tries, and 0 of 7 lines and 0 of 8 directions led back up. "
         "The red one-way arrow drop.mamook-clearing now stands across ledge-1 at (705, 1654) and points north, as mamook-clearing-drop asks. "
         "It has 0.6 of the full size, so that floor stays free on both sides. This replaces the earlier note that no arrow is drawn and nobody had tried the drop.")
h.append({"id":"leaders-held","for":["reviewer"],"text":
 "The three leaders of F015, F016 and F017 are unchanged on purpose. mamook-clearing-drop says to change nothing else on the map in this correction of 2026-12-29. "
 "The findings are right and stay open for a later round, once the editors allow more changes.","applies_to":{"box":[600,1180,1510,1475]}})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False); open('out/handoff.json','a').write('\n')
why="Not changed in this round: the editors' remark mamook-clearing-drop says to change nothing else on the map in this correction of 2026-12-29, and an editors' remark goes before a finding. The finding is right. May this be fixed in this run, or does it wait for the next one? "
r=[("F015","Proposed then: the leader comes in at a slant from the name's lower left corner to a dot at about (612, 1297) and crosses one dashed side."),
("F016","Proposed then: the leader goes straight up from the dot to just below the last letters, without the bend, with the same dot as the other four."),
("F017","Proposed then: the leader slants from (1135, 1246) to the top of the name at about (1200, 1417), and the hill at (1162, 1343) moves a little aside.")]
json.dump([{"id":i,"reply":"question","text":why+t,"changed":[]} for i,t in r],open('out/replies.json','w'),indent=2); open('out/replies.json','a').write('\n')
open('out/report.md','w').write("""# Wajaom Woodlands (51/0), decorator, round r0

A correction of one place. The remark mamook-clearing-drop asks for one arrow and nothing else on the map.

## Changed
- **mamook-clearing-drop**: a red one-way arrow, `drop.mamook-clearing`, stands across ledge-1 at (705, 1654) and points north, from the clearing down into the hollow. It has 0.6 of the full size, as the hollow is only about 20 px wide there. The handoff `mamook-drop` now says that the drop was tried in the game, and that people cannot get back up.

## Not changed, on purpose
- **F015, F016, F017** (three leaders to Aydeewa Subterrane tunnels): the findings are right, but the remark says to change nothing else in this correction, and an editors' remark goes before a finding. Each is answered with the question whether it may be fixed in this run.
- All other decor and every label are as they were.

## Unsure of
- Whether the editors want the three leaders fixed in this run.

## Still true from the last run
- **Zfech Rise** stands a little south-east of the game map's figure, to leave room for the tunnel and its name.
- **Judenah Signal Tower** stands at its place in the data, about 70 px west of the game map's figure, and is drawn much smaller than there. It covers part of the dashed tunnel beside it.
- Five exit names stand wholly or partly on the sea, as the land beside them has no room.
""")
