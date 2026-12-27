import json,re,sys
S=float(sys.argv[1]) if len(sys.argv)>1 else 0.9
drops=[('west-maze','one-way-w1',636,926,166),('west-maze','one-way-w2',701,929,0),('west-maze','one-way-w3',573,995,-8),
('west-maze','one-way-w4',698,992,180),('west-maze','one-way-w5',633,1057,194),('west-maze','one-way-w6',703,1056,0),
('north-ways','one-way-n1',1018,739,90),('north-ways','one-way-n2',1143,674,180)]
s=open('decor.svg').read()
add={}
add['north-ways']=['<path id="water.shaft-pool" class="rm-f-pond" data-layer="landmarks" d="M1011,592 L1014,590 L1017,592 L1017,594 L1014,595 L1011,594 Z"/>',
 '<path id="water.shaft-pool.edge" class="rm-s-water_edge" data-layer="landmarks" d="M1011,594 L1014,595 L1017,594"/>']
for g,i,x,y,a in drops:
    w,h,ax,ay=(round(v*S,1) for v in (112,40,44,21))
    add.setdefault(g,[]).append(f'<use id="{i}" href="#rm-one-way" data-layer="decorations" x="{x-ax:g}" y="{y-ay:g}" width="{w:g}" height="{h:g}" transform="rotate({a} {x} {y})"/>')
for g,l in add.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s)
open('out/decor.svg','w').write(s)
d=json.load(open('scratch/labels.base.json'))
P={ # id: anchor(way end), arrow angle, gap, length, label centre/left, align, printed
'z7l8':((1112,479),208,14,84,(820,412),'center','printed at (820, 412)'),
'z7l0':((1434,672),330,14,84,(1508,546),'center','printed at (1508, 552); moved 6 px up off the grid line'),
'z7l2':((1405,1152),0,22,84,(1522,1190),'center','printed at (1522, 1220); moved 30 px up off the grid line at 1216'),
'z7l4':((862,1313),90,18,84,(696,1440),'center','printed at (696, 1464); moved 24 px up off the grid line at 1472'),
'z7l6':((1276,1220),45,18,56,(1342,1290),'left',None)}
for L in d['labels']:
    k=L['id'].split(':')[1]; a,ang,gap,ln,c,al,pr=P[k]
    L['anchor']['map']=list(a); L['arrow']={'angle':ang,'gap':gap,'length':ln}
    L['label'].update(offset=[c[0]-a[0],c[1]-a[1]],align=al,valign='middle',wrap=520)
    L['note']=(f'gamemap: {pr}' if pr else 'exits: the game map prints no name here; placed at the end of the way')+'. The arrow starts at the end of the drawn way.'
json.dump(d,open('out/labels.json','w'),indent=1)
