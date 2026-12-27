import json
g=json.load(open('walkable.geojson'))
C={(133,197):-8,(165,220):-8,(220,216):-40,(276,212):-60,(281,231):-36,(324,188):-96,(317,219):-24,(353,224):-56,(363,205):-48,(407,236):-28,(412,285):16,(124,252):-8,(168,252):12,(200,264):24,(100,292):24,(110,328):36}
def bb(f):
    xs=[];ys=[]
    def w(c):
        if isinstance(c[0],(int,float)): xs.append(c[0]);ys.append(c[1])
        else:
            for d in c:w(d)
    w(f['geometry']['coordinates']); return min(xs),min(ys),max(xs),max(ys)
isl={k:None for k in C}
for f in g['features']:
    b=bb(f); c=((b[0]+b[2])/2,(b[1]+b[3])/2)
    if f['properties']['level']!=0 or b[2]-b[0]<10: continue
    k=min(C,key=lambda k:(k[0]-c[0])**2+(k[1]-c[1])**2)
    assert isl[k] is None; isl[k]=b; print(k,C[k],b,f['properties']['h'])
t=json.load(open('out/trim.json')); ops=t['trims'][0]['ops']
for k,h in C.items():
    b=isl[k]
    ops.append({"op":"notfloor","box":[round(b[0]-.5,1),round(b[1]-.5,1),round(b[2]+.5,1),round(b[3]+.5,1)],"h":[h-.2,h+.2],"why":f"a flat collision sheet at {h} yalm inside and around the island at {k[0]},{k[1]}: nothing is drawn on it"})
json.dump(t,open('scratch/try-plates.json','w'),indent=1)
