import json
p='out/review-delta.json'
d=json.load(open(p))
c=d['coverage']
c["M-15"]="shore south of the lighthouse's name, the sea fades to the edge"
c["N-15"]="shore as in the data; its loose end lies on the map's edge, which is right"
d['summary']=("The map reads well and matches the data: all four exits are open, streets, passages, piers and bridges are whole, "
 "and every name and landmark of the game map is there. Nothing would mislead a player. Five blemishes are left: the islets' lines are too strong, "
 "the guild's leader stops short of its room, two landmarks differ a little from the game map, and two gold buildings throw a drop's shadow.")
br="followed: the upper bridge is a plain bar at x 1114 to 1190, y 579 to 598 with two solid sides and open ends, as on the game map; the river runs on above and below it"
ps="followed: both covered passages have the land colour, thin dashed sides (E-08) and open mouths"
isl="followed: all five islets are drawn at their places, in the shape of the data; only the strength of their lines is off, see the finding on S-02"
d['remarks']={"surveyor:upper-river-bridge":"followed: the bridge's deck shows in both trims at its place, and the map draws it",
 "cartographer:upper-river-bridge":br,"decorator:upper-river-bridge":br,"reviewer:upper-river-bridge":br,
 "cartographer:rock-passages":ps,"reviewer:rock-passages":ps,"cartographer:islets":isl,"reviewer:islets":isl}
d['new']=[
{"role":"cartographer","cell":"A-9/d4","box":[128,1108,190,1226],"ids":["wall-t8fd25","wall-td1238","wall-t38f47","wall-t89e15","wall-t9d735","wall-t1f6b6"],
 "severity":"low","category":"design","title":"the islets' lines have full strength",
 "text":"The outlines of the five islets and of the lighthouse island are as dark as the walls beside the streets. S-02 and F-03 give the lines of every place nobody can reach half their opacity, and the docks, ringed jetties and lighthouse platform beside them already have it. Right: data-unreached=\"1\" on these six walls; their shapes stay as they are. The decorator's handoff islet-lines asks for the same. Also in: A-10, E-9, F-9, G-10, G-11, M-13, N-13, M-14, N-14, K-14, L-14, K-15, L-15."},
{"role":"decorator","cell":"C-7/d4","box":[404,950,424,970],"ids":["shop.guild"],
 "severity":"low","category":"correctness","title":"the guild's leader stops short of its room",
 "text":"The leader of Fishermen's Guild ends at (414,960), in the narrow strip between the ship's hull and its inner outline, and its dot nearly touches both lines. Room 412, the guild, lies at x 371 to 417, y 979 to 1027, so the end is about 27 px off it. N-11 ends a shop's leader on that room's floor, as those of the other three ships do. Right: end it inside the inner outline, for example at (411,995), still at a clear slant to the pier's lines. The label can stay. Also in: C-8."},
{"role":"decorator","cell":"L-4/c1","box":[1504,404,1686,468],"ids":["root-w","root-e"],
 "severity":"low","category":"correctness","title":"the tree at the residential gate is not drawn as the game map draws it",
 "text":"The game map draws both roots as slim ovals, round at the top and the bottom. The texture and the heights show a round foot too, down to about y 466. root-w and root-e are round only at the top and end in a cornered foot with a flat side, so they look like cut boxes. The game map also carries the trunk's sides on past the back wall, as a short line up from each outer corner, about (1520,446) and (1671,446), to about y 418; here the outline stops at the corners. Right (L-01): a round foot on both roots at the same place and width, and the two short lines. Also in: L-3, M-3, M-4."},
{"role":"decorator","cell":"E-5/d4","box":[662,652,720,710],"ids":["consulate.roof"],
 "severity":"low","category":"correctness","title":"the consulate's inner roof square floats free of its wall",
 "text":"On the game map the inner square touches the building's north-east wall: that wall is its fourth side. The texture shows the same, a raised roof strip that starts at that wall between about (693,647) and (722,676). consulate.roof is a closed square that stands about 7 px away from the wall, so it reads as a separate box on the roof. Right: let its two sides run north-east until they end on the wall and leave out the side along it; the south-west side stays. Also in: F-5."},
{"role":"compose","cell":"M-7/a2","box":[1540,770,1710,940],"ids":["wall-t2dd74","wall-tce9d9","wall-tab0db"],
 "severity":"low","category":"design","title":"two gold buildings throw a drop's shadow",
 "text":"The ground round the Air Travel Agency and the Orastery has the soft shadow of a drop, while the three warehouses, the consulate and the stall have none. H-06 says buildings have none. Both have a roof or terrace people can walk on, which is probably why the shadow is there, but on the map both are plain gold buildings (R-06), and the flat floor beside them looks darker for no visible reason. For the editors to decide: no shadow at a gold shape, or keep it at walkable roofs. Also in: L-6, M-6, L-7, D-6, E-6, D-7, E-7, E-8."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
