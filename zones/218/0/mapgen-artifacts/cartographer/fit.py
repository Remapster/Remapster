import re,math,subprocess,json
from PIL import Image
S={'D-10':([(560,1265),(557,1275),(558,1284),(554,1289),(546,1293),(539,1292),(530,1294),(527,1299),(527,1309),(523,1318),(523,1325),(528,1333),(543,1328),(550,1330),(554,1334),(557,1341),(555,1348),(558,1357),(565,1362)],
 [(560,1359),(553,1346),(536,1344),(523,1333),(519,1321),(524,1289)]),
'E-12':([(565,1507),(570,1515),(576,1518),(583,1514),(590,1509),(590,1494),(594,1487),(604,1484),(609,1486),(617,1483),(622,1477),(622,1467),(625,1460),(623,1451)],
 [(571,1514),(577,1514),(583,1507),(590,1479),(599,1475),(603,1468),(623,1451)]),
'F-9':([(752,1158),(751,1166),(755,1175),(755,1186),(759,1193),(764,1197),(772,1196),(780,1199),(790,1200)],
 [(755,1164),(766,1171),(778,1175),(781,1186),(790,1199)])}
def pts(l,st=2):
  o=[]
  for a,b in zip(l,l[1:]):
    n=max(1,round(math.dist(a,b)/st)); o+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
  return o+[l[-1]]
Image.MAX_IMAGE_PIXELS=None
IM=Image.open('heightmap.L0.webp')
def grid(x0,y0,x1,y1):
  g={}
  for u in range(x0,x1+1):
    for v in range(y0,y1+1):
      q=IM.getpixel((u*4,v*4))
      if q[3]>128: g[u,v]=-32.995+q[0]/255*65.097
  return g
B={'D-10':(500,1256,590,1376),'E-12':(556,1444,644,1530),'F-9':(740,1150,800,1212)}
d=open('out/drawing.svg').read()
fl=re.search(r'id="floor-1".*? d="([^"]*)"',d).group(1)
FP=set(re.findall(r'\d+,\d+',fl))
for k,(new,old) in S.items():
  x0,y0,x1,y1=B[k]; g=grid(*B[k])
  # cliff cells: >=4 yalm difference within 4 px; mid height ~14 (D/E), 
  cl=[p for p in g if (lambda w:len(w)>4 and max(w)-min(w)>=4)([g[q] for q in ((p[0]+i,p[1]+j) for i in(-1,0,1) for j in(-1,0,1)) if q in g])]
  for n,l in(('now',new),('old',old)):
    ds=[min(math.dist(p,c) for c in cl) for p in pts(l)]
    print(k,n,'px from cliff: mean %.1f max %.1f, share within 4 px %.0f%%'%(sum(ds)/len(ds),max(ds),100*sum(x<=4 for x in ds)/len(ds)))
  print('  not in floor-1:',[p for p in new if '%d,%d'%p not in FP])
  # heights just outside old line, i.e. ground between lines
  from shapely.geometry import Polygon,Point
  poly=Polygon(old+ (new if math.dist(old[-1],new[0])<math.dist(old[-1],new[-1]) else new[::-1])).buffer(0)
  h=sorted(v for p,v in g.items() if poly.buffer(-2).contains(Point(p)))
  if h: print('  between the lines: n',len(h),'min/median/90%%/max',h[0],h[len(h)//2],h[int(len(h)*.9)],h[-1])
