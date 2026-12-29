import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The camp, its terraces, bridges and tunnels stand where the data has them, and the tunnels agree with the game map. Every way is open, the passages fade out as they should, and the closed north-east tunnel is right. Only small ink blemishes at the bridges are left."
c=d['coverage']
c['G-7']="west chamber, terraces and ledges follow the heights, small bridges open; the low bank below the terrace point rightly has no line"
c['G-8']="west and south-west terraces and the west tunnel agree with the heights; wall-tabdbb pokes past its ledge; the loose end lint names at wall-65 is trimmed in the finished map"
c['H-7']="tunnel mouth open, ramp gap in the ledge agrees with the heights, high bridge in place; small ink loop where it meets the north rock hill"
c['I-7']="north-east tunnel closed as in the data, east tunnel open; wall-68 pokes past its ledge; the loose end lint names at wall-61 is trimmed in the finished map"
c['I-8']="south-east terrace, long tunnel and hut cave follow the data; wall-60 and wall-67 poke past their ledges; the drops listed in the cave are its tank and jars, rightly left out"
d['new']=[
 {"role":"cartographer","cell":"I-8/b1","box":[1096,962,1126,999],"ids":["wall-67","wall-60","wall-68","wall-tabdbb"],"severity":"low","category":"correctness",
  "title":"Edge lines of four small bridges poke past the ledge",
  "text":"The open-side line of these small bridges runs 2 to 4 px past the ledge it joins and shows as a square or round stub: wall-67 at its north end (1122, 965), wall-60 at its west end (1099, 996), wall-68 at its south end (1122, 890), wall-tabdbb at its north end (862, 968). W-04: a line that meets another ends inside it. Right: end each of the four on the ledge line it meets there, with a shared end point, and leave the decks as they are. Also in: I-7, G-8."},
 {"role":"cartographer","cell":"H-8/a2","box":[966,987,976,1000],"ids":["ledge-45.4","ledge-47.1"],"severity":"low","category":"readability",
  "title":"Two faint lines lie on each other under the west plank bridge",
  "text":"At (971, 992) ledge-45.4 and ledge-47.1 both cross under the deck, less than 2 px apart, and overlap to a dark blot. F-07 asks for one short, faint line under a narrow bridge. In the heights the two ledges have run together here. Right: keep ledge-45.4 across the deck and let ledge-47.2 end on ledge-45.1 at the north edge of the bridge, so that ledge-47.1 is not needed."},
 {"role":"cartographer","cell":"H-7/d3","box":[1042,901,1054,911],"ids":["ledge-46.3","ledge-48.1","wall-49"],"severity":"low","category":"readability",
  "title":"Small ink loop where the plank bridge meets the north rock hill",
  "text":"North-east of the bridge's end ledge-46.3, ledge-48.1 and wall-49 close round a sliver of floor about 1 px wide at (1048, 906), which reads as a blot. The lower step there is only 4 to 5 px wide in the heights, a nook that can go (W-07). Right: one line from (1052, 907) to the end of wall-49 at (1046, 907), without the second one beside it. The bridge stays open onto the terrace."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 66/4

The map is sound: every way is open and nothing is on the wrong level. Three low findings, all for the cartographer, are about ink where bridges meet ledges.

What I am unsure of:

- **Trees.** Five large conifers grow in the camp. L-09 allows trees in a dungeon where they really grow, but the game map has none. The stencil is 32 by 56 px, and at each of the five places it would cover a terrace, a bridge or the south rock hill. I accept leaving them out; an editor may want them after all.
- **Height tone.** The terraces lie about 8 yalms above the camp floor and have almost the same tone. mapgen's own minimum range causes this, so I raised no finding. Ledges and shadows alone show which side is high.
- **Low banks.** Three banks of 1.0 to 1.2 yalms below the terrace points have no line. That is just over the climb of 1 yalm. I agree with the cartographer: the game map shows nothing there, and a line would crowd the bridges.
- **Small bridges.** Their decks are drawn up to the cliff, though the data leaves a gap of about 3 px behind them. At this scale that is fine.
- **West tunnel.** The brief lists stairs to 66/1 there. I saw no steps in this map's heights, and did not look at map 66/1.
""")
