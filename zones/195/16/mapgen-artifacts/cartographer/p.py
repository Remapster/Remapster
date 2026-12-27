s=open('scratch/draw.py').read()
s=s.replace("geoms=[g for g in N.geoms if g.area>150]+[east]","""past=[box(*b) for b in ((915,890,950,936),(1319,1045,1350,1078),(1767,790,1795,822),(700,1164,744,1194),(522,444,554,490),(330,1176,362,1220))]
geoms=[g for g in N.geoms if g.area>150 and not any(g.representative_point().within(b) for b in past)]+[east]""")
s=s.replace("""    assert b.geom_type=='Polygon',(a,b.geom_type,[x.bounds for x in b.geoms])
    rings=[list(r.coords) for r in [b.exterior]+list(b.interiors)]
""","""  for b in getattr(b,'geoms',[b]):
    rings=[list(r.coords) for r in [b.exterior]+list(b.interiors)]
""")
open('scratch/draw.py','w').write(s)
