p='scratch/draw.py'; s=open(p).read()
import re
new={
'bones-arena':'M911 626 Q921 616 925 601 Q937 584 936 564 M925 601 Q914 596 905 600 M921 611 Q910 605 901 609 M926 600 Q934 602 938 609 M923 608 Q931 611 935 619 M917 619 Q926 621 930 629',
'bones-west':'M782 1155 Q795 1146 811 1154 Q830 1167 852 1167 M823 1161 Q828 1157 827 1151 M832 1165 Q838 1160 837 1153 M841 1167 Q845 1161 843 1155 M849 1167 Q852 1161 849 1155 M818 1158 Q816 1168 809 1174 M829 1164 Q831 1170 827 1176',
'bones-south':'M860 1258 Q866 1270 878 1281 M862 1262 Q871 1259 874 1250 M866 1268 Q878 1265 882 1255 M871 1274 Q883 1272 888 1262 M876 1279 Q887 1279 892 1271'}
for k,v in new.items(): s=re.sub(rf"bones\('{k}','[^']*'\)",f"bones('{k}','{v}')",s)
s=s.replace("1264,1052,.95","1261,1053,.92").replace("926,754,1,","926,750,.95,")
open(p,'w').write(s)
import json
json.dump([
{"id":"no-wood","for":["reviewer"],"text":"decorator:wood-round-the-arena: no wood is drawn on purpose. The data has bare rock cliffs all round the gully; in the north single trees cling to them, and they stop nobody. The wood of that remark does not exist here.","applies_to":{"box":[540,440,1400,1420]}},
{"id":"rock-arch-left-out","for":["reviewer"],"text":"The natural rock arch over the northern arena is not drawn. It is 9 to 20 yalms up and people walk under it; solid lines would read as walls on the floor, two dashed ones as a covered way. Editor: should it be hinted at?","applies_to":{"box":[788,524,968,724]}},
{"id":"plants-stand-for-groups","for":["reviewer"],"text":"Each canopy stencil stands for one of the five groups of giant plants, twelve plants in all. Each is moved some px, that at (1258,1138) about 45, so that its crown stays clear of walls, bones and the round rock. No stencil has their broad leaves; canopy is the nearest.","applies_to":{"box":[760,1000,1300,1236]}},
{"id":"no-arrows","for":["reviewer"],"text":"The three drops of stops.geojson lie on a shelf inside the rock west of the neck, off the drawn floor, so they have no arrow. The terrace ledge has none either: people walk round to its top in the open.","applies_to":{"box":[796,686,984,916]}},
{"id":"no-labels","for":["reviewer"],"text":"labels.json is empty on purpose: the zone has no game map, and the data names no place and has no exit here.","applies_to":{"sub_area":"gully"}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Boneyard Gully (8/101), decorator, r0

## Remarks
- `wood-round-the-arena`: nothing to do. The rim is bare rock cliff all round (3D views and texture map). Only single trees cling to it in the north; they stop nobody. No wood drawn.

## Drawn
- Three fossil skeletons on the ground, traced from the texture map: in the arena, and two in the south-west hollow.
- The five groups of giant plants in the southern hollows, one `canopy` stencil each.
- The tree on the closed hillock in the arena.
- No water (the data has none), no stairs, no labels: the data names no place and has no exit.

## Unsure
- The rock arch over the arena is left out, as its lines would read as walls or a covered way. An editor may want it hinted at.
- `canopy` is the nearest stencil for the giant plants, which have a few broad leaves. The one at (1258, 1138) stands about 45 px south-west of its true place, clear of the walls and the round rock.
- Fainter or smaller bones are left out: at (812, 584), (900, 670), (992, 908), (1248, 1148), and the rib cage in the rock face at (860, 556), outside the floor.
- The doors `_084` and `_085` are not marked. The data does not say whether they close in the game.
""")
