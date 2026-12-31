import re,json
P=[("f8",817,994),("g9",871,1100),("h7",1039,915),("h8",1041,996),("i8",1168,963),("h9",1080,1197),("i10",1168,1219),("g10w",857,1228),("g10e",870,1323),("h10",984,1324),("h11",1041,1348)]
L=open('drawing.svg').read().split('\n')
for n,x,y in P:
    print('==',n,x,y)
    for l in L:
        m=re.search(r' d="([^"]+)"',l)
        if not m: continue
        v=[float(t) for t in re.findall(r'-?\d+\.?\d*',m[1])]
        pts=list(zip(v[::2],v[1::2])) 
        near=[p for p in pts if abs(p[0]-x)<16 and abs(p[1]-y)<16]
        if near: print(re.search(r'id="([^"]+)"',l)[1], (re.search(r'class="([^"]+)"',l) or [0,''])[1],near)
    
d=json.load(open('stops.geojson'))
for f in d['features']:
    if 'drop' in json.dumps(f['properties']): print(f['properties'],f['geometry']['coordinates'][:2],f['geometry']['coordinates'][-1])
