import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map matches the data and the game map: four halls, the sunken cross, the corridors and the west stairs are all there, the walls join and both passages are open. The only point is the missing one-way arrow at the ledges of the cross, where the present stencil is too large to fit."
c=d['coverage']
c["I-9"]="south-east hall closed, corridor open; the drops listed at (1149,1152) are a low rock heap and need no line"
c["H-8"]="four ledges round the sunken cross, all joined; corridor mouths open; the drops listed are teleporter stones and need no line; no one-way arrow, see the finding"
c["I-8"]="east corridor open and fading to 162/2; it is lighter than the aisle because the shadow of the ledges fades out there (H-06), no fault"
d['new']=[{"role":"compose","cell":"H-8/b3","box":[918,982,1066,1130],"ids":["ledge-1","ledge-2","ledge-3","ledge-4"],"severity":"low","category":"design","title":"No one-way arrow at the ledges of the cross: the stencil does not fit",
"text":"The four ledges are drops of about 4 yalms from the raised quarters (52) to the aisles (48), and E-09 asks for a red arrow at such a drop. The decorator left it out, and I agree for now: the stencil rm-one-way is 112 px long, its part past the edge is about 60 px, and the aisles are 24 px wide, so the head would lie across the opposite ledge. The ledge lines and the shadow show the drop, not that it is one way. For the editors: a smaller arrow for narrow places, or a word that such ledges go without one. Also in: G-8, G-9, H-9."}]
json.dump(d,open(p,'w'),indent=1)
