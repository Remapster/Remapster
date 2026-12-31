import json
M={'F-8':(816,994),'G-9':(871,1100),'H-7':(1039,917),'H-8':(1041,994),'I-8':(1168,963),'H-9':(1082,1197),'I-10':(1167,1218),'G-10a':(857,1229),'G-10b':(871,1323),'H-10':(987,1324),'H-11':(1040,1346)}
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
seen=set()
for n,(x,y) in M.items():
  print(n)
  for i,f in enumerate(d['features']):
    g=f['geometry'];c=g['coordinates']
    L=[c] if g['type']=='LineString' else c
    if any(abs(p[0]-x)<9 and abs(p[1]-y)<9 for l in L for p in l):
      seen.add(i);print('  ',f['properties'],c)
print('OTHER drops')
for i,f in enumerate(d['features']):
  if i not in seen and 'drop' in str(f['properties'].get('kind','')): print(f['properties'],f['geometry']['coordinates'][:1],f['geometry']['coordinates'][-1:])
