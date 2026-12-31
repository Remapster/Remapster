import re
P='out/decor.svg'; s=open(P).read()
# fresh start of the groups, so that a second run replaces the first
s=re.sub(r'(<g id="[^"]+" data-name="[^"]+">).*?</g>',r'\1\n</g>',s,flags=re.S)
G={}
def add(g,x): G.setdefault(g,[]).append(x)
n={}
def nid(k): n[k]=n.get(k,0)+1; return f'{k}-{n[k]}'
def line(g,x1,y1,x2,y2): add(g,f'<line id="{nid("stair")}" class="rm-s-stair" data-layer="stairs" x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}"/>')
def steps(a,b,d=5.5):
    k=round((b-a)/d); return [round((a+(b-a)*i/k)*2)/2 for i in range(k+1)]
for x in steps(927,1043): line('north-walkway',x,633,x,655)
for y in steps(714,829): line('east-walkway',1229,y,1251,y)
for y in steps(970,1085): line('west-walkway',589,y,611,y)
for x in steps(799,915): line('south-walkway',x,1145,x,1167)
def edge(pts,x,inside_right):  # y range where x lies on the floor side of the broken end
    ys=[]
    for i in range(int(pts[0][1])+2,int(pts[-1][1])-1):
        for (xa,ya),(xb,yb) in zip(pts,pts[1:]):
            if ya<=i<=yb and yb>ya:
                e=xa+(xb-xa)*(i-ya)/(yb-ya)
                if (x>=e+2 if inside_right else x<=e-2): ys.append(i)
                break
    return (min(ys),max(ys)) if ys and max(ys)-min(ys)>5 else None
def broken(g,pts,a,b,right):
    for x in steps(a,b):
        r=edge(pts,x,right)
        if r: line(g,x,r[0],x,r[1])
broken('nw-platform',[(519,631),(516,640),(509,646),(506,657)],511,527,True)
broken('se-platform',[(872,1015),(870,1024),(866,1028),(868,1034),(866,1041)],871,914,True)
broken('se-platform',[(1358,1143),(1357,1158),(1351,1163),(1349,1169)],1310,1354,False)
broken('sw-platform',[(846,1271),(845,1285),(841,1291),(837,1297)],799,843,False)
def box(g,k,x,y,w): add(g,f'<rect id="{nid(k)}" class="rm-f-paper rm-s-building" data-layer="landmarks" x="{x-w/2:g}" y="{y-w/2:g}" width="{w}" height="{w}"/>')
for g,x,y in [('nw-platform',664,708),('nw-platform',792,708),('nw-platform',664,836),('se-platform',1176,964),('se-platform',1048,1092)]: box(g,'pillar',x,y,10)
for g,x,y in [('nw-platform',687,590),('nw-platform',769,590),('nw-platform',546,731),('nw-platform',546,813),('se-platform',1096,884)]: box(g,'corner-tower',x,y,18)
for p in ['1168,502 1167,491 1176,478 1185,491 1182,502','1113,535 1106,524 1104,508 1120,510 1124,524','1100,580 1088,588 1074,579 1087,570 1101,571']:
    add('ne-platform',f'<polygon id="{nid("spike")}" class="rm-f-paper rm-s-building" data-layer="landmarks" points="{p}"/>')
S={'tree':(22,50,44,52),'bush-3':(16,23,32,25)}
def st(g,k,x,y,f=1):
    a,b,w,h=[v*f for v in S[k]]
    add(g,f'<use id="{nid(k.split("-")[0])}" href="#rm-{k}" data-layer="decorations" x="{x-a:g}" y="{y-b:g}" width="{w:g}" height="{h:g}"/>')
for a in [('nw-platform','tree',588,787,.92),('nw-platform','bush-3',622,752,.92),('nw-platform','tree',642,814,1.08),
 ('nw-platform','bush-3',668,659),('nw-platform','tree',835,746,.92),('nw-platform','bush-3',807,771),
 ('se-platform','bush-3',1168,1092,.92),('se-platform','tree',1206,1094,1.08),('se-platform','bush-3',1147,1152),('se-platform','tree',1183,1148,.92),
 ('sw-platform','tree',629,1262),('sw-platform','bush-3',653,1274)]: st(*a)
for g,v in G.items(): s=re.sub(rf'(<g id="{g}" [^>]*>\n)',lambda m:m[1]+'\n'.join(v)+'\n',s)
open(P,'w').write(s)
