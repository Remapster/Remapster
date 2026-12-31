import json,re,subprocess
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
F='out/drawing.svg'
s=subprocess.run(['git','show','HEAD:./drawing.svg'],capture_output=True,text=True).stdout or open('drawing.svg').read()
s=open('drawing.svg').read()
L={int(k):v for k,v in json.load(open('scratch/lines.json')).items()}
def pts(d): return [tuple(map(int,a.split(','))) for a in re.findall(r'-?\d+,-?\d+',d)]
def get(i): return re.search(rf'<path id="{i}"[^>]*? d="([^"]+)"',s)[1]
def put(i,d):
    global s
    s=re.sub(rf'(<path id="{i}"[^>]*? d=")[^"]+',lambda m:m[1]+d,s)
W={i:pts(get(i)) for i in re.findall(r'id="(wall-4\d\d)"',s)}
closed={i for i in W if get(i).strip().endswith('Z')}
def poly(i):
    r=[pts(x) for x in get(i).split('Z') if x.strip()]
    r=[Polygon(x) for x in r]; r.sort(key=lambda p:-p.area)
    p=r[0]
    for h in r[1:]: p=p.symmetric_difference(h)
    return p
FL={i:poly(i) for i in('floor-1','floor-2')}
def seg(w,q):
    "index i so that q is on w[i]-w[i+1]"
    P=Point(q);return min(range(len(w)-1),key=lambda i:LineString(w[i:i+2]).distance(P))
def swap(wid,new,fl='floor-1'):
    """replace the stretch of wall wid between new[0] and new[-1] (both on it) by new"""
    w=W[wid]
    c=wid in closed
    if c: w=w+[w[0]]
    n=new
    a,b=seg(w,n[0]),seg(w,n[-1])
    if a>b or (a==b and Point(w[a]).distance(Point(n[0]))>Point(w[a]).distance(Point(n[-1]))): n=n[::-1];a,b=b,a
    i,j=a,b+1
    if w[a+1]==n[0]: i=a+1
    if w[b]==n[-1]: j=b
    old=w[i:j+1]
    new2=[w[i]]+[q for q in n if q not in(w[i],w[j])]+[w[j]]
    r=Polygon(old+new2[::-1][1:-1]).buffer(0) if len(old+new2)>4 else Polygon()
    ring=old+new2[::-1]
    from shapely.ops import polygonize
    r=unary_union([p for p in polygonize(unary_union([LineString(ring)]))])
    before=FL[fl].area
    FL[fl]=FL[fl].symmetric_difference(r)
    print(wid,n[0],n[-1],'old',len(old),'floor',round(FL[fl].area-before),'region',round(r.area))
    w=w[:i]+new2+w[j+1:]
    W[wid]=w[:-1] if c else w
def T(l): return [tuple(x) for x in l]
def mid(k,p=0,a=1,b=-1): return T(L[k][p])[a:b]
swap('wall-406',[(1130,775)]+mid(1)+[(1190,818)])
swap('wall-412',[(1143,1257)]+mid(2)+[(1194,1254)])
swap('wall-416',[(939,1340)]+mid(3)+[(977,1360)])
swap('wall-403',[(471,1560)]+mid(4)+[(532,1542)])
swap('wall-414',[(809,1431)]+mid(5)+[(836,1488)])
swap('wall-419',[(1290,1634)]+mid(6)+[(1323,1672),(1333,1674)],'floor-2')
swap('wall-409',[(1129,924)]+mid(7)+[(1163,1009)])
swap('wall-408',[(1467,878)]+mid(8)+[(1490,934)])
swap('wall-415',[(650,1158)]+mid(9)+[(690,1188)])
swap('wall-404',[(654,1675)]+mid(10,0)+[(654,1733)]+[(644,1743),(635,1743)]+[(619,1732)])
swap('wall-405',[(644,1751),(652,1750),(654,1743),(662,1740),(663,1734)])
swap('wall-405',[(1399,1159)]+mid(11,0,0)+[(1414,1175)])
swap('wall-409',[(906,1077)]+mid(12,0,0)+[(952,1096)])
swap('wall-400',[(855,742)]+mid(13)+[(866,783)])
# ponds
swap('wall-410',[(1186,902),(1191,902),(1190,916),(1193,918),(1196,918),(1199,916),(1208,918),(1209,903),(1226,904)])
swap('wall-410',[(1277,999),(1272,1002),(1263,1004),(1258,1002),(1254,1004),(1255,1018),(1242,1015)])
swap('wall-416',[(984,1378),(985,1383),(970,1384),(972,1393),(970,1398),(972,1402),(984,1401),(989,1404),(995,1407)])
swap('wall-416',[(903,1428),(889,1432),(890,1420),(886,1418),(881,1420),(872,1418),(866,1416),(848,1417)])
# hollow
swap('wall-415',[(854,1077),(867,1082),(870,1083)])
west=[(830,1178),(820,1174),(825,1148),(820,1127),(808,1127),(809,1110),(818,1105),(821,1097),(838,1094),(840,1082),(848,1077),(854,1077)]
east=[(883,1110),(880,1123),(869,1132),(871,1156),(839,1164),(840,1175)]
w=W['wall-415'];sh=w[w.index((854,1077)):w.index((883,1110))+1]
hol=west+sh[1:]+east[1:]; assert Polygon(hol).is_valid
def dd(p,c=True): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if c else '')
for i in W: put(i,dd(W[i],i in closed)); assert LineString(W[i]).is_simple,i
for i,p in FL.items():
    parts=list(getattr(p,'geoms',[p])); print(i,p.is_valid,[round(q.area,1) for q in parts],'holes',[round(Polygon(r).area,1) for q in parts for r in q.interiors])
    parts=[q for q in parts if q.area>50]
    d=[]
    for q in parts:
        for r in [q.exterior,*q.interiors]:
            if Polygon(r).area<4: continue
            c=[(round(x),round(y)) for x,y in r.coords[:-1] if abs(x-round(x))+abs(y-round(y))<1e-6]
            off=[(x,y) for x,y in r.coords[:-1] if abs(x-round(x))+abs(y-round(y))>=1e-6]
            if off: print('dropped collinear',off)
            for x,y in c:
                m=min((LineString(W[k]+([W[k][0]] if k in closed else [])).distance(Point(x,y)),k) for k in W)
                if m[0]>0.8: print('  floor point off walls',(x,y),m)
            d.append(dd(c))
    put(i,' '.join(d))
f34=re.search(r'<path id="floor-34".*?/>',s)[0]
s=s.replace(f34,f34+f'\n<path id="floor-35" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{dd(hol)}"/>')
w8=re.search(r'<path id="wall-418".*?/>',s)[0]
s=s.replace(w8,w8+''.join(f'\n<path id="{i}" class="rm-s-wall" data-layer="walls" d="{dd(p,False)}"/>' for i,p in(('wall-420',west),('wall-421',east))))
open(F,'w').write(s)
P=FL['floor-1']
for r in(2.5,3,3.5,4): 
    e=P.buffer(-r);print('eroded',r,[(round(g.area),round(g.centroid.x),round(g.centroid.y)) for g in getattr(e,'geoms',[e])])
