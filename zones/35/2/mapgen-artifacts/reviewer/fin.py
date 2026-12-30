import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The six light shafts have the colour of the land outside and the six balconies have no arrow, as the two new remarks ask. Walls, ways, doors and ledges agree with the data in all six buildings, and the new ledge ends of compose are there. One blemish is raised: two walls south of the middle split hall run together."
d['remarks']={"cartographer:light-shafts-not-brown":"followed","decorator:no-drop-balconies":"followed"}
d['new']=[{"role":"cartographer","cell":"H-9/b3","box":[1000,1178,1048,1186],"ids":["wall-111","wall-125"],"severity":"low","category":"design",
"title":"Two walls south of the middle split hall run together",
"text":"The south wall of the split hall (wall-111 and wall-125, y 1180) and the north wall of the long hall below it (y 1184) are 4 px apart from middle to middle, for about 14 px on each side of the door. Only 1 px of paper stays between them, so at normal size they read as one thick bar. R-01 asks for one shared line, or at least 8 px between two. Right: one line along the middle, at about y 1182, on each side of the door from x 1018 to the west and from x 1030 to the east, with both halls' side walls ending on it and both floors reaching it. The door between x 1018 and 1030 stays open. The pairs that are 6 px apart, such as wall-88 and wall-89 in G-9, show clear paper between them and are not meant."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 35/2, The Garden of Ru'Hmet

All 60 cells looked at. One new finding, low; nothing else is open.

- **Remark light-shafts-not-brown: followed.** The six light shafts have their outline and the exact colour of the land outside. The two long pits (H-7, H-10) stay brown.
- **Remark no-drop-balconies: followed.** No arrow stands at the six balconies, and their ledge lines have no gap.
- **The ticket's reason (#282): the map has what applies.** The ledges in the three split halls narrow at their free ends, and ledge ends at an opening stay wide. This map has no roads, no leaves and no natural ground, so the other parts of the change have nothing to show here.
- **New, low:** two walls south of the middle split hall (H-9) are 4 px apart and read as one thick bar.

## Routes

- North door to south door of the main building, by H-7, H-8, H-9, H-10: clear, round both pits and the central shaft and through the split hall. The two close walls are raised here.
- Ring room to the platform in the central shaft, H-9 to H-8: the ramp reads as open from the south.
- West outer rooms to east outer rooms on the upper way, F-9, G-9, H-9, I-9, J-9: clear, over both footbridges; the way below them runs on north to south.
- Corner plazas to the halls, by G-8, I-8, G-10, I-10: every ramp is open between its two ledges.
- Gallery rooms to the six balconies, F-9, H-10, I-10, J-9: each ends at an unbroken line, so nobody would think of a way down.
- Each of the five towers, from the end hall round the shaft to both hexagons: clear, the rings open to their ramps. No way leads out of a tower on foot; the handoffs say people come by teleport.

## Checks

- All 11 doors are open. The five islands that reach lists are the towers, meant.
- The loose ends that lint lists are the free ends of ledges beside ramps, and its eight stubs are the faint lines under the footbridges. All are right.
- The 22 drops with no line are the short rest beside the hexagon ramps (20, accepted in F003) and a step at the end wall of the two end halls (2), as before.

## For the editors

- From an earlier review, still so: plazas at about -5 yalms, halls at 0 and galleries at 6 look nearly alike. `mg tone` keeps at least 120 yalms from lowest to highest. Should a dungeon with storeys this close have a narrower scale?

## Unsure

- The cartographer's handoff gallery-platforms still says that people can drop from the balconies. The remark says they cannot, and the map follows the remark; the sentence should go.
- That people come to the towers by teleport is the cartographer's word; my data does not show it.
- The game draws no surface on the ramp in the central shaft. The walkable data and the railings say people walk there; I have not seen it in the game.
""")
