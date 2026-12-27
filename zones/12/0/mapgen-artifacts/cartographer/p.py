s=open('scratch/draw.py').read()
def r(a,b):
  global s
  assert a in s,a; s=s.replace(a,b)
r(' R("832,998 832,1018"),',' R("832,998 832,1018"),\n R("1030,1248 1066,1248 1080,1253"),')
r('T=T.union(R("1284,811 1296,801 1320,801 1335,793 1341,786",6.5)) .','ce=R("1282,814 1296,802 1320,801 1333,795 1341,786 1344,772 1344,757 1349,744",6.5)\nT=T.union(ce.difference(box(1325,700,1400,788))) .')
r("""'z0ce':R("1341,787 1344,772 1344,757 1349,744",6.5)""","'z0ce':ce.intersection(box(1325,700,1400,788))")
r("""'z0c8':R("576,1281 577,1262 576,1246",6)""","""'z0c8':G("570,1281 571,1262 569,1246 582,1246 583,1262 582,1281")""")
r("box(690,1060,762,1130)","box(724,1060,762,1130)")
r(",box(1330,730,1345,787.5)]",",box(1325,700,1400,788)]")
r("op=unary_union(list(C.values())).buffer(1.6)","op=unary_union(list(C.values())).buffer(1.6).union(box(566,1279.4,586,1282.6)).union(box(1328,786.4,1354,789.6))")
r('"912,1123 912,1146"]','"912,1123 912,1146","742,1242 762,1242","774,1242 792,1242"]')
r("for p in geoms(poly):\n    d=","for p in geoms(poly):\n    if p.area<14: continue\n    d=")
r("  for x in ls: wl(","""  for x in ls:
    c=list(x.coords)
    for i in (0,-1):
      q=Point(c[i]);d=q.distance(E)
      if 1<d<14:
        n=E.boundary.interpolate(E.boundary.project(q));t=(n.x,n.y)
        c=[t]+c if i==0 else c+[t]
    x=LineString(c)
    wl(""")
open('scratch/draw.py','w').write(s)
