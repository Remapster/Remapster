import json
p='out/labels.json'; j=json.load(open(p))
j['labels']=[l for l in j['labels'] if l['id']!='teleport.dynamis_hieroglyphics:41']
j['labels'].append({"id":"teleport.dynamis_hieroglyphics:41","type":"door","anchor":{"map":[1041,892]},
"label":{"text":"Dynamis - Qufim","align":"center","valign":"middle","offset":[188,-42]},
"leader":{"points":[[-3,-24]],"shape":"straight","start":"dot","attach":"auto"},"link":{"zone":41},
"note":"feedback: dynamis-name; the brief's exit at (1035, 892). Dot in the middle of the way, 6 px east of the marker, which lies on the wall. No land beside it is wide enough, so the name stands on the plateau to the east with a leader"})
json.dump(j,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='dynamis-name']
h.append({"id":"dynamis-name","for":["reviewer"],"applies_to":{"box":[1030,830,1320,900]},"text":"The name Dynamis - Qufim is there by the remark dynamis-name, which settles F012. The way in is only about 9 px wide and no land beside it holds the name, also not in two lines, so it stands on the plateau to the east with a leader that crosses one wall, wall-t14cca. Its dot is at (1041, 892), in the middle of the way, not on the marker at (1035, 892), which lies on the wall."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Qufim Island, map 126/0: decorator, round r0

This run adds one name. Nothing else was changed.

## Changed
- dynamis-name (settles F012): the way into Dynamis has its name, Dynamis - Qufim, small and pale (type door). The way is only about 9 px wide, and the land beside it holds the name neither in one line nor in two. So it stands on the plateau to the east, in one line, with a leader that crosses one wall. The dot is in the middle of the way at (1041, 892), 6 px east of the marker, which lies on the wall.

## Kept
- tower-hand-trace, tower-front-view: Delkfutt's Tower, its name and its leader stay as they are.
- crystal-ridges-as-chains: the seven chains stay. The one in J-8 departs from the points of the remark, so that the way into the south cave stays open (F008).
- Sea, pit, great wall, banner of Jeuno and all other labels. F002 holds: nothing stands between Behemoth's Dominion and its arrow.

## Unsure
- The name Dynamis - Qufim begins about 100 px from its way, as no nearer place is free. Its dot nearly fills the way.
- The tail of the J in the banner's JEUNO reaches over the grid line y 1216. The place is the tool's own.
- The dot of Misareaux Coast nearly fills the cave's arm, which is about 6 px wide, and its leader crosses both dashed sides of the cave.
- `svgq.py labels` marks Outpost (its box is 2 to 3 px from the great wall), Lower Delkfutt's Tower (its box touches the tower, the coast and a grid line) and Port Jeuno (it lies on the sea). All three are as before.
- North of the coast ends at (296, 346) and (586, 304) the water fades beside the land with no shore line, as neither the data nor the game map shows one.
""")
