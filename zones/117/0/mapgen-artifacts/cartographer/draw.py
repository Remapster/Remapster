import json,re
from shapely.geometry import shape,Polygon,LineString,Point,box
from shapely.ops import unary_union,substring
W=open('walls.svg').read(); T={}
for m in re.finditer(r'<path id="(wall-\w+)"[^>]*? d="([^"]+)"',W):
  p=[(float(x),float(y)) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
  if len(p)>1: T[m[1]]=LineString(p)
g=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
g=Polygon(g.exterior,[r for r in g.interiors if Polygon(r).area>1000 and not Polygon(r).contains(Point(1168,720))])
big=lambda x:max(x.geoms,key=lambda k:k.area) if x.geom_type!='Polygon' else x
parts=lambda x:[k for k in getattr(x,'geoms',[x]) if k.geom_type=='Polygon']
m=big(g.difference(box(1382.5,520,1450,602)).difference(box(600,660,664.5,712)))
m=big(m.buffer(2.5).buffer(-4).buffer(1.5))
op=m.buffer(-5.5).buffer(5.6)
n=0
for k in parts(m.difference(op)):
  t=sum(1 for q in parts(op) if q.distance(k)<.3); 
  L=max(k.bounds[2]-k.bounds[0],k.bounds[3]-k.bounds[1])
  if (t>=2 or L>14) and k.area>12:
    c=k.buffer(-1); c=c if c.area>4 else k
    m=m.union(c.buffer(4.2)); n+=1; print('widen',[round(v) for v in k.bounds],round(k.area),t)
m=m.union(Polygon([(1362,597),(1382,593),(1383,604),(1384,609),(1376,612)])).union(Polygon([(663,675),(673,680),(680,676),(668,668)]))
m=big(m).buffer(1).buffer(-2).buffer(1); m=big(m)
def simp(r,t=2.0):
  p=Polygon(r).simplify(t); o=[]
  for x,y in list(p.exterior.coords)[:-1]:
    q=(round(x),round(y))
    if not o or o[-1]!=q:o.append(q)
  o=o[:-1] if o[0]==o[-1] else o
  import math
  i=0
  while i<len(o):
    p,q,r=o[i-1],o[i],o[(i+1)%len(o)]
    u=(p[0]-q[0],p[1]-q[1]);v=(r[0]-q[0],r[1]-q[1]);a,b=math.hypot(*u),math.hypot(*v)
    if min(a,b)<13 and max(a,b)<16 and math.degrees(math.acos(max(-1,min(1,(u[0]*v[0]+u[1]*v[1])[path]))))<82: print('spike',q); o.pop(i)
    else: i+=1
  return o
ext=simp(m.exterior); holes=[simp(r) for r in m.interiors if Polygon(r).area>200]
P=Polygon(ext,holes); print(P.is_valid,len(ext),[len(h) for h in holes])
# exits: cut the ring with a polygon beyond each exit
beyond={'meriphataud-pass':box(780,340,900,430),'sarutabaruta-pass':box(940,1585,1040,1640),'buburimu-pass':box(1381,980,1450,1045)}
ends={'meriphataud-pass':Polygon([(798,340),(900,340),(900,442)]).buffer(0),'sarutabaruta-pass':box(940,1624,1040,1640),'buburimu-pass':Polygon([(1393,981),(1470,981),(1470,1058)])}
mouths=[box(1377,595,1390,604),box(655,674.5,673,692)]
allb=unary_union(list(beyond.values()))
floor=big(P.difference(allb))
def ip(q):
  o=[]
  for x,y in list(q)[:-1]:
    c=(round(x),round(y))
    if not o or o[-1]!=c:o.append(c)
  return o
D=lambda c,z=False:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in c)+(' Z' if z else '')
def area(x,y):
  if y>1180 : return 'sarutabaruta-pass' if y>1518 and x<1035 else 'ahropahgo-pass'
  if x<850 and y<560 or y<530 and x<930: return 'meriphataud-pass'
  if x>1240 and y>980: return 'buburimu-pass'
  if x>1285 and y<660: return 'shakrami-cove'
  if x<740 and y<745: return 'west-cove'
  if x<830 and y>960: return 'southwest-heights'
  return 'canyon'
A={k:[] for k in ('canyon','meriphataud-pass','west-cove','shakrami-cove','southwest-heights','buburimu-pass','ahropahgo-pass','sarutabaruta-pass')}
A['canyon'].append(f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join([D(ip(floor.exterior.coords),1)]+[D(ip(r.coords),1) for r in floor.interiors])}"/>')
nf=2
def fl(a,c,cls,layer):
  global nf
  A[a].append(f'<path id="floor-{nf}" class="{cls}" data-layer="{layer}" d="{D(c,1)}"/>'); nf+=1
