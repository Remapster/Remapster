import json
d={"format":"remapster-review-delta/1",
"summary":"Main Deck and Lower Deck lie exactly over each other, and their hull, walls and level of detail look like one hand. Two things mislead a player who goes from one to the other: the only way between them, the stairs in the cabin, cannot be recognised on the Main Deck, and the Lower Deck shows an open way in the north-west that ends at a shut door.",
"new":[
{"map":"220/0","role":"decorator","cell":"H-12/c1","box":[923,1432,1127,1626],"ids":["wall-t2e6bb","floor-4","floor-5"],"severity":"medium","category":"missing","title":"The stairs down to the Lower Deck are not drawn",
"text":"The way to the Lower Deck (220/101) is the stairs in the cabin: a wide flight goes down south from about y 1432 to y 1563, between x 974 and 1076, to a landing at y 1563 to 1626. From there one flight goes down west and one east. The main deck heightmap shows the steps of the first flight, and so does mg view 220 0 --at 1025,1390 --yaw 180 --pitch -25 --height 9 --of zone. The map has only the dashed outline wall-t2e6bb there, which reads as one more room, so a player does not see where to go down. 220/101 does draw its two side flights, at x 913 to 978 and 1072 to 1137. The style guide has a flight drawn that leads in or out of a building, and this one leads out of the cabin to the other map. Right: thin stair lines inside the dashed outline, across the climb: level ones on the wide flight, upright ones on the two side flights (x 923 to 974 and 1076 to 1127, y 1563 to 1626), in the same place and style as on 220/101. The landing between them stays plain. The outline itself is the rope rail round the stairwell and can stay as it is."},
{"map":"220/101","role":"cartographer","cell":"G-6/a3","box":[807,728,855,810],"ids":["floor-2","wall-tef87f","wall-t4538f"],"severity":"medium","category":"wrong","title":"The north-west way is drawn open, but a shut door ends it",
"text":"At its west end the corridor goes on past x 855 with dashed sides and fades out, as a passage does. In the game a heavy shut door fills its whole width there: see mg view 220 101 --at 960,770 --yaw 270 --of zone. The walkable floor ends at x 855, and outside the hull there is nothing to walk on. passages.json lists a passage to 220/0 at (824, 770), at height 2.2, but the main deck above lies at about 7.2, has no way down there, and 220/0 rightly draws none. No exit is listed there either, and the door is not among those in doors.md. A player would look for a way to the Main Deck that does not exist. Right: take out floor-2 and close the corridor with a built wall at x 855, from (855, 728) to (855, 810), that joins wall-tef87f and wall-t4538f."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 220

Looked at: 220/0 (Main Deck) and 220/101 (Lower Deck), whole, and the three listed passages on both maps, two spots in 3D.

Two findings, both medium: the stairs down in the cabin are not drawn on 220/0 (decorator), and the north-west way on 220/101 is drawn open though a shut door ends it (cartographer).

## Unsure

- **The north-west door on 220/101.** The 3D view shows it shut, and nothing lies behind it. It may be the door for boarding, which opens in port. The data given here has no exit and no door entry for it. If the editors want it shown as a way out, the finding falls. The passage listed there in `passages.json` looks like a mistake of the program that works them out.
- **The stairwell on 220/0.** Its dashed outline is closed at the west and east ends, where the side flights go on under the cabin floor. The style guide wants passages open on both maps. I did not raise it, because the outline is the rope rail round the stairwell, and people on the cabin floor cannot step in from the sides.
- **Stair lines under the upper deck.** The stairs lie under the upper deck and the wheelhouse. Whether lines there stay readable among the dashed cabin walls shows only once they are drawn.
- **The titles.** Both banners say "Ferry", and only 220/101 has a second line, "Lower Deck". 220/0 names its two decks with labels. mapgen makes the banner, so this is no finding.
- Neither map has a game map, so names and landmarks could be compared only with each other and with the data.
""")
