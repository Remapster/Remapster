import json,re
from PIL import Image,ImageDraw
g=json.load(open('walkable.geojson'))
print(g.keys(), len(g['features']), g['features'][0]['properties'], str(g['features'][0]['geometry'])[:200])
W=Image.new('L',(2048,2048),0);dw=ImageDraw.Draw(W)
s=open('drawing.svg').read()
F=Image.new('L',(2048,2048),0);df=ImageDraw.Draw(F)
for m in re.finditer(r'<path id="(floor-[^"]*)"[^>]*? d="([^"]*)"',s):
    for sub in re.split(r'(?=M)',m[2]):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',sub)]
        if len(n)>=6: df.polygon(list(zip(n[::2],n[1::2])),fill=1)
json.dump(0,open('/dev/null','w'))
import collections
print(collections.Counter(str({k:v for k,v in f['properties'].items() if k in('level','reached','kind','walked','reach')}) for f in g['features']).most_common(8))
for f in g['features']:
    geo=f['geometry']; ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    if f['properties'].get('reached') is False: continue
    for p in ps:
        for i,r in enumerate(p): dw.polygon([tuple(c[:2]) for c in r],fill=1 if i==0 else 0)
W.save('scratch/w.png');F.save('scratch/f.png')
