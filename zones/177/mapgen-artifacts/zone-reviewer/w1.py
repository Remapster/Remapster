import json
d={"format":"remapster-review-delta/1",
"summary":"177/5, 177/6 and 177/9 now look drawn by one hand: natural ground and uneven walls, a round laid floor in each tiled hall, and small rooms as soft crosses. The three findings are fixed and there is no new one. Each map is open where it meets map 1, which is not finished.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"All floor of 177/9 is natural ground and all 21 walls are uneven, as on 177/5 and 177/6. Only the tiled middle of the north-east hall is laid floor. The hall's door narrows at the rock neck, the small rooms and the passage are open, and the stair lines meet the walls."},
{"id":"F002","status":"fixed","why":"Both eastern halls of 177/5 have a round laid floor at (1152, 896) and (1280, 1152), on the tiles of the texturemap, in the size and colour of the one on 177/6, with no line round it."},
{"id":"F003","status":"fixed","why":"The four small rooms of 177/5 are crosses with short arms and soft corners, along the traced walls and like those of 177/6 and 177/9. Their openings are still there."}]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, 177 (Ve'Lugannon Palace)

Looked again at the two changed maps, 177/5 and 177/9, whole and close, and compared them with 177/6 as seen in r0. All three findings are fixed. No new ones.

## Unsure

- **Built or natural.** All three maps now show the palace as natural ground, because the game has bare rock there. If the editors would rather have it built, all three change. The six maps still to come should follow the same choice.
- **Small rooms.** They are crosses, as in the data; the game map draws circles.
- **Corridor walls.** Those of 177/9 wave a little more than those of 177/5 and 177/6, as they follow the ribs of the rock more closely. I take this as within one hand and raised nothing.
- **Passages.** All known ones lead to or from map 1, which is not finished, so only the near ends could be checked.
""")
