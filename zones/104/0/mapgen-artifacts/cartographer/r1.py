import re
p='out/drawing.svg';s=open(p).read()
new=[(756,1002),(756,1012),(757,1027),(757,1034),(759,1040),(757,1048),(756,1062),(763,1069),(772,1067),(784,1069),(793,1068),(802,1066)]
def fix(m,i):
    pts=re.findall(r'(-?\d+),(-?\d+)',m);pts=[(int(a),int(b)) for a,b in pts]
    a,b=pts.index((756,1002)),pts.index((802,1066))
    n=new if a<b else new[::-1]
    lo,hi=min(a,b),max(a,b);assert hi-lo<12,(a,b)
    return pts[:lo]+n+pts[hi+1:]
def d(p):return 'M'+' L'.join(f'{x},{y}' for x,y in p)
def path(i,f):
    global s
    r=re.compile(rf'(<path id="{i}"[^>]* d=")([^"]+)(")');assert r.search(s)
    s=r.sub(lambda m:m[1]+f(m[2])+m[3],s)
path('wall-t3813d',lambda t:d(fix(t,0)))
def fl(t):
    a,b=t.split('Z',1);return d(fix(a,0))+'Z'+b
path('floor-1',fl)
path('floor-3',lambda t:d([(1530,564),(1537,565),(1547,561),(1570,564),(1570,592),(1548,590),(1537,586),(1530,588)])+'Z')
path('floor-2',lambda t:d([(576,1387),(562,1391),(558,1388),(536,1385),(536,1346),(550,1350),(561,1359),(576,1366)])+'Z')
open(p,'w').write(s)
