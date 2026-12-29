import re
d=open('drawing.svg').read()
P={m[1]:m[2] for m in re.finditer(r'id="(wall-\d+)"[^>]* d="([^"]+)"',d)}
O=2048
# open coasts: points from the line's start to the frame, and from its end to the frame
ext={'wall-117':("1984,764 2048,756","1984,861 2048,850"),
'wall-118':("1984,892 2048,878","1984,922 2048,910"),
'wall-123':("1984,1092 2048,1118","1984,1240 2048,1246"),
'wall-138':("1984,1432 2048,1446","1984,1606 2048,1590"),
'wall-141':("1984,1762 2048,1778","1984,1874 2048,1900"),
'wall-140':("1984,1894 2048,1880","1984,1957 2048,1964"),
'wall-129':("1192,1982 1202,2048","1218,1982 1212,2048"),
'wall-139':("1690,1982 1706,2048","1738,1968 1726,1982 1718,2048")}
area={**{k:'dvucca-isle' for k in('wall-129','wall-139')}}
sea=["M0,0 L2048,0 L2048,2048 L0,2048 Z"];lines={}
for i in range(101,142):
    k=f'wall-{i}'; s=P[k]; assert s.count('M')==1
    if s.endswith('Z'): assert k not in ext; sea.append(s); continue
    pts=re.findall(r'-?\d+,-?\d+',s); a,b=ext[k]; a=a.split(); b=b.split()
    sea.append('M'+' L'.join(a[::-1]+pts+b)+' Z')
    for n,(p,q) in enumerate(((pts[0],a),(pts[-1],b)),1):
        # end at 1979 where compose would otherwise keep the short line thin
        q=q[:-1]
        if f'{i}-{n}' in ('139-1','117-2','118-2','140-2','141-2'):
            (x,y),(u,v)=[tuple(map(int,r.split(','))) for r in (p,q[-1])]
            t=min(1,(1979-x)/(u-x),(1979-y)/(v-y) if v>1979 else 1); q=[f'{round(x+t*(u-x))},{round(y+t*(v-y))}']
        # begin 2.5 px past the wall's end: two half-opaque round ends one over the other show as a dark dot
        (x,y),(u,v)=[tuple(map(float,r.split(','))) for r in (p,q[0])]
        l=((u-x)**2+(v-y)**2)**.5; p=f'{round(2*(x+2.5*(u-x)/l))/2:g},{round(2*(y+2.5*(v-y)/l))/2:g}'
        lines.setdefault(area.get(k,'east-shore'),[]).append(f'<path id="coast-{i}-{n}" data-layer="decorations" class="rm-s-decoration" data-unreached="1" d="M{p} L{" L".join(q)}"/>')
C='M1959,1357 L1967,1353 L1974,1359 L1975,1370 L1967,1376 L1960,1371 L1957,1364 Z'
sea.append(C)
lines['east-shore'].append(f'<path id="coast-islet" data-layer="decorations" class="rm-s-decoration" data-unreached="1" d="{C}"/>')
G={k:[] for k in('sharug-isle','dvucca-isle','east-shore','islets-north','islets-west')}
G['sharug-isle']+=[f'<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{" ".join(sea)}"/>',
'<path id="water.pond" data-layer="water" class="rm-f-pond" d="M969,1031 L977,1032 L985,1031 C988,1034 989,1037 989,1040 C989,1044 987,1048 983,1050 L976,1051 L971,1047 L972,1038 Z"/>',
'<path id="water.pond-edge" data-layer="decorations" class="rm-s-water_edge" d="M985,1031 C988,1034 989,1037 989,1040 C989,1044 987,1048 983,1050"/>']
for n,(x,y,s,mi) in enumerate([(1077,889,.9,0),(1108,892,1,1),(966,984,.95,0),(1005,983,1,1),(1066,992,.9,0),(938,1022,.95,1),(1079,1056,1,0),(985,1122,.92,1),(1018,1124,1,0)],1):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if mi else ''
    G['sharug-isle'].append(f'<use id="hill-{n}" data-layer="decorations" href="#rm-hill" x="{x-18*s:g}" y="{y-32*s:g}" width="{36*s:g}" height="{34*s:g}"{t}/>')
for a,l in lines.items(): G[a]+=l
o=open('decor.svg').read()
o=re.sub(r'(<g id="[^>]*>\n).*?(</g>)',r'\1\2',o,flags=re.S)  # empty the groups, all is built anew
for k,v in G.items():
    o,c=re.subn(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+''.join(e+'\n' for e in v),o); assert c==1
open('out/decor.svg','w').write(o)
