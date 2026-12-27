import json
nf=[{"op":"notfloor","box":[186,222,248,273],"h":[-6.2,10],"why":"west court: tops of the court wall and the closed stilt houses, 7 yalm or more over the terraces, no way up"},
{"op":"notfloor","box":[261.5,222,312,290],"h":[-6.2,10],"why":"east court: tops of the court wall, the closed stilt houses and the hilltop in the middle, no way up"},
{"op":"notfloor","names":["_komo_hang3","_ie2_base","rogoku_base_h"],"why":"skin canopies on a pole, stall awnings and the tops of two jar cages"}]
base=[{"op":"cut","above":4,"why":"tree crowns, cave roofs and the stilt houses over the floor"},
{"op":"drop","names":["_komo_hang3","_ie2_base"],"why":"skin canopies and stall awnings over the ground of the courts"}]
br=["0:985","0:911","0:715","0:740","0:741","0:742","0:743","0:744","0:745","0:746","0:747","0:773","0:774","0:775","0:776","0:777","0:778","0:779","0:780"]
low=[{"source":"main","box":b,"h":[-20,-10.6]} for b in ([277.8,245.8,287.4,258.2],[287.7,249,289.9,259.8],[191.6,261.8,194.9,265.2])]
import re
for l in open('scratch/meshes.txt'):
    m=re.match(r'(0:\d+) \| hasi2_coi1[ab] .*\| \[([^\]]+)\]',l)
    if m:
        a,b,c,d=map(float,m[2].split(','))
        s={"source":"main","box":[round(a-.2,1),round(b-.2,1),round(c+.2,1),round(d+.2,1)],"h":[-20,-10.2]}
        if not any(abs(x["box"][0]-s["box"][0])<.5 and abs(x["box"][1]-s["box"][1])<.5 for x in low): low.append(s)
t={"format":"remapster-trim/2","trims":[
{"name":"camp","why":"the whole map with its bridges: two open courts and the caves round them","target":[{"source":"main"}],"exclude":low,"ops":base+nf},
{"name":"under-bridges","why":"the same map without its bridges: the ground below them","target":low,"ops":base+[
 {"op":"drop","ids":br,"why":"the plank bridges, the platform in the east court and the trunks over the gaps between the terraces"},
 {"op":"drop","box":[277.8,245.8,290,260],"h":[-14.6,-3],"why":"rails, posts and hangings of the bridges in the east court"}]+nf}]}
json.dump(t,open('out/trim.json','w'),indent=1)
u=t["trims"][1]
u["target"]=[{"source":"main"}]
u["exclude"]=[{"source":"main","box":s["box"],"h":[s["h"][1],-7]} for s in low]
u["ops"][3]={"op":"drop","names":["hasi3_tesuri1","_hasi3_ha","_hasi3_kazari","hasi1_tesuri","hasi1_hasira","_hasi1_kazari1","_hasi1_kazari2"],"why":"rails, posts and hangings of the bridges in the east court"}
json.dump(t,open('out/trim.json','w'),indent=1)
