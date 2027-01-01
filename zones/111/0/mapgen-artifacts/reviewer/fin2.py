import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['M-13']="the game map has its compass here and ours stands bottom left, so nothing is missing; only the fading sea"
d['summary']="The map has both things the ticket asks for: the far cliffs are drawn as pale lines, and the way into Dynamis has its name. All ways stay open and every exit can be reached. One small blemish is new, where a far cliff meets the tunnel to Ranguemont Pass; the pale box past the gate of Fei'Yin is still there."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:dynamis-name":"followed"}
d['new']=[{"role":"cartographer","cell":"E-11/c1","box":[653,1337,667,1372],"ids":["wall-27","wall-28"],"severity":"low","category":"readability",
"title":"The far cliff stops on the tunnel's dashed sides instead of crossing it",
"text":"The far cliff west of the canyon crosses the tunnel to Ranguemont Pass, but it is drawn in two pieces. wall-27 ends blunt on the tunnel's north side at (663,1356), wall-28 begins blunt on its south side at (655,1361), and between them there is a gap. From y 1339 to 1356 wall-27 also runs only 3 to 5 px beside the dashed side wall-4, so it looks like a third side of the tunnel. The full texture map shows one cliff that runs on over the tunnel, leaning south-west from about (663,1346) by (660,1352) to (655,1362). Right: one unbroken pale line over the tunnel, as the sheet of E-02 shows a far cliff over a dashed way, with data-unreached=\"1\" kept. Also in: E-10."}]
d['changes']=[{"id":"F011","status":"open","why":"As before in the new drawing: past y 567 the way is one even pale box that ends straight at y 532, with no side lines, and the two walls are cut off square at about y 565."},
{"id":"F012","status":"fixed","why":"Looked at all six: 8, 10 and 11 stand right of their towers and 12 above its own, all on free ground, and 1 stands on bare paper. Only the glow of the 6 touches ledge-t7577b, which still reads whole. An editor placed them."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes')
open('out/report.md','w').write("""# Review r0 of map 111/0, hand-opened ticket: far cliffs and the Dynamis name

Both changes are on the map. The far cliffs at E-9 to F-11, F-6 to J-6 and I-10 to K-10 are pale lines with their shape from the full texture map. Dynamis - Beaucedine has its name at F-11, small and pale, with a leader to the middle of the way. Nothing sends the map back. One low finding is new, for the cartographer: the far cliff stops on the tunnel to Ranguemont Pass instead of crossing it. F011 (low, for compose) is still open.

## Routes

I walked all routes again on the whole map, as every drawn cell counts as changed.

- Xarcabard to the upper field, down the ramp to the middle terrace: F-6, G-6, G-7, H-7, H-8. Clear; the far cliff north of the canyon is pale and is not taken for a way.
- Northwest tower to the top terrace, down the ramp to the west pocket: F-7, F-8, G-8, G-9, F-9. Clear.
- Middle terrace with the middle tower and the pit, down the ramp to the southwest tower: H-8, H-9, G-9. Clear; the numbers 10 and 6 no longer hide a ledge.
- Southwest tower by the way into Dynamis to Ranguemont Pass: G-9, F-9, F-10, F-11, E-11, E-10. Clear; at the tunnel's bend the far cliff muddles the dashes (new finding).
- Southwest tower east to the terrace of I-7 and I-8 and the north tower: G-9, H-9, I-8, I-7. Clear.
- That terrace down the ramp to the east field and the east tower: I-9, J-9, J-8. Clear.
- East field to the south tower, Batallia Downs and the pit in the south-west: I-10, H-10, H-11, H-12, G-10. Clear; the far cliff east of the canyon keeps its distance.
- East field past the pit to Fei'Yin: J-8, I-7, J-7, J-6, J-5, J-4. Clear up to the gate; the way past it is F011.

## Checks

- `reach`: all 10 exits can be reached. `doors`, `leaders` and `decor-check` are clean.
- `lint` lists 26 loose ends: 14 as in the last run (sides of ramps, the two ends of the coast) and 12 ends of far cliffs, which stop where the terrain data ends or the cliff runs out.
- `labels` flags the box of the sea's name; its letters stand about 14 px off the coast.
- `measure.py drops` lists 145 with no line close by, as many as in the last run. I did not look at them one by one again.

## What I am unsure of

- **The other far cliffs.** The game map also shows some at F-6 to G-7, E-7 to F-9, G-10 to H-11 and K-5 to K-7. The ticket does not name them, and the cartographer asks an editor about them, so I raised nothing. I have no picture of 136/0 here, so I cannot say whether it draws them, nor compare the two maps' lines.
- **Pits or ponds.** The three hollows are brown, as the remark dry-hollows-pits and W-12 say by name. The brief lists deep water in all three, and W-12 since 2026-12-31 makes such a hollow a pond. An editor should say which holds.
- **Signs or arrows at the towers.** The remarks psoxja-one-arrow and glacier-tower-stencil still ask for arrows and names, E-12 for signs. The finished map shows only the signs, and I took that as wanted.
- **Red arrows.** Whether people can jump down any ledge is not tried in the game.
""")
