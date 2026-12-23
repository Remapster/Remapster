s=open('scratch/w/build.py').read()
s=s.replace("""def poly(a,i,pts,cls): add(""","""def poly(a,i,pts,cls):
    from shapely.geometry import Polygon
    if cls==G:
        q=Polygon(pts).buffer(-1.5,join_style='mitre'); pts=[(round(x,1),round(y,1)) for x,y in list(q.exterior.coords)[:-1]]
    add(""")
s=s.replace("t=open('decor.svg')","""line('great-tower','ring.wall-west',(1072.4,1248.4),(1089,1287),'rm-s-building')
line('great-tower','ring.wall-east',(1139,1212),(1157,1248),'rm-s-building')
t=open('decor.svg')""",1)
open('scratch/w/build.py','w').write(s)
