import json
json.dump([{"id":"F006","reply":"fixed","text":"The map now has the label \"Stellar Fulcrum\", type door, anchored on the platform at 811,1237, with no arrow and no leader. It stands just under the chamber, box 731,1277 to 891,1305, about 24 px from the platform's edge and clear of walls and horizontal grid lines. The platform keeps its shape.","changed":["teleport.stellar-fulcrum"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('stellar-fulcrum-place','spiral-stair-dashes')]
h+=[{"id":"stellar-fulcrum-place","for":["reviewer"],"text":"The brief sets the way to Stellar Fulcrum by hand at 772,1273, outside the chamber's wall. The name is tied to the warp platform at 811,1237 instead, the only thing there that can be the teleport. The game map prints no name there.","applies_to":{"box":[731,1210,891,1305]}},
{"id":"spiral-stair-dashes","for":["reviewer"],"text":"E-03 asks for dashes along the rims of a spiral stair that goes on to the next map. None are drawn on either stair here: past the last step at x 1216 the inner rim is already the solid outline of the pit, and the outer rim has a wall that compose draws and fades out. Dashes would lie on those lines and not show. If the inner rim is to be dashed there, the cartographer's pit outline would have to change first.","applies_to":{"box":[1156,772,1276,1276]}}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator's report, map 158/3, round r0

## Findings
- F006, no name on the teleport to Stellar Fulcrum: fixed. The name stands small and pale just under the south-west chamber, without arrow or leader.

## The ticket
- N-02: done with F006. The brief lists no other way to another zone.
- W-12: the two wells are the cartographer's. The preview fills both brown. Nothing of the decor lies on them, and no red arrow stands there.

## On the map, as before
- The tower's outer outline at half opacity, traced from the game map, as the data has no wall there.
- The warp platform in the south-west chamber, open to the north-east, with its short flight of steps.
- Steps in both spiral stairs, down to where the data stops at x 1216. 12 lines stand for about 16 steps.
- The label "Twelfth Floor", where the game map prints it.

## Unsure
- The brief sets the way to Stellar Fulcrum by hand, just outside the chamber's wall. That the warp platform is the teleport is a conclusion from its shape and place; nothing in the folder states it.
- E-03 asks for dashes along the rims where a spiral stair goes on to the next map. None are drawn, as solid lines already run along both rims there. The reviewer may see it otherwise.
- "Twelfth Floor" reads like a subtitle on the game map. If mapgen's title already says it, the label can go.
""")
