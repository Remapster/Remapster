import json
d=json.load(open('walkable.geojson'))
def rings(g):
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
boxes={'D7':(440,800,580,880),'F6':(700,660,790,760),'K6':(1370,770,1395,830),'I9':(1140,1095,1200,1220),'F10':(770,1190,830,1245)}
for i,f in enumerate(d['features']):
    for poly in rings(f['geometry']):
        xs=[p[0] for p in poly[0]];ys=[p[1] for p in poly[0]]
        bb=(min(xs),min(ys),max(xs),max(ys))
        for n,b in boxes.items():
            pts=[p for p in poly[0] if b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3]]
            if pts: print(n,i,{k:v for k,v in f['properties'].items() if len(str(v))<60},'piece',[round(v) for v in bb],'in box x',min(p[0] for p in pts),max(p[0] for p in pts),'y',min(p[1] for p in pts),max(p[1] for p in pts))
