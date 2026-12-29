import json
p='out/decor.svg'; s=open(p).read()
def add(g,x):
    global s
    i=s.index('<g id="%s"'%g); j=s.index('</g>',i); s=s[:j]+x+'\n'+s[j:]
def flight(g,name,ps,a,b,horiz=True,m=False):
    for k,t in enumerate(ps,1):
        c=(a,t,b,t) if horiz else (t,a,t,b)
        if m: c=(2048-c[0],c[1],2048-c[2],c[3])
        add(g,'<line id="stair.%s-%d" data-layer="stairs" class="rm-s-stair" x1="%d" y1="%d" x2="%d" y2="%d"/>'%((name,k)+c))
r=lambda a:range(a,a+21,5)
for m,w,far in((0,'west',''),(1,'east','')):
    flight(w+'-ramp',w+'-upper',r(1014),820,844,m=m)
    flight(w+'-ramp',w+'-lower',r(1078),820,844,m=m)
    flight(w+'-dead-end',w+'-dead-end',r(1078),884,908,m=m)
    flight('far-%s-ramp'%w,'far-'+w,r(1206),756,780,m=m)
    flight('south-%s-ramp'%w,'south-'+w,r(886),1204,1228,horiz=False,m=m)
flight('great-hall','hall',r(950),1012,1036)
flight('start-chamber','entry',r(1398),1012,1036)
for n,mx,my in(('nw',0,0),('ne',1,0),('sw',0,1),('se',1,1)):
    X=lambda x:2048-x if mx else x
    Y=lambda y:2176-y if my else y
    f=0 if mx^my else 1
    P=lambda x,y:'%d,%d'%(X(x),Y(y))
    d='M%s L%s A7 7 0 0 %d %s L%s A7 7 0 0 %d %s L%s A7 7 0 0 %d %s Z'%(P(1001,1058),P(1010,1058),f,P(1015,1070),P(1006,1079),f,P(994,1074),P(994,1065),f,P(1001,1058))
    add('great-hall','<path id="plinth.%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="%s"/>'%(n,d))
add('great-hall','<circle id="hall-column" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="1024" cy="1088" r="3"/>')
add('teleporter-chamber','<polygon id="teleporter.base" data-layer="landmarks" class="rm-f-paper rm-s-building" points="1014,1206 1034,1206 1034,1226 1014,1226"/>')
add('teleporter-chamber','<circle id="teleporter.disc" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1024" cy="1216" r="6"/>')
open(p,'w').write(s)
json.dump([
 {"id":"no-names","for":["reviewer"],"text":"The game map prints no name on this map but the title, and the brief lists no exit, so labels.json is empty. Nothing is missing.","applies_to":{"box":[736,832,1312,1442]}},
 {"id":"teleporter-landmark","for":["reviewer"],"text":"The game map leaves the teleporter out. It is drawn from the texture map and the 3D view, as a base with a round disc: it is what players go to on this map. The four small posts at its corners are left out, as they would close up at this size.","applies_to":{"box":[1012,1204,1036,1228]}},
 {"id":"hall-plinths-drawn","for":["reviewer"],"text":"The game map leaves out the four low plinths and the middle column of the great hall. They are drawn as decorations, as they stand in the way of players. The single pillars elsewhere are left out, as on the game map.","applies_to":{"box":[992,1056,1056,1120]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 75/1, round r0

There were no remarks and no findings.

- **Stairs**: 12 flights, five lines each, 5 px apart, from wall to wall, where the texture map shows treads and the height map a climb of about 4 yalms.
- **Teleporter**: a landmark at (1024, 1216), a square base with a round disc. The game map does not show it.
- **Great hall**: the four low plinths and the middle column, as decorations. The game map does not show them.
- **Water, gold buildings, woods**: none on this map.
- **Labels**: none. The game map prints only the title, and the map has no exit.

Unsure of:

- Whether the editors want the plinths and the column, which the game map leaves out.
''')
