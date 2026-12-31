import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three remarks are followed: the north hall is closed at the boulder row by two whole walls with bare paper between, the boulders are gone, and the terrace ledge stands without an arrow. The way to Western Altepa Desert and both ways to map 174/2 are open, and everything south of the row hangs together. One blemish is left for compose: a small hard-edged light patch in the south tunnel."
d['remarks']={
"cartographer:boulder-row-closes-hall":"Followed. wall-3 and wall-4 run by the points of the remark from the west to the east wall, without a gap; the floor between them is out and bare paper shows. The hall stays open to map 174/2 in the north.",
"decorator:no-drop-terrace":"Followed. The red arrow is gone and no other stands there. ledge-tc8159 is whole from wall to wall.",
"decorator:no-single-boulders":"Followed. boulder.west, boulder.middle and boulder.east are gone and nothing stands in their place."}
d['coverage'].update({
"H-8":"The terrace ledge is whole and has its shadow on the lower side from wall to wall. The dashed line is the foot of the rock under the lip. The loop opens to the south-east. The rock in the loop is raised, closed and without floor, as it should be.",
"I-8":"The climbing way round the rock is open all the way, about 10 yalm up to 20; a smooth slope, so no line. Clean.",
"H-9":"The narrow place and the tunnel south follow the rock. At b4 a light patch with straight edges lies along the west wall, and a smaller one at the east wall: raised for compose.",
"I-9":"Only the south wall of the climbing way. Clean.",
"H-10":"The tunnel climbs and bends east with whole walls. The lighter tone is its height, about 25 to 40 yalm.",
"I-10":"The tunnel's end fades out past the cut in the data, open, with solid sides. Clean.",
"H-11":"Only the outer wall of the bend. Clean.",
"I-11":"The exit's arrow starts at the tunnel's end and points to the name, clear of all lines. Clean."})
d['new']=[{"role":"compose","cell":"H-9/b4","box":[996,1200,1008,1217],"ids":["tone.light","tone.L0.b1"],"severity":"low","category":"design",
"title":"A hard-edged light patch along the west wall of the south tunnel",
"text":"Where the floor goes over to the lighter shade, a strip about 3 px wide and 10 px high lies along the west wall, from about (997, 1202) to (1000, 1212), with straight sides and square corners. It is #ebd29e beside #e4bf76, so the darker edge along the wall (F-01) breaks off there as well. South and east of it, to about (1006, 1207), the edge has more steps. The rest of the change of shade is soft. The height map has 28.3 yalm at (998, 1204), a piece of the rock wall, and 25.0 on the floor at (1006, 1204): the shade seems to come from the rock. Right would be the same soft change as in the middle of the tunnel, up to the wall. A smaller one lies at the east wall, near (1036, 1212)."}]
d['changes']=[{"id":"F001","status":"fixed","why":"The shadow now runs along the whole foot of ledge-tc8159, on the lower side. The mask rm-drops, 0 in the west before, is 155 of 255 at (1000, 964), 182 at (1010, 956) and 179 at (1020, 952); it only gets weaker close to the west wall."}]
json.dump(d,open(p,'w'),indent=1)
