import re
p='out/drawing.svg'; s=open(p).read()
def pts(d): return [tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',d)]
def area(r): return sum(r[i][0]*r[(i+1)%len(r)][1]-r[(i+1)%len(r)][0]*r[i][1] for i in range(len(r)))
def d_of(i): return re.search(r'id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
def ring(r): return 'M'+' L'.join('%d,%d'%q for q in r)+' Z'
def put(i,new):
    global s; old=d_of(i); s=s.replace('id="%s"'%i+s.split('id="%s"'%i)[1].split('/>')[0],('id="%s"'%i+s.split('id="%s"'%i)[1].split('/>')[0]).replace(old,new))
# wall-4 to its true corner, floor-2 along it
old='L724,953 L750,935'; new='L724,955 L731,950 L737,947 L741,941 L750,935'
assert s.count(old)==2; s=s.replace(old,new)
trunk=[(726,940),(729,941),(730,943),(727,947),(724,947),(723,943)]
def holes(fl,rs):
    d=d_of(fl); o=area(pts(d))
    for r in rs:
        if area(r)*o>0: r=r[::-1]
        d+=' '+ring(r)
    put(fl,d)
holes('floor-2',[trunk])
holes('floor-1',[pts(d_of(i)) for i in ('ledge-t2fda2','ledge-t6ecab','ledge-1','ledge-t0d5c0')])
open(p,'w').write(s)
