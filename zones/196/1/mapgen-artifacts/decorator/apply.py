import re,json
p='out/decor.svg'; s=open(p).read()
def put(g,x):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n)'%g, lambda m:m.group(1)+x, s)
def flight(i,xs,y0,y1):
    d=' '.join(f'M{x},{y0} L{x},{y1}' for x in xs)
    return f'<path id="stairs.{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>\n'
put('great-cavern', flight('landing',(990,994,998),900,907)+flight('upper',(985,989,993,997,1001),893,900)+flight('middle',(977,981,985,989,993),886,893)+flight('foot',(979,983,987,991),879,886))
W='739,918 L752,919 L752,925 L750,933 L742,940'
E_='1309,918 L1296,918 L1296,925 L1298,933 L1306,940'
put('west-tunnels', f'<path id="water.west-pool" data-layer="water" class="rm-f-pond" d="M{W} L731,936 L728,928 L732,922 Z"/>\n<path id="water.west-pool-edge" data-layer="water" class="rm-s-water_edge" d="M{W}"/>\n')
put('east-tunnels', f'<path id="water.east-pool" data-layer="water" class="rm-f-pond" d="M{E_} L1317,936 L1320,928 L1316,922 Z"/>\n<path id="water.east-pool-edge" data-layer="water" class="rm-s-water_edge" d="M{E_}"/>\n')
open(p,'w').write(s)
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id'].endswith('z5g2'):
        l['arrow'].update(gap=40,length=100); l['label']['offset']=[0,200]
        l['note']='exits.json: the exit label compose generates (rid:z5g2>z0b5); the game map prints no name here. Below grid line 1344, so that no line runs through it'
    else:
        l['arrow'].update(gap=40,length=84); l['label']['offset']=[-140,-32]
        l['note']='gamemap: printed at (790, 1345), in two lines. Moved up between the grid lines 1216 and 1344'
json.dump(d,open(p,'w'),indent=2)
