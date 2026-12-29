import json,numpy as np
H=np.load('scratch/H.npy');M=np.load('scratch/M.npy')
d=json.load(open('out/trim.json'));fs=json.load(open('walkable.geojson'))['features']
for i,t in enumerate(d['trims'][1]['target']):
    a,b,c,e=t['box'];s=slice(int(b*4),int(e*4)),slice(int(a*4),int(c*4))
    h=H[s];ok=~np.isnan(h)
    print(i,t['box'],t.get('h'),'top-surface land',ok.sum()/16,'reached',M[s].sum()/16, 'h',(np.percentile(h[ok],[0,50,100]).round(0) if ok.any() else None))
