import json
d=json.load(open('stops.geojson'))
for n,b in {'C-7':(390,790,430,850),'K-14':(1315,1755,1365,1785),'B-13':(270,1645,295,1685),'canal door':(1015,380,1050,415)}.items():
    print(n)
    for x in d['features']:
        c=x['geometry']['coordinates']
        if x['properties']['kind']!='unseen': continue
        ps=c if isinstance(c[0][0],(int,float)) else [p for q in c for p in q]
        if any(b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3] for p in ps): print(' ',[[round(v) for v in p] for p in ps],x['properties'])
