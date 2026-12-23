s=open('scratch/w/lab.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('(985,1018),(1290','(985,1016),(1290'); r('[[45,-4],[280,-118]]','[[45,0],[280,-114.3]]')
r('(925,1232)','(930,1228)'); r('[[-30,52]]','[[-25,57.7]]'); r('[[-67,206]]','[[-67,208.7]]')
r('(1085,1103)','(1088,1096)')
r("N[1]['note']","N[3]['leader']['shape']='straight'\nN[1]['note']")
r('[874,948]','[870.5,950]')
open('scratch/w/lab.py','w').write(s)
b=open('scratch/w/build.py').read()
b=b.replace('(1072.4,1248.4),(1089','(1073,1253),(1089')
open('scratch/w/build.py','w').write(b)
import json
json.dump([
{"id":"artisan-bridge-label","for":["reviewer"],"text":"The Artisan Bridge label is type door and stands about 60 px up the street from where the game's map prints it: two piers of the drawing stand in the printed place. No turned label of this length fits between two vertical grid lines, so it crosses x=832, as the game's own crosses a grid line.","applies_to":{"box":[815,870,930,1030]}},
{"id":"gold-on-rooms","for":["reviewer"],"text":"The gold fill follows each room's drawn outline, so it is a little smaller than the game map's blocks, and the narrow strips between a room and the street wall stay floor. The stables (room 443) have no gold: the game's map draws none, the room lies under the street.","applies_to":{"box":[715,756,1207,1281]}},
{"id":"rings-cut-at-roads","for":["reviewer"],"text":"The tower rings are cut where the drawn roads and the residential corridor pass over them, so nothing looks like a barrier on a road.","applies_to":{"box":[990,1200,1715,1860]}},
{"id":"viette-leader","for":["reviewer"],"text":"The game's leader to Viette's runs over two closed blocks. Ours leaves by the shop's door and through the east court, and the label is about 80 px lower than printed.","applies_to":{"box":[980,880,1520,1030]}}
],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Upper Jeuno, decor, round 1

No notes and no open findings. No water on this map.

- Landmarks of the game's map: the two square clock towers with their crossed roofs, all gold blocks, the small block south of the eatery, the temple's roof line, the square in the tower hall, and the five rings round the tower with their two cross walls.
- Names: all seven shops, Artisan Bridge and the four exits. The shop names keep the large type (F003) and Chocobo Stables stands east of the street on open paper (F002).
- Labels printed across a grid line on the game's map (Viette's, Infirmary, Temple, Residential Area) are moved between the lines.
- Batallia Downs stands west of the drawn road, which runs through the printed place.
- Left out: stairs and doors, and the shop icons. No small decorations are drawn; the game's map has none.

Unsure of:
- Artisan Bridge is small (type door) and crosses the grid line x=832; the piers leave no room for more.
- The rings are circles fitted by eye to the game's map, good to a few px. The texture shows the core ring further out; the game's map is followed.
""")
