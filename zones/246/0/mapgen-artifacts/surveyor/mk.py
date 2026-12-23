import json
X=[(0,0),(51.2,0)]
ships=[]
def nf(box,h,why): return {"op":"notfloor","box":box,"h":h,"why":why}
ops=[]
for n in "NS":
    for dx,_ in X:
        d=dx
        x0=round(224.6+d,1); x1=round(273+d,1)
        if n=="N":
            y=[131,205]; ship=[237+d,141,263+d,166.5]; aw=[229.5+d,158.5,236.5+d,166.5]
            name="north-"+("west" if d==0 else "east")
        else:
            y=[307,381]; ship=[235+d-.2,345.5,261+d-.2,370]; aw=[261.2+d,345.5,268+d,353.5]
            name="south-"+("west" if d==0 else "east")
        ship=[round(v,1) for v in ship]; aw=[round(v,1) for v in aw]
        ops.append(nf([x0,y[0],x1,y[1]],[-5.5,-1.2],f"{name} dock: top of the brick wall behind the quay and roof of the corridor, 8 yalms over the quay, no way up"))
        ops.append(nf(aw,[-8.2,-4.3],f"{name} dock: the awning over the gangway"))
        ships.append({"op":"scenery","box":ship,"h":[-13,-2],"why":f"{name} dock: the docked airship's cabin and deck, a vehicle (note airship-decks)"})
t={"format":"remapster-trim/1","layers":[
{"name":"bridge","why":"Harbor Bridge at street height, with the tower at its west end and the ways to Qufim Island, Lower Jeuno and the Residential Area",
 "target":[{"source":"main","box":[130,120,224,300]},{"source":"main","box":[224,240,400,275],"h":[-1,8]}],
 "ops":[{"op":"cut","above":3,"why":"roofs, vaults, gates and towers over the streets"}]},
{"name":"port","why":"the storey under the bridge: stairs, Air Travel Agency halls, terminal rooms, shops and the four docks",
 "target":[{"source":"main","box":[224,120,330,400],"h":[-13,-1]},{"source":"sub"}],
 "ops":[{"op":"cut","above":3,"why":"the bridge deck over the storey below, the roofs of the halls and terminal rooms, the canopies of the docks"}]+ops+ships}]}
json.dump(t,open('out/trim.json','w'),indent=1)
