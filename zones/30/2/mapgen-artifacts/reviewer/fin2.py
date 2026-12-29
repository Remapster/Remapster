import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("F001 to F004 are put right: the pale cliff lines run on as in the heights and on the game map, the knoll is drawn like its neighbour, and wall-15 and wall-16 share one line. "
 "One fault the last review missed is left: the mound on the island at F-10 has floor on it. Small dark dots show where pale lines meet.")
d['new']=[x for x in d['new'] if x['role']=='compose']+[{"role":"cartographer","cell":"F-10/b2","box":[709,1252,795,1309],"ids":["floor-6"],"severity":"medium","category":"wrong",
 "title":"The mound on the island at F-10 is filled as floor",
 "text":"Inside wall-25 the finished map has the same floor colour (#eac883) as the island round it, so the mound reads as a place to walk on. Nobody gets up there: a step of 3 to 6 yalm runs along its foot where I measured it (north, east and south), the handoff mound-f10 says so too, and the game map leaves the oval unfilled. floor-6 has the oval as a second closed part, but both parts run in the same direction, so it is filled and not cut out. In floor-5 the part round pit-k9 runs the other way, and there it works. Right would be: turn round the order of the points of the second part of floor-6, so that the mound shows bare paper inside wall-25. The wall stays as it is. It was so in review r0 already, which passed it by mistake."}]
d['coverage']['F-10']="the island and wall-25 are right, but the mound inside wall-25 is filled as floor: finding"
d['coverage']['K-11']="wall-27 and the south of wall-34 unchanged, clean"
d['coverage']['L-10']="islands K-10 and L-10 unchanged, clean"
d['coverage']['L-11']="wall-34 and the west side of wall-31 unchanged, clean"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
