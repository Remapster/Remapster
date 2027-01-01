import json
p='out/labels.json';L=json.load(open(p))
L['labels'][0]['note']="exits.json: the exit label compose generates (rid:z4gc>z5v1); arrow and name stand at the north end of the drawn way, in its middle, where the tunnel leads on (E-05, F002)"
json.dump(L,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'
H=[h for h in json.load(open(p)) if h['id']=='no-stairs-south']
def a(i,f,b,t): H.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
a('exit-arrow-north',['reviewer'],[1060,740,1370,980],"The arrow and name of Cloister of Tides stand at the north end of the drawn way, as the tunnel turns north there. To start the arrow there, the label's anchor is at (1217, 960), not at the exit (1152, 960), which has not moved. svgq.py labels says that the arrow starts 9 px beside its road: it measures to the floor of the bank, and the middle of the way is water. The arrow also lies along the vertical grid line at x 1216, because the middle of the way does.")
a('water-filled',['reviewer'],[928,860,1232,1122],"The stream and four hollows are filled with rm-f-pond (ticket-2026-12-31, W-12), though the game map shows plain ground. The fill ends exactly on the cartographer's shore lines and on the rock wall between them. Past the exit it fades with the walls. The entry no-water-drawn of the last run no longer holds.")
a('two-small-hollows',['reviewer'],[958,1004,1044,1090],"Two more hollows, about 9 square yalms each, at (966, 1011) and (1037, 1082), have water in the data and are left as plain floor, as the cartographer chose: they are about 12 px wide and below the 25 to 60 square yalms that the ticket names. If they are wanted, the cartographer has to cut them out of the floor first; the fill is then mine.")
a('boulder',['cartographer','reviewer'],[964,1072,994,1102],"A rock about 25 px across and 2 to 3 yalms high stands free in the cave at about (978, 1086). In the 3D view its sides look steep nearly all round, and the height map breaks off along most of its edge. W-08 (2026-12-30) asks for a closed outline with bare paper inside for a rock people walk round, also where the game map leaves it out. Against it: walkable.geojson and reachable.geojson run over its top, and a low mound people can walk over has no outline. I could not settle which it is, and have drawn nothing.")
json.dump(H,open(p,'w'),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"The arrow and the name moved 8 px east, to x 1217, the middle of the way. The arrow's tail is now at y 862, where the cartographer's new end of floor-2 lies (y 868 west, 860 east). The arrow lies along the grid line at x 1216, which cannot be helped in the middle of the way; it reads clearly in the preview.","changed":["exit.zone_line:z4gc"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 160/6 (Den of Rancor), r0

## Remark ticket-2026-12-31

- **Stream**: the water in the north-east of the cave, along the east tunnel and on past the exit is filled with the pond colour (`water.stream`). It ends on the cartographer's shore lines. In the preview the way to Cloister of Tides reads as open: no line crosses it, and the water fades out at its end.
- **Hollows**: the four that the cartographer cut out of the floor are ponds too (`water.pond-west`, `-middle`, `-south`, `-south-east`). They have the same pebbled bed as the stream, and the floor data has water in them.
- The two hollows of about 9 square yalms stay plain floor.

## Finding F002

Fixed. The arrow and the name stand in the middle of the way, at x 1217, and the arrow starts at its new end.

## Unchanged

No stairs: the south tunnel is a ramp. The game map shows no landmark and no name but the title.

## Unsure

- The rock at about (978, 1086) looks in 3D like one people walk round, which W-08 wants outlined. The floor data runs over it. Nothing is drawn; the question is in the handoff for the cartographer and the reviewer.
- Whether the two smallest hollows should be ponds as well.
- The exit arrow lies along a grid line. That is the price of standing in the middle.
""")
