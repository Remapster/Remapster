import json
g=json.load(open('walkable.geojson'))['features'][0]['geometry']
ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
pts=[(x*4,y*4) for p in ps for r in p for x,y in [q[:2] for q in r]]
B={'rang':(640,1330,730,1380),'bat':(1050,1390,1090,1470),'xar':(690,760,840,840),'fei':(1225,500,1272,600),
'nw':(746,870,758,930),'n':(1098,870,1110,930),'mid':(1002,1030,1014,1090),'sw':(836,1194,900,1206),'e':(1190,1034,1250,1046),'s':(1066,1280,1078,1340)}
for k,(a,b,c,d) in B.items():
    q=[p for p in pts if a<=p[0]<=c and b<=p[1]<=d]
    print(k,len(q),*( [round(f(v[i] for v in q),1) for i in (0,1) for f in (min,max)] if q else []))
    if k in('rang','xar','bat','fei'):
        i=0 if k in('rang','xar') else 1
        print('  ',[(round(x),round(y)) for x,y in sorted(q,key=lambda p:p[i]*(-1 if k=='bat' else 1))[:14]])
