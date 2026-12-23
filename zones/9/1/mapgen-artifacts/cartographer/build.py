import re,math
from shapely.geometry import LineString
C=2048
rots={'north':lambda u,v:(u,v),'west':lambda u,v:(v,C-u),'south':lambda u,v:(C-u,C-v),'east':lambda u,v:(C-v,u)}
def rot(d,f):
    out=[]
    for c,a in re.findall(r'([MLQAZ])([^MLQAZ]*)',d):
        n=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        if c=='A':
            p=f(*n[5:7]); out.append('A%g,%g 0 %d %d %d,%d'%(n[0],n[1],n[3],n[4],*p))
        elif c=='Z': out.append('Z')
        else: out.append(c+' '.join('%d,%d'%f(*n[i:i+2]) for i in range(0,len(n),2)))
    return ' '.join(out)
def pts(d):  # rough points, for matching traced ids only
    r=[]
    for c,a in re.findall(r'([MLQAZ])([^MLQAZ]*)',d):
        n=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        if c=='A': r.append(tuple(n[5:7]))
        elif c!='Z': r+= [tuple(n[i:i+2]) for i in range(0,len(n),2)]
    return r
W=[ 'M987,954 L966,954 L966,902 L979,902 L979,890 L987,890',
 'M979,890 L966,890 L966,838 L1018,838 L1018,851 L1030,851 L1030,859',
 'M1030,851 L1030,838 L1082,838 L1082,890 L1069,890 L1069,902 L1061,902',
 'M1069,902 L1082,902 L1082,954 L1061,954',
 'M997,954 L1018,954 L1018,902 L1005,902 L1005,890 L997,890',
 'M1005,890 L1018,890 L1018,877 L1030,877 L1030,869',
 'M1030,877 L1030,890 L1043,890 L1043,902 L1051,902',
 'M1043,902 L1030,902 L1030,954 L1051,954']
WF='M966,954 L966,902 L979,902 L979,890 L966,890 L966,838 L1018,838 L1018,851 L1030,851 L1030,838 L1082,838 L1082,890 L1069,890 L1069,902 L1082,902 L1082,954 L1030,954 L1030,902 L1043,902 L1043,890 L1030,890 L1030,877 L1018,877 L1018,890 L1005,890 L1005,902 L1018,902 L1018,954 Z'
G={k:[] for k in ['round-hall','north-wing','west-wing','south-wing','east-wing','glacier-passage']}
def wall(g,d,layer='walls'): G[g].append([layer,'rm-s-wall_built',d])
def floor(g,d,layer): G[g].append([layer,'rm-f-floor_built',d])
for k,f in rots.items():
    floor(k+'-wing',rot(WF,f),'floor-L0')
    ws=list(W)
    if k=='east':
        # no way to the hall from this room; the passage door is in its outer wall instead
        ws[0]='M966,923 L966,902 L979,902 L979,890 L987,890'
        ws[4]='M966,933 L966,954 L1018,954 L1018,902 L1005,902 L1005,890 L997,890'
    for d in ws: wall(k+'-wing',rot(d,f))
# passage
floor('glacier-passage','M1107,966 L1107,883 L1360,883 L1360,909 L1133,909 L1133,966 Z','floor-L0')
floor('glacier-passage','M1360,883 L1396,883 L1396,909 L1360,909 Z','context')
wall('glacier-passage','M1107,966 L1107,883 L1360,883')
wall('glacier-passage','M1133,966 L1133,909 L1360,909')
# hall
h='round-hall'
R='A57.5,57.5 0 0 '
G[h].append(['floor-L0','rm-f-floor_built','CIRCLE'])
edge='L1008,978 Q1007,989 998,990 Q990,990 990,998 Q989,1007 978,1008 L969,1007'
ledge='M1007,969 '+edge+' L966,1005 L954,1005 L954,979 L966,979 L984,984 L979,966 L979,954 L1005,954 L1005,966 Z'
for k in ('north','west','south'):
    f=rots[k]
    floor(h,rot(ledge,f),'floor-L1')
    G[h].append(['walls','L','M1007,969 '+edge if k=='north' else rot('M1007,969 '+edge,f)])
    wall(h,rot('M979,954 L979,966 L984,984 L966,979 L954,979',f))
    for a in ('M969,1007 '+R+'1 984,984','M984,984 '+R+'1 1007,969'): wall(h,rot(a,f),'walls-hidden')
floor(h,'M1016,967 L1041,969 L1043,966 L1043,954 L1069,954 L1069,966 L1064,984 L1066,986 L1060,989 Q1052,993 1044,988 Q1039,982 1032,981 L1032,1005 A20.6,20.6 0 1 1 1016,1005 Z','floor-L1')
wall(h,'M1041,969 '+R+'1 1064,984','walls-hidden')
n='M1005,954 L1005,966 L1007,969 '+R+'1 1041,969 L1043,966 L1043,954'
for k in ('north','west','south'): wall(h,rot(n,rots[k]))
wall(h,'M1069,954 L1069,966 L1064,984 '+R+'1 1079,1041 L1082,1043 L1094,1043')
G[h].append(['walls','L','M1016,967 L1016,1005 A20.6,20.6 0 1 0 1032,1005 L1032,981 Q1039,982 1044,988 Q1052,993 1060,989 L1066,986'])
# traced ids: the longest traced line lying along each drawn one
tr={}
for m in re.finditer(r'id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read()): tr[m[1]]=LineString(pts(m[2]))
cand=[]
items=[(g,i) for g in G for i,x in enumerate(G[g]) if x[0].startswith('walls')]
for g,i in items:
    b=LineString(pts(G[g][i][2])).buffer(4)
    for t,l in tr.items():
        o=l.intersection(b).length
        if o>.4*l.length and o>9: cand.append((o,t,g,i))
ids={};used=set()
for o,t,g,i in sorted(cand,reverse=True):
    if t in used or (g,i) in ids: continue
    ids[g,i]=t;used.add(t)
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
names={'round-hall':'Round Hall','north-wing':'North Wing','west-wing':'West Wing','south-wing':'South Wing','east-wing':'East Wing','glacier-passage':'Passage to Beaucedine Glacier'}
out=[head];nw=nf=0
for g in ['north-wing','west-wing','south-wing','east-wing','glacier-passage','round-hall']:
    out.append(f'<g id="{g}" data-name="{names[g]}">')
    for i,(layer,cls,d) in enumerate(G[g]):
        if layer.startswith('walls'):
            t=ids.get((g,i))
            if t: 
                if cls=='L': t=t.replace('wall-','ledge-')
            else: nw+=1; t=('ledge-%d' if cls=='L' else 'wall-%d')%nw
            out.append(f'<path id="{t}" class="rm-s-wall_built" data-layer="{layer}" d="{d}"/>')
        else:
            nf+=1
            if d=='CIRCLE': out.append(f'<circle id="floor-{nf}" class="{cls}" data-layer="{layer}" cx="1024" cy="1024" r="57.5"/>')
            else: out.append(f'<path id="floor-{nf}" class="{cls}" data-layer="{layer}" d="{d}"/>')
    out.append('</g>')
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')
print(nw,'own ids',len(ids),'traced')
