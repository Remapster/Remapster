import json
DR=["decorator","reviewer"]
def e(i,f,t,b,**k): return dict(id=i,**{"for":f},text=t,applies_to={"box":b},**k)
json.dump([
e("ship-closed",DR,"A single arena without exits: the ship's rim is closed all round, and the whole reached floor counts as one island. The data has no exit here.",[905,655,1143,1635],meant=True),
e("boarding-gate-1o3",["editor","decorator","reviewer"],"Door _1o3 (I-9) stands in the bulwark of the east side deck. The height map shows the bulwark, about 2 yalms high, running on under it, and only the hull shelf lies outside. The rim is drawn closed. Not known: whether this gate ever opens in the game. If it does, the wall needs a gap from y 1118 to 1148.",[1132,1114,1146,1152]),
e("side-deck-fences",DR,"A fence crosses each side deck at y 1168. The east one is open at the gate _1o2; the west one has no door in the data and is heaped with planks, so it is closed. South of it the west deck is drawn as a part nobody reaches, with paler lines.",[905,1160,949,1480],meant=True),
e("east-side-deck",["reviewer","surveyor"],"The floor data of the east side deck stops at about y 1259. The pictures show the same open deck on to the bulwark at y 1476, so it is drawn to there, as street and not as a room, though the brief suggests a room.",[1101,1168,1141,1478]),
e("mast-houses",DR,"The two closed shapes on the middle line are the deckhouses round the masts: solid, no floor, no hole. The brief lists 1003,850 to 1046,901 as floor nobody walks; the 3D view shows it lies inside the closed house, so it is left out. They need a landmark (mast) to be understood.",[994,846,1054,1160]),
e("bow-platform",DR,"The platform at the bow, with the bow gun on it, is higher than the foredeck and nobody is known to get onto it. It is floor inside a ledge.",[998,660,1050,775],meant=True),
e("broken-gallery",DR,"The gallery along the west wall of the hold is broken: only the short ends at both landings are floor, and people can fall from them. Between y 1221 and 1322 only two girders are left (x about 966 and 984); they are not drawn as floor. The decorator may show them. The dashed lines are the low alcoves under the landings.",[957,1192,991,1350]),
e("stairs",["decorator"],"Stairs, left as plain floor. Foredeck (up) to main deck: x 966 to 992 and 1056 to 1082, y 890 to 1002. Low steps before the stern wall: x 960 to 992 and 1056 to 1088, y 1121 to 1133. Hold, north: from the landing down east x 987 to 1028, y 1182 to 1208, then down west x 1033 to 992, y 1208 to 1233. Hold, south: the same, y 1335 to 1361 and 1309 to 1335. Up to the cabin: x 1011 to 1037, y 1424 to 1460. Two curved flights on both sides of the cabin's dais.",[950,885,1098,1605]),
e("hold-drops",DR,"The ledges in the hold stand between flights side by side. Stairs in the same hall lead back up, so they need no arrow.",[957,1180,1064,1363]),
e("east-stern-door",DR,"A second double door is modelled in the stern wall at 1064 to 1086, 1157. The data has no door there, and planks lie before it, so the wall is closed.",[1052,1140,1103,1160]),
e("cabin-dais",DR,"The dais and the raised sides of the cabin are only 1 yalm high and have steps: no line.",[952,1570,1096,1632]),
e("hull",["decorator","reviewer"],"The hull outside the bulwarks (x 884 to 1164, y 643 to 1637), the bowsprit and the sloping shelf are not floor and are not drawn. A pale hull outline as a landmark would make the ship easier to recognise.",[884,600,1164,1690])],
open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# The Ashu Talif, 60/0, round r0

First drawing: foredeck, main deck, both side decks, hold and stern cabin. There were no remarks or findings, and there is no game map to compare with, so all shapes come from the texture and height maps and the 3D views.

## On purpose
- The rim is closed all round, as the data has no exit. The decks and halls are drawn as street, as people walk through one to the next.
- Mast houses are solid. The hull outside the bulwarks is left out.
- The west side deck behind its fence is paler, as nobody is known to reach it. The east one is open at its gate and drawn to the bulwark, further than the floor data goes.
- Only the two ends of the broken gallery in the hold are floor.
- Small jogs are straightened: the main deck's sides, the posts at the stern wall, the hall before the cabin stairs, the pillars in the hold.
- Not drawn from the traced lines: the hull, the beams at the bow, the guns and clutter, doubled lines of the bulwarks.

## Unsure
- Whether the gate `_1o3` in the east bulwark ever opens.
- Whether people can walk the girders of the gallery.
- Whether the west side deck can be reached past the broken fence.
- Whether people can get onto the bow platform.

## What the checks still list
- `lint`: the open foot of the hold's north stair, and the short piece of fence beside the gate `_1o2`. Both are right.
- `doors`: `_1o3`, see above.
- `drops`: guns, clutter and the 1 yalm dais; two at the stern belong to the hull below the cabin.
""")
