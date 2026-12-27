import sys;sys.path.insert(0,'scratch')
from net import *
from shapely.ops import linemerge,unary_union,polygonize,nearest_points
from shapely.geometry import box
from shapely import from_wkt
L0=json.load(open('scratch/lines0.json'))
wm=np.load('scratch/s1.npz')['wm']
rm={1,2,3,59,66,65,69,26,50,35,89,70,71,55,56,11,46,54,97,99,128,4,6,8}
ls=[[tuple(p) for p in c] for i,c in enumerate(L0) if i not in rm]
rock=[(763,1152),(766,1133),(775,1125),(790,1121),(803,1118),(806,1135),(802,1150),(792,1161),(778,1160),(763,1152)]
hollow20=[(966,830),(970,796),(978,784),(992,779),(1006,785),(1015,800),(1018,825),(1012,850),(1000,861),(984,860),(972,850),(966,830)]
ls+=[[(748,1101),(750,1134),(748,1160),(747,1185)],rock,hollow20]
# black shaft: its ring as one closed line
sh=[p for i in(4,6) for p in ([tuple(q) for q in L0[i]] if i==4 else [tuple(q) for q in L0[i]][::-1])]
r=[sh[0]]
for p in sh[1:]:
    if p!=r[-1]:r.append(p)
ls.append(r)
closure=[]
def clip(test):
    global ls
    out=[]
    for c in ls:
        cur=[c[0]]
        for p,q in zip(c,c[1:]):
            if test(p,q):
                closure.append([p,q])
                if len(cur)>1:out.append(cur)
                cur=[q]
            else:cur.append(q)
        if len(cur)>1:out.append(cur)
    ls=out
inb=lambda p,b:b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3]
clip(lambda p,q:p[1]>=1645 and q[1]>=1645 and p[0]<1150)
clip(lambda p,q:p[1]<=563 and q[1]<=563)
clip(lambda p,q:any(inb(p,b) and inb(q,b) for b in[(286,708,306,723),(1674,708,1702,723)]))
# join the free ends onto the bank or cliff they stop short of
def join(pt,target_test=lambda c:True):
    i=next(i for i,c in enumerate(ls) if pt in(c[0],c[-1]))
    best=None
    for j,c in enumerate(ls):
        if j==i or not target_test(c):continue
        for k in range(len(c)-1):
            s=LineString(c[k:k+2]);d=s.distance(Point(pt))
            if best is None or d<best[0]:
                q=nearest_points(s,Point(pt))[0];best=(d,j,k,(round(q.x),round(q.y)))
    d,j,k,q=best;print('join',pt,q,round(d,1))
    if q not in(ls[j][k],ls[j][k+1]):ls[j].insert(k+1,q)
    if ls[i][0]==pt:ls[i].insert(0,q)
    else:ls[i].append(q)
ls=[([(865,1106)]+c if c[0]==(868,1129) else c+[(865,1106)] if c[-1]==(868,1129) else c) for c in ls]
for p in[(767,652),(833,652),(865,1106),(954,1220),(1029,1220),(1053,1413)]:join(p)
closure+=[[(992,1649),(1008,1649)],[(1054,1649),(1035,1649)]]
closure+=[[(808,548),(792,548)]]
MV={(292,719):(289,719),(298,714):(302,716),(1676,719):(1682,717),(1685,723):(1695,721)}
notch=lambda p:1674<=p[0]<=1688 and 724<=p[1]<=735
ls=[[MV.get(p,p) for p in c if not notch(p)] for c in ls]
closure=[[MV.get(p,p) for p in c] for c in closure]
closure+=[[(289,719),(302,716)],[(1682,717),(1695,721)]]
# mouths of the two exit tunnels
L46="288,718 288,705 294,692 282,682 285,668 272,654 272,648 259,650 240,648 227,641 215,622 218,606"
R46="302,717 296,712 303,694 295,682 293,660 288,646 272,638 264,635 246,641 234,628 227,628 230,615 228,606"
L17="1682,717 1687,708 1682,702 1680,695 1689,682 1692,664 1698,650 1718,635 1731,638 1736,640"
R17="1695,720 1697,706 1692,692 1704,680 1704,670 1699,663 1712,647 1718,648 1736,650"
ps=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
json.dump([ls,closure],open('scratch/patched.json','w'))
if __name__=='__main__':
    for c in ls:
        for e in(c[0],c[-1]):
            if sum(e in x for x in ls)==1 and c[0]!=c[-1]:print('end',e,end=' ')
    pol=list(polygonize(unary_union([LineString(c) for c in ls+closure])))
    W=np.load('scratch/W.npy')[::2,::2]
    for p in sorted(pol,key=lambda p:-p.area):
        m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m);d.polygon(list(p.exterior.coords),fill=1)
        for h in p.interiors:d.polygon(list(h.coords),fill=0)
        m=np.asarray(m)>0;q=p.representative_point()
        print(round(p.area),(round(q.x),round(q.y)),'walk',round(W[m].mean(),2),'water',round(wm[m].mean(),2))
