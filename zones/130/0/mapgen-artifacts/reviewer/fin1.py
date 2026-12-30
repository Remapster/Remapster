import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map now has what the ticket asks for: The Shrine of Ru'Avitau with its number stands clear south of the ring, with a leader to the dome, and every other name is clear too. The ribs, the two plinths and the covered line are put right. Left are the tone of two outer islands, for compose, and one low blemish on the new leader."
d['remarks']={}
d['new']=[{"role":"decorator","cell":"I-9/c1","box":[1140,1098,1170,1124],"ids":["exit.zone_line:z3m4","wall-346"],"severity":"low","category":"readability",
"title":"The shrine's leader grazes the corner of the forecourt",
"text":"Between its bends 1107,1080 and 1166,1122 the leader of exit.zone_line:z3m4 passes 3.8 px from the middle of wall-346 at its corner 1145,1111, so that hardly any paper shows between the two lines, while 18 px are free on the other side, to the ring's end wall-325 (N-11). Right looks like: the leader about midway between the two. With the bends at 1112,1075 and 1171,1118 it measures 10 px to wall-346, 12 px to wall-325 and 20 px to this exit's own arrow. Keep the dot, the name and the arrow where they are."}]
d['changes']=[
{"id":"F001","status":"open","why":"Unchanged: floor-297 is #ebca86 and floor-294 #e7c47d at their middles, floor-300 and floor-303 are #f1d9a9, at the same height."},
{"id":"F002","status":"fixed","why":"Each rib is a narrow band of two lines from the spoke's end at the dome's edge, opens, and ends on dome-top, as on the game map."},
{"id":"F003","status":"fixed","why":"Both outer circles are smaller and stand free of the ledge, with a little floor showing all round."},
{"id":"F004","status":"fixed","why":"wall-130 is one straight faint line from wall to wall; the hook is gone."},
{"id":"F005","status":"fixed","why":"Name and number stand together at 1120,1475, clear of every line and name; the ring's edge is free. The leader crosses only the dome, and the arrows of z3m0 and z3m4 are where they were."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## The ticket'); j=r.index('## Routes'); k=r.index('## Unsure of'); t=r.index('## Tools')
routes=r[j:k].replace("Their one name is hard to read at its number (new finding).","Their one name now stands south of the ring; its leader ends in the dome (F005 fixed).")
new="""# Review r1 of 130/0, Ru'Aun Gardens

The 41 cells this review needs looked at. F002 to F005 are fixed. Open: F001 (medium, compose) and one new low finding for the decorator, the shrine's leader close beside a corner of the forecourt.

## The ticket

Done. The Shrine of Ru'Avitau is the only name here with a second line, "Map #1, #2". Name and number stand together in I-12, clear of walls, landmarks and other names. All other names stand clear as well.

"""+routes+"""## Unsure of

- **The shrine's name is far from the dome**, about 480 px, beside the Hall of the Gods. The leader makes clear what it names, and I found no free place nearer. An editor may want it otherwise.
- **One name for seven exits.** The map does not show which arrow leads to Map #2. In exits.json the four spokes lead to Map #1, and the three southern exits together have Map #1, #2.
- **The leader's dot lies on no floor**, which the leaders check flags. It lies in the dome, the thing it names, so I raise nothing.
- **Links.** The name now belongs to z3m4 and seven exits have no text. In labels.json all seven ways into the shrine keep their link to zone 178; whether each works in Remapster cannot be seen from this folder.
- **The broken walkway in the north-west** is drawn as the data has it; the game map draws it whole.
- **The cause of F001** is still a guess; the difference is measured.

"""+r[t:].replace("I ran it with","In r0 I ran it with").replace("## Tools\n","## Tools\n\nThe drops were not run again: of the walls only wall-130 changed.\n",1)
open('out/report.md','w').write(new)
