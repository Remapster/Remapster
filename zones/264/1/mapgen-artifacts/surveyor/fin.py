import json
d=json.load(open('out/trim.json'));t=d['trims'][0]
t['why']="the valley floor under the canopy, between its rock rims"
t['ops'][5]['why']="hilltops behind the rock rims, 3 yalms and more up: the four doors in the valley's necks would close nothing if people walked over the hills. An inference: the data counts them as reachable. The cover passes without this op too"
json.dump(d,open('out/trim.json','w'),indent=1)
W=[200,200,305,325]
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
C,R,D="cartographer","reviewer","decorator"
H=[
e("hills-not-floor",[C,R],"Judgement to check: the green hilltops round the valley (3 yalms and more up, mostly 7 to 10) are marked as not floor. The data counts them as reachable, and at some corners of the north and southwest arenas the grass climbs at about 36 degrees, which the data's walker takes. Against it: rock rims line the valley, and doors _peb, _pec, _ped and _7bp stand in its narrow necks, where they would close nothing if the hills were open. No in-game proof was at hand. With the hills counted the cover passes as well (99.2% of the target, 98.9% of all floor). To undo: remove the last op of the trim forest; the wall lines then break into 58 pieces.",W),
e("brief-passages-on-hills",[C,D,R],"The brief's passages at heights of about 8 to 11 yalms lie on those hilltops and are no ways if hills-not-floor holds. The ways out along the valley floor are the two at height -0.3: door _7b6 in the west, px (852, 932), and door _7bp in the southeast, px (1108, 1252). Leave the wall open there.",W),
e("walkable-has-hills",[C,R],"walkable.geojson and walkable.floor-L0.png still show the hills as floor, with straight outer edges where the data was cut. Follow the forest trim's picture and wall lines for the shape of the valley.",W),
e("tree-hollows",[C],"Five round green patches joined to arena corners by a thin neck are ground at the foot of trees on the hills, left by the cut. They are no floor: close the wall across the corner. They are near (237,215), (271,217), (235,233), (251,249), (220,279) and (220,298) in map units.".replace("Five","Six"),[212,210,275,302]),
e("central-tree",[C,D],"The ring in the middle of the southeast arena is the mound of a giant tree; people walk round it. The trim removes its trunk and limbs.",[257,284,265,296]),
e("open-wall-lines",[C],"The wall preview has gaps at the west side of the southeast arena, near (248,278) to (248,296), and at the north side of the east hall, near (269,259) to (283,259). The rock rim goes on there in the picture.",[245,256,285,297]),
e("removed-shapes",[R],"The game map draws only a faint wood, with no ways or landmarks. The trim removes the canopy, trunks, limbs, giant flowers, two fallen roots and the root arches over the ways, which hid ground. It loses no shape the game map draws singly.",W)]
json.dump(H,open('out/handoff.json','w'),indent=1)
