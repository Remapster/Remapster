import re
p='out/decor.svg'; s=open(p).read(); G={}
def add(a,x): G.setdefault(a,[]).append(x)
for a,ys,n in(('north-stairs',range(886,907,4),'north'),('south-stairs',range(1142,1163,4),'south')):
    for i,y in enumerate(ys,1): add(a,f'<path id="stair-{n}-{i}" data-layer="stairs" class="rm-s-stair" d="M1014,{y} L1034,{y}"/>')
for a,x,y in(('north-east-chamber',1088,896),('south-west-chamber',960,1152)):
    i='teleporter-'+a.replace('-chamber','')
    add(a,f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="10"/>')
    add(a,f'<circle id="{i}-disc" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="5"/>')
    for k,(dx,dy) in enumerate(((-8,-8),(8,-8),(8,8),(-8,8)),1):
        add(a,f'<circle id="{i}-pole-{k}" data-layer="landmarks" class="rm-f-ink" cx="{x+dx}" cy="{y+dy}" r="2.5"/>')
for a,x,y in(('north-chamber',1024,960),('south-chamber',1024,1088)):
    i='platform-'+a.split('-')[0]
    add(a,f'<rect id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x-10}" y="{y-10}" width="20" height="20"/>')
    add(a,f'<circle id="{i}-disc" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="6"/>')
for a,c in {'north-hall':[(992,800),(1056,800)],'south-hall':[(992,1248),(1056,1248)],'west-hall':[(864,992),(864,1056)],'east-hall':[(1184,992),(1184,1056)],'west-chamber':[(960,1024)],'east-chamber':[(1088,1024)]}.items():
    for k,(x,y) in enumerate(c,1): add(a,f'<circle id="column-{a}-{k}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="5"/>')
for a,l in G.items():
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)</g>',lambda m:m[1]+'\n'.join(l)+'\n</g>',s); assert n==1,a
open(p,'w').write(s)
