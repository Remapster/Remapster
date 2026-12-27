import re,json
from shapely.geometry import Polygon
f='out/drawing.svg'; s=open('scratch/r0.svg').read()
def P(t): return Polygon([tuple(map(float,q.split(','))) for q in t.split()])
def dd(t,z=False): return 'M'+' L'.join(t.split())+(' Z' if z else '')
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
def after(i,x):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]*/>)'%i,lambda m:m[1]+'\n'+x,s); assert n==1,i
def W(i,d,x=''): return f'<path id="{i}" class="rm-s-wall" data-layer="walls"{x} d="{d}"/>'
# F007, F008
setd('ledge-44',dd("1027,1394 1028,1380 1032,1372 1044,1370 1048,1362 1051,1357 1050,1353 1042,1353 1033,1352"))
setd('ledge-46',dd("1102,1304 1104,1311 1107,1316 1104,1321 1098,1324 1090,1319"))
# F006
setd('ledge-42',dd("1081,1177 1076,1182 1077,1188")); after('ledge-42',W('ledge-55',dd("1076,1198 1077,1204 1079,1210")))
# F003
after('ledge-50',W('ledge-56',dd("657,948 664,949 668,947 674,946")))
# F004
B={'101':"1191,986 1197,986 1199,992 1197,998 1189,998 1184,996 1184,992 1190,990",
   '102':"1183,1057 1189,1057 1191,1063 1189,1069 1178,1069 1177,1064 1182,1062",
   '103':"1242,1236 1248,1233 1253,1236 1254,1246 1248,1247 1246,1242 1242,1240"}
setd('ledge-51',dd("1189,967 1190,978 1191,986")); setd('ledge-52',dd("1159,1061 1172,1062 1177,1064")); setd('ledge-53',dd("1223,1243 1234,1241 1242,1240"))
for l,k in (('ledge-51','101'),('ledge-52','102'),('ledge-53','103')): after(l,W('wall-'+k,dd(B[k],True)))
m=re.search(r'<path id="floor-70"[^>]* d="([^"]*)',s); setd('floor-70',m[1]+' '+' '.join(dd(v,True) for v in B.values()))
# F005
foot="1114,871 1118,867 1124,867 1129,872 1130,879 1126,883 1118,882 1114,878"
pil="1140,872 1145,867 1153,867 1158,873 1161,882 1156,889 1149,891 1142,886 1140,879"
isl=P(' '.join(re.findall(r'\d+,\d+',re.search(r'id="wall-t6e51c"[^>]* d="([^"]*)',s)[1]))).buffer(0).difference(P(pil).buffer(.01))
isl=max(getattr(isl,'geoms',[isl]),key=lambda g:g.area)
pts=[(round(x),round(y)) for x,y in isl.exterior.coords[:-1]]
pts=[p for i,p in enumerate(pts) if p!=pts[i-1] and p not in((1146,889),(1147,867))]
# walls: shore only, open where the pillar's outline stands
on=[P(pil).exterior.distance(__import__('shapely').Point(p))<1 for p in pts]; print(list(zip(pts,on)))
t=' '.join(f'{x},{y}' for x,y in pts)
setd('floor-69',dd(t,True)+' '+dd(foot,True))
n=len(pts); st=next(i for i in range(n) if on[i] and not on[(i+1)%n]); run=[pts[st]]
i=(st+1)%n
while True:
    run.append(pts[i])
    if on[i]: break
    i=(i+1)%n
setd('wall-t6e51c',dd(' '.join(f'{x},{y}' for x,y in run)))
u=' data-unreached="1"'
after('wall-t6e51c',W('wall-104',dd(pil,True),u)+'\n'+W('wall-105',dd(foot,True),u))
# F001
setd('floor-78',dd("1283,794 1316,794 1316,806 1283,806",True)); setd('floor-77',dd("1113,1475 1126,1475 1126,1508 1113,1508",True))
open(f,'w').write(s)
A=[("F007",["ledge-44"],"The ledge now runs from (1044, 1370) along the foot of the cliff and west to the shore line at (1033, 1352), where it ends. The two terraces stay joined east of it."),
("F001",["floor-77","floor-78"],"Both ways end straight now: floor-78 east at x 1316, floor-77 south at y 1508, about 33 px past the exit each. The bends beyond are left out."),
("F004",["ledge-51","ledge-52","ledge-53","wall-101","wall-102","wall-103","floor-70"],"Each boulder is a closed outline with no floor inside, shaped after the heights, and the ledge runs from the wall to it."),
("F006",["ledge-42","ledge-55"],"Two short ledges, open between y 1188 and 1198."),
("F003",["ledge-56"],"A short ledge from the shore at (657, 948) to (674, 946). The way up beside it, x 676 to 684, stays open."),
("F005",["floor-69","wall-t6e51c","wall-104","wall-105"],"Both rocks are closed pale outlines with no floor inside. The west foot looks hollow in the reef trim, but in 3D it is solid."),
("F008",["ledge-46"],"The ledge goes on to the shore line and ends there at (1102, 1304). The west end is as it was.")]
json.dump([{"id":i,"reply":"fixed","text":t,"changed":c} for i,c,t in A],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json')); h=[e for e in h if e['id']!='low-knob']
for e in h:
    if e['id']=='rocks' and 'gate chambers' not in e['text']: e['text']+=" The same goes for the boulders in the three gate chambers and the two rocks on the islet at (1124,865)."
h=[e for e in h if e['id']!='exit-ways']
h.append({"id":"exit-ways","for":["decorator"],"text":"The ways past the two exits to Caedarva Mire end straight now: east at (1316,800), south at (1120,1508). The arrows start at those ends."})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read(); r=r.replace("round r0\n\nThere were no remarks and no findings.","round r1\n\n**Round r1.** Seven findings (F001, F003 to F008), all fixed; what was done with each is in replies.json. There are no remarks. The rest of the drawing is as in r0."); open('out/report.md','w').write(r)
