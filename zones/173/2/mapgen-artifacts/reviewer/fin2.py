import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['K-10']="the south tunnel's stub, east side, starts at the wall end and fades"
d['summary']="The map is sound and would guide a player. The six ways on to the other maps now fade out, the exit road, arrow and label sit as on the game's map, the two holes at the east end are dry pits, and the shell cave's wall is unbroken. Only the rock bridge missing from the surveyor's layer stays open; the map itself draws it."
d['new']=[]
d['changes']=[{"id":i,"status":s,"why":w} for i,s,w in [
("F001","fixed","floor-2 is a short straight stub to y 1040 and the arrow goes on north from its end"),
("F002","fixed","one unbroken line runs round the corner at (1068, 1315); no gap or burr at zoom 8"),
("F003","open","the surveyor has not run since: the layer tunnel still shows the hall floor where the bridge is. The map draws the bridge rightly, so it stays low"),
("F004","fixed","the context stubs floor-4 to floor-9 now fade out with thin sides at all six cuts; at x 1792 only a very faint step of tone is left"),
("F005","fixed","mg view with the dark filter shows bare rock in both holes; they are filled brown with no ripples. The fill lightens the inner rim of the outlines a little, which does not hurt the reading"),
("F006","fixed","all six openings have a stub that starts at the wall ends, is as wide as the opening and fades with its far end open"),
("F007","fixed","the way goes straight north from the wall ends to y 1040; the curl to the west is gone"),
("F008","fixed","both lines are flush left at x 170, where the game's map prints them, clear of walls")]]
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Second review, map 173/2

Seven of the eight open findings are fixed. F003 (low, surveyor) stays open: that role has not run since. No new findings.

Corrected: the first review took the two holes at the east end for water. The 3D view with the dark filter shows bare rock, so the pits are right. The brief still calls them a stream.

Unsure of:
- **Gallery edges.** The walkable data has gaps between the rock columns through which the galleries join the hall. Heights, 3D view and the game's map show a rock face, so the lines stay. Someone in the game could check (968, 1046) and (992, 1054).
- **The four rock humps in the hall** (K-8), about 4 yalms high, are not drawn; the game's map leaves them out too.
- **Pit fills.** They lie over the inner rim of the outlines and lighten it a little; seen only close up.
- **The reports.** The island at L-7 is the north shelf, reached from another map; door _4t2 is the shell. The drops list is the same as last time; I did not look at each drop closely.
""")
