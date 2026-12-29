import subprocess,re
p='out/decor.svg'; s=open(p).read()
def add(area,x):
    global s
    n=s.count(f'<g id="{area}" '); assert n==1,area
    s=re.sub(rf'(<g id="{area}" [^>]*>\n)(.*?)(</g>)',lambda m:m[1]+m[2]+x+'\n'+m[3],s,count=1,flags=re.S)
for a,y0 in(('north-stairs',887),('south-stairs',1143)):
    for i in range(6):
        y=y0+4*i; add(a,f'<path id="{a}.tread-{i+1}" data-layer="stairs" class="rm-s-stair" d="M1014,{y} L1034,{y}"/>')
def plat(a,x,y,h):
    add(a,f'<path id="{a}.platform" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M{x-h},{y-h} L{x+h},{y-h} L{x+h},{y+h} L{x-h},{y+h} Z"/>')
    add(a,f'<circle id="{a}.disc" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="5"/>')
plat('north-east-hall',1088,896,10); plat('south-west-hall',960,1152,10); plat('centre-hall',1024,1024,9)
for i,(dx,dy) in enumerate(((-8,-8),(8,-8),(8,8),(-8,8))):
    add('centre-hall',f'<circle id="centre-hall.pillar-{i+1}" data-layer="landmarks" class="rm-f-ink" cx="{1024+dx}" cy="{1024+dy}" r="3"/>')
def col(a,k,x,y,r): add(a,f'<circle id="{a}.column{k}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
col('north-hall','',1024,832,6); col('south-hall','',1024,1216,6)
col('north-west-hall','',960,896,4); col('south-east-hall','',1088,1152,4)
for a,cx in(('west-hall',896),('east-hall',1152)):
    for i,(dx,dy) in enumerate(((-18,-18),(18,-18),(18,18),(-18,18))): col(a,f'-{i+1}',cx+dx,1024+dy,6)
open(p,'w').write(s)
