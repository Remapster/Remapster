import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map reads well and its walls, floors, doors, stairs, exit and names sit on the data. The one thing the ticket asks for is not there yet: "
 "the round drop in the hall has no red arrow, as no role has run since. The brown shade in the four closed necks is gone.")
d['coverage']['F-10']="second flight of stairs, the way fades out past the zone line, then the brown arrow and the name Beaucedine Glacier; all clear of each other"
d['changes']=[
 {"id":"F002","status":"fixed","why":"The shade is gone. In all four necks the floor now has the same colour as the middle of the rooms, (241,218,164), measured beside the closed walls at (1056,894), (1154,1056), (864,1026) and (992,1154). The wall lines still close the necks."},
 {"id":"F003","status":"open","severity":"medium","why":
  "Still missing: neither decor.svg nor map.svg has an rm-one-way, and the hall shows none. It was low only because the unseen plate at -0.8 yalm left a doubt whether this is a pit. "
  "The regeneration ticket now settles it as a round drop with ledges inside, and the 3D view shows the walked hall of 9/4 open below, so the arrow W-11 asks for is clearly missing: medium. "
  "For the decorator: exactly one small rm-one-way on decorations, across wall-41, tail on the ledge, head in the dark part. "
  "The ticket's example (1056,991) lies on the edge, but the corner of wall-37 at (1064,982) is only about 12 px behind it, and the tail is 13 px long even at the smallest size, 0.3. "
  "More room is a little to the north-west, in front of the passage from the north rooms: about (1046,985), turned about 119 degrees so that it points to the middle of the hall, size about 0.4 to 0.45. There the tail has the open passage behind it and about 13 px to the walls on both sides. "
  "Any spot on the ledge is fine if the tail touches no wall. wall-41, its data-hole and its fill stay as they are, and the three square holes get no arrow. "
  "The handoffs hall-shaft and pits that say no arrow: for the hall that is the older rule, for the square holes it still holds."}]
json.dump(d,open(p,'w'),indent=1)
