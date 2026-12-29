import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
i=h.index(d['south-passage'])
h[i]={"id":"west-bank-left-out","for":["decorator","reviewer"],"meant":True,
 "applies_to":{"box":[1132,1088,1268,1244]},
 "text":"Remark west-bank-strip: the low west bank, real ground in the data that nobody can reach, is left out on purpose, as on the east side. That includes its strip past y 1184. Only the river's shore is drawn, dark, as one line (wall-tbeb37), with bare paper behind it. This replaces the light bank of the last run and what F001 asked for here. The ways to 2/1 in the brief at y 1184 are this bank and the cliff over it, so no floor is drawn at them. No floor covers the water west of this line any more: the river water must end at it. Past y 1184 there is no measured data here: the shore turns east and then south as on the game map."}
h.insert(i+1,{"id":"join-with-2-1","for":["reviewer"],
 "applies_to":{"box":[1190,1180,1336,1244]},
 "text":"Remarks river-course and west-bank-strip: 2/1 was not in this folder. The last run's handoff said that the west bank is light on 2/1 too. If 2/1 still draws it as light land, the two maps no longer match at the join, and that is to be settled on 2/1."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Report, map 2/2, Carpenters' Landing, r0

## Remark west-bank-strip
- **Strip taken out:** the light west bank is gone from I-9 to J-9, with its floor, the line at its back and its short run past y 1184 (`floor-6`, `floor-7`, `wall-tdd7a0`).
- **Shore:** it stays exactly where it was, and is now dark like the east shore. It is one line from the headland of the North Landing to the south end, `wall-tbeb37`, which also takes the place of `wall-t6fb37`.
- This goes before F001, which had asked for light lines on this bank.

## Remark river-course
- Carried out in the last run and kept: both shores follow the game map where nobody can walk, the landing stays on the data, and the east bank is left out. The course was not changed this round.

## Unchanged
- Everything else, as the remark asks. A comparison of the preview before and after shows changes only along the west bank.

## Checks
- The four loose ends are the open ends of the river.
- The ways to 2/1 with no floor are cliff tops, the river bed and the bank now left out. The handoff names them as meant.
- The door _02u belongs to the ferry and needs no opening.
- The check lists 53 drops with no line beside walked floor, the tallest 7.1 yalms. They were not looked at one by one, in this run or the last, because the remark wants the rest to stay as it is.

## Unsure
- The drawing of 2/1 is not in this folder, so the join was not checked against it. If 2/1 still shows its side of the west bank as light land, the strip now stops at the join, and 2/1 needs the same change.
- The east shore south of about (1295, 1147) is not on the game map. It is a smoothed form of the data, and past y 1184 it is by eye.
""")
