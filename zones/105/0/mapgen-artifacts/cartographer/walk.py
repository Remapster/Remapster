g=json.load(open('walkable.geojson'))
W=Image.new('1',(H.shape[1],H.shape[0]));d=ImageDraw.Draw(W)
for f in g['features']:
    if f['properties']['level']==0:
        c=f['geometry']['coordinates']
        d.polygon([((x-X0)*k,(y-Y0)*k) for x,y in c[0]],fill=1)
        for h in c[1:]: d.polygon([((x-X0)*k,(y-Y0)*k) for x,y in h],fill=0)
W=nd.binary_closing(np.array(W),iterations=int(1.5*k))
