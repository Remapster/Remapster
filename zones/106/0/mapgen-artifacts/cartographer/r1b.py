import re,math
s=open('out/drawing.svg').read()
def ed(i,*prs):
  global s
  m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)(")'%re.escape(i),s); d=m[2]
  for a,b in prs:
    assert d.count(a)==1,(i,a,d.count(a)); d=d.replace(a,b)
  s=s[:m.start(2)]+d+s[m.end(2):]
ed('ledge-t4fee2',(' L1156,761',''),(' L1139,779',''))
ed('ledge-tdcd47',('M1287,956 L1293,952','M1293,952'),(' L1258,976',''))
ed('ledge-tf3413',(' L1325,853',''),(' L1333,787',''))
ed('ledge-t839f2',(' L1290,1008','')); ed('ledge-t6a917',(' L1365,947',''))
ed('ledge-t2c20d',(' L1238,784',''),(' L1293,853','')); ed('ledge-t25933',(' L1227,944',''))
open('out/drawing.svg','w').write(s)
