s=open("scratch/r1.py").read()
new='''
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
'''
s=s.replace("wallp={",new+"wallp={",1)
a=s.index("    big=p.area>400"); b=s.index("    d=\" \".join(S(list")
s=s[:a]+'''    if p.area>400: p=place(BIG,p,4)
    elif not p.interiors: p=place(SMALL,p,4)
    else: p=p.simplify(1.2)
'''+s[b:]
open("scratch/r1.py","w").write(s)
