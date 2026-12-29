import json
a=json.load(open('out/trim.json')); o=a['trims'][0]['ops']
o=[x for x in o if 'bend' not in x['why']]
S=[([271,308,274.6,314.4],[-25,-15],"foot"),([274.6,308,281.6,314.4],[-22.4,-13],"middle"),([274.6,304,281.6,308],[-19.2,-13],"top")]
T={"south":(lambda X,Y:(X,Y),0),"west":(lambda X,Y:(244.8+314.2-Y,256.1+X-271.1),0),"south-west":(lambda X,Y:(526-X,Y-16),10)}
for n,(f,d) in T.items():
    for b,h,p in S:
        x0,y0=f(b[0],b[1]);x1,y1=f(b[2],b[3])
        o.append({"op":"notfloor","box":[round(v,1) for v in (min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))],"h":[round(h[0]+d,1),round(h[1]+d,1)],
          "why":f"{n} bend, a ramp, {p} of it: outer top of the roof, 2 yalms and more over the ramp; counted as floor, it kept pieces of roof over the way"})
a['trims'][0]['ops']=o; json.dump(a,open('out/trim.json','w'),indent=1)
