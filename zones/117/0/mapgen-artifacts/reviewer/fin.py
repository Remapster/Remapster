import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['J-12']='only the south edge of the southeast bay, whole'
d['summary']="The four changed remarks are followed: the Crag of Mea stands from the front in the size of the game map, its old outline is gone, and the names and arrows are where the editors want them. All four exits are open, named and reachable. Two blemishes are left: the ends of the wall under the crystal chain show, and one mountain foot all but touches its wall."
d['remarks']={
"cartographer:crag-lines-out":"followed: the five wall lines are gone, the floor runs on, and the one thin wall lies at (1167, 591) to (1167, 639). Its id is wall-18, as mg compose refuses chain-wall-1.",
"decorator:labels-as-before":"followed: labels.json has the anchors, offsets, arrows and leader of the remark, and Ahropahgo Pass stays at (1082, 1286).",
"decorator:crystal-ridges-as-chains":"followed: crystal-ridge-1 is one open line through the two points with data-chain. compose lays its link too short, see the finding for compose.",
"decorator:crag-front-view":"followed: the stencil crag, 146 by 139 px, has the middle of its foot at (1168, 793); crag-west and crag-east are gone."}
d['new']=[
{"role":"compose","cell":"I-5/c1","box":[1159,589,1175,641],"ids":["crystal-ridge-1","wall-18"],"severity":"low","category":"design","title":"The link of the crystal chain is shorter than its wall",
"text":"The chain north of the Crag runs from (1167, 591) to (1167, 639), 48 px, but its one link is drawn only from about y 596 to y 634. So about 5 px of wall-18 stick out as a thin spike at each end, and the ridge looks like a spindle. L-06 has the links hide the wall. The use in map.svg is 48 by 13.8 px, while the stencil's box is 34 by 12, so its height limits the link. Right is a link, or several, as long as the line, so that no wall shows. The points of the line and of the wall are those of the remarks and stay."},
{"role":"decorator","cell":"F-9/b3","box":[720,1126,756,1162],"ids":["rock-southwest-5"],"severity":"low","category":"design","title":"The right foot of rock-southwest-5 all but touches its wall",
"text":"The tip of the right foot of rock-southwest-5, at about (752, 1155), ends about 1 px from the wall of its rock. Right is about 3 px of clear paper, as the other mountains have it now. Move it about 2 px west; its left foot has a little more room than that. Keep the mountain."}]
d['changes']=[{"id":"F005","status":"fixed","why":"Looked at closely: all three mountains are there. The left foot of rock-mid-3, the left foot of rock-southwest-1 and the west peak of pass-north-1 each have about 3 px of clear paper to the wall."}]
json.dump(d,open(p,'w'),indent=1)
