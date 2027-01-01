import json
p='out/labels.json'; d=json.load(open(p,encoding='utf-8'))
d['labels'].append({"anchor":{"map":[1062,928]},"id":"teleport-name.walk-of-echoes",
 "label":{"align":"right","offset":[-57,0],"text":"Walk of Echoes","valign":"middle","wrap":91},
 "leader":{"attach":"right","points":[],"shape":"straight","start":"dot"},
 "note":"brief: table of exits, Walk of Echoes (298) at (1056, 928); outside the court, where its two lines do not fit clear of the walls and the grid line at y 960","type":"door"})
json.dump(d,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
for x in json.load(open('stops.geojson'))['features']:
    q=x['properties']
    if q['kind']=='drop': c=x['geometry']['coordinates']; print(c[0],c[-1],{k:v for k,v in q.items() if k not in('kind','stops')})
