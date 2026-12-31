import json
d=json.load(open('walkable.geojson'))
P=[f['geometry']['coordinates'] for f in d['features'] if f['properties']['level']==0]
def cross(axis,v,lo,hi):
  out=[]
  for poly in P:
    xs=[]
    for r in poly:
      for a,b in zip(r,r[1:]):
        p,q=(a,b) if axis=='y' else (a[::-1],b[::-1])
        if (p[1]>v)!=(q[1]>v): xs.append(p[0]+(v-p[1])*(q[0]-p[0])/(q[1]-p[1]))
    xs.sort(); out+= [(round(s),round(e)) for s,e in zip(xs[::2],xs[1::2]) if e>lo and s<hi]
  return out
G=[('y',range(778,798,2),600,680,'gate 640 N'),('y',range(778,800,2),860,930,'gate 896 N'),('y',range(1028,1050,2),860,930,'gate 896 S'),('y',range(1286,1306,2),860,930,'gate 896 door'),('y',range(1286,1306,2),1110,1190,'1152 gate'),('x',range(758,780,2),625,690,'gate 768 upper'),('x',range(1014,1034,2),625,690,'gate 1024'),('x',range(656,674,2),880,945,'balc gate'),('x',range(756,778,2),880,945,'mid gate'),('y',range(866,884,2),690,745,'small room gate')]
for ax,rg,lo,hi,n in G:
  print(n)
  for v in rg: print('  ',v,cross(ax,v+.3,lo,hi))
