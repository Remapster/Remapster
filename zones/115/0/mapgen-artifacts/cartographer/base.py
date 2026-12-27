import json
from shapely.geometry import *
from shapely.ops import unary_union
import re
def walk():
    d=json.load(open('walkable.geojson'))
    return unary_union([shape(f['geometry']).buffer(0) for f in d['features'] if f['properties']['level']==0])
def traced():
    s=open('walls.svg').read(); out={}
    for m in re.finditer(r'<path ([^>]*)/>',s):
        at=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1]))
        pts=[]; subs=[]
        for c in re.finditer(r'([ML])(-?[\d.]+),(-?[\d.]+)|(Z)',at['d']):
            if c[4]: pts.append(pts[0])
            else:
                if c[1]=='M': pts=[];subs.append(pts)
                pts.append((float(c[2]),float(c[3])))
        out[at['id']]=(at,subs)
    return out
