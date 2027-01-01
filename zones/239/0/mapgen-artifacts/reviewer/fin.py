import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="Windurst Walls names both ways into Dynamis now: Dynamis - Windurst above the residential square and Dynamis - Windurst [D] beside the ring of Heavens Tower, small, pale and clear of walls and other names. Drawing and decor are as the last review left them, and every exit can be reached. One blemish: two paper-coloured specks in the floor at the tower's entrance."
d['remarks']={"decorator:dynamis-name":"followed"}
d['new']=[{"role":"cartographer","cell":"H-7/b1","box":[1002,860,1046,866],"ids":["floor-9"],"severity":"low","category":"correctness",
"title":"two paper specks in the floor at the entrance of Heavens Tower",
"text":"floor-9 stops short of the gold shape on both sides of the tower's entrance: its edge runs from (1002,863) to (1012,865) and from (1036,865) to (1046,863), while the gold's edge arches up to about y 859 between them. Two small wedges of bare paper, about 7 by 4 px, show there as darker specks in the light floor, near (1009,863) and (1039,863). Right: the floor runs on under the gold across the whole entrance, for example with the sides of its entrance strip at x 1002 and x 1046 in place of 1012 and 1036. The gold hides what lies under it. Nothing else of floor-9 needs to change."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
