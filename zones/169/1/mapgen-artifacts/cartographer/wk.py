import json
from shapely.geometry import shape,Point
g=json.load(open('walkable.geojson'))
fs=[(f['properties']['level'],f['properties']['piece'],f['properties']['h'],shape(f['geometry'])) for f in g['features']]
print(g['units'],fs[0][3].bounds)
u=1
for n,x,y in [('arch N',1184,772),('sump W',922,736),('sump mid',1120,1120),('sump b',1114,1120),('br hole',992,792),('br',992,800),('arch992',992,954),('928',928,1030),('1112',1112,992),('848',851,1120),('1084',1083,1184),('1324',1325,928),('w land',720,1120),('e land',816,1120),('hall mid',768,1120),('w tun',700,1120),('neck',693,1120),('pillar',1056,1056),('ring',1051,1056),('chan e',1274,1120),('alc',941,753),('alc2',937,753),('shaft',955,722)]:
    print(n,x,y,[(a,b,h) for a,b,h,s in fs if s.buffer(0).contains(Point(x,y))])
