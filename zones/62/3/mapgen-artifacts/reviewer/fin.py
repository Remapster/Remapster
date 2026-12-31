import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({
"F-10":"tunnel north of the lava hall open, west lake and its rocks closed, way onto the path open; the lake's brown is in the new finding",
"G-10":"tunnel along the lava hall open to the twin pools, east lake closed; the lake's brown is in the new finding",
"F-11":"west lake with its rocks, the path beside it open and its wall whole; the lake's brown is in the new finding",
"G-11":"east lake with its rocks, the path open at its narrowest by the leaning rock; the lake's brown is in the new finding",
"F-12":"round south chamber, closed where the ground ends, no exit there in the data; clean",
"G-12":"door at 832,1504 open between its frames, tunnel sides whole; clean"})
d["summary"]="The passage at the gate in K-5 is as the remark asks: the chamber and the blind tunnel are gone, and a short open way goes on west and fades out. All ways and both doors are open, walls join, and every pool lies where the texture has it. Two low points are left: the two lava lakes are filled as pits, which W-12 no longer wants, and the ragged tone step in the north tunnel."
d["remarks"]={"cartographer:passage-at-gate-k5":"followed"}
d["new"]=[{"role":"cartographer","cell":"F-11","box":[708,1272,958,1469],"ids":["wall-8","wall-9"],"severity":"low","category":"design",
"title":"The two lava lakes are filled as pits",
"text":"wall-8 and wall-9 have data-pit=\"1\", so both lakes are dark brown. W-12 says since 2026-12-29 that a lake of lava is no pit, M-04 keeps lava ochre, and the game map tints both lakes a light gold. They became pits by F004 of 2026-12-27, which is older than that rule and wanted them like the matching hall of 62/2. Their lines, their rocks and the path between them are right and stay. Right would be both lakes without the pit's brown, and the hall of 62/2 changed with them (Z-01). The style guide does not say which fill a lake of lava gets instead, nor whether the small pools count as lakes, so an editor's word is needed first; the handoff lava-lake-rule asks for it. Low, because nobody can walk there and no way is misread. Also in: F-10, G-10, G-11."}]
d["changes"]=[{"id":"F002","status":"open","why":"softer in the middle of the tunnel now, but the tone still breaks off in a hard edge at the west wall, 1401-1403, 633, and the light scrap at the east wall, 1420-1423, 630-637, is still there"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 62/3 (Halvung)

The remark passage-at-gate-k5 is followed. One new finding, low, for the cartographer: the two lava lakes are filled as pits. F002 stays open, low, for compose. Nothing sends the map back.

## Routes

- Gate K-5 to the north hall J-6, by K-5 and K-6: the gate is open, and the short way west of it fades out and reads as a way on. Clear.
- North hall to the centre hall H-8, west way, by I-6, H-6, H-7: open past the pool of the round chamber. Clear.
- North hall to the centre hall, east way, by J-7, I-7, I-8: open past both round chambers; the cross way in I-7 is open too. Clear.
- Centre hall to the lava hall, west way, by G-7, F-8, E-9, E-10, F-10: open, with room to walk round the pools. Clear.
- Centre hall to the lava hall, east way, by H-9, I-9, H-10, G-10: open between the two small pools and over the rock bridge between the twin pools. Clear.
- Lava hall to the south chamber F-12, by F-10, G-11, G-12: the path is open between the lakes, and so is the door. The lakes' brown is the new finding. The chamber is a dead end in the data and drawn closed.

## Unsure of

- **The lakes' colour.** W-12 now says a lake of lava is no pit, but not what it gets instead, nor whether the small pools count. An editor should decide it for 62/2 as well. I cannot see that map from here.
- **The south chamber.** The game map lets the way fade out near 832,1532. The data has a closed chamber and no exit there, so I left it as drawn.
- **The gate's dashed sides.** I took the dashes west of the gate as right, since E-02 has them under a gate. All of the way there also lies under rock, where a cave has solid sides.
""")
