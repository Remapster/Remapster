import json
h=json.load(open('out/handoff.json')); d={e['id']:e for e in h}
d['abbey-ledges']['text']="The outer ring is a ledge: the drop of 4 to 5 yalms from the grass to the cobbled path in the north-west and to the river; the tracer missed it at the path, the height map shows it. The inner ring is the edge of the abbey's mound. Along most of it lies an open ditch, 3 to 8 yalms deep, with no floor in it: that is drawn as three pits (abbey-ditch). Between them the ring is one ledge. The bent bridge at (1080, 1030) is the only way up."
d['dark-hollows']['text']="Four dead ends stop at a pit each: (604, 1003), (996, 1238), (1579, 1122) and (1131, 737), wall-66 to wall-69. They are marked data-pit, compose fills them brown. The data flags their bottoms as water, but what one sees is black: no water there. The game map has gold spots at the first three; it does not draw the fourth, nor its dead end."
d['river-banks']['text']="22 small banks beside the river are floor nobody reaches from the ways without wading; reach lists them as islands, and also the dead end with the pit at (1090, 738), which one reaches by wading only. That is right. Banks under about 100 square px, seven or more slivers, are left out and count as river. The bank at (1188, 1316), behind wall-57, is new."
d['way-to-85-0']['text']="At (543, 1088) the way south is drawn as open floor, not as a room behind door _2d2: the game map draws it as a way, and people walk through it to the other map. A stone wall with the door in it stands at the edge of this map: its two short ends are wall-73 and wall-74, the gap is the door. The west branch of the game map belongs to map 85/0."
h.append({"id":"abbey-ditch","for":["decorator","reviewer"],"text":"The ditch round the abbey's mound, wall-70 to wall-72: open, with a dark bottom and no floor people walk, so three pits (W-12). The game map draws one plain line there. It is dry: no water in it. The bent bridge crosses it between wall-70 and wall-71.","applies_to":{"box":[1012,1012,1088,1109]}})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"The bank has its floor now: floor-34, between wall-57 and the shore wall-t598f6, which has a point more at (1202, 1321) where the two lines meet. The river's water is to end at wall-57.","changed":["floor-34","wall-t598f6"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read(); tail=r[r.index('## What is drawn'):]
tail=tail.replace("- Slivers of river","- The posts of the two gates end about 1 px before the door, as their square ends add to them: the gap one sees is about as wide as the door.\n- Slivers of river",1)
tail=tail.rstrip()+"\n- Whether the ditch round the abbey should be filled as a pit. It fits W-12, but the game map shows one line only.\n- The shore line of the pond is still in this drawing. The style guide gives pond edges to the decorator; I kept it so that the edge is not lost.\n"
open('out/report.md','w').write("""# La Vaule [S], map 85/1, round r0

The drawing of 2026-12-23, brought to the style guide of today. There were no remarks. Walls and floors not named here are unchanged.

- F006, fixed: the low bank in the river's bend has its floor (floor-34).
- Pits (W-12): the four black hollows at the dead ends are closed outlines now, marked as pits, and follow the mouth of each. Before, the floor just stopped at a line.
- Pits at the abbey (W-12): the ditch round the mound was one line. It is open, with no floor in it, so it is three pits now, with ledges between them.
- The bent bridge up to the abbey (F-07) has its floor on the upper level, and its rails no longer poke past the ledge.
- Gates (R-06): the openings of doors _2d0 and _2d1 looked narrower than the doors and are put right. The door _2d2, on the way to map 85/0, has its stone wall on both sides now.
- Exits: looked at, unchanged. The three ways past the edge run on and fade.
- The styles in the file are those of today's tokens.

"""+tail)
