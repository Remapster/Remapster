import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ramp and platform in the central shaft are now floor, the eleven rings are open to their ramps, and the ramps in the hexagons have side lines. Nothing else changed, and no new fault came with it. The tone of the three storeys stays nearly even, because mapgen allows no narrower scale."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"wall-148 runs along both sides of the ramp and round the platform; both are light floor, joined to the ring room at the south rim, as in the walkable data."},
{"id":"F002","status":"fixed","why":"All eleven rings show the floor's colour inside and are open where their ramp comes up; the legs are kept."},
{"id":"F003","status":"accepted","why":"ledge-125 to ledge-144 stand along the ramps in all ten hexagons where the drop is highest. They end about 5 px short; what is left without a line is about 1.6 yalms high and 1.6 long at each side. At full length compose would shut the way to the floor beside the ramp, so the shorter line is better."},
{"id":"F004","status":"accepted","why":"The cartographer cannot do it: mg tone keeps at least 120 yalms from lowest to highest, so -6, 0 and 6 have no effect. The style guide has a map with little height hardly change colour, and the ledges show the storeys. A narrower scale is for the editors."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
