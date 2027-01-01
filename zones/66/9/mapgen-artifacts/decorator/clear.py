import re,sys
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
S=.9
crown=[(16,2),(20.5,12),(18.6,11.8),(24,21),(21.6,20.8),(27.4,31),(24.8,30.8),(30.4,41),(23,43.4),(16,44),(9,43.4),(1.6,41),(7.2,30.8),(4.6,31),(10.4,20.8),(8,21),(13.4,11.8),(11.5,12)]
trunk=[(14.6,54),(15,44),(17,44),(17.4,54),(16,54.6)]
W={'rm-s-wall':3,'rm-s-wall_built':3,'rm-s-step':2,'rm-s-decoration':2,'rm-s-building':2.5}
def lines():
    out=[]
    for f in('drawing.svg','out/decor.svg'):
        for m in re.finditer(r'<path ([^>]*)>',open(f).read()):
            a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[1])); w=[W.get(c,2) for c in a.get('class','').split() if c.startswith('rm-s-')]
            if not w: continue
            for sub in re.split(r'(?=M)',a['d']):
                p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
                if 'Z' in sub and p:p.append(p[0])
                if len(p)>1: out.append((a['id'],LineString(p),w[0]/2,a['data-layer'],a['class']))
    return out
L=lines()
own={1:'wall-9',2:'wall-10',3:'wall-11',4:'wall-12',5:'wall-13',6:'wall-14'}
def shape(x,y,s=S): return [Polygon([(x+(a-16)*s,y+(b-54)*s) for a,b in q]) for q in(crown,trunk)]
def near(n,x,y,s=S):
    g=unary_union(shape(x,y,s)); return sorted((round(g.distance(l)-h,1),i,la) for i,l,h,la,c in L if i!=own[n])[:4]
if __name__=='__main__':
    for n,(x,y) in {1:(907,915),2:(1153,915),3:(1148,967),4:(1023,978),5:(1086,1020),6:(955,1234)}.items():
        print(n,x,y,near(n,x,y))
    print('4 now',near(4,1023,974))
    for dx in range(-3,4):
        for dy in range(0,6):
            d=near(4,1023+dx,974+dy)[0]
            if d[0]>=1.5: print(4,dx,dy,d)
