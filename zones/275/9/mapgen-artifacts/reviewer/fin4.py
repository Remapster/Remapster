import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map is clean: true shapes, joined walls, all eight doors and the six passages open. The long hall has its two ledges without a red arrow, as E-09 now asks, and the lift shaft is a closed brown pit where two corridors end. Only F002 is left, low and for compose: the square ends of the two ledge lines."
d["remarks"]={"cartographer:lift-shaft-pit":"followed","reviewer:lift-shaft-pit":"followed"}
d["changes"]=[{"id":"F002","status":"open","why":"wall-taad7e and wall-t2388c still end square at y 1126 in map.svg, with no taper (W-10)."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 275/9, Outer Ra'Kaznar [U1], regeneration ticket

No new findings. F002 (square ends of the two ledge lines in the long hall, low, for compose) is still open.

- **E-09, the reason for the ticket: followed.** The red arrow in the long hall is gone and both ledges keep their lines. The height map shows the side strips open to the top of the ramp in the south, so the ramp leads back up in the same hall.
- **lift-shaft-pit: followed.** One closed square, x 757 to 907, y 725 to 875, filled brown, with its line across the ends of both corridors. floor-18 and floor-19 are gone; there is no lift, name or arrow.

## Routes

- Door _7mc (H-6) to the north chamber and the square hall, by H-6, H-7, I-7: clear.
- North chamber west to the lift shaft, by H-6, G-6: ends at the line of the pit; the brown tells why.
- Square hall to door _7m5, by I-7, J-7, K-7: clear.
- Square hall to door _7mz, by I-7, I-8, J-8: clear.
- Square hall by door _7me and the middle chamber to the long hall, by H-7, H-8, G-8: clear.
- Long hall to the west chamber and door _7mf, by G-8, F-8: clear.
- West chamber north to the lift shaft, by F-8, F-7, G-7: ends at the line of the pit.
- Long hall, low end up the ramp to the high end, by G-8, G-9: the ramp reads as open both ways; the side strips are reached from its top.
- Long hall to door _7mg, by G-9, F-9, F-10: clear.
- Long hall to door _pm0, by H-9, H-10: clear.

The game map has the same corridors, chambers and halls, and no landmark or name.

## What I am unsure of

- **The shaft itself.** The game map draws none, and I did not check its extent in the data; its place and size rest on the remark lift-shaft-pit.
- **The tone of the long hall.** It climbs 10 yalm and hardly changes tone, while the corridors down to the shaft do. I took this as the tone scale of compose and raised nothing.
""")
