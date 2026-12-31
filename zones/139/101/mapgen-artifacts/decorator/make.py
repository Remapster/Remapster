import math,re
wall=[[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)] for d in re.findall(r'class="rm-s-wall"[^>]* d="([^"]+)"',open('drawing.svg').read())]
S=[(756,760,12),(828,752,15),(877,751,21),(924,748,15),(958,785,16),(988,781,8),(1000,807,18),(1010,843,14),(1030,905,14),(1034,933,9),(1023,962,19),(1009,1009,12),(989,1028,11),(978,1045,8),(990,1087,9),(1007,1120,14),
(708,790,13),(740,791,14),(670,816,15),(720,824,16),(701,854,15),(664,879,22),(705,902,13),(670,925,23),(690,960,13),(700,987,12),(697,1011,9),(722,1032,18),(650,988,13),(758,1037,11),(770,1062,16),(727,1070,12),(770,1099,18),(795,1080,13),(872,1096,17),(838,1112,17),(870,1143,13),(898,1142,13),(876,1182,10),(893,1175,8)]
foot=[(774,772),(812,755),(820,773),(782,790)]
def sd(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1)))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
out=[];R=[]
for x,y,r in S:
    w=min(sd((x,y),a,b) for l in wall for a,b in zip(l,l[1:]))-6
    f=min(sd((x,y),a,b) for a,b in zip(foot,foot[1:]+foot[:1]))-5
    r2=min(r,w,f);R.append([x,y,r2])
for _ in range(20):
    for i,a in enumerate(R):
        for b in R[i+1:]:
            over=a[2]+b[2]+4-math.hypot(a[0]-b[0],a[1]-b[1])
            if over>0:
                k=a[2]+b[2]; a[2]-=over*a[2]/k; b[2]-=over*b[2]/k
for i,((x,y,r),(_,_,r0)) in enumerate(zip(R,S)):
    if r<r0-1: print('shrunk',x,y,r0,round(r,1))
    if r<5: print('dropped',x,y); continue
    n=8 if r>=15 else 7
    pts=[]
    for k in range(n):
        q=r*(1+(-.07 if (k*5+i)%3==0 else 0)); t=2*math.pi*(k+(i%5)/5)/n
        pts.append(f'{round(x+q*math.cos(t))},{round(y+q*math.sin(t))}')
    out.append(f'<polygon id="spire-{i+1}" data-layer="decorations" class="rm-f-paper rm-s-decoration" points="{" ".join(pts)}"/>')
pl=["848,834 870,834 893,847 886,870 866,866 847,860","897,880 920,866 936,884 950,905 932,922 914,914","932,925 947,938 933,960 906,978 890,960 905,938","825,973 842,963 874,966 878,992 858,996 827,995","785,920 811,920 821,945 821,968 803,968 787,950","804,845 831,862 831,880 816,899 788,890 793,865"]
out+=[f'<polygon id="floor-plate-{i+1}" data-layer="decorations" class="rm-s-detail" points="{p}"/>' for i,p in enumerate(pl)]
out+=[f'<circle id="floor-ring-{n}" data-layer="decorations" class="rm-s-detail" cx="860" cy="916" r="{r}"/>' for n,r in(("outer",33),("inner",16))]
c=(797,772.5)
inner=" ".join(f'{round(c[0]+(x-c[0])*.55)},{round(c[1]+(y-c[1])*.55)}' for x,y in foot)
out+=['<polygon id="statue" data-layer="landmarks" class="rm-f-paper rm-s-building" points="'+" ".join(f'{x},{y}' for x,y in foot)+'"/>',f'<polygon id="statue-inner" data-layer="landmarks" class="rm-s-detail" points="{inner}"/>']
cave=['<circle id="cave-disc" data-layer="landmarks" class="rm-s-building" cx="728" cy="678" r="23"/>','<circle id="cave-disc-inner" data-layer="landmarks" class="rm-s-detail" cx="728" cy="678" r="16"/>']
s=open('decor.svg').read()
for g,l in(('cave',cave),('arena',out)):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+"\n".join(l)+"\n",s)
open('out/decor.svg','w').write(s)
