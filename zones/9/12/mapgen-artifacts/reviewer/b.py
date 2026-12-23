import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The two lifts now have their platforms and names, and nothing else changed. The map is complete and every way and the exit can be reached. Two blemishes are left: the angular round walls of the lift rooms, and the Lift names standing a little too close to them."
d['coverage'].update({"I-7":"east lift platform drawn in its ring; the name Lift stands close to the round wall, about 3 to 4 px off. Door _i9k flagged narrow is fine, as wide as the walkway","I-8":"unchanged: east stairs and east side room, clean","J-8":"unchanged: faded stub of the east stairs, clean"})
d['new']=[{"agent":"decorator","cell":"G-7/c2","box":[852,882,1196,914],"ids":["lift.west","lift.east"],"severity":"low","category":"readability",
"title":"The Lift names press against the round walls",
"text":"The t of lift.west and the L of lift.east stand only about 3 to 4 px from the lines of wall-1 and wall-2. Right: the same height and size, each about 6 px further out (offset -91 and 91 in place of -85 and 85); the ground there is empty. Also in: I-7."}]
d['changes']=[{"id":"F001","status":"open","why":"The cartographer has not run since: wall-1 and wall-2 are the same straight pieces and still show corners all the way round."},
{"id":"F002","status":"fixed","why":"A platform circle of radius 9 stands centred in each ring, and each lift is named Lift beside its round room, on the ground level with the platform. Without a leader it still reads as that room's name."}]
json.dump(d,open(p,'w'),indent=1)
n=open('out/notes.md').read().replace('# Review 1, map 9/12','# Map 9/12, after the zone review')
if 'line class' not in n:
    n+="- The lift platforms have the radius F002 asks for. Whether their line style matches 9/13's could not be checked: that map's drawing is not in this sandbox.\n"
open('out/notes.md','w').write(n)
