import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='decor-kept':
        e['text']="decor.svg and labels.json are the original's as it is now, unchanged. None of the nine places in the table of differences needs other water, landmarks, decorations or labels: places 1 to 4 are changes of floor and rock, which are the drawing's; places 5 to 9 are gone exits, and labels.json has no exit label. No decor and no label lies on the ways at D-7, F-6, I-9 and K-6, so nothing of mine changes if their walls move (see d7-open-behind-rocks and f6-tunnel-not-walkable)."
new=[
{"id":"d7-open-behind-rocks","for":["cartographer","reviewer"],"applies_to":{"box":[444,808,566,874]},
 "text":"Place 4: the way at D-7 is drawn on to x 448, but the walkable floor ends at the new rocks, at about (560,853). The brief lists the ground behind them, (448,817) to (560,872), as floor no path reaches, and the 3D view from (564,853) to the west shows rocks standing across the way there. The older note d7-way-closed says that nothing bars it earlier; the data of this run says otherwise. By E-11 and the remark gone-exit-d7 the wall should stand at the rocks, about x 560, with no floor or walls drawn behind it. The game map does draw the way on to about x 460, so please decide."},
{"id":"f6-tunnel-not-walkable","for":["cartographer","reviewer"],"applies_to":{"box":[705,668,771,736]},
 "text":"Place 5: the walkable floor ends at the tunnel mouth, at about (764,728). The brief lists the ground in the tunnel, (709,672) to (763,728), as floor no path reaches, and the game map does not show the tunnel. By E-11 and the remark gone-exit-f6 the wall would then close the mouth and the dashed tunnel would go. Less sure than D-7: in the 3D view the mouth stands open and no rock fills it, so only the walkable data says that people stop there."},
{"id":"k6-cave-not-walkable","for":["cartographer","reviewer"],"applies_to":{"box":[1376,776,1392,818]},
 "text":"Places 2 and 9, to check with the other two: the walkable floor in the sea cave is only a small piece at its mouth, (1382,807) to (1387,814), not joined to the beach in the data. The cave is drawn on to y 780. In the 3D view it is open and goes on into the rock past the mouth, so I cannot tell where people stop."}]
ids={e['id'] for e in new}
h=[e for e in h if e['id'] not in ids]+new
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 40/0, round r0

No feedback and no findings for the decorator this round.

`decor.svg` and `labels.json` are the original's as it is now, unchanged. I composed the map, compared the whole of it with the game map, and looked at the listed places at zoom 5 beside the game map, the texture map and the walkable floor, and at D-7, F-6 and K-6 in 3D.

| place | result |
|---|---|
| 1, 7 (F-10) | The cave is gone. No decor stood there; the sea ends under the shore line. |
| 2, 9 (K-6) | No decor or label. How far people get into the cave is unsure, see below. |
| 3, 5 (F-6) | No decor on the new rocks; `rock.15` is the original's. The tunnel is drawn, but the walkable floor ends at its mouth. |
| 4, 5 (D-7) | No decor or label. **The way is drawn about 110 px past the new rocks, where the walkable floor ends.** |
| 8 (I-9) | The way is walkable to its drawn end. No decor or label. |

`svgq.py labels` finds all five labels clear. `decor-check` and `leaders` report only what the approved original has too, so I left it.

## For the cartographer and the reviewer

- D-7: rocks stand across the way at about x 560. By E-11 the wall belongs there, with nothing drawn behind it.
- F-6: the walkable data stops at the tunnel mouth, about (764, 728). By E-11 the tunnel would go.

Both are in `handoff.json`. The last run's report called these ways closed at their ends and did not mention this. None of my files change if the walls move.

## Unsure

- F-6 and K-6: in 3D both openings stand open, and only the walkable data says that people stop there.
- D-7: the game map still draws the way to about x 460, against the data.
- This zone's game map prints no place names. The five names are kept from the original (T-03), and their notes cite a printed position that this game map does not have.
- I-9: a low fence crosses the way at (1151, 1105). The walkable floor goes through it, so I drew nothing.
""".replace("| 3, 5 (F-6)","| 3, 6 (F-6)"))
