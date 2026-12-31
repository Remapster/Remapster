import json
h=[
{"id":"no-labels","for":["reviewer"],"meant":True,"applies_to":{"box":[600,640,1440,1520]},"text":"labels.json is empty on purpose. There is no game map, no exit with an id, and the data names no place here. The conflux at (1224, 1436) is a marker and a starting point (N-02). The names of the groups, such as Fountain arena, are the cartographer's own."},
{"id":"towers-and-spires","for":["reviewer"],"applies_to":{"box":[720,750,1356,1500]},"text":"Ten towers at the corners of the bays and six spires round the conflux arena are drawn from the texture map, outside the wall. The 3D view shows them as tall landmarks. The handed-on list has five spires; the sixth is in the south at (1224, 1485). decor-check names them because their fill meets the wall line they stand on; the walls stay visible."},
{"id":"rock-on-the-edge","for":["reviewer","cartographer"],"applies_to":{"box":[1264,1348,1296,1378]},"text":"A second large rock stands on the edge of the conflux arena at (1280, 1363), across the wall line. It is drawn as a landmark with paper inside, which hides about 29 px of the wall. The cartographer may prefer to lead the wall round its inner side."},
{"id":"plants","for":["reviewer"],"applies_to":{"box":[636,936,1312,1400]},"text":"Broadleaf trees and bushes really grow on the sand patches: the 3D view shows them, the texture map has the crowns cut away. So L-09 allows them. There are fewer than in the game, moved some px to keep clear of the walls. The narrow strip of sand at (778, 1200) has none, as there is no room."},
{"id":"no-arrows","for":["reviewer"],"applies_to":{"box":[630,670,1412,1480]},"text":"No red arrow is drawn. The long drops in stops.geojson are the edges of flat ground far below the arenas that nobody gets to. One of 0.7 yalm length at (748, 1194) falls 32 yalms beside the arena, where no floor of this map lies."},
{"id":"scenery-left-out","for":["reviewer"],"applies_to":{"box":[652,408,1028,1196]},"text":"The platforms and stair pieces in the void are left out, as in the drawing. The four small braziers round the basin, about 4 px across, are left out as too small."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 182/104, round r0

No remarks and no findings for me.

## Drawn
- Water: the basin at F-7, as a pond, with its stone rim and the fountain in its middle.
- Stairs: the four long flights between the arenas and the five broken ends.
- Landmarks: ten corner towers at the bays, six spires round the conflux arena, the large rock on its edge at (1280, 1363).
- Decorations: five trees and four bushes on the sand patches, where the 3D view shows trees and bushes.
- Labels: none. No game map, exit or data gives a name.

## Unsure
- The towers were not in the handed-on notes. They are as tall as the spires, so both are drawn.
- The rock on the edge hides a short piece of the wall.
- The basin has the greener colour of ponds (S-03).
- The platforms in the void are left out; an editor may want them as pale scenery.
""")
