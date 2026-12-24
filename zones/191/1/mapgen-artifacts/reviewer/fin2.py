import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['M-14']="nothing drawn, right: only the lower half of the game map's compass is here (P-01), no floor in the data"
d['summary']="The three one-way arrows at the drops with a geyser are gone, as geyser-ways asks, and the two at the drops without one stay. Walls join, ways, exits and passages are open, and pools and labels are right. Only the low finding for compose is left: the arrows' light border pales the lines beside them."
d['remarks']={"decorator:geyser-ways":"followed: one-way.north-east, one-way.middle and one-way.east are gone from ledge-1, ledge-2 and ledge-3; one-way.west and one-way.south-west still cross ledge-4 and ledge-5"}
d['changes']=[{"id":"F003","status":"open","why":"Not changed at the two arrows that are left: at E-10/b3 the border pales ledge-4 and the wall north of the way, at F-12/d2 ledge-5 and the wall beside its north end. At J-3, H-9 and I-8 it is gone with the arrows, and ledge-1, ledge-2 and ledge-3 have their full strength again."}]
json.dump(d,open(p,'w'),indent=1)
