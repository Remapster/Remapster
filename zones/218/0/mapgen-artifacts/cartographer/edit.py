import re
p='out/drawing.svg'; s=open(p).read()
def getd(i): return re.search(r'id="%s"[^>]*? d="([^"]+)"'%i,s)[1]
def setd(i,d):
    global s; s=s.replace(getd(i),d,1)
def rep(i,a,b):
    d=getd(i); assert d.count(a)==1,(i,a,d.count(a)); setd(i,d.replace(a,b))
# floor: trench holes out
rings=re.findall(r'M[^M]+',getd('floor-1')); assert len(rings)==17
setd('floor-1',' '.join(r.strip() for k,r in enumerate(rings) if not 3<=k<=13))
setd('floor-2',re.findall(r'M[^M]+',getd('floor-2'))[0].strip())
# closed cave mouths, floor
rep('floor-1','L1068,590 L1070,566 L1073,564 L1079,566 L1081,563 L1079,560 L1063,564','L1068,590 L1068,575 L1063,564')
rep('floor-1','L1484,665 L1489,650 L1483,648 L1484,656 L1481,659 L1461,654','L1484,665 L1478,660 L1461,654')
rep('floor-1','L1438,909 L1451,910 L1450,919 L1454,921 L1457,916 L1452,902','L1438,909 L1445,908 L1452,902')
rep('floor-1','L1658,974 L1672,973 L1676,976 L1675,984 L1681,982 L1676,967','L1658,974 L1667,972 L1676,967')
rep('floor-1','L1013,1298 L1033,1293 L1036,1296 L1034,1303 L1038,1305 L1041,1300 L1036,1286','L1013,1298 L1026,1293 L1036,1286')
# walls
rep('wall-133','M1081,559 L1075,558 L1069,560 L1068,563 L1063,564','M1063,564')
rep('wall-137','L1068,590 L1070,568','L1068,590 L1068,575 L1063,564')
rep('wall-137','M1482,658 L1481,659 L1461,654','M1484,665 L1478,660 L1461,654')
rep('wall-139','L1484,665 L1489,650 L1487,649','L1484,665')
rep('wall-136','L1438,909 L1444,909','L1438,909 L1445,908 L1452,902')
rep('wall-138','M1453,921 L1457,917 L1456,913 L1452,902','M1452,902')
rep('wall-138','L1658,974 L1670,973','L1658,974 L1667,972 L1676,967')
rep('wall-139','M1679,985 L1682,979 L1681,973 L1677,969 L1676,967','M1676,967')
rep('wall-135','L1013,1298 L1026,1295','L1013,1298 L1026,1293 L1036,1286')
rep('wall-136','M1041,1300 L1036,1286','M1036,1286')
def rm(i):
    global s; s,n=re.subn(r'<path id="%s"[^>]*/>\n?'%i,'',s); assert n==1,i
for i in range(123,128): rm('floor-%d'%i)
for i in 'floor-14 floor-115 wall-116 floor-117 wall-118 wall-119 floor-120 wall-121 wall-122 wall-175 wall-176 wall-177'.split(): rm(i)
led={'ruin-west':['t16a86'],'ruin-northwest':['t1098b'],'ruin-central':['t80ee6','t36183','t6c6f1','t91b79'],
 'ruin-southeast':['te9f78'],'ruin-south':['t2e411'],'ruin-scorchvale':['tbada6'],'high-plateau':['t221bd']}
w=open('walls.svg').read()
for g,ids in led.items():
    m=re.search(r'(<g id="%s"[^>]*>)(.*?)(</g>)'%g,s,re.S)
    body='\n' if g!='high-plateau' else m[2]
    for i in ids:
        d=re.search(r'id="wall-%s"[^>]*? d="([^"]+)"'%i,w)[1]
        body+='<path id="ledge-%s" data-layer="walls" class="rm-s-wall_built" d="%s"/>\n'%(i,d)
    s=s[:m.start()]+m[1]+body+m[3]+s[m.end():]
open(p,'w').write(s)
