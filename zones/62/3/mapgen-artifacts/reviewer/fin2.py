import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"]["F-12"]="round south chamber, closed where the ground ends, no exit there in the data; the low shelf at 794-804, 1582 is a bank at the wall's foot and needs no line; clean"
d["summary"]="The two lava lakes are no longer brown: they show the ochre of the land inside their closed lines, with their rocks and the path between them, as the remark lava-lakes asks. The passage at the gate in K-5 is still as its remark asks, all ways and both doors are open, and the small pools are brown pits at their places. Only a slight edge in the tone of the north tunnel is left, low, for compose."
d["remarks"]={"cartographer:lava-lakes":"followed"}
d["new"]=[]
d["changes"]=[
{"id":"F006","status":"fixed","why":"wall-8 and wall-9 have no data-pit any more and both lakes show the ochre of the land, with no fill and no floor; their lines are closed, the rocks and the path between them are there, and the small pools stayed brown, as the remark lava-lakes asks"},
{"id":"F002","status":"open","why":"the tone now changes evenly in the middle of the tunnel and the light scrap at the east wall is gone, but along both walls a strip 1 to 2 px wide still breaks off in a hard edge, at 1401-1402, 631 and at 1416-1418, 627"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 62/3 (Halvung)

The remark lava-lakes is followed, and F006 is fixed: both lakes show the ochre of the land, and the small pools stayed brown. The earlier remark passage-at-gate-k5 still holds. There is no new finding. F002 stays open, low, for compose. Nothing sends the map back.

## Routes

- Gate K-5 to the north hall J-6, by K-5 and K-6: the gate is open, and the short way west of it fades out and reads as a way on. Clear.
- North hall to the centre hall H-8, west way, by I-6, H-6, H-7: open past the pool of the round chamber. Clear.
- North hall to the centre hall, east way, by J-7, I-7, I-8: open past both round chambers; the cross way in I-7 is open too. Clear.
- Centre hall to the lava hall, west way, by G-7, F-8, E-9, E-10, F-10: open, with room to walk round the pools. Clear.
- Centre hall to the lava hall, east way, by H-9, I-9, H-10, G-10: open between the two small pools and over the rock bridge between the twin pools. Clear.
- Lava hall to the south chamber F-12, by F-10, G-11, G-12: the path is darker than the lakes and stands out as the only way; it and the door are open. The chamber is a dead end in the data and drawn closed.

## Unsure of

- **The lakes without a fill.** They have the same colour as the land and the rocks in them, so nothing says that they are lava. The remark asks for this, so it is no finding. The game map tints them a light gold.
- **The matching lakes.** The remark names 63/2 and 63/4 as the maps that look the same. The handoffs name the hall of 62/2. I cannot see any of them from here, so an editor should check that the right map changes too (Z-01).
- **The south chamber.** The game map lets the way fade out near 832,1532. The data has a closed chamber and no exit there, so I left it as drawn.
- **The drops the tool lists.** It names 62 without a line. By their places, most are banks of the small pools, the chamber west of the gate that was taken out, and rough ground at the walls. I measured only the one in the south chamber.
""")
