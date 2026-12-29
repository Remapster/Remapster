import json
d=json.load(open('walkable.geojson'))
rings=d['features'][0]['geometry']['coordinates']
R=[tuple(p) for p in rings[0]][:-1]
niche=[(977,1040),(943,1072),(1135,1040),(1169,1072),(1232,1104)]
R=[p for p in R if min((p[0]-a)**2+(p[1]-b)**2 for a,b in niche)>=20]
def rdp(P,t):
    if len(P)<3: return P
    (ax,ay),(bx,by)=P[0],P[-1]; L=((bx-ax)**2+(by-ay)**2)**.5 or 1
    ds=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L for x,y in P]
    i=max(range(len(P)),key=lambda k:ds[k])
    return [P[0],P[-1]] if ds[i]<=t else rdp(P[:i+1],t)[:-1]+rdp(P[i:],t)
def near(x,y): return min(range(len(R)),key=lambda i:(R[i][0]-x)**2+(R[i][1]-y)**2)
runs=[('wall-tfcea4',(768,1253.6),(1242.4,1152),(768,1254),(1242,1152)),
 ('wall-td77c0',(1253.4,1152),(1088,922.4),(1254,1152),(1088,922)),
 ('wall-t02a41',(1088,933.6),(896,986.4),(1088,934),(896,986)),
 ('wall-te65b9',(896,997.4),(768,1114.4),(896,998),(768,1114)),
 ('wall-tebc20',(768,1125.6),(768,1242.4),(768,1126),(768,1242))]
n=len(R); W=[]
for id,a,b,A,B in runs:
    i,j=near(*a),near(*b); P=[R[(i+k)%n] for k in range((j-i)%n+1)]
    P=[A]+[(round(x),round(y)) for x,y in rdp(P,1.6)[1:-1]]+[B]
    Q=[P[0]]
    for p in P[1:]:
        if p!=Q[-1]: Q.append(p)
    W.append((id,Q))
def path(P,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in P)+(' Z' if z else '')
hole=[(989,922),(994,922),(997,924),(998,929),(997,933),(993,935),(988,932),(987,926)]
pil=[[(845,1135),(850,1134),(854,1135),(854,1140),(850,1143),(845,1141)],
 [(907,1165),(913,1165),(914,1169),(912,1175),(907,1174),(906,1170)],
 [(815,1194),(820,1193),(823,1198),(821,1203),(815,1203),(814,1198)],
 [(877,1194),(882,1194),(884,1198),(882,1202),(877,1201),(876,1198)],
 [(874,1227),(878,1225),(883,1228),(883,1233),(878,1235),(873,1232)]]
led=dict(
 north=[[(838,1118),(846,1116),(850,1118),(856,1123)],[(878,1117),(869,1117),(864,1121)]],
 south=[[(887,1251),(879,1251),(872,1245)],[(853,1253),(858,1251),(862,1248)]],
 east=[[(932,1162),(931,1168),(925,1176)],[(933,1195),(932,1190),(929,1186)]],
 west=[[(798,1209),(798,1204),(797,1199),(803,1191)],[(795,1173),(797,1178),(800,1182)]])
floor=path([p for _,w in W for p in w],True)
o=[]
def el(id,layer,cls,dd,x=''): return f'<path id="{id}" class="{cls}" data-layer="{layer}" {x}d="{dd}"/>'
F='rm-f-floor_field'
o+=['<g id="tunnels" data-name="Tunnels">',
 el('floor-1','floor-L0',F,floor+' '+path(hole,True)+' '+' '.join(path(p,True) for p in pil),'fill-rule="evenodd" ')]
for i,b in enumerate([[(768,1114),(768,1126),(730,1126),(730,1114)],[(768,1242),(768,1254),(730,1254),(730,1242)],
  [(896,986),(896,998),(858,998),(858,986)],[(1242,1152),(1254,1152),(1254,1190),(1242,1190)],[(1088,922),(1088,934),(1050,934),(1050,922)]],1):
    o.append(el(f'floor-{i+1}','context',F,path(b,True),'data-covered="no" '))
o+=[el(i,'walls','rm-s-wall',path(w)) for i,w in W]+['</g>','<g id="north-room" data-name="North room">',
 el('wall-t3ea95','walls','rm-s-wall',path(hole,True),'data-hole="1" '),'</g>','<g id="west-hall" data-name="West hall">']
o+=[el(f'wall-{i}','walls','rm-s-wall',path(p,True)) for i,p in enumerate(pil,1)]
k=1
for s in led.values():
    for l in s: o.append(el(f'ledge-{k}','walls','rm-s-wall',path(l))); k+=1
o+=['</g>']
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(o)+'\n</svg>'))
print([len(w) for _,w in W])
