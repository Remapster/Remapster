import json,sys
g=json.load(open('walkable.geojson'))
x0,y0,x1,y1,s=map(float,sys.argv[1:6])
polys=[]
for f in g['features']:
  if f['properties']['level']!=0: continue
  c=f['geometry']['coordinates']
  polys+= c if f['geometry']['type']=='MultiPolygon' else [c]
def inside(x,y):
  n=False
  for p in polys:
    for r in p:
      for (a,b),(c,d) in zip(r,r[1:]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: n=not n
  return n
y=y0
while y<=y1:
  x=x0;l=''
  while x<=x1: l+='#' if inside(x,y) else '.'; x+=s
  print(int(y),l); y+=s
