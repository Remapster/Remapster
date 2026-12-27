import json,heapq
from PIL import Image
im=Image.open('maps/16/heightmap.caves.webp'); j=json.load(open('maps/16/heightmap.caves.json'))['height']
k=(j['max']-j['min'])/255
def run(name,box,s,t,lim):
    x0,y0,x1,y1=[2*v for v in box]; g=im.getchannel(0).crop((x0,y0,x1,y1)); W,H=g.size; p=g.load()
    s=(2*s[0]-x0,2*s[1]-y0); t=(2*t[0]-x0,2*t[1]-y0)
    # minimax step path
    D={s:0};P={};q=[(0,s)]
    while q:
        d,c=heapq.heappop(q)
        if c==t: break
        if d>D[c]: continue
        for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
            n=(c[0]+dx,c[1]+dy)
            if 0<=n[0]<W and 0<=n[1]<H:
                e=max(d,abs(p[n]-p[c])*k)
                if e<D.get(n,99): D[n]=e;P[n]=c;heapq.heappush(q,(e,n))
    path=[t]
    while path[-1]!=s: path.append(P[path[-1]])
    path.reverse(); print(name,'largest step on the easiest way',round(D[t],2))
    print([( (a+x0)/2,(b+y0)/2,round(j['min']+p[a,b]*k,1)) for a,b in path if 1][::6])
run('west',(825,890,905,965),(900,895),(864,928),1)
run('middle',(955,890,1030,965),(958,960),(996,928),1)
run('east',(1145,955,1220,1030),(1150,965),(1186,992),1)
