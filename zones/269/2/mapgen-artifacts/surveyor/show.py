import json
g={(int(a),int(b)):(f,s) for a,b,f,s in json.load(open('scratch/grid.json'))}
for name,fn in(('floor max',lambda f,s:max(f)),('floor min',lambda f,s:min(f)),('roof',lambda f,s:min([h for h,_ in s if h>max(f)+3],default=99))):
    print(name); print('    '+''.join('%3d'%(u%1000) for u in range(162,336,2)))
    for v in range(186,311,2):
        print('%3d '%v+''.join('%3s'%(int(round(-fn(*g[u,v]))) if g[u,v][0] else '.') for u in range(162,336,2)))
