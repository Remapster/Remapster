import json
p='out/handoff.json'; d=json.load(open(p))
d.append({"id":"log-east-moved","for":["reviewer"],"applies_to":{"box":[958,1020,978,1052]},
"text":"For ticket-2026-12-31, log-east and log-east-fill follow the cartographer's moved wall-3. log-east now runs from the end of wall-3 (970,1050) over (975,1047) to the bank's corner (969,1035), so the east side is closed like the west one. Its outer line lies within about 1.5 px of the wood's outer edge in the texture map. The way between the two sides is unchanged by the decor."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Decorator, map 264/6, round r0 (regeneration ticket)

## Remark

- ticket-2026-12-31: done. The cartographer had already moved wall-3, the east side of the fallen log. `log-east` and `log-east-fill` now go with it: the outer line moved about 3 to 5 px west, and runs from the end of wall-3 to the corner of the bank at (969, 1035). The fill reaches up between wall-3 and the bank. The east side is now closed, where a small gap stood open at its south end before.

There were no findings for the decorator. Nothing else was changed.

## On the map, as before

- Wood: one outline after the patch of treetops on the game map; compose fills it with jungle trees.
- Hollow tree: the trunk round the bay at (1080, 840), open to the south.
- Fallen log: its two sides at the way into the large clearing, (960, 1040).
- Water, stairs, exits: the data shows none.
- Labels: none. The game map prints only the title.

## Unsure

- The east side of the log is drawn about 6 px wide, and the wood is a little narrower. Any closer, its two lines would run together.
- The game map's treetops do not line up with the data. The wood follows them where they are printed.
- The hollow tree and the log are not on the game map. They explain wall lines that are hard to read without them.
- The other big trees with arched roots are not drawn one by one. The one over the path at (1140, 1348) would hide the path.
''')
