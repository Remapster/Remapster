import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The 16 ledges asked for in F001 are drawn in both big chambers. They stand on the drops of the height map, join the walls and leave every way open. The rest of the map is unchanged, and there is no new finding."
d['changes']=[{"id":"F001","status":"fixed","why":"ledge-1 to ledge-16 stand where the ground falls from the shelf (about 0) to the chamber floor (about -4), checked with height profiles across each. They are open where the front eases into a slope, as at the tunnels. The short piece at (826, 1236) without a line lies 5 to 7 px from the wall, too narrow to show. Map 5 is not in this folder, so the match with its ledges is not checked."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d['coverage']),d['new'])
