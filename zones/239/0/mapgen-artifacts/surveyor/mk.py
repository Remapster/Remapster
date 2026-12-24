import json
ground=["wi_ro_fl","wi_ro_wo1","wi_my0","wi_z_jmp","wi_ha_fl38","wi_ha_fl39"]
import subprocess
ids=[]
for n in ground:
    r=subprocess.run(["./mg","extract","meshes","239","--name","^"+n,"--ids"],capture_output=True,text=True).stdout
    l=json.loads(r[r.index("["):]); print(n,len(l),l); ids+=l
tree={"op":"drop","ids":["0:1012","0:813","0:814","0:815","0:940","0:809"],"why":"tree crowns and a loose house part west of the residential square that the cut leaves standing"}
base={"op":"cut","above":3,"why":"the great tree of Heavens Tower, tree crowns and roofs nobody walks on"}
street={"name":"street","why":"the isles, bridges, the ring round Heavens Tower and the manors' roof terraces",
 "target":[{"source":"main"},{"source":"sa406"}],
 "exclude":[{"source":"main","box":[237.4,96.6,261.8,124.7],"h":[-1.5,8.2]}],
 "ops":[base,{"op":"keep","ids":ids,"why":"the bare ground: hills by the south shore and the islets, which the cut would open"},tree]}
rooms=[("Koru-Moru",[155,209,177,231],[9.3,13]),("Yoran-Oran",[162,148,184,169],[16.8,20.5]),("House of the Hero",[225,88,244,112],[16.8,20.5]),("Zonpa-Zippa",[330,148,352,168],[11.8,15.5]),("Shantotto",[340,220,364,239],[6.8,10.5])]
inside={"name":"inside","why":"the rooms of the manors and the passage to Toraimarai Canal under the Hero's isle",
 "target":[{"source":"main"},{"source":"sub"}],
 "exclude":[{"source":"main","box":b,"h":h} for _,b,h in rooms]+[{"source":"main","box":[237.4,96.6,261.8,124.7],"h":[8.3,15]}],
 "ops":[dict(base,why=base["why"]+", with the manors' roof terraces and the hill over the passage"),
  {"op":"keep","ids":[i for i in ids if i not in("0:56","0:57")],"why":"the bare ground, as in street; not the hill over the passage"},tree]}
json.dump({"format":"remapster-trim/2","trims":[street,inside]},open("out/trim.json","w"),indent=1)
