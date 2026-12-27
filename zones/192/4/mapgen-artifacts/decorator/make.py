import json,re
p='out/decor.svg'; s=open(p).read()
def L(i,d): return f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>'
H=lambda x0,x1,ys:' '.join(f'M{x0},{y} L{x1},{y}' for y in ys)
V=lambda y0,y1,xs:' '.join(f'M{x},{y0} L{x},{y1}' for x in xs)
way=[L('stairs.way.1',H(988,996,range(743,764,5))),L('stairs.way.2',V(732,740,range(1001,1022,5))),
 L('stairs.way.3',H(1052,1060,range(656,697,5))),L('stairs.way.4',H(1052,1060,range(614,635,5))),
 L('stairs.way.5',V(604,612,range(1064,1075,5)))]
plat=[L('stairs.platform',H(1053,1059,(798,802,806)))]
for g,e in(('way-down',way),('teleporter-platform',plat)):
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)(?:<path.*\n)*',lambda m:m[1]+'\n'.join(e)+'\n',s); assert n==1
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
x=d['labels'][0]
x['anchor']['map']=[1088,608]
x['arrow']={'angle':0.0,'gap':8,'length':52}
x['label']={'text':'Toraimarai Canal','align':'left','valign':'middle','offset':[76,0]}
x['note']='exits: z5cc, Toraimarai Canal. Moved to the open end of the way at (1088, 608), where the drawn floor ends; the zone line itself is at (1056, 688)'
d['labels']=[x,{'id':'place.rose-tower','type':'place','anchor':{'map':[1024,896]},'label':{'text':'Rose Tower','align':'left','valign':'middle','offset':[112,0]},
 'note':'gamemap: printed at (1014, 378), under the title, as the name of this map. Stands beside the tower: the hall is too narrow for it, and there is nothing at the title to name'}]
json.dump(d,open(p,'w'),indent=1)
