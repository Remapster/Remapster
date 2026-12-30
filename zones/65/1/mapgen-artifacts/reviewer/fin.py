import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Both tunnel remarks are followed and the red arrows have the narrow bright glow with the ledge fading in it. Ways, exits, passages, doors, courts and names hold up against the data and the game map. One blemish is left: some red arrows sit with their head on the ledge or their tail hardly past it."
d["remarks"]={"cartographer:no-tunnel-ledges":"followed: ledge-156 and ledge-157 are gone, both tunnels are plain open floor, and the other ledges across tunnels are still there, also at I-8 and K-9",
"decorator:no-tunnel-arrows":"followed: drop.g8 and drop.h8 are gone with nothing in their place, the other nine arrows at drops are still there"}
d["new"]=[{"role":"decorator","cell":"G-9/c1","box":[888,1108,908,1136],"ids":["drop.g9-north","drop.g9-south","drop.c4","drop.k11","drop.e9","arrive.b4"],
"severity":"low","category":"correctness","title":"Some red arrows lie with a barb on the ledge or a wall",
"text":"By E-09 the head lies on the lower level with room around it, and the tail starts on the upper one. At drop.g9-north the west barb, at about (890, 1117), lies on ledge-109 itself, so the ledge fades in two places and is hard to follow. The same at drop.g9-south (barb at (900, 1190) on ledge-56), drop.c4 (barb at (377, 548) on ledge-5) and drop.k11 (barb at (415, 1371) plus 1000 in x, so (1415, 1371), on ledge-57). At drop.e9 the tail ends at (570, 1195), only about 3 px past ledge-4. At arrive.b4 the barbs, at about (252, 460) and (259, 461), touch both tunnel walls; the tunnel is wider a few px farther south. Right: slide each of the first four a few px along its way towards the low side, or make it a little smaller, so that the whole head is clear of the ledge and the tail still starts above it; slide drop.e9 a few px back, and arrive.b4 a few px south. drop.i8, drop.k9 and drop.j11 show how it looks when it is right. Also in: C-4, B-4, E-9, K-11."}]
d["new"][0]["text"]=d["new"][0]["text"].replace("(barb at (415, 1371) plus 1000 in x, so (1415, 1371), on ledge-57)","(barb at (1415, 1371) on ledge-57)")
d["changes"]=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review of map 65/1 (Mamook), regeneration for the red arrows

All 55 cells looked at. One new finding, low: some red arrows lie with a barb on their ledge or a wall.

- **Ticket.** The red arrows have the narrow, bright glow, and the ledge under them fades in it. The map has no two-way arrow, so the longer tail does not show here.
- **Remarks.** no-tunnel-ledges and no-tunnel-arrows are both followed: the tunnels at G-8 and H-7 are plain open floor, and the other ledges and arrows are still there.
- **Checks.** Labels, leaders, doors and reach are clean. The loose ends in lint are ledges that stop where the ground slopes evenly. For the ten in the tunnels I measured the heights. The eight stubs are the sides of the four big doors. The seven spots of decor-check are the houses and rocks, drawn on their wall on purpose. The drops without a line that the tool lists are short: 2.3 yalm or less, but for one of 5.6 yalm that is only 1.3 yalm high.

## Routes

- Bhaflau Thickets (B-4) to the northwest court (D-7, E-7), by C-4, C-5, D-5 and D-6: clear; one drop with its arrow. People only arrive at B-4.
- Northwest court to the pond court (F-7) and the north chamber (G-6), by E-6 and F-6: clear, the door is open.
- Pond court to the upper court (I-7) and Wajaom Woodlands (K-7), by G-7, H-6 and J-7: clear.
- Upper court to the middle court (I-8), by I-7: one-way, with its arrow.
- Northwest court to the pool (D-8) and the southwest court (E-8, F-8): clear.
- Passages at E-9 to the southwest court: one-way, with its arrow.
- Southwest court to the middle court, by G-8 and H-8, and pond court to the middle court, by H-7: clear, no line across any more.
- Bhaflau Thickets (F-10) to the southwest court, by G-9: two drops with their arrows.
- Middle court to the east court (J-9, K-9), by J-8, and by I-10 (one-way, with its arrow): clear.
- East court to the far court (L-9) and Wajaom Woodlands (M-9), by K-8 and L-8: clear; back by K-9 one-way, with its arrow.
- Wajaom Woodlands (L-10) to the east court, by K-11 and K-10: one-way, with its arrow.
- East court to the passages at J-12, by J-10 and J-11: one-way, with its arrow; also by I-10 and I-11.

## Unsure of, for the editors

- **Name at F-10.** Bhaflau Thickets stands near where the game map prints it. That is also right under the end of the south passage at E-9, which leads to map 3 and which the game map does not draw. A player could take the name for that passage. I did not raise it.
- **Passages marked for one direction.** The brief marks (608, 1200) at E-9 as arrival only and (1224, 1460) at J-11 as leaving only, set by hand. E-09 speaks of exits, so I asked for no red arrow at these two passages.
- **B-4.** Nobody has tried whether people can leave there. If they can, the brown arrow has to come back.
- **North chamber at G-6.** Which map its two tunnels lead to is still not known.
- **Creeks at F-8, I-8 and K-9.** Drawn as water after the data, plain on the game map; still undecided.
- **Prison cells.** Pairs of the small rings look like a figure at full view. No rule covers this.
""")
