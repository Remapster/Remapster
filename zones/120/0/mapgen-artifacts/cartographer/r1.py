import re,json
P='out/drawing.svg';s=open(P).read()
def el(i): return re.search(r'<path id="%s"[^>]*>'%re.escape(i),s)[0]
def ed(i,f):
    global s
    a=el(i);b=f(a);assert a!=b,i;s=s.replace(a,b)
def sub(pairs):
    def f(a):
        for x,y in pairs:
            assert len(re.findall(r'(?<!\d)'+x+r'(?!\d)',a))==1,(x,a[:60])
            a=re.sub(r'(?<!\d)'+x+r'(?!\d)',y,a)
        return a
    return f
cliff=[('1516,919','1517,920'),('1518,912','1519,913'),('1521,910','1522,911')]
fl=el('floor-1'); fwd=fl.index('1511,918')<fl.index('1515,907')
def rock(fw): return [('1511,918','1509,918'),('1515,907','1512,913 L1513,907' if fw else '1513,907 L1512,913'),('1522,905','1521,904')]
ed('wall-17',sub(rock(True))); ed('wall-10',sub(cliff)); ed('floor-1',sub(rock(fwd)+cliff))
app=lambda t:(lambda a:a.replace('"/>',' '+t+'"/>'))
pre=lambda t:(lambda a:a.replace(' d="M',' d="M'+t+' L'))
ed('wall-111',app('L1337,1615 L1346,1625'))
ed('ledge-t5e85b',pre('1295,1242 L1295,1251 L1290,1262 L1271,1263 L1268,1258'))
ed('ledge-t72db4',pre('1284,815 L1274,813 L1266,809'))
ed('ledge-t9485e',pre('1220,879 L1213,879 L1203,874'))
ed('ledge-t6eb77',pre('1348,943 L1340,942 L1331,938'))
ed('ledge-tebb61',app('L1386,782 L1373,783'))
ed('ledge-t7384b',pre('1487,1125 L1486,1116 L1482,1106'))
ed('ledge-t9cd6a',app('L881,809 L886,813 L893,816'))
ed('ledge-t0a547',app('L1466,1040'))
assert 'wall-112"' not in s
a=el('ledge-t8392c'); s=s.replace(a,a+'\n<path id="wall-112" class="rm-s-wall" data-layer="walls" d="M1071,1261 L1075,1267 L1075,1274 L1073,1284"/>')
open(P,'w').write(s)
