import re, os
R='./'
G=[]
def flip(d,fx=0,fy=0):
    out=[]
    for c,a in re.findall(r'([MLAZ])([^MLAZ]*)',d):
        v=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        if c=='A':
            if fx!=fy: v[4]=1-v[4]
            p=v[5:]
        else: p=v
        for i in range(0,len(p),2):
            if fx:p[i]=2048-p[i]
            if fy:p[i+1]=2048-p[i+1]
        if c=='A': v[5:]=p
        else: v=p
        out.append(c+' '.join(','.join('%g'%x for x in v[i:i+2]) for i in range(0,len(v),2)) if c!='A' else 'A%g,%g %g %d %d %g,%g'%tuple(v))
    return ' '.join(out)
def area(i,name,floors=(),walls=(),extra=()):
    s=[f'<g id="{i}" data-name="{name}">']
    for n,(lay,d) in enumerate(floors,1):
        s.append(f'<path id="floor-{i}{"-%d"%n if n>1 else ""}" class="rm-f-floor_built" data-layer="{lay}" d="{d}"/>')
    for wid,d in walls:
        s.append(f'<path id="{wid}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
    G.append('\n'.join(s+list(extra)+['</g>']))
# hall
hallL='M1007,1169 A56,56 0 0 1 978,1146 A70,70 0 0 1 902,1070 A53,53 0 0 1 902,978 A70,70 0 0 1 978,902 A56,56 0 0 1 1010,878'
hallNE='M1038,878 A56,56 0 0 1 1070,902 A70,70 0 0 1 1146,978 A56,56 0 0 1 1170,1010'
hallSE='M1170,1038 A56,56 0 0 1 1146,1070 A70,70 0 0 1 1070,1146 A56,56 0 0 1 1041,1169'
core='M974,974 A110,110 0 0 1 1074,974 A110,110 0 0 1 1074,1074 A110,110 0 0 1 974,1074 A110,110 0 0 1 974,974 Z'
coreR='M974,974 A110,110 0 0 0 974,1074 A110,110 0 0 0 1074,1074 A110,110 0 0 0 1074,974 A110,110 0 0 0 974,974 Z'
hf=hallL+' L'+hallNE[1:]+' L'+hallSE[1:]+' Z '+coreR
area('hall','Hall',[('floor-L0',hf)],[('wall-tdbc8b',hallL),('wall-hall-2',hallNE),('wall-hall-3',hallSE),('wall-t7fa9b',core)])
# rooms r 54
area('north-room','North room',[('floor-L0','M972,754 A54,54 0 1 1 1038,820 L1010,820 A54,54 0 0 1 972,782 Z')],
 [('wall-north-room-1','M972,754 A54,54 0 1 1 1038,820'),('wall-north-room-2','M1010,820 A54,54 0 0 1 972,782')])
area('west-room','West room',[('floor-L0','M754,972 A54,54 0 0 0 754,1076 L782,1076 A54,54 0 0 0 782,972 Z')],
 [('wall-west-room-1','M754,972 A54,54 0 0 0 754,1076'),('wall-west-room-2','M782,972 A54,54 0 0 1 782,1076')])
area('east-room','East room',[('floor-L0','M1228,1010 A54,54 0 1 1 1294,1076 L1266,1076 A54,54 0 0 1 1228,1038 Z')],
 [('wall-east-room-1','M1228,1010 A54,54 0 1 1 1294,1076'),('wall-east-room-2','M1266,1076 A54,54 0 0 1 1228,1038')])
pl='M827,1211 L817,1221 A16,16 0 1 0 827,1231 L837,1221'
disc='M817,1221 A16,16 0 1 0 827,1231 A16,16 0 0 0 817,1221 Z'
sw='M793,1179 A54,54 0 1 1 781,1197'
def rm(i,n,fx,lid,wid):
    area(i,n,[('floor-L0',flip(sw+' Z',fx)),('floor-L1',flip(disc,fx))],[(wid,flip(sw,fx)),(lid,flip(pl,fx))])
rm('southwest-room','Southwest room',0,'ledge-td37d4','wall-southwest-room-1')
rm('southeast-room','Southeast room',1,'ledge-tf5c2a','wall-southeast-room-1')
ne='M1216,778 A54,54 0 1 1 1216,886 A54,54 0 1 1 1216,778 Z'
area('northeast-room','Northeast room',[('floor-L0',ne),('floor-L1',flip(disc,1,1))],[('wall-t3a435',ne),('ledge-tec479',flip(pl,1,1))])
# corridors
area('northwest-corridor','Northwest corridor',[('floor-L0','M972,754 L786,754 L754,786 L754,972 L782,972 L782,796 L796,782 L972,782 Z')],
 [('wall-northwest-corridor-1','M972,754 L786,754 L754,786 L754,972'),('wall-northwest-corridor-2','M972,782 L796,782 L782,796 L782,972')])
o,n='M754,1076 L754,1170 L781,1197','M782,1076 L782,1168 L793,1179'
f=o+' L799,1210 L808,1194 L793,1179 L782,1168 L782,1076 Z'
for i,nm,fx in(('west-corridor','West corridor',0),('southeast-corridor','Southeast corridor',1)):
    area(i,nm,[('floor-L0',flip(f,fx))],[(f'wall-{i}-1',flip(o,fx)),(f'wall-{i}-2',flip(n,fx))])
area('north-corridor','North corridor',[('floor-L0','M1010,820 L1038,820 L1038,878 L1010,878 Z')],[('wall-north-corridor-1','M1010,820 L1010,878'),('wall-north-corridor-2','M1038,820 L1038,878')])
area('east-corridor','East corridor',[('floor-L0','M1170,1010 L1228,1010 L1228,1038 L1170,1038 Z')],[('wall-east-corridor-1','M1170,1010 L1228,1010'),('wall-east-corridor-2','M1170,1038 L1228,1038')])
area('south-passage','South passage',[('floor-L0','M1007,1169 L1041,1169 L1041,1216 L1007,1216 Z'),('context','M1007,1216 L1041,1216 L1041,1252 L1007,1252 Z')],
 [('wall-ta94fd','M1007,1169 L1007,1216'),('wall-south-passage-2','M1041,1169 L1041,1216')])
import sys,math
sys.path.insert(0,R)
from svgedit import arc_centre
def curves(m):
    out=[];cur=None
    for c,a in re.findall(r'([MLAZ])([^MLAZ]*)',m[1]):
        v=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        if c!='A':
            out.append((c+a).strip())
            if v: cur=tuple(v[-2:])
            continue
        end=tuple(v[5:])
        if v[0]<20: out.append((c+a).strip());cur=end;continue
        cx,cy,rx,ry,phi,t0,turn=arc_centre(cur,('A',v[0],v[1],v[2],int(v[3]),int(v[4])),end)
        k=max(1,math.ceil(abs(turn)/(math.pi/3.2)-.01)); d=turn/k; h=4/3*math.tan(d/4)*rx
        for i in range(k):
            a0=t0+d*i;a1=a0+d
            q=end if i==k-1 else (round(cx+rx*math.cos(a1)),round(cy+rx*math.sin(a1)))
            c1=(cur[0]-h*math.sin(a0),cur[1]+h*math.cos(a0));c2=(q[0]+h*math.sin(a1),q[1]-h*math.cos(a1))
            out.append('C'+' '.join('%d,%d'%(round(x),round(y)) for x,y in(c1,c2,q)));cur=q
    return ' d="'+' '.join(out)+'"'
G=[re.sub(r' d="([^"]+)"',curves,g) for g in G]
n={'floor':0,'wall':0}
def num(m):
    if re.fullmatch(r'(wall|ledge)-t[0-9a-f]{5}',m[1]): return m[0]
    k=m[1].split('-')[0]; n[k]+=1; return f'path id="{k}-{n[k]}"'
G=[re.sub(r'path id="([^"]+)"',num,g) for g in G]
head=open(R+'drawing.svg').read().split('</defs>')[0]+'</defs>'
open(R+'out/drawing.svg','w').write(head+'\n'+'\n'.join(G)+'\n</svg>\n')
