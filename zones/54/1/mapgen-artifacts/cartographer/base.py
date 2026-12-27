import json,re,sys
from lxml import etree
from shapely.geometry import shape,LineString,Polygon,box
from shapely.ops import unary_union,linemerge
g=json.load(open('walkable.geojson'))
W=[(shape(f['geometry']).buffer(0),f['properties']) for f in g['features']]
def traced():
    out={}
    for grp in etree.parse('walls.svg').getroot():
        for e in grp:
            if not e.get('d'): continue
            pts=[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',e.get('d'))]
            if 'Z' in e.get('d').upper(): pts.append(pts[0])
            out[e.get('id')]=(grp.get('id')[6:],LineString(pts),e.get('data-h'),e.get('data-kind'))
    return out
T=traced()
