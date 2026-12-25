import numpy as np, contourpy, re
from scipy import ndimage as N
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import unary_union, nearest_points
z=np.load('scratch/m.npz'); mo=z['mo'].astype(float); h=z['h']; m=z['m']; ref=z['ref']
def polys(mask,sig,tol):
    g=N.gaussian_filter(np.pad(mask.astype(float),4),sig)
    c=contourpy.contour_generator(z=g).lines(.5)
    r=[Polygon((np.array(l)-4+.5)/2+[700,450]).buffer(0) for l in c if len(l)>8]
    return [q.simplify(tol) for q in r if q.area>8]
r=sorted(polys(mo,3.0,.9),key=lambda p:-p.area)
P=Polygon(r[0].exterior,[q.exterior for q in r[1:] if q.area>150])
# the slab beside the entry tunnel and the nub beside the north tunnel are outside the wall
P=P.difference(Polygon([(970,1240),(991,1249),(986,1262),(984,1286),(982,1295),(970,1295)]))
P=P.difference(Polygon([(905,753),(918.5,753),(919,790),(913,790),(910,780)]))
if P.geom_type!='Polygon': P=max(P.geoms,key=lambda q:q.area)
def rnd(ring):
    o=[]
    for x,y in ring.coords:
        p=(int(round(x)),int(round(y)))
        if not o or o[-1]!=p:o.append(p)
    return o[:-1] if o[0]==o[-1] else o
rings=[rnd(P.exterior)]+[rnd(i) for i in P.interiors]
for c in ((989,1249),(981,1353)):
    k=[p for p in rings[0] if abs(p[0]-c[0])<=3 and abs(p[1]-c[1])<=5]; print('kink',k)
    for p in k: rings[0].remove(p)
cuts={'exit':((905,1427),(950,1427)),'nw':((783,683),(815,683)),'se':((1302,1168),(1302,1198)),
 'n1':((991,601),(988,626)),'n2':((983,592),(979,624)),'e1':((1252,717),(1249,741)),'e2':((1262,716),(1258,748))}
ends={}
for k,(a,b) in cuts.items():
    L=LineString([a,b]); hit=[]
    for ri,ring in enumerate(rings):
        i=0
        while i<len(ring):
            p,q=ring[i],ring[(i+1)%len(ring)]
            X=LineString([p,q]).intersection(L)
            if not X.is_empty and X.geom_type=='Point':
                v=(int(round(X.x)),int(round(X.y)))
                near=[w for w in(p,q) if abs(w[0]-v[0])+abs(w[1]-v[1])<=2]
                if near: v=near[0]
                else: ring.insert(i+1,v); i+=1
                if v not in hit: hit.append(v)
            i+=1
    print(k,hit); ends[k]=hit[:2]
F=Polygon(rings[0],rings[1:]); print('valid',F.is_valid,F.area,[len(r) for r in rings])
big=lambda *b:Polygon([(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])])
from shapely.ops import split
def part(poly,key,pt=None):
    a,b=ends[key]; a,b=np.array(a,float),np.array(b,float)
    return split(poly,LineString([a+(a-b)*.05,b+(b-a)*.05])).geoms
def sidemost(key,fn): return [g for g in part(F,key) if fn(g)][0]
ctx=[g for g in part(F,'exit') if g.centroid.y>1427][0]
i,j=[rings[0].index(e) for e in ends['exit']]; i,j=min(i,j),max(i,j)
A=rings[0][i:j+1]; B=rings[0][j:]+rings[0][:i+1]
ctxr,outer=(A,B) if len(A)<len(B) else (B,A)
main=Polygon(outer,rings[1:])
dead={'nw':big(700,560,830,683),'se':big(1302,1100,1400,1230),'n2':big(920,580,983,630),'e2':big(1258,700,1320,760)}
# pools: cut from the floor, wall to wall
pools=[Polygon([(1210,970),(1210,986),(1210,992),(1213,999),(1213,1010),(1220,1010),(1222,996),(1222,989),(1218,984),(1218,970)]),
 Polygon([(1100,1006),(1110,1008),(1124,1012),(1140,1016),(1140,1027),(1128,1027),(1122,1029),(1114,1030),(1100,1030)]),
 Polygon([(951,1040),(948,1052),(944,1066),(943,1075),(962,1075),(963,1064),(967,1050),(969,1040)])]
