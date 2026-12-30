import json
f=json.load(open('stops.geojson'))
for x in f['features']:
    g=x['geometry'];c=g['coordinates']
    pts=c if g['type']=='LineString' else [p for l in c for p in l]
    print(x['properties'],pts[0],pts[-1])
import re
d=open('drawing.svg').read();e=open('decor.svg').read()
fb={r['id']:r['text'] for n in('cartographer','decorator') for r in json.load(open(n+'.feedback.json'))['remarks'] if r['id']=='southwest-pool-is-water' for r in [dict(r,id=n)]}
for n,t in fb.items():
    for p in re.findall(r'd="([^"]+)"',t): print(n,p in d or p in e)
print(re.findall(r'id="((?:ledge|wall)-\d+)"',d),'data-pit' in d)
