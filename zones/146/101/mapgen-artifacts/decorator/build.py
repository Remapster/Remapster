import subprocess,sys,re
# pattern, left half; (ix,iy,corner) in the 2x picture of the arena
H=[(484,158,0),(380,180,0),(292,262,1),(302,272,1),(370,238,0),(430,230,0),(452,258,0),(455,314,1),(400,330,0),(365,357,0),(312,354,1),(338,410,0),(338,512,1),(268,530,0),(238,480,0),(238,404,1),(215,390,0),(197,412,0),(192,470,0),(240,620,0),(330,712,0),(405,727,1),(413,712,1),(330,656,0),(312,600,0),(368,555,1),(440,600,0),(484,657,1)]
L=[(740+x/2,1120+y/2,c) for x,y,c in H]
R=[(1964-x,y,c) for x,y,c in L[::-1]][1:-1]
P=L+R;n=len(P)
def cmd(i):
    a,b=P[i],P[(i+1)%n];p,q=P[i-1],P[(i+2)%n]
    c1=(a[0]+(b[0]-p[0])/6,a[1]+(b[1]-p[1])/6) if not a[2] else (a[0]+(b[0]-a[0])/3,a[1]+(b[1]-a[1])/3)
    c2=(b[0]-(q[0]-a[0])/6,b[1]-(q[1]-a[1])/6) if not b[2] else (b[0]-(b[0]-a[0])/3,b[1]-(b[1]-a[1])/3)
    return 'C'+' '.join('%d %d'%(round(x+1e-6),round(y)) for x,y in(c1,c2,b[:2]))
d='M%d %d'%P[0][:2]+' '+' '.join(cmd(i) for i in range(n))+' Z'
B='data-layer="landmarks" class="rm-f-paper rm-s-building"'
S={k:[] for k in('low-ground','north-path','causeway','arena')}
S['north-path'].append(f'<circle id="stone.clearing" data-layer="landmarks" class="rm-s-building" cx="982" cy="550" r="36"/>')
for i,(x,y) in enumerate([(945,494),(1018,491),(946,592),(1016,592)],1): S['north-path'].append(f'<circle id="pillar.clearing-{i}" {B} cx="{x}" cy="{y}" r="6"/>')
for i,(x,y) in enumerate([(946,707),(998,709),(950,777),(994,777),(943,836),(1005,834)],1): S['north-path'].append(f'<circle id="pillar.path-{i}" {B} cx="{x}" cy="{y}" r="4"/>')
def palm(i,x,y,k,m):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    S['north-path'].append(f'<use id="palm-{i}" data-layer="decorations" href="#rm-palm" x="{x-24*k:g}" y="{y-50*k:g}" width="{48*k:g}" height="{52*k:g}"{t}/>')
palm(1,907,630,1,1); palm(2,1042,636,.9,0)
j=0
for y in(1010,1067,1124):
    for x in(934,1030):
        j+=1;S['causeway'].append(f'<path id="spire.causeway-{j}" {B} d="M{x} {y-7} L{x+6} {y} L{x} {y+7} L{x-6} {y} Z"/>')
S['arena']+= [f'<path id="pattern.outer" data-layer="decorations" class="rm-s-detail" d="{d}"/>',
 '<circle id="pattern.ring" data-layer="decorations" class="rm-s-detail" cx="982" cy="1349" r="49"/>',
 '<circle id="pattern.middle" data-layer="decorations" class="rm-s-detail" cx="982" cy="1349" r="24"/>',
 f'<path id="rock.winged" {B} d="M957 1586 L945 1586 L947 1614 L950 1640 L963 1657 L1001 1657 L1014 1640 L1017 1614 L1016 1586 L1007 1586 Z"/>']
T=[[(1142,1152),(1169,1165),(1153,1177),(1139,1193),(1132,1175),(1119,1165)],
[(1147,1479),(1167,1486),(1174,1504),(1155,1535),(1144,1522),(1131,1509),(1143,1500)],
[(1201,1348),(1220,1348),(1241,1343),(1239,1360),(1246,1383),(1222,1380),(1201,1377),(1204,1362)],
[(690,1330),(716,1333),(742,1330),(735,1350),(741,1370),(718,1364),(692,1370),(696,1350)],
[(790,1486),(793,1505),(806,1517),(787,1523),(771,1538),(765,1520),(751,1507),(771,1500)],
[(803,1167),(818,1184),(830,1194),(816,1203),(807,1215),(799,1204),(779,1192),(792,1183)]]
for i,t in enumerate(T,1): S['arena'].append(f'<path id="rock-tower-{i}" {B} d="M'+' L'.join('%d %d'%p for p in t)+' Z"/>')
s=open('decor.svg').read()
for k,v in S.items(): s=re.sub(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+''.join(x+'\n' for x in v),s)
open('out/decor.svg','w').write(s)
