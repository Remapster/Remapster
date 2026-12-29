import json
# name, ground height, axis, outer end of stairs, direction towards the tower, centre line
T=[("the west plateau's tower",100,'v',220,1,188),("the north tower",20,'v',220,1,276),
("the middle tower",60,'v',260,1,252),("the east tower",0,'u',300,1,260),
("the south-west tower",40,'u',212,1,300),("the south tower",0,'v',332,-1,268)]
def box(ax,e,d,c,a,b,w):
    p,q=sorted((round(e+d*a,2),round(e+d*b,2)))
    return [p,c-w,q,c+w] if ax=='u' else [c-w,p,c+w,q]
sel=[];ops=[]
for n,g,ax,e,d,c in T:
    sel.append({"source":"main","box":box(ax,e,d,c,0,6,1),"h":[g-11.2,g-3.5]})
    sel.append({"source":"main","box":box(ax,e,d,c,5.8,11.2,2.15),"h":[g-5,g+0.35]})
    ops.append({"op":"cut","above":3,"box":box(ax,e,d,c,0,5.9,1),"why":f"the snow and the vault over the stairs of {n} (snow at {g} yalms)"})
    ops.append({"op":"cut","above":3,"box":box(ax,e,d,c,5.9,11.2,2.15),"why":f"the shell of {n}, over the round room inside"})
field={"name":"field","why":"the snow fields and terraces, the way north-west to Xarcabard [S] and the tunnel south to Batallia Downs [S]; the six towers stand",
"target":[{"source":"main"}],"exclude":sel,
"ops":[
{"op":"cut","above":4,"box":[265.8,354.5,269.9,368.1],"why":"the cliff over the tunnel to Batallia Downs [S]"},
{"op":"cut","above":4,"box":[258,368.1,270,397.2],"why":"the roof of the same tunnel beyond the cliff"},
{"op":"drop","names":["_gar_w13_h","_gar_w14_h"],"why":"the crowns of the snowy conifers, which hide the snow people walk on"}]}
st={"name":"stairs","why":"inside the six towers: from the entrance down the stairs under the snow to a door","target":sel,"ops":ops}
json.dump({"format":"remapster-trim/2","trims":[field,st]},open("out/trim.json","w"),indent=1)
json.dump({"format":"remapster-trim/2","trims":[field,st]},open("out/trim.json","w"),indent=1)
