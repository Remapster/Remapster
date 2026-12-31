import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows nine chambers, two bends and three halls on one level, and agrees with the height map, the texture and the 3D views: all 16 doorways are open and the rim is closed. The only fault found is in the finish: the free ends of the partitions are cut off square. Nothing goes back to the surveyor, the cartographer or the decorator."
d['new']=[{"role":"compose","cell":"F-7/c1","box":[786,826,862,902],
"ids":["wall-t99b16","wall-tda68d","wall-tc6f41","wall-t32211","wall-t3ee6e","wall-t9bf67","wall-tca2c1","wall-t1c362","wall-tdc8a3","wall-t0f180"],
"severity":"low","category":"design","title":"The free ends of the partitions are cut off square",
"text":"W-10: a wall line that ends in the open tapers, a short built one over a quarter of its length and to half its width. In map.svg the 14 free ends of the ten partitions keep their full 3 px and end square; at zoom 8 this shows at (788, 828) and (824, 864). The four or five sides of the drawing need no change: the cartographer drew plain lines, as asked. Right looks like this: each free end narrows to about 1.5 px, while the ends that meet the outer wall and the corners of the U keep their full width. Also in: F-6, G-6, G-7, H-7, E-8, F-9, G-9, H-9, F-10, G-10."}]
d['new'][0]['text']=d['new'][0]['text'].replace("The four or five sides of the drawing need no change: the cartographer drew plain lines, as asked.","drawing.svg needs no change: the cartographer drew plain lines, as the guide asks.")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of Nyzul Isle, map 77/1

The map can be used as it is. One finding, low, for compose: the free ends of the partitions are cut off square (W-10).

## Routes

The map has no exits, passages or named places, so the walk starts in the largest hall and goes to every other area.

- North hall to chamber H-7: G-5, H-5, H-6, H-7. The corridor narrows to an open doorway. Nothing raised.
- H-7 west to F-7, the north-west bend and E-8: H-7, G-7, F-7, E-7, E-8. The partitions read as walls to walk round. Square ends raised.
- E-8 to the south-west bend, F-9 and H-9: E-8, E-9, F-9, G-9, H-9. The two gates in E-8 are drawn open, as they are doors in the data. Cleared up by the handoff gates-e8.
- E-8 to F-8, and from there north to F-7 and south to F-9: E-8, F-8, F-7, F-9. F-8 is empty in the data too. Nothing raised.
- H-9 to the south hall: H-9, H-10, H-11, G-11. Nothing raised.
- H-7 to I-7, I-8, I-9 and H-9: H-7, I-7, I-8, I-9, H-9. The round columns read as landmarks; the 3D view shows three struts, as drawn. Nothing raised.
- I-8 to the east hall: I-8, J-8, K-8. Nothing raised.
- The bare middle in H-8: closed on all sides, and the data has no floor there. Nothing raised.

## Checks

- reach, doors, drops, labels, leaders and decor-check: OK. reach reports the whole floor as one island because there are no exits; the handoff's reason holds.
- lint: 14 loose ends. All are free ends of partitions, which the height map shows at the same places.
- There is no game map here, so landmarks and names could not be compared with one.

## Unsure

- Doors: the data does not say when the nine doors shut, or whether any works one way only. If one does, it needs the one-way sign (E-09, T-05). An editor who knows the event should say.
- Closed stubs: I looked at two of the 11 in 3D (north of I-7, east of F-8), and both are solid walls. For the other nine I rely on the surveyor's handoff and the same shape in the height map.
- Partitions: I looked at H-7 and E-8 in 3D. For F-7, F-9 and H-9 I rely on the height map and the handoff.
""")
