import re,math
p='out/decor.svg'; s=open(p).read()
def rm(i):
    global s
    s,n=re.subn(rf'<path id="{i}"[^>]*/>\n','',s); assert n,i
def gold(area,i,d):
    global s
    s,n=re.subn(rf'(<g id="{area}"[^>]*>\n(?:(?!</g>).*\n)*)',lambda m:m[1]+f'<path id="{i}" data-layer="landmarks" class="rm-f-building rm-s-building" d="{d}"/>\n',s,count=1); assert n,i
for i in ['guard-house','small-shed','sea-travel-agency','sea-travel-agency-wings','inn-closed-wing','inn-counter-back','inn-counter','mayor-counter-back','mayor-counter']: rm(i)
for w in 'we':
    for k in '123': rm(f'stair-roof-{w}-{k}')
# stairs: same flights, lines about 5 px apart
fl={}
for m in re.finditer(r'<path id="(stair-[\w-]+?)-(\d+)"[^>]*d="M([\d.]+),([\d.]+) L([\d.]+),([\d.]+)"/>\n',s):
    fl.setdefault(m[1],[]).append([float(v) for v in m.groups()[2:]])
for f,ls in fl.items():
    a,b=ls[0],ls[-1]
    nx,ny=a[3]-a[1],a[0]-a[2]; L=math.hypot(nx,ny)
    dist=abs(((b[0]-a[0])*nx+(b[1]-a[1])*ny)/L)
    n=max(1,round(dist/5)); out=[]
    for k in range(n+1):
        t=k/n*(len(ls)-1); j=min(int(t),len(ls)-2); u=t-j
        q=[ls[j][c]+(ls[j+1][c]-ls[j][c])*u for c in range(4)]
        if f=='stair-inn-n':  # stop at the inn's round end
            y=q[1]
            if y>=1092 and y<=1130: q[2]=min(q[2],1161-math.sqrt(max(0,19.5**2-(y-1111.5)**2)))
        q=[round(v*2)/2 for v in q]
        out.append(f'<path id="{f}-{k+1}" data-layer="stairs" class="rm-s-stair" d="M{q[0]:g},{q[1]:g} L{q[2]:g},{q[3]:g}"/>\n')
    first=s.index(f'<path id="{f}-1"')
    s=re.sub(rf'<path id="{f}-\d+"[^>]*/>\n','',s)
    s=s[:first]+''.join(out)+s[first:]
    print(f,len(ls),'->',n+1,round(dist/n,1))
gold('main-gate','guard-house','M1102,874 L1140,874 L1140,897 L1102,897 Z')
gold('west-terrace','small-shed','M826,1240 L837,1240 L837,1253 L826,1253 Z')
gold('harbour','sea-travel-agency','M1101,1239 L1121,1239 L1121,1243 L1126,1243 L1126,1262 L1121,1262 L1121,1266 L1101,1266 L1101,1262 L1096,1262 L1096,1243 L1101,1243 Z M1101,1243 L1101,1262 M1121,1243 L1121,1262')
gold('guild-terraces','guild-houses','M957,1095 L997,1095 L997,1108 L1004,1108 L1004,1121 L1047,1121 L1047,1108 L1054,1108 L1054,1095 L1094,1095 L1094,1190 L1087,1198 L1079,1203 L1067,1203 L1059,1198 L1054,1190 L1054,1146 L1047,1146 L1047,1134 L1004,1134 L1004,1146 L997,1146 L997,1190 L992,1198 L984,1203 L972,1203 L964,1198 L957,1190 Z M957,1108 L984,1108 M1067,1108 L1094,1108')
gold('room-482','inn','M1160,1044 L1237,1044 L1237,1131 L1161,1131 A19.5,19.5 0 0 1 1161,1092 L1201,1092 L1201,1080 L1160,1080 A18,18 0 0 1 1160,1044 Z')
gold('room-484','mayors-residence','M818,1132 L872,1186 A18,18 0 0 1 847,1211 L818,1182 L814,1185 L790,1161 Z')
open(p,'w').write(s)
