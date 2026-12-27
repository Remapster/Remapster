import json,re
p='out/decor.svg'; s=open(p).read()
# east tower: the solid outline is 26 px, its top 1 px higher than on the original
def up(m): return re.sub(r'(\d+),(\d+)',lambda q:f"{q[1]},{int(q[2])-2}",m[0])
s,n=re.subn(r'<path id="tower\.east(-lines)?"[^>]*/>',up,s); assert n==2
def add(g,x):
    global s
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+x,s); assert n==1,g
c=lambda i,x,y:f'<circle id="tower.yagudo-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="3.5"/>\n'
add('west-valley',c('west',738,776)+c('southwest',776,856))
add('starfall-fields',c('northeast',1311,476)+c('east',1393,925))
top='<path id="tower.stone-top" data-layer="landmarks" class="rm-s-detail" d="M1022,806 L1027,806 L1027,811 L1022,811 Z"/>\n'
g='stone-tower' if '<g id="stone-tower"' in s else 'outpost'
add(g,top); open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
d['labels']=[l for l in d['labels'] if l['id']!='outpost']
for l in d['labels']:
    if l['id'].endswith('z2n2'):
        l['label'].update(offset=[0,-105],wrap=560); l['arrow'].update(gap=38,length=48)
        l['note']='exits: one line between two grid lines, the arrow from the end of the drawn way'
    if l['id'].endswith('z2n0'):
        l['label'].update(offset=[0,134],text='Windurst\nWaters [S]'); l['arrow'].update(gap=42,length=80)
        l['note']='exits: wrapped to stand clear of the walls in the west, between two grid lines; the arrow from the end of the drawn way'
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
