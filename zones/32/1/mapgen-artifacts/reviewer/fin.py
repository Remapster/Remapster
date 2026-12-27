import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['I-13']="only paper south of the data's end; wall-2 tapers out at y 1600, rightly free as the sea is open"
d['summary']="The map is clean and reads at once: the tunnel from Tavnazian Safehold, the open gate, the quay, the docks and the sea all match the data and the game map. The one finding is a low one for compose, on the water's fade at the south end."
d['new']=[{"role":"compose","cell":"I-12/b4","box":[1112,1536,1172,1600],"ids":["water.sea","wall-t0cd6c"],"severity":"low","category":"design",
"title":"The water is almost gone round the south rock",
"text":"The sea fades from full colour at about y 1536 to bare paper at y 1600. The south rock stands inside that fade, so its lower half looks as if it stood on paper, and both cave walls lose their water too. S-05 wants full colour along every coast, islets included, and the game map keeps its water coloured round this rock and fades it only at the very end. Right would be a shorter fade that starts south of about y 1580, or full colour near the rock and the walls. The decorator tried to run the water on to y 1628 and took it back, so this is for compose. Also in: G-12, H-12."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of Sealion's Den, map 32/1

One finding, low, for compose: the water is almost gone round the south rock (I-12).

What I am unsure of:

- **The south part of the quay (y 1285 to 1471).** The game map draws water there. The texture shows the same ground running on, so I agree with drawing it as floor. The walkable data stops at y 960, so nobody can tell from it whether people get to this part, the rest of the quay south of y 960, or the docks. If they cannot, F-03 would ask for paler lines there.
- **The three rocks in the sea** have lines at full strength. S-02 asks for half opacity on islets that only the game map has. These are in the data, so I raised nothing.
- **The gate.** The game map draws a line across the way at door _0w0. The map leaves it open, as R-03 asks.

Tool lines that are no finding: the two loose wall ends at y 1600 (the sea is open there), and two drops of 1.2 yalm at (1040, 940), which are low rocks on the bank.
""")
