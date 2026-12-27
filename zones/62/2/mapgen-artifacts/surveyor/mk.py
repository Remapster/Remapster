import json,sys
ABOVE=float(sys.argv[1])
def nf(b,h,w): return {"op":"notfloor","box":b,"h":h,"why":w}
S="rock shelves on the canyon wall, high over the walkway; no way leads to them"
P="the bed of the lava pools under the hall floor"
nots=[{"op":"notfloor","names":["mag_camid"],"why":"the lava: one flat sheet per 16 by 16 square, running on under the rock and past the cave walls, below steep banks; the floor is the rock above it"},
nf([176,229.3,189,290],[3,60],S),nf([184,214.3,189,229.3],[10,60],S),nf([176,188,189,195.9],[3,60],S),
nf([238,243,340,248],[3,60],S),nf([238,251.5,299,256],[3,60],S),nf([309,251.5,340,256],[3,60],S),
*[nf(b,h,"the top edge of an arch over the tunnel, a strip under 1 yalm wide; the floor is below it") for b,h in [([303,181,304.3,187],[-1,1]),([197.3,207.4,202.7,208.4],[36,37]),([159.6,197.3,160.6,202.7],[36,37]),([143.6,293.3,144.6,298.7],[6,7])]],
nf([192,208,224,256],[-4.2,-2.2],P),nf([272,208,288,240],[-14.2,-12.1],P),nf([240,272,256,304],[-14.2,-12.1],P)]
cut={"op":"cut","above":ABOVE,"why":"cave roofs and ceilings over the floor"}
t={"format":"remapster-trim/2","trims":[
{"name":"main","why":"the whole map, with the upper way where two lie one over the other","target":[{"source":"main"}],
 "exclude":[],"ops":[cut]+nots},
{"name":"lower","why":"the ways that run under others: the low tunnel in J-9, the walkway under the upper ledges in F-6 and F-7, the hall under the high tunnel in G-7, the shelf under the sloping bridge in I-8",
 "target":[{"source":"main","box":[300,256,326,290],"h":[-15,3]},{"source":"main","box":[173,190,193,236],"h":[-7,3.5]},{"source":"main","box":[200,212,232,226],"h":[-2.2,5]},{"source":"main","box":[296,250,316,256.5],"h":[-15,-6]}],
 "ops":[dict(cut,why="roofs, and the upper way, over the lower one")]}]}
t["trims"][0]["exclude"]=[{"source":"main","box":b,"h":h} for b,h in [([303,261.4,320,288],[-15,3.5]),([173,190,180.6,231],[-7,3.5]),([184.6,190,188.6,214.6],[-7,3.5]),([200,212,232,221],[-2.2,5]),([299,251.5,309,255],[-15,3])]]
if not t["trims"][0]["exclude"]: del t["trims"][0]["exclude"]
json.dump(t,open('out/trim.json','w'),indent=1)
