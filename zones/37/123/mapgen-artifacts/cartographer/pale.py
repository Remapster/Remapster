import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def P(x,y,m): return f"{2048-x if m else x},{y}"
def path(pts,m): return 'M'+' L'.join(P(x,y,m) for x,y in pts)
n=28
plat=[(882,1400),(882,1429),(873,1440),(871,1452),(876,1465),(887,1473),(896,1475),(905,1473),(916,1465),(921,1452),(919,1440),(910,1429),(910,1400)]
for m,wall,pill,pit in ((0,'wall-te7acb',(13,14,15),17),(1,'wall-t144c5',(19,20,21),23)):
    a=path([(878,1297),(864,1297),(864,1388),(852,1388),(836,1417)],m)
    b=path([(914,1297),(928,1297),(928,1388),(940,1388),(956,1417)],m)
    c=path([(836,1417),(822,1443),(864,1517),(928,1517),(970,1443),(956,1417)],m)
    d=path([(856,1428),(864,1412)]+plat+[(928,1412),(936,1428)],m)
    W='class="rm-s-wall_built" data-layer="walls"'
    old=re.search(rf'<path id="{wall}"[^>]*/>',s).group(0)
    rep(old,f'<path id="{wall}" {W} d="{a}"/>\n<path id="wall-{n}" {W} d="{b}"/>\n<path id="wall-{n+1}" {W} data-unreached="1" d="{c}"/>')
    for k in pill: rep(f'id="wall-{k}" {W}',f'id="wall-{k}" {W} data-unreached="1"')
    old=re.search(rf'<path id="wall-{pit}"[^>]*/>',s).group(0)
    rep(old,old.replace('data-pit="1"','data-pit="1" data-unreached="1"')+f'\n<path id="wall-{n+2}" {W} d="{d}"/>')
    n+=3
open(p,'w').write(s)
