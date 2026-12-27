import json,sys
sys.path.insert(0,'scratch')
def rdp(p,t):
    if len(p)<3: return p
    (ax,ay),(bx,by)=p[0],p[-1]; dx,dy=bx-ax,by-ay; L=(dx*dx+dy*dy)**.5
    best,bi=-1,0
    for i,(x,y) in enumerate(p[1:-1],1):
        d=abs((x-ax)*dy-(y-ay)*dx)/L if L else ((x-ax)**2+(y-ay)**2)**.5
        if d>best: best,bi=d,i
    if best<=t: return [p[0],p[-1]]
    return rdp(p[:bi+1],t)[:-1]+rdp(p[bi:],t)
g=json.load(open('walkable.geojson'))
R=[[tuple(q[:2]) for q in f['geometry']['coordinates'][0]][:-1] for f in g['features'] if f['properties']['level']==0]
cuts=[[((640,1111),(640,1129)),((768,1065),(768,1047)),((1216,1193),(1216,1175)),((1472,1321),(1472,1303)),((1577,1152),(1559,1152)),((1024,1047),(1024,1065)),((1280,873),(1280,855))],
      [((919,768),(937,768)),((1047,704),(1065,704))]]
for r,cs in zip(R,cuts):
    near=lambda p:min(range(len(r)),key=lambda i:(r[i][0]-p[0])**2+(r[i][1]-p[1])**2)
    ix=[(near(a),near(b)) for a,b in cs]
    for k in range(len(ix)):
        a=ix[k][1]; b=ix[(k+1)%len(ix)][0]
        seg=r[a:b+1] if a<=b else r[a:]+r[:b+1]
        s=rdp(seg,2.3)
        print('SEG',len(seg),len(s)); print(' '.join('%d,%d'%(round(x),round(y)) for x,y in s))
