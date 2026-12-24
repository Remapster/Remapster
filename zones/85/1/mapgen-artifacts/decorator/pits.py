import re
p='out/decor.svg';s=open(p).read()
o={'west':'M592,986 L591,1000 L593,1010 L599,1015 L607,1015 L613,1011 L625,1008 L626,1003',
'south':'M973,1236 L980,1230 L987,1230 L992,1225 L1001,1225 L1008,1231 L1010,1240 L1007,1248 L1003,1249',
'east':'M1580,1101 L1587,1109 L1592,1120 L1591,1130 L1586,1137 L1576,1138 L1561,1136',
'north':'M1132,717 L1138,727 L1144,737 L1143,748 L1138,753 L1126,753 L1114,752'}
for k,d in o.items():
    if k=='north':
        s=re.sub(r'(<path id="pit.north"[^>]* d=")[^"]*',lambda m:m[1]+d,s)
    else:
        def f(m): return m[0].replace('rm-f-building rm-s-building','rm-f-building')+f'\n<path id="pit.{k}.edge" data-layer="landmarks" class="rm-s-building" d="{d}"/>'
        s=re.sub(rf'<path id="pit.{k}"[^>]*/>',f,s)
open(p,'w').write(s)
import json
R=p.rsplit('/',1)[0]
h=[
("maison-left-out",["reviewer","coordinator"],"The game map also names Maison de Beaulaurand, west of the gate at (776, 1120). That place and its floor belong to map 85/0, so it has no label here. It needs its label on 85/0.",[472,1072,788,1328]),
("peehune-spelling",["reviewer","coordinator"],"The river's name on the game map is small and faded. I read it as The Peehune: both letters after the P have the eye of an e. The Pechune is possible. No text file here has the name; it should be spelled the same on 85/0.",[1028,664,1182,704]),
("finger-by-position",["reviewer"],"Devil's Finger is drawn as the rock pillar at (1254, 1045), seen in 3D. The game map starts its leader at about (1264, 1018), some 28 px north. That the pillar is the landmark is a reading: no data names it.",[1246,1036,1262,1053]),
("long-leaders",["reviewer"],"The leaders of Bellenorgue Abbey and Devil's Finger cross more than one wall, against the leader rule. The labels stand where the game map prints them (Devil's Finger 45 px higher, so that its leader crosses the walls more cleanly), and the game map's own leaders cross the same ways. I found no free spot nearer by eye for either name.",[1048,1010,1822,1567]),
("pits",["reviewer"],"The gold spots at three dead ends are pits about 12 yalms deep, drawn in gold as the game map fills them. The fourth pit, at (1132, 732), is not on the game map: a thin outline only, to show why the floor ends there.",[587,716,1595,1250]),
("river-longer",["reviewer"],"The river's water follows the drawn shores, so in the north and south it runs further than on the game map. The floor behind the thin water edge lines stays floor, though the game map draws water there.",[530,662,1268,1456]),
("exit-arrow-north",["reviewer"],"The exit's arrow points north and starts at the end of the drawn road, at (1377, 732), as the game map's arrow does. The generated one pointed east.",[1348,640,1700,820])]
json.dump([{"id":a,"for":b,"text":c,"applies_to":{"box":d}} for a,b,c,d in h],open(R+'/handoff.json','w'),indent=1)
open(R+'/report.md','w').write('''# Decorator, map 85/1 (Lavaule [S]), r0

No feedback and no findings were open.

## Drawn
- Water: the river from shore to shore and under the six bridges; the pond.
- Landmarks: Bellenorgue Abbey (gold, with the lines of its nave), Devil's Finger, and the three gold pits at the dead ends.
- Decoration: a thin outline of the fourth pit in the north, which the game map leaves out.
- Labels: The Peehune, The Rofeule, Devil's Finger, Bellenorgue Abbey, and the exit Jugner Forest [S] with its arrow to the north.

## Checks
- `labels`: all 5 clear.
- `leaders`: both leaders are still reported, for crossing more than one wall; Devil's Finger also for running along one for 17 px. See long-leaders in the handoff.
- `decor-check`: still names fills on walls. The pits share the slanted wall line at their edge, and Devil's Finger touches the pond's shore; both are meant.

## Unsure
- The spelling of The Peehune (peehune-spelling).
- Whether the rock pillar is Devil's Finger (finger-by-position).
- The two long leaders (long-leaders).
- Maison de Beaulaurand is left to map 85/0 (maison-left-out).
''')
