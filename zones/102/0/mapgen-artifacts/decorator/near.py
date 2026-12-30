import re,math
s=open('drawing.svg').read()
W=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]*?class="rm-s[^>]*? d="([^"]+)"',s):
    P=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    W.append((m[1],P))
def near(x,y,only=None):
    best=(1e9,)
    for i,P in W:
        if only and not i.startswith(only): continue
        for a,b in zip(P,P[1:]):
            L=math.dist(a,b)
            if not L: continue
            t=max(0,min(1,((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))[path]))
            q=(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])); d=math.dist(q,(x,y))
            if d<best[0]: best=(d,i,q,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))
    return best
if __name__=='__main__':
    for x,y,n in [(487,616,'W'),(440,725,'NE'),(720,722,'SE'),(740,900,'N'),(997,965,'N'),(540,1028,'E'),(689,1042,'SW'),(964,1274,'S'),(1244,745,'E'),(1397,840,'NW'),(1498,1282,'E'),(1434,1398,'E')]:
        print(x,y,n,near(x,y))
