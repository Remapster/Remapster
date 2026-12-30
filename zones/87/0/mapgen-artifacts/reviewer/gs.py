import json,subprocess,copy
base=json.load(open('labels.json'))
def find(o):
    if isinstance(o,dict):
        if o.get('id')=='place.gold-street': return o
        for v in o.values():
            r=find(v)
            if r: return r
    if isinstance(o,list):
        for v in o:
            r=find(v)
            if r: return r
for typ,pts in {'place':[(1412,1146),(1316,1212),(1312,1213),(1540,1152),(1420,1146),(1330,1147)],'region':[(1412,1146),(1412,1147),(1424,1147),(1430,1147),(1316,1212),(1312,1212),(1340,1147),(1545,1152)]}.items():
    for x,y in pts:
        d=copy.deepcopy(base);l=find(d);l['type']=typ;l['anchor']['px'] if 'px' in l['anchor'] else None
        a=l['anchor']
        for k,v in a.items():
            if isinstance(v,list) and len(v)==2:a[k]=[x,y]
        json.dump(d,open('scratch/l.json','w'))
        o=subprocess.run(['./mgpy','svgq.py','labels','-l','scratch/l.json','--label','place.gold-street','--full'],capture_output=True,text=True).stdout
        print(typ,x,y,'|',' / '.join(o.splitlines()[:7])[:420])
