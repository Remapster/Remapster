import json,math
def dp(p,e):
    if len(p)<3:return p
    a,b=p[0],p[-1];L=math.dist(a,b) or 1e-9
    ds=[abs((b[0]-a[0])*(a[1]-q[1])-(a[0]-q[0])*(b[1]-a[1]))/L if L>1e-6 else math.dist(a,q) for q in p[1:-1]]
    m=max(ds)
    if m<=e:return [a,b]
    i=ds.index(m)+1
    return dp(p[:i+1],e)[:-1]+dp(p[i:],e)
B={'cave-field':(868,930,960,992),'bigfield-w':(996,1055,1025,1150),'ne-east':(970,822,1050,895),'ne-west':(915,840,1006,900),'wt-west':(740,1070,830,1150),'wt-east':(1215,1090,1308,1180)}
fs=json.load(open('reachable.geojson'))['features']
for n,(a,b,c,d) in B.items():
    print('==',n)
    for f in fs:
        g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for q in ps:
            for r in q:
                if len(r)<100: continue
                run=[]
                k=next((i for i,p in enumerate(r) if not(a<p[0]<c and b<p[1]<d)),0)
                for p in r[k:]+r[:k+1]:
                    if a<p[0]<c and b<p[1]<d: run.append(p)
                    else:
                        if len(run)>6: print(' '.join('%d,%d'%(round(x),round(y)) for x,y in dp(run,1.2)))
                        run=[]
