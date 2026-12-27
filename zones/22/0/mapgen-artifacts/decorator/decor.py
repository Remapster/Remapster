import math,subprocess,re
W={};
def add(a,s): subprocess.run(['./mgpy','svgq.py','add',a,s],check=True)
def P(r,n,off=0): return 'M'+' L'.join(f'{round(800+r*math.sin(math.radians(off+i*360/n)))},{round(1216-r*math.cos(math.radians(off+i*360/n)))}' for i in range(n))+' Z'
def seg(r0,r1,off): return ' '.join('M'+' L'.join(f'{round(800+r*math.sin(math.radians(off+i*45)))},{round(1216-r*math.cos(math.radians(off+i*45)))}' for r in (r0,r1)) for i in range(8))
s='spire-of-vahzl'
add(s,f'<path id="spire-buttresses" data-layer="landmarks" class="rm-s-building" d="{seg(62,68,22.5)}"/>')
add(s,f'<path id="spire-outer" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{P(62,16)}"/>')
add(s,f'<path id="spire-middle" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{P(44,16)}"/>')
add(s,f'<path id="spire-ribs" data-layer="landmarks" class="rm-s-building" d="{seg(22,44,0)}"/>')
add(s,f'<path id="spire-inner" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{P(22,8)}"/>')
for a,i,x,y in (('western-ground','west',416,736),('southeastern-ground','southeast',1248,1056),('eastern-ground','east',1760,736)):
    add(a,f'<circle id="kiosk-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="6"/>')
n=0
def st(a,k,x,y,f=1.0):
    global n; n+=1
    w,h,ax,ay=(32,56,16,54) if k=='conifer' else (28,20,14,18)
    g=lambda v:f'{v*f:.1f}'
    add(a,f'<use id="{k}-{n}" data-layer="decorations" href="#rm-{k}" x="{x-ax*f:.1f}" y="{y-ay*f:.1f}" width="{g(w)}" height="{g(h)}"/>')
for x,y,f in ((1652,609,.95),(1603,620,1),(1621,632,.93),(1558,712,1),(1450,745,1),(1491,802,1),(1635,788,.94),(1618,812,1)): st('eastern-ground','conifer',x,y,f)
for x,y,f in ((1197,1365,.95),(1177,1390,1),(1138,1448,.93),(1119,1457,1)): st('southern-ground','conifer',x,y,f)
for x,y,f in ((1073,852,.92),(1011,889,.95),(1063,908,1.05),(1066,940,1)): st('western-ground','rock',x,y,f)
for x,y,f in ((1515,1240,1),(1647,1236,1.05)): st('southeastern-ground','rock',x,y,f)
d=open('drawing.svg').read()
for i in 't5dc65 tbe3cd td6e45 t4d857 t722d2 tc2c52'.split():
    p=re.search(f'id="wall-{i}"[^>]* d="([^"]+)"',d).group(1)
    add('southeastern-ground',f'<path id="rock-fill-{i}" data-layer="decorations" class="rm-f-rock rm-s-step" d="{p}"/>')
