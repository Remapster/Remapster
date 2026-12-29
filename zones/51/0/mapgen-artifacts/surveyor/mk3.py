import json,re
d=json.load(open('out/trim.json'))
t=open('scratch/names.txt').read().split()
plants=sorted(n for n in t if n.startswith('_') and not re.match(r'_kan_|_boss|_totem|_nazo|_hachi',n))
far=sorted(n for n in t if re.match(r'en_goz|gs_|kazan',n))
L,T=d['trims']
sea=L['ops'][0]
L['ops']=[sea,{"op":"drop","names":plants,"why":"trees, bushes, ferns and grass: they stand on the ground everywhere and their low leaves hide it"},
{"op":"drop","names":far,"why":"far scenery nobody reaches: the volcano over the sea, hills behind the edges and the city far in the east; a cut leaves only slivers of it"},
{"op":"cut","above":3,"why":"cliff tops, ruin arches and tower tops over the ground"}]
T['ops']=[{"op":"drop","box":[0,0,512,512],"h":[-60,200],"why":"everything but the tunnels: the ground beside them is the land trim's"},
{"op":"keep","names":["goz_tnl_ana1","goz_tnl_ana3","goz_jisp_ana1"],"why":"the tunnels and the hollows they start in"},
{"op":"cut","above":3,"why":"the tunnel ceilings"}]
json.dump(d,open('out/trim.json','w'),indent=1)
