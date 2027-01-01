import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The low court in H-7, which nobody can reach, now has pale outer walls as the ticket asks; the ledge, the hall's walls and the floor are as they were, and there is no arrow. "
"The rest of the map is right and easy to follow. One blemish for compose: a tiny dark stub at the foot of each pale side wall.")
d['remarks']={'cartographer:ticket-2026-12-31':'followed'}
c=d['coverage']
c['I-8']+='. Door _200 has no line because it is an opening, which is right'
c['H-9']+='. Doors _20n and _20t lie in this doorway, rightly without a line; _20r and _20s (C-14) lie far off this map\'s floor'
c['H-7']+=' (raised). The 1 yalm steps of the drops check are the platforms\' edges and the kerb along the north wall, which need no line'
d['new']=[{"role":"compose","cell":"H-7/a3","box":[968,927,980,934],"ids":["wall-ted8fb","wall-t95e85","ledge-ted8fb"],
"severity":"low","category":"design","title":"Dark stubs at the foot of the pale side walls",
"text":"Where the pale side walls of the low court (wall-tb05b3, wall-t11b8c) meet the ledge, at (971, 929) and (1077, 929), the lowest 2 px or so of each pale wall are in full colour. At zoom 1 they show as two dark dots on top of the ledge. In map.svg they come from the corner pieces that compose adds to wall-ted8fb, wall-t95e85 and ledge-ted8fb at the shared end point: one arm of each runs 0.8 units up along the pale wall, past the ledge's own edge. In drawing.svg the lines only share their end point, so the cartographer has nothing to change. Right: where a pale line (data-unreached) meets a full one, the corner piece has no arm along the pale line, and the pale wall runs down to the ledge's edge. Both spots are in H-7. Other maps with pale walls may have the same."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write('''# Review r0, map 72/4 (Alzadaal Undersea Ruins), regeneration ticket #1856

The change the ticket asks for is on the map: the curved north wall and the two short sides of the low court (H-7) are pale. The ledge, the walls of the hall and the floor have stayed, and no arrow came back. The earlier remarks hold too: no arrow at the ledge, stairs from wall to wall, three platform stencils. One new finding, low, for compose: a dark stub about 2 px high at the foot of each pale side wall.

## Routes

The map has no zone line; people come and go by the teleporters, so the walk starts at the platforms.

- West platform to the west chamber, H-7, H-8, G-8: open all the way, both doorways read as openings.
- East platform to the middle chamber and on to the east chamber, H-7, H-8, I-8, J-8, I-9, J-9: open all the way.
- Hall to the south way, H-8, H-9: the doorway and the stairs read well, and the name beside them says that this is the way into Silver Sea Remnants.
- Hall to the low court, H-7: the ledge closes it from wall to wall, and the pale walls behind it now say that nobody gets there. stops.geojson has an unseen wall along the whole ledge. Raised: the dark stubs at (971, 929) and (1077, 929).

## What I am unsure of

- **The two columns in the low court, (996, 922) and (1052, 922).** They keep full lines inside the pale part. The remark names the outer walls only, so I raised nothing. F-03 speaks of each wall of such a part. My data show this map only, so I cannot say how the zone's other maps draw them; whoever compares the twelve maps should look.
- **The same look on all twelve maps.** I could check it here only against the remark, not against the other maps.
- **The name at the south way.** The place in the list of exits is set by hand and not exact; an earlier review saw only a shut double door at the top of the stairs.
''')
