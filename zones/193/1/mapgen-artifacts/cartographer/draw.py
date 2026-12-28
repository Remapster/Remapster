import re
from shapely.geometry import LineString, Polygon
from shapely.geometry.polygon import orient
src=open('walls.svg').read()
T={m[1]:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[2])] for m in re.finditer(r'id="wall-(t\w+)".*? d="([^"]+)"',src)}
def simp(p,t=1.1): return [(round(x),round(y)) for x,y in LineString(p).simplify(t).coords]
def d(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def cut(p,a,b): return p[p.index(a):p.index(b)+1]
# north
w892=simp([(969,280)]+T['t892e5'][T['t892e5'].index((953,280)):]+[(928,624),(939,626)])
w1025=simp(T['t1025c'])
q=T['te0601']; w0601=simp([(936,512),(936,505)]+q[3:q.index((946,407))+1]+[(954,406),(960,403),(973,404),(978,410)])
q=T['t12923']; e=simp(q[:q.index((982,397))+1]+[(976,396)])
w=simp(cut(q,(978,410),q[-1]))
q=T['tcec33']; tce=[(976,396),(970,398),(963,394),(954,396),(952,392),(957,387),(963,387),(970,381),(973,381),(975,373),(984,375),(983,368),(980,360),(965,363)]
q=T['t026fd']; w026=simp([(965,363)]+q[1:q.index((971,296))]+[(969,296)])
print(w026[-3:],w892[:3],w1025[-2:],w[-1],e[0])
ringA=w892+w1025[::-1][1:]+w0601+w[1:]+e+tce[1:]+w026[1:]
poolA=[(948,361),(954,360),(957,363),(969,366),(974,369),(975,373),(985,383),(976,392),(977,398),(976,402),(973,403),(976,408),(955,408),(954,405),(951,401),(948,397),(950,393),(947,388),(944,384),(944,381),(949,378),(952,374),(951,369),(948,368)]
# middle
q=T['ta6894']; m1=simp([(960,792)]+q[:-1]+[(856,1088)])
q=T['t1bbee']; m2=simp([(964,880),(964,888),(970,894),(977,894),(980,899),(976,906),(978,912),(970,919)]+q[q.index((953,924)):])
q=T['t923a9']; m3=simp([(960,808)]+q[:q.index((957,869))+1]+[(966,876),(964,880)])
ringB=m1+m2[::-1]+m3[::-1][1:]
poolB=[(941,880),(950,878),(962,877),(972,876),(990,890),(990,905),(973,908),(966,909),(960,915),(943,915),(937,909),(929,907),(926,909),(920,907),(918,900),(918,891),(921,890),(928,896),(935,896),(941,892)]
# south
c1=simp([(877,1354)]+T['t67ca1'])
c2=simp(T['ta75cb'][:]+[(1043,1462)]); c3=simp(T['t05106'])
ringC=c3+c2[::-1][1:]+c1[1:]
def closed(p): return p
pil=[('wall-1',[(844,884),(849,885),(850,891),(845,893),(842,889)]),('wall-t76ea9',[(849,917),(853,921),(851,927),(845,927),(843,924),(844,919)]),('wall-t6943d',[(867,939),(874,937),(877,941),(875,946),(868,945)])]
L=[(902,1330),(908,1331),(911,1334),(910,1338),(906,1340),(902,1338),(901,1334)]
R=[(1920-x,y) for x,y in L]
pits=[('wall-te8d43',L),('wall-t859db',R),('wall-t79035',[(x,y+128) for x,y in L]),('wall-t4135a',[(x,y+128) for x,y in R])]
def floor(ring,holes):
    P=Polygon(ring); assert P.is_valid, ring
    for h in holes: P=P.difference(Polygon(h))
    out=''
    for g in getattr(P,'geoms',[P]):
        print('floor piece',round(g.area),g.bounds)
        if g.area<12: continue
        rs=[g.exterior]+list(g.interiors)
        out+=' '.join(d([(round(x),round(y)) for x,y in r.coords[:-1]],True) for r in rs)+' '
    return out.strip()
def P(id,layer,cls,dd,extra=''): return f'<path id="{id}" data-layer="{layer}" class="{cls}"{extra} d="{dd}"/>\n'
F='rm-f-floor_field';W='rm-s-wall'
def wl(id,p,z=False,x=''): return P(id,'walls',W,d(p,z),x)
def ctx(n,p): return P(f'floor-{n}','context',F,d(p,True))
A='<g id="north-caves" data-name="North caves">\n'+P('floor-1','floor-L0',F,floor(ringA,[poolA]))
A+=ctx(4,[(969,280),(974,280),(980,268),(987,262),(985,250),(1000,250),(997,269),(992,272),(978,289),(971,296),(969,296)]).replace(' d=',' data-covered="no" d=')
A+=ctx(5,[(920,512),(921,534),(930,544),(958,547),(958,532),(941,530),(936,524),(936,512)])
A+=ctx(6,[(1192,704),(1192,720),(1198,725),(1216,726),(1216,741),(1192,742),(1182,736),(1177,724),(1176,704)])
for i,p in [('wall-t892e5',w892),('wall-t1025c',w1025),('wall-te0601',w0601),('wall-t12923',e),('wall-2',w),('wall-tcec33',tce),('wall-t026fd',w026)]: A+=wl(i,p)
B='<g id="middle-cave" data-name="Middle cave">\n'+P('floor-2','floor-L0',F,floor(ringB,[poolB]+[p for _,p in pil]))
B+=ctx(7,[(960,792),(971,792),(976,785),(977,765),(992,765),(991,798),(983,808),(960,808)])
B+=ctx(8,[(856,1088),(857,1098),(865,1108),(876,1124),(890,1110),(884,1104),(875,1096),(872,1088)])
for i,p in [('wall-ta6894',m1),('wall-t1bbee',m2),('wall-t923a9',m3)]: B+=wl(i,p)
for i,p in pil: B+=wl(i,p,True)
B+=wl('ledge-td72c0',[(849,1066),(856,1065),(860,1068),(867,1064),(874,1064),(881,1062)])
C='<g id="south-caves" data-name="South caves">\n'+P('floor-3','floor-L0',F,floor(ringC,[p for _,p in pits]))
C+=ctx(9,[(1048,1152),(1048,1118),(1064,1118),(1064,1152)])
for i,p in [('wall-t67ca1',c1),('wall-ta75cb',c2),('wall-t05106',c3)]: C+=wl(i,p)
for i,p in pits: C+=wl(i,p,True,' data-hole="1"')
s=open('drawing.svg').read().replace('</svg>',A+'</g>\n'+B+'</g>\n'+C+'</g>\n</svg>')
open('out/drawing.svg','w').write(s)
