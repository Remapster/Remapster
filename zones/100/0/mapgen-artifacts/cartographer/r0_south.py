import re,json
p='out/drawing.svg'; s=open(p).read()
def getd(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s); assert n==1,i
def pts(d): return re.findall(r'-?\d+,-?\d+',d)
def L(q): return 'M'+' L'.join(q)
ridge=pts(getd('wall-t7fb5b'))
a=ridge.index('816,1488'); b=ridge.index('1067,1460')
cliff=ridge[a:b+1]+'''1072,1469 1081,1474 1090,1474 1103,1470 1112,1466 1122,1465 1131,1473 1142,1485 1149,1496 1157,1499 1168,1500 1180,1497 1188,1496 1194,1503 1204,1513 1210,1524 1220,1528 1233,1527 1246,1528 1257,1525 1265,1518 1270,1507 1271,1495 1268,1483'''.split()
setd('wall-t7fb5b',L(cliff))
e=pts(getd('wall-t935ef')); setd('wall-t935ef',L(e[:e.index('1268,1483')+1]))
w=pts(getd('wall-tfe6b5')); wi=w.index('783,1488'); setd('wall-tfe6b5',L(w[:wi+1]))
subs=[x.strip() for x in getd('floor-1').split('Z') if x.strip()]
o=pts(subs[0])
i=o.index('1268,1483')
j=max(k for k,v in enumerate(o) if v=='783,1488')
out=o[:i+1]+cliff[::-1][1:]+o[j:]
keep=[]
for h in subs[1:]:
    q=[tuple(map(int,v.split(','))) for v in pts(h)]
    if max(y for x,y in q)<1450: keep.append(h)
    else: print('hole out',q[0])
setd('floor-1',' '.join(x+' Z' for x in [L(out)]+keep))
rm='''wall-t05c35 wall-t7c129 wall-tf924e wall-tbefda wall-t717b1 wall-td2407 wall-4 wall-7 wall-11 wall-12 wall-t1087f wall-t144b1
wall-tbb408 wall-tf5048 wall-t27d63 ledge-1 ledge-2 ledge-6'''.split()
s,n=re.subn(r'<g id="south-field".*?</g>\n','',s,flags=re.S); assert n==1
for r in rm:
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%r,'',s); assert n==1,r
new='<path id="floor-14" class="rm-f-floor_field" data-layer="context" fill-rule="evenodd" data-covered="no" d="M783,1488 L788,1506 L788,1520 L787,1540 L823,1540 L823,1530 L816,1515 L811,1505 L816,1488 Z"/>\n'
k=s.index('</g>',s.index('<g id="exits"')); s=s[:k]+new+s[k:]
open(p,'w').write(s)
