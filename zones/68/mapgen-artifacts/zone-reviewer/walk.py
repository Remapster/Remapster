import json
def rings(m):
  g=json.load(open(f'maps/{m}/walkable.geojson'))
  for f in g['features']:
    ge=f['geometry'];ps=ge['coordinates'] if ge['type']=='MultiPolygon' else [ge['coordinates']] if ge['type']=='Polygon' else []
    for p in ps:
      for i,r in enumerate(p): yield f['properties'],i,r
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
def inside(x,y,r):
  c=False
  for a,b in zip(r,r[1:]+r[:1]):
    if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
  return c
print(json.load(open('maps/2/walkable.geojson'))['features'][0]['properties'])
pts={1:[(951,1090),(1021,1083),(1078,1073),(1108,1117),(1025,1147),(1086,1147),(985,1120)],2:[(1202,1088),(1217,1127),(1287,1138),(1269,1152),(1213,1169),(1326,893),(1381,869),(1430,931),(1400,954),(1422,970),(1250,1115),(1376,930),(768,1024)],3:[(953,1218),(981,1265),(954,1279),(957,1310),(977,1346),(925,1250),(930,1310),(900,900),(866,1280),(880,1280)],4:[(1010,1016),(1081,1005),(1101,1025),(1025,1063),(1038,1097),(1055,1055)],5:[(815,938),(844,958),(828,992),(770,992),(782,992),(835,1055)],7:[(1412,796),(1264,857),(1283,869),(1361,866),(1310,828),(1390,830),(830,1250)]}
for m,ps in pts.items():
  R=list(rings(m))
  for x,y in ps:
    ins=[(i,round(area(r))) for q,i,r in R if inside(x,y,r)]
    print(m,(x,y),ins)
