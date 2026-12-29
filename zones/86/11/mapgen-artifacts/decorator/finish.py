import re,json
p='out/decor.svg'; s=open(p).read()
def setd(i,d):
    global s
    s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%re.escape(i),lambda m:m[1]+d,s); assert n==1,i
ne="C1257,787 1261,787 1264,788 C1271,790 1277,795 1277,801 C1277,812 1267,827 1254,828 C1240,830 1236,822 1231,807"
sw="C1115,1308 1115,1311 1117,1314 C1120,1318 1124,1319 1129,1318"
setd('water.pool-ne-edge','M1253,789 '+ne)
setd('water.pool-ne','M1241,769 L1243,777 L1247,784 L1253,789 '+ne+' L1227,798 L1222,792 L1223,779 L1226,775 L1237,772 Z')
setd('water.pool-sw-edge','M1117,1304 '+sw)
setd('water.pool-sw','M1126,1290 L1121,1297 L1117,1304 '+sw+' L1134,1312 L1141,1308 L1142,1298 L1138,1293 Z')
for i,x,y,r in (('drop-mid-n',1037,993,0),('drop-w-s',883,1059,180)):
    s,n=re.subn(r'<use id="oneway\.%s"[^>]*/>'%i,'<use id="oneway.%s" href="#rm-one-way" data-layer="decorations" x="%d" y="%d" width="112" height="40" transform="rotate(%d %d %d)"/>'%(i,x-44,y-21,r,x,y),s); assert n==1
open(p,'w').write(s)
H=[]
def h(i,to,t,b): H.append(dict(id=i,**{'for':to},text=t,applies_to={'box':b}))
R=['reviewer']
h('no-labels',R,'labels.json is empty on purpose: the game map prints no name but the title, the brief lists no exits to other zones, and nothing on a map says which map a passage leads to (E-04).',[732,663,1321,1380])
h('one-way-arrows',R,'Six red one-way arrows, one at each ledge across a way: drop-n, drop-w-n, drop-mid-n, drop-mid-s, drop-w-s, drop-e. The game map has the ledges but no arrows. That people can drop there and not climb back is read from the heights (about 9 yalms) and has not been tried in the game.',[815,880,1204,1185])
h('green-pools',R,'The two green pools have the pond colour and a thin edge (S-03, S-04). The game map shows soft green patches without an outline. Their shape follows the hollow in the data. The south one is closed 5 to 10 px past the data, to meet the two wall ends of the floorplan.',[1114,766,1280,1320])
h('shallow-pools',R,'The four shallow pools of the brief (pool-w, pool-n, pool-mid, pool-e) are not drawn: the game map shows plain floor there, the textures show damp sand, and the way runs on through them.',[796,904,1250,1123])
h('ramps-no-stairs',R,'The sloping ways out of the two halls have no stair lines. In 3D they are sand slopes with a few broken slabs of rock at the sides, not a built flight, and the game map draws nothing there. If the reviewer reads the slabs as stairs (F-08), faint lines can be added.',[1036,690,1300,1300])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 86/11, round r0

No remarks and no findings to answer.

## Drawn
- The two green pools of the game map, north-east and south-west, in the pond colour with a thin edge.
- A one-way arrow at each of the six ledges, from the high side to the low side.

## Left out on purpose
- Labels: the game map names nothing here and there are no exits to other zones.
- The four shallow pools across the ways: plain floor on the game map.
- Stairs: the slopes out of the two halls are natural ramps with broken slabs of rock.
- Plants and boulders: the game map draws none.

## Unsure
- The six drops were read from the heights, not tried in the game.
- Whether the rock slabs on the slopes should count as stairs (F-08).
- The game map gives the pools no outline; the thin edge follows S-04.
''')
