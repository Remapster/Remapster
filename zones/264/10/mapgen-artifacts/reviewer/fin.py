import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The sunken ways, the low hollow and the clearing in the south-east have their true shape, and all five passages to the other maps are open. The walls follow the foot of the banks in the height map, and the pale gaps between the crowns on the game map fit the drawn ways. One blemish: the wood is almost bare on the land between the western ways."
d['coverage']['G-8']="junction, east bank and the mouth of the low hollow fit height and texture; the wood on the land between the ways is one lone tree, raised as a low finding"
d['new']=[{"role":"compose","cell":"G-8/a3","box":[838,1026,936,1080],"ids":["wood.weald"],"severity":"low","category":"design",
"title":"The wood leaves one lone tree between the western ways",
"text":"The outline wood.weald covers the land between the west way, the junction and the low hollow, but the fill puts a single tree there, at about (861,1050), and none on the strip east of it. The game map draws a close group of crowns on this land (seen with --filter detail), and L-07 wants a wood's trees crowded. The lone tree reads as a landmark. Right would be a few more small trees where they fit clear of the walls. The outline itself is right."}]
json.dump(d,open(p,'w'),indent=1)
