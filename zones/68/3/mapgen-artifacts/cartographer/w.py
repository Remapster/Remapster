import json
d=json.load(open('walkable.geojson'))
f=d['features'][0]['geometry']['coordinates']
def ins(p,r):
  c=False
  for a,b in zip(r,r[1:]+r[:1]):
    if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
  return c
for r in f[1:]: print('hole',[min(q[0] for q in r),min(q[1] for q in r),max(q[0] for q in r),max(q[1] for q in r)])
for p in [(1068,1310),(1050,1310),(960,900),(900,1090),(870,1280),(880,1280),(1054,738),(960,980),(860,985),(866,980)]: print(p,ins(p,f[0]) and not any(ins(p,r) for r in f[1:]))
