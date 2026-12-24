import re
from shapely.geometry import LineString
p='out/drawing.svg';s=open(p).read()
mv='''984,1040 983,1042;980,1040 978,1041;974,1034 972,1035;974,1030 971,1031;970,1027 969,1027;989,1046 988,1047;1125,1034 1123,1036;1117,1034 1115,1035;1130,1029 1131,1027;1128,1039 1127,1041;901,1002 900,1004;893,1002 891,1003;907,998 909,996;905,1008 904,1010;851,682 852,682;842,681 841,681;1037,887 1036,887;1046,887 1047,887'''
for m in mv.split(';'):
    a,b=m.split(); s,n=re.subn(r'(?<![\d,])'+a+r'(?!\d)',b,s); print(a,b,n)
def W():
    o={}
    for m in re.finditer(r'<path id="([\w-]+)" class="rm-s-wall" data-layer="walls"[^>]* d="([^"]+)"/>\n?',s):
        c=re.findall(r'\d+,\d+',m[2]); o[m[1]]=(c,'Z' in m[2],m[0],m[2])
    return o
again=True
while again:
    again=False; w=W(); e={}
    allp=re.findall(r'<path id="([\w-]+)" class="rm-s-(?:wall|wall_built|detail)" data-layer="walls"[^>]* d="([^"]+)"',s)
    for i,(c,z,_,_) in w.items():
        if not z:
            for q in(c[0],c[-1]): e.setdefault(q,[]).append(i)
    for q,v in e.items():
        if len(v)!=2 or v[0]==v[1] or sum(q in re.findall(r'\d+,\d+',d) for _,d in allp)!=2: continue
        a,b=w[v[0]][0],w[v[1]][0]
        if a[0]==q:a=a[::-1]
        if b[-1]==q:b=b[::-1]
        L=lambda c:LineString([tuple(map(int,x.split(','))) for x in c]).length
        keep,drop=sorted(v,key=lambda i:-(L(w[i][0])+1e4*i.startswith('wall-t')))
        s=s.replace(w[drop][2],''); s=s.replace(f'd="{w[keep][3]}"','d="M'+' L'.join(a+b[1:])+'"')
        print('joined',q,'keep',keep,'drop',drop); again=True; break
open(p,'w').write(s)
