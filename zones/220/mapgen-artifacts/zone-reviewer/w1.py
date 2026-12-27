import json
d={"format":"remapster-review-delta/1",
"summary":"The two decks fit together. The shut door in the north-west of the Lower Deck is a wall now, and the stairs between the maps can be recognised on both. On the Main Deck the wide flight above the landing still does not show, because compose leaves it out; the map's own reviewer has passed that on to compose.",
"new":[],
"changes":[
{"id":"F001","status":"fixed","why":"Both side flights show on 220/0 now, at x 926 to 974 and 1076 to 1124, y 1563 to 1626, in line with those of 220/101, with a plain landing between them. So a player sees where the way down is. The wide flight, y 1435 to 1555, is still missing on the finished map: its lines are drawn, but compose leaves them out. The decorator can do no more about it. The map's reviewer says it goes on as a finding of its own for compose, so I raise it no second time."},
{"id":"F002","status":"fixed","why":"The corridor on 220/101 ends at a wall at x 855, from y 728 to 810, joined at both corners. Nothing is drawn beyond it any more, and 220/0 has no way there either."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 220

Looked at: 220/0 (Main Deck) and 220/101 (Lower Deck), whole, and closer at the stairs on both maps and the north-west corridor. Both findings of r0 are fixed, and there is no new one.

## For the editors

- **The wide flight in the cabin on 220/0 does not show.** The decorator drew it (y 1435 to 1555), but compose leaves it out. The decorator thinks this is the rule that no flight wholly inside a room is drawn: the flight lies inside the outline of the wheelhouse, which is one storey higher. That is inferred, not confirmed. The two side flights do show, so the way down can be found, but its upper part looks like plain floor. The map's reviewer says this goes on as a finding for compose; I have not seen that finding myself.

## Unsure

- **The north-west door on 220/101** is a wall now. It may be the door for boarding, which opens in port; the data given here has no exit and no door entry for it.
- **The stairwell on 220/0** has a closed dashed outline at its west and east ends, though the style guide wants passages open on both maps. I left it, because the line is the rope rail round the stairwell.
- **The titles.** Both banners say "Ferry", and only 220/101 has a second line, "Lower Deck". mapgen makes the banner, so this is no finding.
- Neither map has a game map, so names and landmarks could be compared only with each other and with the data.
""")
