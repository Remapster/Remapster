import math,re,json
def rib(pts,ticks=True):
    L=[];R=[]
    for i,(x,y,w) in enumerate(pts):
        a=pts[max(i-1,0)];b=pts[min(i+1,len(pts)-1)]
        dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);nx,ny=-dy/n*w/2,dx/n*w/2
        L.append((round(x+nx),round(y+ny)));R.append((round(x-nx),round(y-ny)))
    P=L+R[::-1];n=len(P);d='M%.0f,%.0f'%P[0]
    f=lambda p:'%.0f,%.0f'%p
    d='M'+f(P[0])
    for i in range(n):
        p0,p1,p2,p3=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        d+=' C'+f((p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6))+' '+f((p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6))+' '+f(p2)
    d+=' Z'
    if ticks:
        for l,r in list(zip(L,R))[1:-1]: d+=' M'+f(l)+' L'+f(r)
    return d
out=[]
def body(id,*ps,ticks=True): out.append(f'<path id="{id}" data-layer="landmarks" class="rm-f-paper rm-s-detail" d="{" ".join(rib(p,ticks) for p in ps)}"/>')
def lines(id,d): out.append(f'<path id="{id}" data-layer="landmarks" class="rm-s-detail" d="{d}"/>')
lines('bones-cage-ribs','M843,557 L845,566 M854,558 L855,568 M866,558 L867,567 M877,555 L880,564')
body('bones-cage-spine',[(838,552,4),(846,553,8),(855,554,8),(864,554,8),(873,552,8),(884,548,4)])
lines('bones-spine-ribs','M922,604 L907,600 M915,611 L902,608 M925,612 L938,619 M920,620 L930,629')
body('bones-spine',[(927,601,4),(925,608,8),(921,615,9),(915,622,9),(909,628,5)],[(937,563,2),(938,571,7),(936,579,8),(933,587,7),(930,593,4)])
body('bones-west-ribs',[(806,590,5),(810,580,5),(819,571,2)],ticks=False)
body('bones-tail-north',[(892,664,1),(901,666,5),(907,671,7),(907,679,7),(903,686,7),(899,692,4)])
body('bones-tail-south',[(986,893,1),(985,901,5),(988,908,7),(994,913,7),(1002,915,8),(1010,914,5)])
body('bones-east-ribs',[(1246,1137,2),(1254,1136,4),(1263,1140,6)],[(1245,1151,2),(1253,1150,4),(1262,1154,6)],[(1244,1163,2),(1251,1162,4),(1259,1167,6)],ticks=False)
body('bones-spine-loose',[(940,598,2),(947,593,4),(956,592,6)],ticks=False)
for i,q in enumerate([(1276,1053,.9,0),(1246,1052,.9,1),None,(1272,1129,1.05,1)],1):
    if not q: continue
    x,y,k,m=q
    w,h=round(48*k,1),round(52*k,1)
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    out.append(f'<use id="giant-plant-{i}" data-layer="decorations" href="#rm-palm" x="{x-24*k:.1f}" y="{y-50*k:.1f}" width="{w}" height="{h}"{t}/>')
s=open('out/decor.svg').read()
s=re.sub(r'(<g id="gully"[^>]*>).*?</g>',lambda m:m[1]+'\n'+'\n'.join(out)+'\n</g>',s,count=1,flags=re.S)
open('out/decor.svg','w').write(s)
j=json.load(open('out/labels.json'));l=j['labels'][0]
l['arrow']={'angle':14,'gap':62,'length':60};l['label']['offset']=[133,38]
json.dump(j,open('out/labels.json','w'),indent=2)
