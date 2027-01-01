p='out/decor.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('<path id="rock-east" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M1443,1555 L1420,1567 L1412,1586 L1418,1605 L1443,1611 Z"/>',
'<path id="rock-east-fill" data-layer="landmarks" class="rm-f-paper" d="M1441,1556 L1420,1567 L1412,1586 L1418,1605 L1441,1611 Z"/>\n<path id="rock-east" data-layer="landmarks" class="rm-s-decoration" d="M1443,1555 L1420,1567 L1412,1586 L1418,1605 L1443,1611"/>')
r('d="M80,80 L1968,80 L1968,1968','d="M80,80 L1385,80 L1390,190 L1430,245 L1640,260 L1707,325 L1749,371 L1823,413 L1887,325 L1968,290 L1968,1968')
open(p,'w').write(s)
