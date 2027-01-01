import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The ticket's change is on the map: both red arrows are at size 0.3, cross their ledges and stand clear of the walls. Exit z440 now reads as a way in and only z442 as the way out to Beadeaux. Nothing is open.",
"remarks":{},
"coverage":{
"I-6":"unchanged: hall wall and pond edge are clean",
"J-6":"unchanged: the east side of the hall and the pond rock are clean",
"I-7":"one-way-south is small, straight and in the middle of the tunnel; the ledge still shows on both sides of it",
"J-7":"one-way-north stands clear of both walls across ledge-12; one-way-west points into the map in the middle of its tunnel",
"K-7":"the brown arrow is gone, the way past z440 fades out as before"},
"new":[],
"changes":[
{"id":"F006","status":"fixed","why":"Both arrows are at 0.3 (width 33.6) and cross their ledges. Seen at zoom 14, one-way-south has about 1.5 px of floor on each side of its head, one-way-north about 2 px to the east wall. 2 px do not fit in the south tunnel at the smallest size L-06 allows, so this is as good as it gets."},
{"id":"F007","status":"fixed","why":"No brown arrow or name stands at z440; one-way-west at (1330,928) points west into the map and touches no wall. Beadeaux with one brown arrow stands straight below the road of z442. The two exits lie within 160 px, so one name is enough (E-05)."}]},
open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r1, Qulun Dome (148/0)

The ticket's change is on the map: both red arrows are at size 0.3 and clear of the walls (F006). Exit z440 is now drawn as a way in only (F007). Nothing is open.

## Routes

- Exit z444 to the west hall, by F-7, G-7, G-8, F-8: open all the way, door _440 included.
- North half to south half of the west hall, by F-8, F-9, G-9: through the gap in the bone; it reads as the only way.
- Exit z440 to the north-east hall, by K-7, J-7, J-6: walked again. The red arrow leads in, the next one down into the hall; nothing suggests a way out at z440.
- North-east hall to exit z442, by I-6, I-7, I-8: walked again. One drop down, then out along the brown arrow to Beadeaux.
- East bank to west bank of the pond, J-6 to I-6: the picture shows water from wall to wall, see below.

## Unsure

- **The pond.** People arrive at z440, drop into the hall, and can leave only at z442, on the other side of the pond. So they probably wade through it, or have some other way across. The floor data has no walkable floor there and calls the water deep in places. Somebody should try it in the game: if people wade through, the two shores need the lighter line (S-04). I raised no finding.
- **The two ledges** are 1.3 to 1.7 yalm high, over the climb of 1.0. Nobody has tried in the game whether people can climb them at the sides. If they can, their two red arrows are wrong.
- **One way at z440 and z442** comes from the data's marks alone; the directions of the two drops agree with it.
- **Free floor beside the arrows** is about 1.5 px in the south tunnel and 1.3 px in the east one, not quite the 2 px of E-09. The arrows are at the smallest size allowed.
""")
