import re
p='out/decor.svg'; s=open(p).read()
def smooth(d):
    P=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
    n=len(P); out=f'M{P[0][0]},{P[0][1]}'
    for i in range(n):
        a,b,c,e=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        k=8
        h=(b[0]+(c[0]-a[0])/k,b[1]+(c[1]-a[1])/k); g=(c[0]-(e[0]-b[0])/k,c[1]-(e[1]-b[1])/k)
        out+=' C%.1f,%.1f %.1f,%.1f %d,%d'%(*h,*g,*c)
    return out+' Z'
def f(m):
    a,d=m.group(1),m.group(2)
    return (f'<path id="water-{a}" data-layer="water" class="rm-f-pond" d="{d}"/>\n'
            f'<path id="pond-edge-{a}" data-layer="decorations" class="rm-s-water_edge" d="{smooth(d)}"/>')
s,n=re.subn(r'<path id="water-([a-z-]+)" data-layer="water" class="rm-f-pond rm-s-water_edge" d="([^"]+)"/>',f,s)
print(n); open(p,'w').write(s)
