import json
p='out/handoff.json'; h=json.load(open(p))
h=[x for x in h if x['id']!='south-room-missing']
for x in h:
    if x['id']=='beams-no-floor':
        x['text']="The pieces of level 1 in the brief (now P30, P33, P34, at 12.98 to 13.48 yalms on the west and east side of the middle hall) are leaning planks; the roof beams and timber posts over the big halls are already marked as not floor. None is a bridge and the trim removes them all. Draw no floor-L1 and no walls-hidden for them: the floor of this map is one level. The game map does not draw them either."
B=["cartographer","reviewer"]
h[:0]=[
{"id":"south-room-measured","for":B,"applies_to":{"box":[258,278,312,310]},
 "text":"New data: the south room is in this map now, with its texture, heights, floor and wall lines. This replaces south-room-missing, and the cartographer's south-room (shape by eye) can be checked against it. Measured in map units (times 4 for px): the hall's outer wall 258 282 to 286 310; the stone platform in it 264 288 to 280 304; the wooden walkway from the north between about 270 and 274 (floor data 269.7 to 274.3), joining the platform at 288; the way east between y 294 and 298 from the platform's side at 280 to 312, inside the hall over the channel, then as a corridor from about 287. All at 5.8 yalms, no step between them. The traced lines also show seven small wall pillars round the hall (corners and the middle of the west and south side); the game map does not draw them."},
{"id":"south-stairs-foot","for":B,"applies_to":{"box":[308,292,321,300]},
 "text":"For south-stairs-shut: the foot of the stairs is at x 312 (px 1248) in the 3D data, and the walkable floor ends there too, between y 294 and 298 (px 1176 to 1192). So the closing wall goes where the remark puts it. The stairs climb on from 312 to 320 in the 3D data and the game map draws that piece, with a cross line at their foot. The trim's cut of 3 yalms takes the upper steps away from about 316, so the picture shows a torn end there: it is only the cut, no edge of the map. I did not keep the steps, as nothing is to be drawn east of 312."},
{"id":"south-gate-open","for":B,"applies_to":{"box":[266,276,278,284]},
 "text":"The gate between the middle hall and the south room (door _77v, middle 272 280): the walkable floor runs through it without a break at 5.8 yalms, about 270 to 274 wide. The picture has no planks from about 278.5 to 281.5, and the whole zone's 3D has none either, so the gap is not a fault of the cut; most likely the planks belong to the moving door. It is the same at _p7l and _p7m. Draw the walkway through, open. Beside it the channel goes on through the gate's neck, 268 to 276 wide: this is one of the places of channels-run-on-beside-the-ways, (1088, 1120) px, which its list does not name, as the data did not have the room then."}]
json.dump(h,open(p,'w'),indent=2)
