s=open('scratch/extra.py').read()
s=s.replace("def chain(","""EXT={(1241,728):(1240,723),(839,935):(845,937),(984,965):(979,965),(1497,1240):(1496,1235),(857,1336):(856,1331),(453,541):(452,531),(763,669):(764,661),(919,1274):(915,1274),(1091,1243):(1100,1243),(1051,995):(1052,1004),(773,1123):(773,1132),(1523,807):(1548,812),(632,1189):(627,1189),(891,1411):(890,1420),(1433,1399):(1431,1421),(571,1123):(572,1134)}
rock=unary_union([LineString(r.exterior.coords) for r in [outer]+R])
def reach_wall(p):
    'a ledge that runs on to the rock ends on a point of its line'
    q=Point(EXT[p]); c=rock.interpolate(rock.project(q)); return (round(c.x),round(c.y))
def chain(""",1)
s=s.replace("        wall('ledges'","""        if k==0 and s[0] in EXT: p=[reach_wall(s[0])]+p
        if k==len(out)-1 and s[-1] in EXT: p=p+[reach_wall(s[-1])]
        wall('ledges'""",1)
s=s.replace("chain('599f0'","""wall('ledges','ledge-t4f9d4',P('570,1106 569,1116 571,1123')+[reach_wall((571,1123))])
chain('599f0'""",1)
open('scratch/extra.py','w').write(s)