for k,b in beyond.items(): fl(k,ip(big(P.intersection(b).difference(ends[k])).exterior.coords),'rm-f-floor_field','context')
# covered ways, sides hand set along the traced lines
NE=[(1382,593),(1389,587),(1394,581),(1407,576),(1413,577),(1420,575),(1424,568),(1428,561),(1427,553),(1422,544)]
SE=[(1383,604),(1391,595),(1397,588),(1408,584),(1421,586),(1426,582),(1430,576),(1435,573),(1437,560),(1435,545)]
i,j=4,4 # inside part ends at the exit (1413,580)
fl('shakrami-cove',NE[:i]+[(1413,577),(1413,585)]+SE[:j][::-1],'rm-f-paper','floor-L0')
fl('shakrami-cove',NE[i:]+SE[j:][::-1]+[(1413,585)],'rm-f-paper','context')
WN=[(663,675),(657,689),(651,693),(641,697),(634,697),(628,688),(620,689),(617,694),(625,703),(641,705),(655,701),(667,690),(673,680)]
fl('west-cove',WN,'rm-f-paper','floor-L0')
used=set(); W_=[]; nw=[1]
def wall(c,cand,cls='rm-s-wall',a=None):
  """split a line at the borders between the traced lines along it"""
  ln=LineString(c); pos=[ln.project(Point(p)) for p in c]
  lab=[]
  for s,t in zip(c,c[1:]):
    mid=LineString([s,t]); best=None
    for k in cand:
      l=T[k]; q=[l.distance(mid.interpolate(f,normalized=True)) for f in (.2,.5,.8)]
      sc=sum(q)/3
      if sc<4.5 and l.length>12 and (best is None or sc<best[0]): best=(sc,k)
    lab.append(best[1] if best else None)
  # smooth: unlabelled runs join the previous; keep one run per id
  runs=[]
  for q,k in enumerate(lab):
    if runs and (k is None or runs[-1][0]==k or (k in used|{r[0] for r in runs})): runs[-1][2]=q+1
    elif runs and runs[-1][0] is None: runs[-1][0]=k; runs[-1][2]=q+1
    else: runs.append([k if k not in used else None,q,q+1])
  # tiny runs are merged into the one before
  r2=[]
  for r in runs:
    if r2 and LineString(c[r[1]:r[2]+1]).length<60: r2[-1][2]=r[2]
    else: r2.append(r)
  for k,s,t in r2:
    pts=c[s:t+1]
    if k is None: k=f'wall-{nw[0]}'; nw[0]+=1
    else: used.add(k)
    mx=LineString(pts).interpolate(.5,normalized=True)
    A[a or area(mx.x,mx.y)].append(f'<path id="{k}" class="{cls}" data-layer="walls" d="{D(pts)}"/>')
cands=[k for k in T]
def openring(c):
  """the ring without its parts past exits and at the mouths"""
  r=LineString(c+[c[0]]).difference(unary_union([allb]+mouths))
  from shapely.ops import linemerge
  r=linemerge(r) if r.geom_type!='LineString' else r
  for q in getattr(r,'geoms',[r]):
    o=[]
    for x,y in q.coords:
      v=(round(x),round(y))
      if not o or o[-1]!=v:o.append(v)
    if len(o)>1: yield o
snap={}
for o in openring(ext):
  for e in (0,-1):
    for tgt in sorted([(1382,593),(1383,604),(663,675),(673,680)],key=lambda t:Point(o[e]).distance(Point(t)))[:1]:
      if Point(o[e]).distance(Point(tgt))<9: print('mouth',o[e],'->',tgt); o[e]=tgt
  print('line',o[0],o[-1],len(o)); wall(o,cands)
