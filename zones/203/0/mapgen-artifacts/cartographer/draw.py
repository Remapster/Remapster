import re,math
src=open('walls.svg').read()
T={i:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)] for i,d in re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',src)}
def rdp(p,e):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]; L=math.hypot(bx-ax,by-ay) or 1
    d=[abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L for x,y in p[1:-1]]
    m=max(d); i=d.index(m)+1
    return rdp(p[:i+1],e)[:-1]+rdp(p[i:],e) if m>e else [p[0],p[-1]]
W=4.5; Y=1632
t=lambda k:T['wall-t'+k]
west=[(503,Y)]+[q for q in t('e19d1')[::-1] if q[1]<Y]+[(532,904),(546,893),(568,878),(580,858),(597,837)]
north=[(597,837)]+t('5fdac')[::-1][1:]+[(1142,795)]
arena=t('c52b1')
south=[(1306,812),(1303,823),(1273,800),(1257,798),(1244,804),(1237,815),(1233,834),(1209,870),(1202,893),(1170,897)]+[q for q in t('702bf')[2:] if not(1085<q[0]<1120) and q[0]>1020]+[(998,916)]
inner=t('0255a')
mid=[inner[-1]]+t('8614c')[::-1][1:] if t('8614c')[0][1]>t('8614c')[-1][1] else [inner[-1]]+t('8614c')
east=t('e0041')[::-1]
low=[q for q in east if q[1]<Y]+[(609,Y)]
if mid[1][1]>mid[-1][1]: mid=[mid[0]]+mid[1:][::-1]
mid=[q for q in mid if q!=(612,1530)]; mid.append(low[0])
S=[('wall-te19d1','way',rdp(west,W)),('wall-t5fdac','way',rdp(north,W)),('wall-tc52b1','arena',rdp(arena,2.5)),
('wall-t702bf','way',rdp(south,2.5)),('wall-t0255a','way',rdp(inner,W)),('wall-t8614c','way',rdp(mid,W)),('wall-te0041','way',rdp(low,W))]
ring=[]
for i,a,p in S:
    print(i,p)
    assert not ring or ring[-1]==p[0],(i,ring[-1],p[0])
    ring+=p if not ring else p[1:]
D=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
ctx=[(503,Y),(503,1648),(489,1670),(499,1696),(613,1696),(623,1670),(609,1648),(609,Y)]
g={'arena':['<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="%s Z"/>'%D(ring)],
'way':['<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="%s Z"/>'%D(ctx)]}
for i,a,p in S: g[a].append('<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'%(i,D(p)))
f='out/drawing.svg'; s=open(f).read()
s=s[:s.index('</defs>')+7]+'\n<g id="arena" data-name="Arena">\n'+'\n'.join(g['arena'])+'\n</g>\n<g id="cave-way" data-name="Cave way">\n'+'\n'.join(g['way'])+'\n</g>\n</svg>\n'
open(f,'w').write(s)
