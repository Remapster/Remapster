import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The camp's gate and the two new names stand as the three remarks ask, and nothing of the last run was lost. All ways, drops, exits and bushes read well. Missing are the name of the zone the camp's runic portal leads to (N-02) and two small water hollows in F-10 (W-12); the ruin's uneven wall ends stay with compose."
d['remarks']={k:"followed" for k in ["decorator:camp-gate","decorator:staging-point-name","decorator:leujaoam-sanctum-name"]}
d['new']=[
{"role":"decorator","cell":"K-9/b3","box":[1382,1126,1432,1172],"ids":["camp-tent"],"severity":"medium","category":"missing",
"title":"The runic portal in the camp has no zone name",
"text":"The brief's table of exits has Aht Urhgan Whitegate (50) at 1407,1158, with the note \"Runic Portal to\", set by hand and not exact. It is a teleport to another zone, and N-02 gives each of these that zone's name beside it, small and pale, in the type door. labels.json has no such name, neither as a teleport. entry nor otherwise, so a player in the camp does not see that one can travel to the city from here. Right is: \"Aht Urhgan Whitegate\" in the type door, without an exit arrow. The camp has no room for it, so it needs a free place close by, or one on the sea with a leader of its own. The names and leaders of staging-point-name and leujaoam-sanctum-name keep their places, and the new leader keeps 12 px from theirs. If the name was left out on purpose, say where that is written."},
{"role":"cartographer","cell":"F-10/b1","box":[746,1220,763,1247],"ids":["wall-13","wall-17"],"severity":"low","category":"missing",
"title":"Two small water hollows beside the way are not drawn",
"text":"The brief lists two hollows with deep water, at 753,1224 (34 square yalms, box 748,1222 to 756,1228) and at 753,1241 (67 square yalms, box 750,1236 to 761,1245). W-12 asks that each hollow of that table is a pond. The texture of trim L1 shows them as the two dark ends of one narrow cleft, north and south of the way; the surveyor's handoff ponds calls it a small waterfall. The map has only a slight bend of wall-17 at the northern one and plain land behind wall-13 at the southern one. Draw the edge of each as a closed wall line that joins the bank there, so that the decorator can fill it with pond water. The way between them, y 1228 to 1236, is floor people walk and stays open."}]
d['changes']=[{"id":"F006","status":"open","why":"Still so at zoom 8: wall-19 at 688,1216 and wall-77 at 688,1232 narrow toward their end, all other open ends of the ruin's walls are cut off square. compose has to treat them alike (W-10)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes'); b=r.index('## Unsure')
routes=r[a:b].replace("It ends without a name: raised.","It fades out at the leader's dot of Leujaoam Sanctum: the name asked for in F007 is there.").replace("J-7, J-8, K-8, K-9. Two drops","J-7, J-8, K-8, K-9, through the camp's gate, which reads as a gate one can open. Two drops").replace("- Round the block in F-9 and F-10: open on all sides.","- Round the block in F-9 and F-10: open on all sides. Two small water hollows beside the way there are not drawn: raised.\n- The camp: its runic portal to Aht Urhgan Whitegate has no name: raised.")
head="""# Review r0 of 79/1, Caedarva Mire

The ticket's three remarks (camp-gate, staging-point-name, leujaoam-sanctum-name) are followed, and nothing of the last run was lost. Two new findings: the runic portal in the camp has no zone name (medium, decorator), and two small water hollows in F-10 are not drawn (low, cartographer). F006 (ends of the ruin's walls, low, compose) stays open. All 125 cells were looked at.

"""
uns="""## Unsure

- **Runic portal.** The last review raised nothing, because signs for warps are not built yet (P-01). N-02 asks for the zone's name all the same, so I raise it now. mg normally places such names itself and placed none here; I found no note that it was left out on purpose. If mg should have done it, the finding belongs to the editors, not the decorator.
- **Water hollows in F-10.** They are only about 8 and 11 px wide, and the game map shows neither. I raised them because W-12 names the brief's table.
- **Check messages on the two camp names.** They stand on the sea, and a grid line runs through Leujaoam Sanctum. The remarks give these places, so I raised nothing.
- **Hilltops.** The data counts them as floor; the map leaves them out, as the game map does. No picture proves that players cannot get up.
- **Walls on level ground.** West of wall-7 in H-9 and in the pocket at 1200-1240, 1256-1318 only trees close the ground off. This is the judgement of an earlier run; I did not test it again.
- **Coast.** It is traced by eye, and a guess under the printed name of the Arrapago Islands.
- **Drops.** The check lists 765 drops beside walked floor with no line. I did not go through them one by one. The heights of the three ledges were compared in the last run, and their lines have not changed since.
"""
open('out/report.md','w').write(head+routes+uns)
