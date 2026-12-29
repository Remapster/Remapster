import re
from shapely.geometry import LineString,box,Point
from shapely.strtree import STRtree
def lines():
    out=[];d=open('drawing.svg').read()
    for m in re.finditer(r'<path ([^>]*)/>',d):
        a=m.group(1)
        if 'data-layer="walls' not in a: continue
        for s in re.search(r' d="([^"]*)"',a).group(1).split('M')[1:]:
            z='Z' in s; p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)]
            if z:p.append(p[0])
            if len(p)>1: out.append(LineString(p))
    return out
LN=lines(); T=STRtree(LN)
def cross(b):
    return sum(1 for i in T.query(b) if LN[i].intersects(b))
if __name__=='__main__':
    for w,h in((199,89),(362,46)):
        for lim in(0,1,2):
            r=[]
            for y in range(480,1840,8):
                for x in range(480,1500,8):
                    b=box(x-3,y-3,x+w+3,y+h+3)
                    g=any(y<k<y+h for k in range(64,2000,128))
                    if cross(b)==lim and not g: r.append((x,y))
            s=[]
            for p in r:
                if all(abs(p[0]-q[0])>40 or abs(p[1]-q[1])>40 for q in s): s.append(p)
            print(w,lim,s)
