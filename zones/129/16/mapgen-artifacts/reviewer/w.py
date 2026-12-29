import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The cave follows the data and keeps the composition of the game map: hall, north way, northeast way, four chasms. Walls join, both passages are open at their doors, and nothing is missing. One fault: the ledge at the small hollow in the northeast way reads as a stray hook."
c=d['coverage']
c['H-9']="south wall and the south chasm follow the data; ledge-t1a1d7 stands on the real 4 yalm drop to the shelf; wall-3 is a closed pit"
c['I-9']="wall-4 closes the southeast chasm as a pit where it narrows; walls meet it on both sides, clean"
d['new']=[{"role":"cartographer","cell":"I-8/a2","box":[1108,1002,1123,1020],"ids":["ledge-5"],
"severity":"medium","category":"readability","title":"ledge-5 reads as a stray hook, not as the edge of a hollow",
"text":"ledge-5 starts in the blot at the wall (1114,1005), runs down to 1118,1018 and stops in the open at 1111,1010. On the finished map this is a loose hook in the middle of the way, and lint lists its free end. Nobody can see a hollow in it. The height map shows a hollow about 4 yalm deep, with its rim near 1110,1007, 1112,1005, 1117,1006, 1120,1015 and 1118,1018. Its northwest side, left open now, is steep too: from 0.5 to about -4 yalm between 1109,1007 and 1113,1009, some 2 to 3 yalm across. Right would be one small closed natural outline along that rim, free of wall-t54e68 where there is room, so that it reads as a hollow with floor on both sides of it. A closed outline of up to 16 px is drawn thinner (W-01), so the inside stays visible. Keep the floor in it, and add no pit or hole mark: nothing goes on below. If reach then lists the inside as an island, a handoff marked as meant settles it."}]
json.dump(d,open(p,'w'),indent=1)
