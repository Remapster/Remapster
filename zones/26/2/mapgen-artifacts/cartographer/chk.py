import json
from shapely.geometry import shape,Point
fs=[(f['properties'],shape(f['geometry'])) for f in json.load(open('walkable.geojson'))['features']]
for n,p in dict(stubNW=(761,945),stubW=(700,1018),stubE=(875,948),wtunnel=(754,1152),etunnel=(915,1152),chan=(828,1152),basin=(885,1150),br1=(806,1152),br2=(852,1152),under=(845,1062),gapE=(1140,1187),rim=(1130,1202)).items():
    print(n,[(q['level'],q['piece'],q['h']) for q,g in fs if g.buffer(.5).contains(Point(p))])
print([ (q['piece'],g.bounds) for q,g in fs if g.area>5])
