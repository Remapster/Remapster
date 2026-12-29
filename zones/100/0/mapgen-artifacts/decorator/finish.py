import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id'] not in('tree-31-moved','ridges-seen')]
h.append({"id":"tree-31-moved","for":["reviewer"],"applies_to":{"box":[1052,1230,1100,1345]},"text":"tree.31 stood over the ruined wall wall-t6740a, new in the floorplan (F009). Its foot is now at (1072, 1275), north of the wall wall-tcf844. The game map draws this tree at about (1084, 1300), where the ruined walls leave no room for the stencil."})
h.append({"id":"ridges-seen","for":["reviewer"],"applies_to":{"box":[968,1096,1144,1332]},"text":"The three ridges of the ticket (#84), seen with mg view from the south only: at the north and east ridges grass runs up between low rock banks to the saddles, which agrees with the cartographer's arches. At the south ridge, arch at (1035, 1299), rock bands lie across most of the slope, and the view does not settle whether people can climb it. The decor has nothing on the ridges, so it fits either way."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# West Ronfaure, decorator, round r0

There were no remarks and no findings for me. The run is for the ticket about the three arches (#84). I went on from the last run's decor and changed one tree.

## Changed
- tree.31 stood over a ruined wall that is new in the floorplan (F009). It now stands about 65 px farther north, clear of the walls and the road. The game map has it between the two places, where the ruined walls leave no room.

## The three ridges (#84)
- The arches are the cartographer's, who kept all three: by the map's data people can walk onto each ridge.
- I looked at each ridge in 3D from the south. North and east: grass runs up to the saddles, which agrees. South, arch at (1035, 1299): mostly rock bands, and the view does not settle it.
- No decor stands on the ridges, so nothing of mine changes with the answer.

## Kept
- Water: the pond Knightwell with its edge.
- Landmarks: two towers, the Outpost house, the east side of the city wall.
- Decorations: the roads and the other 38 trees.
- All labels, arrows and leaders.

## Unsure
- The south ridge: the data has it only just walkable (about 49 degrees, the limit is 50). Somebody should try it in the game.
- Knightwell has a leader although N-08 names ponds without one; the reason is in the handoff.
- The east side of the city wall is mirrored from the west side, not measured.
- The two arrows to Northern San d'Oria are long (170 and 183 px), as the name does not fit inside the city.
- The roads are faint on the pale high ground in the north.
- Some trees stand a little off their game map places, to keep clear of roads and ruined walls.
- I did not check the height map for stairs or one-way drops in this round.
- The crest of San d'Oria on the game map is left out (P-01: not built yet).
""")
