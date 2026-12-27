import json
under=[[277.2,230,282.8,234],[277.2,262,282.8,266],[246,213.2,250,218.8],[246,277.2,250,282.8]]
ex=[{"source":"main","level":0,"box":b,"h":[23.5,29]} for b in under]
L1=lambda b,h:{"source":"main","level":1,"box":b,"h":h}
L0=lambda b,h:{"source":"main","level":0,"box":b,"h":h}
W=[210,246,222,250]; B1=[233,246,237.5,250]; B2=[242.5,246,247,250]
cut={"op":"cut","above":3,"why":"ceilings and roofs over the halls and ways"}
nf=[{"op":"notfloor","box":[222.2,185,294,312],"h":[26,60],"why":"tops of wall mouldings, arches, capitals and roofs: every floor people walk on here lies at 25.6 yalm or lower"},
    {"op":"notfloor","box":[209.5,245.5,222.5,250.5],"h":[32.8,33.3],"why":"upper side of the ceiling of the way to the Keep, shut in between it and the west hall's floor"}]
low={"name":"halls","why":"the halls and ways of level 0, with every way that runs under another open: the way to the Keep under the west hall, the low walk of the middle room under its two bridges, and the four underpasses of the ring",
 "target":[{"source":"main","level":0}],"exclude":ex,"ops":[cut]+nf}
up={"name":"crossings","why":"the same halls with what crosses over: the west hall over the way to the Keep, the two bridges into the middle room, and the raised middle of the ring over its underpasses",
 "target":[{"source":"main","level":0},L1([210,245,222,251],[37.5,44]),L1(B1,[23.8,24.6]),L1(B2,[23.8,24.6])],
 "exclude":[L0(W,[23,25]),L0(B1,[19,22.5]),L0(B2,[19,22.5]),L1([213,246,219,250],[37.5,38.4])]+[L0(b,[19,22.5]) for b in under],
 "ops":[cut]}
wu={"name":"west-underpass","why":"the underpass of the west hall, on its own floor at 38: it lies over the way to the Keep and under the hall's raised middle",
 "target":[L1([210,245.5,222,250.5],[37.5,38.5])],
 "ops":[{"op":"cut","above":3,"why":"the raised middle of the west hall over its underpass, and the ceiling"}]}
json.dump({"format":"remapster-trim/2","trims":[low,up,wu]},open('out/trim.json','w'),indent=1)
W4="ledge of the wall, 4 yalm above the walk at its foot and with no way up"
def n(b,h,w=W4): return {"op":"notfloor","box":b,"h":h,"why":w}
T=[23.3,26]
hi="tops of wall mouldings, arches and capitals: the floor here lies at 25.6 yalm or lower"
extra=[n([209.5,193.5,222.2,222],[26.5,60],hi),n([209.5,274,222.2,303],[26.5,60],hi),
 n([209.5,222,222.2,274],[43.9,60],"arches and ceiling of the west hall: its floor ends at 43.6 yalm"),
 n([165,245,190,251],[49.4,60],"arches over the way to the Keep, 9 yalm above its floor"),
 n([210,193.5,238,195],T),n([258,193.5,286,195],T),n([210,301,238,302.2],T),n([258,301,286,302.2],T),
 n([210,193.5,211,222],T),n([210,272,211,302.2],T),
 n([285,193.5,286,245],T),n([285,251,286,302.2],T),
 n([237.2,194,238,211.5],T),n([258,194,258.8,211.5],T),n([237.2,285,238,302.2],T),n([258,285,258.8,302.2],T),
 n([237,210.6,259,211.5],T),n([237,284.9,259,285.8],T),
 n([222,221,275,222.6],T),n([222,273.3,275,275],T),
 n([274.2,221,275,245],T),n([274.2,251,275,275],T),
 n([260.5,222.6,267.5,229.2],[21.5,26],"wall foot and ledges of the small side room: its floor lies at 20"),
 n([260.5,266.8,267.5,273.3],[21.5,26],"wall foot and ledges of the small side room: its floor lies at 20")]
low["ops"]+=extra
json.dump({"format":"remapster-trim/2","trims":[low,up,wu]},open('out/trim.json','w'),indent=1)
import copy
M=[213,246,219,250]
wu={"name":"west-underpass","why":"the same halls with the west hall's underpass open: its floor at 38 lies over the way to the Keep and under the hall's raised middle",
 "target":copy.deepcopy(up["target"]),
 "exclude":[e for e in copy.deepcopy(up["exclude"]) if e.get("level")!=1]+[L1([210,246,222,250],[41,47])],
 "ops":[cut]}
json.dump({"format":"remapster-trim/2","trims":[low,up,wu]},open('out/trim.json','w'),indent=1)
lo=copy.deepcopy(low);lo["ops"]=lo["ops"][:3]
json.dump({"format":"remapster-trim/2","trims":[lo,up,wu]},open('scratch/t5.json','w'),indent=1)
def c(b,h,w): return {"op":"cut","box":b,"h":h,"why":w}
low["ops"][1:1]=[c([209.8,246.2,222.2,249.8],28,"west hall and tunnel ceiling over the way to the Keep, right up to its walls"),
 c([233.2,246,236.9,250.2],22.6,"west bridge into the middle room, over the low walk"),
 c([243.2,246,246.8,250.2],22.6,"east bridge into the middle room, over the low walk")]
json.dump({"format":"remapster-trim/2","trims":[low,up,wu]},open('out/trim.json','w'),indent=1)
up["target"][1:]=[{"source":"main","level":k,"box":b,"h":h} for k in(1,2) for b,h in(([209.5,222,222.2,274],[36,43.9]),([213,196,283,301],[23.3,26]))]
wu["target"]=copy.deepcopy(up["target"])
low["ops"][0]=up["ops"][0]=wu["ops"][0]=cut
json.dump({"format":"remapster-trim/2","trims":[low,up,wu]},open('out/trim.json','w'),indent=1)
