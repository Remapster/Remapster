import json
json.dump([
{"id":"F011","reply":"fixed","text":"The dot now stands at (416,1005), in the middle of the ship's inner outline, 15 px from its long sides, and the leader leaves to the south-east, clear of the mast and the pier. Point, name and size are those of remark labels-as-before; the name moved to the south-east of the ship with it. The point is at the very edge of room 412's measured floor: the remark's place in the middle of the shape goes before it.","changed":["shop.guild"]},
{"id":"F012","reply":"fixed","text":"Both roots have a round foot at the same place and width; it ends at about y 468, so that it covers the cornered line of the walls below it. The trunk's two sides run on as short lines from (1520,446) and (1671,446) up to y 418. The walls wall-t94405 and wall-t7c176 still have the cornered foot under the roots; the handoff asks the cartographer to round it.","changed":["root-w","root-e","trunk-w","trunk-e"]},
{"id":"F013","reply":"fixed","text":"The two sides run north-east and end on the wall at (696,653) and (720,676). The side along the wall is gone; the south-west side stays.","changed":["consulate.roof"]}
],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='shop-names']
h+=[{"id":"labels-as-before","for":["reviewer"],"text":"Remark labels-as-before sets the place, type and leader of 11 names, and they are taken over exactly. So shop names on open water, the smaller type of Fishmonger Landing and the Lighthouse without a leader are meant. The four shops are lettered alike, in the building type (F003). The leader check flags five dots as off a room's measured floor; they stand in the middle of the drawn shapes, as the remark asks. water-names.json suggests another place for Blacktea River; the remark keeps it where it is.","applies_to":{"box":[352,352,1840,1920]}},
{"id":"root-feet","for":["cartographer"],"text":"The game map and the height map show both roots at the residential gate with a round foot. wall-t94405 and wall-t7c176, with floor-17 and floor-18, have a cornered one, at (1529,458) to (1558,458) and (1629,458) to (1659,458). The decor's round roots cover it; a round line there would fit them exactly.","applies_to":{"box":[1526,444,1662,470]}}]
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Port Windurst (240/0), decorator, r0

## Remarks
- labels-as-before: followed. The 11 names have the places, types and leaders of the remark, to the px. The exits, Blacktea River and Shiva's Gate are untouched.
- upper-river-bridge: followed. The bridge is as the cartographer drew it, with no water over it.

## Findings
- F011: fixed. The guild's dot stands in the middle of its ship.
- F012: fixed. Both roots have a round foot, and the trunk's sides run on past the back wall as two short lines.
- F013: fixed. The consulate's inner square ends on the north-east wall.

## Kept from earlier findings
- F001, F004, F007: nothing changed there.
- F003: all four shops are lettered alike, now in the building type.
- F008: the leader of Hohbiba-Mubiba's leaves the ship at a slant, crosses the tip of the walkway beside it and keeps clear of the gangway.

## Unsure of
- The walls under the two roots still have a cornered foot. The roots cover it; the handoff asks the cartographer to round it.
- The leader of Hohbiba-Mubiba's crosses the whole east cape to reach its name, as the remark has it.
- The suggested place for Blacktea River in water-names.json is not used, as the remark keeps the name where it is.
- The two dashed lines on the Orastery and the coast south-west of (243,1728) are not on the game map, as before.
""")
