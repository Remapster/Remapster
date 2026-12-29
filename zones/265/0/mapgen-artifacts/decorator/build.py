import re
src=open('decor.svg').read(); t=open('drawing.svg').read()
d=re.search(r'\bd="([^"]*)"',t[t.index('id="floor-1"'):]).group(1)
subs=[('M'+s).strip() for s in d.split('M')[1:]]
def box(s):
    p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
    xs,ys=zip(*p); return min(xs),min(ys),max(xs),max(ys)
def smooth(s):
    p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
    if p[0]==p[-1]: p=p[:-1]
    n=len(p); o=f'M{p[0][0]:g},{p[0][1]:g}'
    for i in range(n):
        a,b,c,e=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        o+=' C'+' '.join(f'{x:.1f},{y:.1f}' for x,y in ((b[0]+(c[0]-a[0])/8,b[1]+(c[1]-a[1])/8),(c[0]-(e[0]-b[0])/8,c[1]-(e[1]-b[1])/8),c))
    return o+' Z'
ponds=[('north',(840,692)),('north-west',(650,818)),('west',(744,948)),('south-west',(757,1058)),('small-west',(776,1109)),
 ('south',(824,1252)),('east',(981,898)),('middle',(1016,1028)),('centre',(918,1061)),('small-south',(937,1269)),('south-east',(1064,1300))]
out=[]
for n,(x,y) in ponds:
    m=[s for s in subs if (lambda b:b[2]-b[0]<80 and b[3]-b[1]<80 and abs((b[0]+b[2])/2-x)<5 and abs((b[1]+b[3])/2-y)<5)(box(s))]
    assert len(m)==1,(n,m)
    s=m[0]
    out.append(f'<path id="pond.{n}" data-layer="water" class="rm-f-pond" d="{s}"/>')
    out.append(f'<path id="pond-edge.{n}" data-layer="decorations" class="rm-s-water_edge" d="{smooth(s)}"/>')
SZ={'rock':(28,20,14,18),'conifer':(32,56,16,54)}
def use(st,id,x,y,k,layer,mir=False):
    w,h,ax,ay=SZ[st]
    tr=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
    return f'<use id="{id}" data-layer="{layer}" href="#rm-{st}" x="{x-ax*k:.1f}" y="{y-ay*k:.1f}" width="{w*k:.1f}" height="{h*k:.1f}"{tr}/>'
ks=[1,1.08,.95,1.05,1.1,.97,1.03]
rocks=[(716,1077),(876,1173),(748,790),(1004,692),(1004,756),(780,885),(1132,1365),(1132,1237),(908,1237),(1260,693),(972,1077),(1132,820),(1132,948),(1095,888),(844,1044),(780,1236),(1032,820)]
for i,(x,y) in enumerate(rocks): out.append(use('rock',f'rock-{i+1}',x,y+8,ks[i%7],'landmarks',i%3==1))
for n,x,y in (('pond',674,803),('pool-west',767,1110),('pool-south',927,1270)):
    out.append(use('rock','rock-'+n,x,y,.92,'landmarks'))
trees=[(735,618),(784,580),(1081,630),(1129,590),(1211,584),(1219,642),(1237,620),(1344,750),(1369,742),(1487,796),(1467,1030),(1475,1090),(1493,1068),
(1286,1145),(1312,1151),(1417,1228),(1322,1330),(1383,1508),(1409,1503),(1086,1525),(1091,1583),(1109,1560),(982,1504),(733,1437),(647,1480),(674,1446),(665,1503),
(495,858),(520,866),(543,986),(570,946),(560,1006),(508,1352),(534,1346)]
tr=[use('conifer',f'conifer-{i+1}',x,y,[1.08,1,.94,1.1,.97,1.04][i%6],'decorations',i%2==1) for i,(x,y) in enumerate(trees)]
g='data-name="Basalt fields">\n'
assert g in src
open('out/decor.svg','w').write(src.replace(g,g+'\n'.join(out+tr)+'\n'))
