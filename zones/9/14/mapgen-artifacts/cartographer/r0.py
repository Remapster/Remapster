import re
p="out/drawing.svg"; s=open(p).read()
holes=re.findall(r'data-hole="1"[^>]*d="M(\d+),(\d+) L(\d+),(\d+) L(\d+),(\d+) L',s)
owner={"floor-1":[],"floor-2":[],"floor-3":[],"floor-4":[]}
for h in holes:
    x0,y0,_,_,x1,y1=map(int,h)
    f="floor-1" if x0<950 and y0<760 else "floor-2" if x0<1020 else "floor-3" if x0<1150 else "floor-4"
    owner[f].append(f" M{x0},{y0} L{x0},{y1} L{x1},{y1} L{x1},{y0} Z")   # other way round than the floor
for f,hs in owner.items():
    assert len(hs)==2,(f,hs)
    s,n=re.subn(rf'(id="{f}"[^>]*d="[^"]*)"',lambda m:m[1]+"".join(hs)+'"',s); assert n==1
for a,b in [("M902,1015 L928,1015","M902,1003 L928,1003"),("M1120,1015 L1146,1015","M1120,1003 L1146,1003"),
            ("L1296,1139 L1296,1165","L1314,1139 L1314,1165")]:
    assert s.count(a)==1; s=s.replace(a,b)
open(p,"w").write(s)
