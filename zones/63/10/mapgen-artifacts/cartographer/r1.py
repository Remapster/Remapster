import re,io,contextlib,subprocess
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
src=open("scratch/build.py").read()
# wall points where a pool meets the wall
for a,b in (("933,1046 937,1032","933,1046 935,1039 937,1032"),("935,1093 929,1073","935,1093 930,1076 929,1073"),("933,1110 935,1093","933,1110 934,1104 935,1093"),
 ("930,1130 935,1151","930,1130 932,1138 935,1151"),("1109,1115 1097,1113","1109,1115 1103,1114 1097,1113")):
  assert a in src or b in src
  if b not in src: src=src.replace(a,b)
open("scratch/build.py","w").write(src)
f=io.StringIO()
with contextlib.redirect_stdout(f): exec(open("scratch/pools.py").read())
R=lambda s:[tuple(map(int,p.split(","))) for p in s.split()]
pools={};cur=None
for ln in f.getvalue().splitlines():
  if "area" in ln: cur=int(ln.split()[0]);pools[cur]=[]
  else: pools[cur].append(R(ln))
out=[]
S=lambda r:"M"+" L".join("%d,%d"%(round(x),round(y)) for x,y in r)+" Z"

from shapely.affinity import affine_transform,translate
BIG=Polygon(R("1035,985 1032,998 1029,1002 1029,1008 1032,1012 1045,1010 1045,1016 1050,1019 1056,1019 1066,1014 1070,1010 1070,999 1066,989 1061,988 1060,993 1063,997 1064,1004 1060,1008 1052,1005 1049,997 1041,998 1038,992 1044,987 1049,990 1050,995 1054,996 1057,994 1057,989 1051,981 1039,981"))
SMALL=Polygon(R("1113,798 1110,800 1110,806 1113,812 1120,816 1124,811 1126,804 1123,798"))
ROT=[(1,0,0,1),(0,-1,1,0),(-1,0,0,-1),(0,1,-1,0)]
def place(shape,target,gap):
  best=None
  c=shape.envelope.centroid;t=target.envelope.centroid
  for r in ROT:
    q=affine_transform(shape,(*r,0,0));k=q.envelope.centroid
    for dx in range(-3,4):
      for dy in range(-3,4):
        x=round(t.x-k.x)+dx;y=round(t.y-k.y)+dy
        z=translate(q,x,y)
        s=z.symmetric_difference(target).area+60*max(0,gap-z.distance(wall))
        if best is None or s<best[0]: best=(s,z,r,z.distance(wall))
  print(round(best[0]),best[2],round(best[3],1));return best[1]
wallp={22:"933,1046 935,1039 940,1040 944,1042 944,1049 941,1053 937,1052",25:"929,1065 933,1060 940,1062 941,1067 941,1071 935,1075 930,1076 929,1073",
29:"933,1110 934,1104 940,1104 944,1106 944,1113 941,1117 937,1116",33:"930,1130 933,1124 940,1126 941,1131 941,1135 935,1139 932,1138",
28:"1109,1115 1103,1114 1104,1107 1106,1104 1114,1103 1117,1108 1116,1113",30:"1129,1118 1124,1113 1126,1107 1134,1107 1138,1110 1140,1114 1138,1118"}
for k,v in pools.items():
  if k in wallp: d=S(R(wallp[k]))
  else:
    p=Polygon(v[0],v[1:])
    if p.area>400: p=place(BIG,p,4)
    elif not p.interiors: p=place(SMALL,p,4)
    else: p=p.simplify(1.2)
    d=" ".join(S(list(r.coords)[:-1]) for r in [p.exterior,*p.interiors])
  out.append(d)
t=src[src.index("P=lambda"):]
exec(src[:src.index("P=lambda")]+t)
t=open("out/drawing.svg").read()
i=t.index('"/>',t.index('id="floor-1"'))
t=t[:i]+" "+" ".join(out)+t[i:]
w="\n".join(f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d="{d}"/>' for n,d in enumerate(out,1))
i=t.index("</g>\n</svg>")
t=t[:i]+w+"\n"+t[i:]
open("out/drawing.svg","w").write(t)
