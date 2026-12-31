import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='south-door-end']
h+=[{"id":"lift-shaft","for":["decorator","reviewer"],"applies_to":{"box":[1191,1163,1361,1333]},
"text":"By the remark lift-shaft-pit: the brown square south of the east hall is an open lift shaft nobody can walk on, drawn as a pit (wall-1). The corridor at door _pmh ends at its north edge, closed by that line on purpose, so F003 (open end) no longer holds and floor-11 is gone. The door has no opening. Put no lift, platform, name or arrow there. The game map draws no shaft."},
{"id":"wall-points","for":["decorator","reviewer"],"applies_to":{"box":[745,717,1103,1331]},
"text":"By the remark wall-blocks-in-halls: the shallow points in the middle of the hall walls (four in the north hall, two each in the south and middle halls) are solid piers. The game map draws straight walls there."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Cartographer, 275/10, regeneration run, round r0

There were two new remarks and no open findings. The rest of the drawing is as the last run left it.

**Remarks**
- wall-blocks-in-halls, done: eight points in the wall lines, each 32 px wide at the wall and 13 px deep, with the tips where the remark puts them. North hall: north, south, west, east. South hall and middle hall: north and south. The floor follows each point. No doorway moved or got narrower. The barrier data shows a solid block at all eight places.
- lift-shaft-pit, done: the shaft is one closed square, wall-1, x 1201 to 1351, y 1173 to 1323, marked as a pit; compose fills it brown. Its north edge closes the corridor. floor-11 is taken out. This takes the place of F003 of the last run, which had the end open, and of the handoff south-door-end.

**Kept from the last run, on purpose**
- The corridor walls stand at the edge of the walkable floor. Small frames, pillars and the slab ends that stick out of the halls are left out.
- The middle hall has its dividing wall, open at door _7m2. The game map does not draw it.
- The five ways to other maps are open and run on 32 px.
- Level 1 has no floor drawn: its pieces are tops of walls, frames and pillars.

**Checks.** `lint` and `reach` are OK. `doors` names _pmh and _7mw. _pmh is closed by the edge of the shaft, as the remark asks; _7mw is open over the whole width of its corridor. `drops` lists 52 drops without a line. I read the first 29 of them in this run: they are small spots, up to 6 yalms long, at places that match the frames and pillars the last run left out. I did not look at them one by one in 3D.

**Unsure**
- The shaft: the 3D view of the whole zone shows four corridors ending round an empty middle, which fits a shaft, but no floor, walls or depth. Its size and the brown fill rest on the remark.
- The red cross in the east hall is still plain floor, on the word of the walkable data and the surveyor, though it looks like a hollow.
''')
