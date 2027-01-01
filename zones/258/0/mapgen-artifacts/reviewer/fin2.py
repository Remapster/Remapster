import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket's point is done: Western Adoulin of the exit at 944,748 stands at 1113,676, over its own arrow, and nothing but Eastern Adoulin is near the other arrow's tip. All five exits are open and named, every drawn way can be followed, and the halls, closed gates and channels match the game map as the editors decided. No new finding."
d['remarks']={"decorator:western-adoulin-over-its-arrow":"followed: the name is centred at 1113,679 by its box (963 to 1263, y 657 to 701), on one line between the grid lines y 576 and 704, above its own arrow; no leader needed, about 71 px from the printed place"}
d['new']=[]
d['changes']=[{"id":"F005","status":"fixed","why":"Western Adoulin now ends at x 1263, about 95 px from the tip of the arrow to Eastern Adoulin at 1340,620; that arrow's own name, about 50 px above the tip, is now clearly the nearest"}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 258/0 Rala Waterways

All 69 cells of this review were looked at. The ticket's point is done: Western Adoulin stands over its own arrow (remark western-adoulin-over-its-arrow followed, F005 fixed). No new finding.

## Routes

- Exit 256,684 (B-5) to exit 944,748 (G-6), by C-5, C-6, D-6, E-6, F-6: open all the way. The name of the second exit now stands over its arrow.
- Exit 944,748 (G-6) to exit 1472,620 (L-5), by H-6, I-6, J-6, K-6, K-5: open. The arrow at L-5 reads as Eastern Adoulin only.
- Exit 256,684 (B-5) to exit 816,1452 (F-11), by C-6, C-7, C-8, D-9 or C-9, C-10, D-10, E-10, E-11: open, also through the gate at 440,1004.
- Exit 1472,620 (L-5) to exit 1712,1260 (M-10), by M-5, M-6, M-7, M-8, N-8, N-9, M-9: open to the crossing at 1784,1004. There the way from the north passes over the way south and does not meet it; the way on is by L-7, L-8, L-9, M-9.
- Tunnels that end at a closed gate, and the short stubs: each ends in one wall, where the game map has its bar or its end.

## Unsure of

- **Open gates.** The game map draws a bar across the tunnels at 440,1004, 632,812 and 1784,1068. The map leaves them open, as halls that stay lie on both sides. No editor has said so in words.
- **Crossing at 1784,620 (N-5).** Only a short piece of the lower way is left, with a wall at both ends and no way to it on this map. It stays because the game map shows it.
- **Water.** The data flags only small parts of the channels as water. The fill follows the game map, which colours them green.
- **Tool lines not raised.** The doors tool lists closed gates (meant, by the handoff closed-gates), the open gates, and doors in left-out halls. The drops I looked at, in B-7, C-9, D-9 and M-9, are shelves, crates and fallen planks; the others lie east of x 1850, in left-out halls. The lines of stops.geojson lie in left-out halls or in the channel of the long hall.
""")
