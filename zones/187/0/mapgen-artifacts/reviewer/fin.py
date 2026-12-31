import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
c['S6']+=" An unseen wall of the game stands at the same place."
c['S8']+=" An unseen wall of the game stands in the archway at x 284, 1 px from it."
c['S9']+=" An unseen wall of the game stands on the same line."
c['S1']+=" The stone door there is shut in 3D. The low ground in front of the door, about (1100, 400), stays drawn with the same ledges as in the original."
c['S2']+=" reach names a 4 px way at (661, 582): the narrow strip behind the manor, drawn as in the original beside it."
c['whole']="Beside the original only the four ways, the exit labels with their arrows and the seven names of shut buildings are gone; land, water, bridges and gold shapes are alike, and the game map and texture show no further difference. North Auction House keeps its name and its whole leader, which crosses two lines as in the original. No exits, so no arrows. Of the drops with no line, those at the manors lie at their gold shapes and those at (952, 470) to (1014, 446) over the covered way that is left out."
d['summary']="The name Heavens Tower is taken out and the tower keeps its gold shape and outline; North Auction House is now the only name. The four closed ways end at a wall with nothing behind them, three of them where the game has an unseen wall and the fourth at a shut door. The rest is as in the approved original. No finding."
d['remarks']={"decorator:heavens-tower-no-name":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 187/0, Dynamis - Windurst

No findings. The change this run is for is there: the name Heavens Tower is gone from H-6, nothing stands in its place, and the gold shape and its outline are whole. North Auction House keeps its name and leader. Against the last map on master, that one name is all that is gone.

## Routes

The map has no exits, so I started on the south shore. I walked it on the finished picture at zoom 2.

- South shore to the closed gate: H-12, G-12, G-13, F-13, D-13, C-13, B-13. The way ends at a wall across the archway. Nothing raised.
- South shore to the closed south road: J-12, J-13, J-14, K-14. The way ends at wall-103. Nothing raised.
- South shore to North Auction House: H-11, I-11, J-11. The leader's dot lies on its floor. Nothing raised.
- South shore to the west isle and the closed west road: G-10, F-9, F-8, F-7, E-6, D-6, C-6. The way ends at wall-101. Nothing raised.
- West isle to the ring round the tower: F-7, G-7, H-7. The gold building has no name, as the remark asks. Nothing raised.
- West isle to the north isle: F-5, G-5, G-4, H-4. The hillside is closed at the stone door. Nothing raised.
- North isle to the east isle and back to the south shore: I-4, J-5, J-7, J-8, J-9, I-10, H-10. Nothing raised.

## Cleared up since the last review

- **West road, south road and gate (C-6/C-7, K-14, B-13).** Nothing is to be seen there in 3D, but `stops.geojson` has an unseen wall that stops people both ways at each: within about 5 px of wall-101, 2 px of wall-103 and 1 px of the gate's wall. The three walls stand right.

## What I am unsure of

- **Canal passage, H-3 and H-4.** It is left out because a stone door stands shut across its mouth in 3D. The files do not say whether the door opens in the event. If it does, the covered way must come back.
- **Low ground in front of that door, H-3 to I-4, about px (1100, 400).** The data shows no way on foot from it back up to the isle, only a drop of 5.7 yalms into it near (1081, 417). In the original people can also come through the canal. Here the drop may be the only way in, and there is no red arrow (E-09). The original has none either, so I did not raise it. Somebody who knows the event could say whether people get there.
- **`reachable.geojson` is no help on this map.** It calls nearly the whole city out of reach and only the closed ways reached, as if the walker had started at the exits that are gone. I judged the large pieces by hand: the forest at D-9 and D-14 is the land around the map, the ring at G-6 is reached by its bridge, and the low ground at I-3 is the point above.
- **Checks.** `lint`, `doors`, `labels`, `leaders` and `decor-check` are clean but for what the original has too. `reach` names one narrow strip behind the manor at E-5, which is drawn as in the original. `drops` lists 15 that the original's list lacks. I looked at the tall ones on the pictures, at the manors and over the left-out passage; I did not look at each of the low ones, 2.4 yalms or less.
""")
