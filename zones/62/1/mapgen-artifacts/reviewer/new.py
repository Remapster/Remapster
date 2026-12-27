import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map is complete and reads well: every tunnel, hall, bridge, exit and passage is there and open, the walls join, and the names are clear of all lines. The two chasms with two storeys of walks follow the data. Only blemishes are left: two patches of floor tone, one dashed line that melts into the edge beside it, and the arrow or name of two exits."
d['new']=[
{"role":"compose","cell":"K-6/a4","box":[1362,788,1376,811],"ids":["floor-1","floor-6"],"severity":"low","category":"wrong",
 "title":"A darker patch lies on the floor where the tunnel meets the upper walk",
 "text":"Between x 1362 and x 1376 the tunnel floor is one shade darker (#e3c27e) than the walk west of it (#ebcd90) and the tunnel east of it (#edd095), with a straight edge on both sides. The ground there climbs evenly from 7.7 to 9.9 yalm (halls, y 800), so it is higher than the walk and should not look lower than both its neighbours. Right is one tone from the walk into the tunnel, up to where the tunnel really goes down, near x 1450."},
{"role":"compose","cell":"J-6/d2","box":[1314,731,1360,741],"ids":["floor-6"],"severity":"low","category":"wrong",
 "title":"The upper bridge changes tone halfway along, though it is flat",
 "text":"The bridge at y 736 is flat at 5.9 to 6.3 yalm from x 1316 to x 1346 (halls), but its floor jumps at x 1335 from #e9cb90 to #edd4a3, with a straight edge across the way. The lighter tone goes on along the eastern walk, which is as high as the western one. Right is one even tone on the bridge and on both walks (H-01). Also in: K-6."},
{"role":"cartographer","cell":"J-6/c1","box":[1290,707,1320,716],"ids":["wall-43"],"severity":"low","category":"readability",
 "title":"The dashes of wall-43 run into the upper tunnel's edge",
 "text":"wall-43 is the north wall of the lower tunnel under the upper one. It lies only 1 to 5 px from the upper tunnel's solid north edge, beside it for its whole length, and its first and last dash touch that edge, so the two read as one smudged double line. The upper edge already shows where the way runs. Right is the crossing without wall-43; wall-42, on the other side, stays as it is."},
{"role":"decorator","cell":"H-7/d1","box":[1050,812,1110,862],"ids":["exit.zone_line:z1qa","exit.zone_line:z1q8"],"severity":"low","category":"design",
 "title":"The arrow of exit z1qa points north-west, not north",
 "text":"The road of z1qa runs north and bends a little to the east where it fades, and the game map's arrow there points straight up, as does the direction of the exit in the brief (270). The arrow drawn, which hangs on the label exit.zone_line:z1q8, has the angle 225 and leads off to the left, away from the road. Right is an arrow that points up (angle 270) from the road's end; the name can stay where it is, left of it."},
{"role":"decorator","cell":"N-4/c3","box":[1738,482,1964,697],"ids":["exit.zone_line:z1q4"],"severity":"low","category":"design",
 "title":"Bhaflau Thickets stands far above its arrow",
 "text":"The name ends at y 570, its road and arrow lie at y 662 to 697, so about 90 to 110 px of empty paper are between them; near is up to 80 px for an exit (N-10), and the other names stand right beside their arrows. The game map prints the name just above the arrow, about y 512 to 636. Right is the same name one row lower, between the grid lines y 576 and y 704 and above the arrow, clear of the road and of the arrow's head by 3 px or more."}]
json.dump(d,open(p,'w'),indent=1)
