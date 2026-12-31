import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
h['east-tower-north-of-room']['text']="The east watchtower, the stencil watchtower-whitegate, stands directly north of its room floor-15, not on its true place, so that the room and its west opening at door _1g0 show (F002, remark watchtowers). It rises over wall-7 on purpose."
h['east-tower-north-of-room']['applies_to']={'box':[1243,1080,1285,1121]}
h['cave-exit-labels']['applies_to']={'box':[310,725,1500,950]}
h['cave-exit-labels']['text']="The two exits to Aydeewa Subterrane and the one to Alzadaal Undersea Ruins have a leader to the cave's mouth and no arrow; for Alzadaal the remark alzadaal-name-at-cave-mouth asks for it. The game map names none of the three, and the land has no room for the names, so they stand on the open sea, as does Halvung. Each leader crosses one dashed side of its narrow cave, as the caves are only 8 px wide. The west Aydeewa leader also crosses the pale line of the unreached beach at x 759."
h['signal-tower-on-coast']['applies_to']={'box':[1117,783,1171,904]}
h['signal-tower-on-coast']['text']="Ulhaba Signal Tower, the stencil tower-aht-urhgan, stands off the walkable land at its true place. As on the game map it rises over the coast line, so it lies on wall-23 on purpose."
h['thickets']['text']="Each clump of the game map is a small wood outline filled with bushes (remark bushes-not-trees). Where the ways of the data lie elsewhere than on the game map, the clump was moved or made smaller to fit beside them. thicket-37 moved by (34, 14) in this run: at its old place its neighbours left no room and it stayed empty."
h['whitegate-exit-label']={'id':'whitegate-exit-label','for':['reviewer'],'applies_to':{'box':[1230,704,1760,1160]},
 'text':"The label exit.whitegate follows the remark whitegate-exit. The data has no zone line for this way, so its id is not in exits.json. Its leader crosses the room's outline, wall-7 and the coast, one line more than N-11 allows, because the remark gives its course. svgq.py leaders says that it crosses the name Ulhaba Signal Tower and runs along the coast: in the preview it passes 15 px east of that name and crosses the coast once, at a slant."}
json.dump(list(h.values()),open(p,'w'),indent=2,ensure_ascii=False)
