import re,json
G=dict(c0=(1403,1172),c1=(1345,1116),c2=(1350,1055),c3=(1088,1096),c4=(1213,880),c5=(1086,780),c6=(684,762),c7=(798,623),c8=(721,598),c9=(768,1086),ca=(1434,1078))
f={x['id']:x for x in json.load(open('features.geojson'))['features']}
d=open('drawing.svg').read()
for g,(X,Y) in G.items():
    print('##',g,X,Y,json.dumps(f['door._2'+g]['geometry']),{k:v for k,v in f['door._2'+g]['properties'].items() if k!='id'})
    for m in re.finditer(r'<(path|polyline|line|rect)\b[^>]*>',d):
        t=m.group(0); i=re.search(r'id="([^"]*)"',t); p=re.search(r' d="([^"]*)"',t)
        if not p: continue
        P=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',p.group(1))]
        c=re.search(r'class="([^"]*)"',t)
        n=[q for q in P if abs(q[0]-X)<16 and abs(q[1]-Y)<16]
        if n: print('  ',i and i.group(1),c and c.group(1),n)
