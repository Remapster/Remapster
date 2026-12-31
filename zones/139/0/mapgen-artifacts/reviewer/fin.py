import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The cave from Yughott Grotto and the arena read clearly: one way in, open from the exit to the pond, with walls and ledges where the heights have them. Two low points are left: the strip behind the south wall is bare paper though its ground is level with the floor beside it, and the subtitle needs a look by the editors."
d['new']=[
{"role":"cartographer","cell":"H-13/c1","box":[888,1541,1252,1656],"ids":["wall-4","wall-6","floor-2"],"severity":"low","category":"design",
"title":"The strip behind the south wall is bare paper, but its ground is not raised above the floor beside it",
"text":"Between wall-4 and wall-6 the map has bare paper, as for a height nobody can get onto (F-05). F-05 leaves out ground that is only cut off and not raised. The heights are even across wall-4 for most of its length: at x 1066 they are 39.73 yalms at y 1620, 39.87 at y 1625 and 40.14 at y 1640. Only in the south-east, near (1210,1590), is there a step of about 1 yalm. wall-4 itself is well founded: of 94 points tried along it, the floor data runs on unbroken across it at only 8, so an unseen wall there is likely, and it should stay. Right would be floor on the strip out to wall-6, and data-unreached=\"1\" on wall-6 if nobody gets there (F-03). reachable.geojson has the strip as reached, stops.geojson confirms only 1.5 yalms of the wall, so whether people get onto it is still the open question of your handoff south-unseen-wall. Also in: G-12, G-13, J-12, I-13, J-13."},
{"role":"data","cell":"H-1","box":[830,190,1220,240],"ids":[],"severity":"low","category":"correctness",
"title":"Subtitle \"Map #1 - East Entrance\" has no source in the files of this review",
"text":"The line under the title says \"Map #1 - East Entrance\". The only exit on this map is at (971,508) and leads west to Yughott Grotto, at the north end of the drawing, and the brief lists no other map or entrance. Nothing in this folder but the finished map has the words, so I cannot tell whether they are right. Please check the entry in zone.json (N-01)."}]
json.dump(d,open(p,'w'),indent=1)
