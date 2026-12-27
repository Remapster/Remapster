import json,re
from shapely.geometry import Polygon,LineString
d=[f for f in json.load(open('scratch/o.json'))['floors']][0]['d']
rings=[[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',s)] for s in d.split('Z') if s.strip()]
def simp(pts,t=2.6): return [tuple(map(int,p)) for p in LineString(pts).simplify(t).coords]
def path(pts,close=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
def rot(r,p):
    i=r.index(p); return r[i:]+r[:i]
def ins(r,p,a):  # put p after vertex a
    if p not in r: r.insert(r.index(a)+1,p)
out=rings[0]
# join points for the ledges and the door
ins(out,(651,1183),(645,1171)); ins(out,(822,1121),(826,1133)) if (826,1133) in out else None
r=rot(out,(1632,878)); r=[p for p in r]
# keep: points that must survive simplifying
keep=[(1632,878),(494,1132),(489,1166),(608,1262),(608,1297),(651,1183),(776,1186),(1632,914)]
ins(r,(608,1262),(630,1261)); ins(r,(608,1297),(589,1298))
def between(a,b):
    i,j=r.index(a),r.index(b); return simp(r[i:j+1])
seg_n=between((1632,878),(494,1132))
pool_w=between((494,1132),(489,1166))
seg_w=between((489,1166),(651,1183))
seg_s1=between((651,1183),(608,1262))
deck=between((608,1262),(608,1297))
seg_s2=between((608,1297),(776,1186))
seg_e=between((776,1186),(1632,914))
holes=[]
for h in rings[1:]:
    holes.append(h)
# insert ledge ends in the two holes
big=next(h for h in holes if (827,1133) in h); ins(big,(822,1122),(827,1133))
def simph(h,start):
    q=rot(h,start); return simp(q+[start])[:-1]
hs=[]
for h in holes:
    s=(822,1122) if h is big else ((697,1119) if (697,1119) in h else h[0]); hs.append(simph(h,s))
ledges={
 'drop-w':('rm-s-wall',[(697,1119),(687,1125),(680,1134),(676,1146),(667,1159),(651,1183)]),
 'drop-e':('rm-s-wall',[(822,1122),(813,1131),(806,1146),(797,1160),(790,1173),(776,1186)]),
}
pit=[(494,1132),(506,1131),(511,1139),(513,1153),(520,1162),(530,1168),(536,1179),(534,1191),(524,1195),(513,1193),(506,1182),(501,1170),(489,1166)]
outer=seg_n+pool_w[1:]+seg_w[1:]+seg_s1[1:]+deck[1:]+seg_s2[1:]+seg_e[1:]
# floor: shore of the pool in place of the tunnel's outline
fl=seg_n+pit[1:]+seg_w[1:]+seg_s1[1:]+deck[1:]+seg_s2[1:]+seg_e[1:]
# the deck: planks, west of the ramp's foot, without the rock in the south-east
A=(537,1268);B=(528,1292)
P=Polygon(outer)
from shapely.ops import split
dl=[(435,1331),(435,1305),(494,1305),(494,1286),(537,1286),(537,1260)]
zone=Polygon([(340,1230),(537,1230),(537,1286),(494,1286),(494,1305),(435,1305),(435,1345),(340,1345)])
dk=P.intersection(zone)
dk=max(getattr(dk,'geoms',[dk]),key=lambda g:g.area)
dkp=[(round(x),round(y)) for x,y in list(dk.exterior.coords)[:-1]]
g=Polygon(fl,hs).buffer(0); print(Polygon(fl,hs).is_valid,g.geom_type,len(outer),sum(map(len,hs)))
o=[]
def add(area,name,items): o.append('<g id="%s" data-name="%s">\n%s\n</g>'%(area,name,'\n'.join(items)))
n=[0]
def w(pts,cls='rm-s-wall',close=False,kind='wall',extra=''):
    n[0]+=1; return '<path id="%s-%d" class="%s" data-layer="walls"%s d="%s"/>'%(kind,n[0],cls,extra,path(pts,close))
add('grotto','Tunnels and caverns',[
 '<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'%' '.join(path(x,1) for x in [fl]+hs),
 w(seg_n),w(seg_w+seg_s1[1:]),w(seg_s2+seg_e[1:])]+[w(h,close=True) for h in hs]+[w(p,c,kind='ledge') for c,p in ledges.values()])
add('west-pool','West pool',[w(pool_w),w(pit,kind='ledge'),w([(511,1139),(516,1146),(525,1149),(535,1147)],kind='ledge')])
jx=608
add('deck-chamber','Deck chamber',[
 '<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" d="%s"/>'%path(dkp,1),
 w(deck),w([(jx,1262),(jx,1272)],'rm-s-wall_built'),w([(jx,1288),(jx,1297)],'rm-s-wall_built'),
 w(DECKEDGE:=[(435,1330),(435,1305),(494,1305),(494,1286),(516,1286)],'rm-s-wall_built',kind='ledge'),
 w([(397,1283),(397,1314)],'rm-s-wall_built',kind='ledge')])
add('east-passage','Passage to map 1',['<path id="floor-3" class="rm-f-floor_field" data-layer="context" d="M1632,878 L1676,878 L1676,914 L1632,914 Z"/>'])
s=open('drawing.svg').read(); s=s.replace('</svg>','\n'.join(o)+'\n</svg>')
open('out/drawing.svg','w').write(s)
