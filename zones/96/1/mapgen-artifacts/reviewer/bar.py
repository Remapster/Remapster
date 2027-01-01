import json,re,math
d=json.load(open('barriers.geojson'))['features']
lines=[]
for m in re.finditer(r"<path ([^>]*)>",open('drawing.svg').read()):
  a=m.group(1); i=re.search(r'id="([^"]+)"',a)
  if not i or not re.match(r'wall|ledge',i.group(1)): continue
  p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',re.search(r'(?:^|\s)d="([^"]+)"',a).group(1))]
  if len(p)>1: lines.append((i.group(1),p))
def sd(q,a,b):
  dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
  t=0 if L==0 else max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/L))
  return math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy)
def near(q): return min((min(sd(q,p[k],p[k+1]) for k in range(len(p)-1)),n) for n,p in lines if len(p)>1)
print(d[0]['properties'])
out=[]
for f in d:
  c=f['geometry']['coordinates']
  while isinstance(c[0][0],list): c=[x for y in c for x in y]
  ds=[near(q)[0] for q in c]
  xs=[q[0] for q in c];ys=[q[1] for q in c]
  far=sum(x>6 for x in ds)/len(ds)
  if far>.5: out.append((max(max(xs)-min(xs),max(ys)-min(ys)),(min(xs),min(ys),max(xs),max(ys)),round(min(ds),1),{k:v for k,v in f['properties'].items() if k!='id'}))
out.sort(key=lambda o:-o[0])
print(len(d),len(out))
for o in out[:45]: print(o)