floor=main.difference(unary_union(pools))
fl=[g for g in (floor.geoms if floor.geom_type=='MultiPolygon' else [floor]) if g.area>25]
print('floors',[round(g.area) for g in fl],'main valid',main.is_valid)
fl=[Polygon(rnd(g.exterior),[rnd(i) for i in g.interiors]) for g in fl]; print([g.is_valid for g in fl])
# areas
areas={'entry-tunnel':[(930,1400),(990,1380),(992,1310),(992,1265)],'south-hall':[(1020,1185),(1060,1165)],
'southeast-hall':[(1140,1155),(1225,1100),(1100,1185),(1200,1165),(1140,1135)],'southeast-tunnel':[(1285,1184),(1345,1155)],
'south-round-cave':[(1090,1090),(1120,1020),(1110,1110)],'west-hall':[(890,1040),(840,1090),(920,1090),(950,1115),(870,990)],
'west-tunnel':[(735,1060),(780,1055),(752,1110)],'middle-cave':[(1025,1025),(990,960),(970,1060),(1055,990)],
'great-hall':[(920,830),(840,930),(960,870),(870,870),(920,760)],'north-hall':[(1045,665),(1015,700),(1080,700),(960,610),(1030,600)],
'north-cave':[(1055,510),(1053,560)],'northwest-tunnel':[(800,700),(835,765),(890,735),(940,735),(770,640)],
'northeast-cave':[(1215,705),(1245,640),(1290,735),(1183,755)],'northeast-crossing':[(1190,800),(1120,770),(1160,800),(1184,830)],
'east-tunnel':[(1190,870),(1245,850),(1140,865)],'east-hall':[(1100,930),(1150,960)],'east-loop':[(1215,992),(1248,1020)]}
seeds=[(n,x,y) for n,s in areas.items() for x,y in s]
def area(p): return min(seeds,key=lambda s:(s[1]-p[0])**2+(s[2]-p[1])**2)[0]
out={n:[] for n in areas}
def D(pts,close=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
nw=0
def add(a,cls,pts,layer,close=False,extra='',pre='wall'):
    global nw; nw+=1
    out[a].append(f'<path id="{pre}-{nw}" class="{cls}" data-layer="{layer}"{extra} d="{D(pts,close)}"/>')
def walls(pts,closed):
    e=[(pts[k],pts[(k+1)%len(pts)]) for k in range(len(pts) if closed else len(pts)-1)]
    def lab(s):
        p=((s[0][0]+s[1][0])/2,(s[0][1]+s[1][1])/2)
        return area(p),any(b.contains(Point(p)) for b in dead.values())
    L=[lab(s) for s in e]
    # drop flips of under 3 edges
    for k in range(1,len(L)-1):
        if L[k][0]!=L[k-1][0]:
            t=k
            while t<len(L) and L[t][0]==L[k][0]: t+=1
            if t-k<3 and t<len(L): 
                for s in range(k,t): L[s]=(L[k-1][0],L[s][1])
    if closed:
        s=next((k for k in range(len(L)) if L[k]!=L[k-1]),0); e=e[s:]+e[:s]; L=L[s:]+L[:s]
    k=0
    while k<len(e):
        t=k
        while t<len(e) and L[t]==L[k]: t+=1
        add(L[k][0],'rm-s-wall',[e[k][0]]+[s[1] for s in e[k:t]],'walls',False,' data-unreached="1"' if L[k][1] else '')
        k=t
walls(outer,False)
for q in rings[1:]: walls(q,True)
for k,a,u in(('nw','northwest-tunnel',0),('se','southeast-tunnel',0),('n1','north-hall',0),('n2','north-hall',1),('e1','northeast-cave',0),('e2','northeast-cave',1)):
    add(a,'rm-s-wall',ends[k],'walls',False,' data-unreached="1"' if u else '','ledge')
# pits
pit=(z['mo'])&(ref-h>1.1)
pit=N.binary_opening(pit,np.ones((3,3))); pit=N.binary_dilation(pit,iterations=2)
want=[(1048,503),(1013,524),(1040,529),(1099,627),(1243,627),(755,629),(1098,665),(1012,679),(1055,681),(1203,693),(1063,714),(844,779),(945,815),(883,821),(970,857),(1228,859),(857,873),(927,873),(819,885),(1076,885),(935,906),(870,920),(1112,921),(822,935),(1078,935),(1163,947),(1127,970),(907,1011),(1036,1035),(906,1049),(857,1064),(1203,1077),(871,1098),(821,1100),(1077,1100),(741,1100),(1226,1113),(1177,1128),(1035,1139),(1191,1162),(1014,1191)]
pp=polys(pit,1.6,.9); used=set()
for w in want:
    c=[(q.distance(Point(w)),n) for n,q in enumerate(pp)]; d,n=min(c)
    if d>4 or n in used or not 30<pp[n].area<260: print('pit?',w,d,n in used,pp[n].area)
    used.add(n); q=rnd(pp[n].exterior); 
    if not Polygon(q).within(main): print('pit over wall',w)
    add(area(w),'rm-s-wall',q,'walls',True,' data-unreached="1"' if w==(755,629) else '','ledge')
F0='\n'.join(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="floor-L0" d="'+' '.join([D(g.exterior.coords[:-1],True)]+[D(i.coords[:-1],True) for i in g.interiors])+'"/>' for n,g in enumerate(fl,1))
s=open('out/drawing.svg').read(); head=s[:s.index('</defs>')+7]
body=f'<g id="cave-floor" data-name="Cave floor">\n{F0}\n</g>\n<g id="way-out" data-name="Way to Buburimu Peninsula">\n<path id="floor-9" class="rm-f-floor_field" data-layer="context" d="{D(ctxr,True)}"/>\n</g>\n'
for n,l in out.items(): body+=f'<g id="{n}" data-name="{n.replace("-"," ").capitalize()}">\n'+'\n'.join(l)+'\n</g>\n'
open('out/drawing.svg','w').write(head+'\n'+body+'</svg>\n'); print('walls',nw)
