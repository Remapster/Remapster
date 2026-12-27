import json
w={'F001':'drop-north, drop-middle and drop-south cross the three ledges, tail on the high floor and head on the low one, in the same style as on maps 3, 4 and 5',
'F002':'drop.map2-ledge crosses the ledge from the upper way to the floor of the ring, and its head is clear of the walls',
'F003':'the eight outlines are gone, the floor is plain and the outer wall is whole',
'F004':'twelve circles with paper inside stand at the mounds, drawn as on map 4',
'F005':'the five mounds are drawn as on map 4; a sixth of the same kind was added in the west caves, near (755, 799)',
'F006':'a built line follows the deck edge from the east wall to the stairs, as on map 3, and the stairs are open',
'F007':'both niches are gone and the wall runs on past them, as on maps 1 and 4',
'F008':'two short straight lines stand at the door and both walls run past it, as on the other maps',
'F009':'the sides of the way to map 1 are solid and fade out, as on map 1'}
json.dump({"format":"remapster-review-delta/1","summary":"All nine findings are fixed, and the five maps now read as drawn by one hand: drops, mounds, deck edges, doors and passages look the same on each. The passages are still open and in line on both sides. Nothing new.","new":[],"changes":[{"id":k,"status":"fixed","why":v} for k,v in w.items()]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 176 (Sea Serpent Grotto)

I looked at the four changed maps whole and at the spot of each open finding up close. All nine findings are fixed, and I have no new ones. Map 3 did not change; I did not look at it again.

## For the editors to decide

- **Central chamber of map 1** (around 1280, 1560): the raised way stands 7 to 8 yalms above the floor beside it and has no red arrow. The decorator names it too. I raised nothing, because the edge runs along the way and not across it. If every drop people can jump down is to have an arrow, this one needs some.
- **Edge of the plank decks on maps 1 and 3**: the cartographer measures a step of 0.87 yalm where people stand, less than the 1 yalm of W-05. I measured about 1.1 and 1.4 on the heightmap. Both maps now have the line. If it is to go, it must go on both.

## What I am unsure of

- That the drops work one way only comes from their height, not from a test in the game.
- Whether people can step on the mounds. They are drawn as circles, not as walls.
- Map 4 leaves out two mounds at the edge of its hall, near (927, 1381) and (1001, 1440), while map 2 draws all of its own. It is too small to raise.
""")
