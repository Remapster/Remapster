import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The tunnel is closed all round, every way is open and the passage to map 174/2 fades out. The slope to the lowest chamber is now plain floor between its two walls, as the picture of W-05 shows it. Nothing is left open.",
"remarks":{},
"coverage":{
"G-8":"unchanged: the west chamber and the hall below it are closed on the west",
"H-8":"unchanged: the way between the chamber and the hall is open, the inner rock is closed",
"G-9":"ledge-tbd88e is gone, the slope is open floor from the walled rock on the west to the whole east wall",
"H-9":"unchanged: south wall whole, the way round the tip of the inner rock is open",
"F-10":"unchanged: the lowest chamber is closed all round, one shade darker",
"G-10":"ledge-1 is gone and the east wall is whole where it ended; the 1.7 yalm step at (886,1243) is the shelf W-05 leaves without a line; the edge of the darker shade follows the foot of the slope"},
"new":[],
"changes":[{"id":"F002","status":"fixed","why":"Both lines are gone from the finished map, the east wall and the floor are unchanged, and the place now looks like the right half of the W-05 picture."}]},
open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r1 of map 174/15 (Kuftal Tunnel)

The 6 cells near the change looked at. No new finding. F002 is fixed: the two shelf lines on the slope (ledge-tbd88e in G-9, ledge-1 in G-10) are gone, as W-05 shows this place. Nothing is open.

## What I am unsure of

- **W-05: its words and its picture do not quite agree here.** The words give a line to a shelf wider than 10 px, and these two are in part 10 to 21 px wide and by the cartographer's measure up to 2.8 yalm high. The picture on the sheet shows this same slope without them, and I went by it. If the editors meant the width to count here, the two lines have to come back.
- **The edge of the darker shade in G-10.** Without the ledge beside it, the step from the main colour to the darker one shows as a faint line at the foot of the slope. H-02 wants flat shades, so I raised nothing.
- **The tone of the climb.** Its middle has the main colour. More shades need a smaller minimum range in compose (F001, accepted in r0).

## Routes

Walked again in r1:

- West hall (G-8) to the lowest chamber (F-10, G-10), by G-9: open from wall to wall, no line in the way. The doubt about the two lines (F002) is cleared up.

From r0, nothing changed near them:

- Passage to 174/2 (F-5) to the junction (I-6), by F-6, G-5, G-6, H-5, H-6: open all the way, lighter towards the passage. Nothing raised.
- Junction (I-6) to the north-east chamber (J-6), by J-7: open; the chamber is a dead end, closed on the game map too.
- Junction (I-6) to the main hall (I-8) and its east end (J-8, J-9), by I-7: open, closed at the end as on the game map.
- Main hall (I-8) to the west chamber (G-7, G-8), by H-7: open; the ring round the inner rock closes by H-8, G-8, H-9 and I-9.

## Checks

lint, reach and doors are clean. There are no labels, leaders or decor to check. The drops with no line are the shelf of W-05 in G-10 (1.7 yalm) and low rock at the foot of the walls, at most 1.5 yalm.
""")
