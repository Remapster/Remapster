import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes']=[{"id":"F001","status":"accepted","why":"The lowest chamber is now one shade darker and the end of the climb at the passage one shade lighter, both plain to see on the finished map. The middle of the climb keeps the main colour because the tone needs at least 120 yalm from lowest to highest and this map has 42; the cartographer cannot do more, and H-01 lets a map with little height change little."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 174/15 (Kuftal Tunnel)

All 22 cells looked at. One new finding, medium, for the cartographer: the two shelf lines on the slope (ledge-tbd88e in G-9, ledge-1 in G-10) are the ones the picture of W-05 shows as wrong. The remark slope-rock-shoulder is followed. F001 is accepted.

## What I am unsure of

- **W-05: its words and its picture do not quite agree here.** The words give a line to a shelf wider than 10 px. From line to wall, ledge-tbd88e is 21 px off at its north end and 12 to 15 px along its middle; ledge-1 is 10 to 15 px off; both come under 10 px at their south ends. The cartographer kept them for that reason. The picture on the sheet shows this same slope with these two lines as wrong, and the rule names G-9 of this map. I went by the picture. An editor can settle it in a word; if the width counts, the finding is to be withdrawn.
- **The tone of the climb.** Its middle has the main colour. More shades need a smaller minimum range in compose.

## Routes

- Passage to 174/2 (F-5) to the junction (I-6), by F-6, G-5, G-6, H-5, H-6: open all the way, lighter towards the passage. Nothing raised.
- Junction (I-6) to the north-east chamber (J-6), by J-7: open; the chamber is a dead end, closed on the game map too.
- Junction (I-6) to the main hall (I-8) and its east end (J-8, J-9), by I-7: open, closed at the end as on the game map.
- Main hall (I-8) to the west chamber (G-7, G-8), by H-7: open; the ring round the inner rock closes by H-8, G-8, H-9 and I-9.
- West hall (G-8) to the lowest chamber (F-10, G-10), by G-9: open. The two lines on the east side of the slope raise the question what they are: raised.

## Checks

reach and doors are clean. There are no labels, leaders or decor to check, and the game map has none but the title. The loose ends lint names are the north ends of the two raised lines. The drops with no line are low rock at the foot of the walls, at most 1.5 yalm. stops.geojson has no drop here, by the decorator's handoff.
""")
