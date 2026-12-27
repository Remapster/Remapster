import re
p='out/decor.svg'; s=open(p).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s" [^>]*? d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i
for i,(x,y) in enumerate([(892,1357),(1238,1256),(1297,1442),(1391,1441),(862,1455)],1):
    q=[(7,3),(3,7),(-3,7),(-7,3),(-7,-3),(-3,-7),(3,-7),(7,-3)]
    setd(f'tower-hut-{i}','M'+' L'.join(f'{x+a},{y+b}' for a,b in q)+' Z')
setd('block-south','M1069,1755 L1077,1755 L1077,1763 L1069,1763 Z')
setd('gate-hut-west-fill','M929,1483 L917,1484 L909,1492 L906,1504 L911,1505 L920,1505 L926,1508 L935,1506 L939,1497 Z')
setd('gate-hut-east-fill','M1183,1481 L1196,1482 L1205,1489 L1208,1504 L1188,1506 L1179,1504 L1175,1493 Z')
open(p,'w').write(s)