for h in holes: wall(h+[h[0]],cands)
def det(a,k,c): A[a].append(f'<path id="{k}" class="rm-s-detail" data-layer="walls" d="{D(c)}"/>'); used.add(k)
det('shakrami-cove','wall-t0b7ba' if 0 else 'wall-side-n',NE[:4]+[(1413,577)]); det('shakrami-cove','wall-side-s',SE[:4]+[(1413,585)])
det('west-cove','wall-t6626e',WN)
# the sunken channel: banks
B={
'ledge-t15897':[(844,617),(841,629),(845,641),(846,656),(858,657),(869,661),(876,671),(877,682),(887,682)],
'ledge-t12130':[(852,617),(850,628),(852,642),(861,652),(875,653),(880,659),(882,670),(887,682)],
'ledge-t32c06':[(882,687),(874,687),(877,701),(877,717),(880,720),(892,722),(911,726)],
'ledge-1':[(911,726),(912,719),(903,718),(887,714),(881,706),(882,687)],
'ledge-tcf4d4':[(948,718),(939,713),(931,717),(917,715),(919,723)],
'ledge-t9a359':[(919,723),(938,722),(947,724)],
'ledge-t0d9d5':[(979,783),(978,800),(981,811),(978,825),(980,839),(970,842)],
'ledge-t89d12':[(974,777),(970,789),(974,800),(973,810),(975,815),(970,824),(973,834),(970,842)],
'ledge-t5521b':[(982,847),(980,862),(978,880),(963,882),(953,886),(947,895),(945,906),(940,914),(915,915)],
'ledge-t0f91a':[(982,847),(975,848),(974,861),(971,870),(962,876),(951,878),(944,882),(940,894),(937,906),(927,909),(917,905),(906,909)],
'ledge-t07b32':[(883,940),(883,968),(875,970)],
'ledge-t0abe6':[(877,936),(874,948),(878,960),(875,970)],
'ledge-t1c8b3':[(886,976),(880,976),(877,988),(878,1008),(888,1009),(901,1011),(909,1021),(909,1036),(918,1040),(928,1043),(942,1043)],
'ledge-t8a633':[(886,976),(883,991),(890,1002),(902,1005),(911,1009),(913,1022),(918,1034),(930,1037),(938,1033),(950,1037)],
}

def out(c,d):
  o=list(LineString(c).offset_curve(d,join_style=2).coords); return [(round(x),round(y)) for x,y in o]
import math
def head(p,q,n):
  L=math.dist(p,q); return n
G={ # west/left bank, east/right bank from the open end to the head; both moved 2 px outward, heads kept 11 px apart
'ledge-t15897':[(842,617),(839,629),(843,641),(844,658),(858,660),(868,663),(874,672),(875,679),(887,679)],
'ledge-t12130':[(853,617),(852,628),(854,641),(862,650),(876,651),(882,658),(885,670),(887,679)],
'ledge-t32c06':[(884,690),(872,690),(875,702),(875,718),(879,722),(892,725),(909,728)],
'ledge-1':[(909,728),(910,717),(902,716),(888,712),(883,705),(884,690)],
'ledge-tcf4d4':[(950,717),(939,711),(931,715),(920,713),(920,725)],
'ledge-t9a359':[(920,725),(938,724),(949,726)],
'ledge-t0d9d5':[(980,783),(980,800),(983,811),(980,825),(982,838),(969,838)],
'ledge-t89d12':[(973,777),(968,789),(972,800),(971,810),(973,815),(968,825),(969,838)],
'ledge-t5521b':[(984,850),(982,863),(980,882),(964,884),(954,888),(949,896),(947,907),(941,916),(915,917)],
'ledge-t0f91a':[(984,850),(973,850),(972,860),(969,869),(961,874),(950,876),(942,881),(938,893),(935,904),(927,907),(917,903),(906,907)],
'ledge-t07b32':[(885,940),(885,954),(885,966),(873,967)],
'ledge-t0abe6':[(876,936),(872,948),(876,958),(873,967)],
'ledge-t1c8b3':[(888,979),(878,979),(875,988),(876,1010),(888,1012),(900,1013),(907,1022),(907,1037),(917,1042),(928,1045),(943,1045)],
'ledge-t8a633':[(888,979),(886,990),(892,1000),(903,1003),(913,1007),(915,1021),(920,1032),(930,1035),(938,1031),(950,1035)],
}
B=G
for k,c in B.items(): A['canyon'].append(f'<path id="{k}" class="rm-s-wall" data-layer="walls" d="{D(c)}"/>')
N={'canyon':'Tahrongi Canyon','meriphataud-pass':'Pass to Meriphataud Mountains','west-cove':'West Cove','shakrami-cove':'Cove at the Maze of Shakrami','southwest-heights':'South-west Heights','buburimu-pass':'Pass to Buburimu Peninsula','ahropahgo-pass':'Ahropahgo Pass','sarutabaruta-pass':'Pass to East Sarutabaruta'}
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'
for k,v in A.items():
  s+=f'<g id="{k}" data-name="{N[k]}">\n'+'\n'.join(v)+'\n</g>\n'
s=s.replace('wall-side-n','wall-90').replace('wall-side-s','wall-91')
open('out/drawing.svg','w').write(s+'</svg>\n'); print({k:len(v) for k,v in A.items()},'ids',len(used),'own',nw[0]-1)
