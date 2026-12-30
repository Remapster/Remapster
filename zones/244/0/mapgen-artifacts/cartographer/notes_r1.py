import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='alley-barrier']
h.append({"id":"alley-barrier","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1112,922,1182,1010]},
"text":"The east alley is closed by a rope between stone posts, drawn as the straight wall wall-8 from (1114,952) to (1146,1006), as on the game map. Nobody reaches the ground behind it: its floor stays and its end wall, wall-7, has half its opacity (F-03). The crates and the rope are not drawn."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"Seen in 3D, on the game map and in the reached floor: the rope closes the whole width. wall-8 is one straight built wall across the alley, from (1114,952) on the north hall's edge to (1146,1006) on the south hall's edge. The end wall behind it, from (1160,925) to (1178,988), is split off wall-t33cf5 as wall-7 with data-unreached. The floor behind stays, and so do the lines of the gold halls.","changed":["wall-8","wall-7","wall-t33cf5"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; r=open(p).read()
r=r.replace("cartographer, r0\n","cartographer, r1\n",1)
r=r.replace("No open findings.\n\n## This run\n","""

## Round r1
- F008, fixed: the rope barrier across the east alley is now a wall (wall-8). The ground behind it, which nobody reaches, keeps its floor, and its end wall (wall-7, split off wall-t33cf5) steps back at half opacity.

## Round r0
""".lstrip("\n").join(["\n\n",""]))
r=r.replace("- Nothing else is changed. The sections below are from the last run and still hold.","- Nothing else was changed in r0. The sections below are from the last run and still hold, but for the east alley (F008).")
open(p,'w').write(r)
