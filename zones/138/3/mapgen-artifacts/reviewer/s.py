import json,math
A={'north-w':(980,938,'E'),'north-e':(1004,951,'W'),'south-w':(980,1026,'E'),'south-e':(1004,1048,'W'),'west-n':(940,980,'S'),'west-s':(968,1004,'N'),'east-n':(1026,980,'S'),'east-s':(1046,1004,'N')}
F=json.load(open('stops.geojson'))['features']
for n,(x,y,w) in A.items():
    r=[]
    for f in F:
        p=f['properties']
        if p['kind']!='drop':continue
        c=f['geometry']['coordinates']
        for a,b in zip(c,c[1:]):
            dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
            if not L: continue
            t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/L))
            d=math.hypot(a[0]+t*dx-x,a[1]+t*dy-y)
            r.append((round(d,1),p.get('down_to'),p['h'],p['way_back'],'left side dir',(round(dy,1),round(-dx,1))))
    print(n,w,min(r,key=lambda q:q[0]))
