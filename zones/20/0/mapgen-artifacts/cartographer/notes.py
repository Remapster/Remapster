import json
D,R=['decorator'],['decorator','reviewer']
def e(id,f,text,box,**k): return dict(id=id,**{'for':f},text=text,applies_to={'box':box},**k)
h=[
e('island-northwest',R,'A separate island: people get here by a memory stream, not on foot. No way in is missing.',[549,484,890,760],meant=True),
e('island-west',R,'A separate island: people get here by a memory stream, not on foot. No way in is missing.',[456,741,992,1146],meant=True),
e('island-southwest',R,'A separate island: people get here by a memory stream, not on foot. No way in is missing.',[480,1061,1178,1628],meant=True),
e('island-southeast',R,'A separate island: people get here by a memory stream, not on foot. No way in is missing. The brief calls it floor behind a door; it is drawn as floor with walls, as the surveyor advises.',[1124,997,1632,1563],meant=True),
e('open-air-pits',R,'Six closed gaps inside the islands are open air with no walked floor below, so they are marked as pits (W-12): two on the north island, one on the west, two on the southwest, one on the southeast. The large one, about 215 px wide, is the same open air as that round the islands, which stays paper. If the brown is too heavy there, take data-pit off wall-t6bf9d only.',[846,1241,1063,1458]),
e('narrow-necks',['reviewer'],'At the necks near 930,545, 1058,1312 and 1248,1375 the lines are moved about 2 px outward on purpose, so that a way 8 to 10 px wide stays visibly open between them.',[910,525,1270,1400]),
e('ruin',R,'Only the walls that stand on the floor and stop people are drawn. The other long strips in the height map are beams on pillars that people walk under; the pillars and the wall pieces under about 12 yalms are left out (W-08). The gap at 618,918 is a doorway the walkable floor runs through, though the 3D view shows a door leaf there and the brief lists no door.',[600,870,780,965]),
e('gates',R,'Doors _0k0, _0kc and _0kd: two short walls with the opening of the door between them. The round ends behind them are floor, not rooms, as the game keeps no room there. The device in the middle of each stands on the floor and has no line.',[1430,712,1530,760]),
e('gates-southwest',D,'The same kind of gate and round end as at 1440,736.',[519,1288,618,1336]),
e('gates-southeast',D,'The same kind of gate and round end as at 1440,736.',[1492,1352,1594,1400]),
e('spire-landmark',D,'The Spire of Mea stands south of this way, its middle near 1184,896; the game map has a dark spot for it. The way south from y 736 is in context and ends at y 800, in front of the tower. The land round the tower is not drawn, as nobody walks there. The exit label starts on top of the place of the tower and will need another spot.',[1048,800,1320,1040]),
e('grass-and-bones',D,'No line stands round the grass patches: they are flat or gentle mounds. Large rib bones stand at about 806,1405, 550,1490 and 1487,1267; real trees grow on the grass.',[528,1160,1587,1560]),
]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report: Promyvion - Mea, 20/0, round r0

There was no feedback and there were no findings.

## Drawn

- Five islands on level 0, natural ground with natural walls, from the traced lines, made simpler. The land at -20 and -40 yalms is left out.
- Six closed gaps inside the islands, marked as pits (W-12).
- The gates at doors _0k0, _0kc and _0kd, each open as wide as its door. The round ends behind them are floor, not rooms.
- The way to the Spire of Mea: open at y 736, its floor going on in `context` to y 800.
- The walls of the ruin on the west island that stop people.

## Moved or left out on purpose

- The traced loops round grass and paving: no drop there.
- Beams on pillars, single pillars, tree trunks, bones and short wall pieces on the west and north islands. The drops report still lists them.
- The small square outlines round the devices in the three round ends.
- Lines at three narrow necks are about 2 px further out, so that the way stays open to the eye.

## Unsure

- **The pits.** The rule asks for the mark, but the large one on the southwest island is the same open air as that round the islands, which is paper. Brown may read as too heavy there.
- **The narrow tips** at about 843,403, 885,750, 978,826 and 460,1135 end in open air with no zone line in the data. They are closed.
- **The doorway in the ruin** at 618,918: the walkable floor runs through, but the 3D view shows a door leaf. It is drawn open.
- **The game map** shows only green stains and no outline, so the shapes come from the data alone.
''')
