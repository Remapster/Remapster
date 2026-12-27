import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clear, hand-drawn looking map that keeps the game map's shapes, pools, roads and names. All three exits are open and every spot can be reached. One small mound makes the mouth of the western way look shut."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Pashhow Marshlands (109/0)

One finding, medium, for the cartographer: the mound `wall-t6f5a0` (G-9/a2) nearly fills the mouth of the western way. All other cells are clean.

Unsure:

- **The severity of that finding.** The way is open in the drawing, and the reach check passes. It only looks shut at normal size, so an editor may call it low.
- **The mounds.** 29 are drawn though the game map has none, and those under 30 square px are left out. I accept this limit (W-05, W-08); the limit itself is the cartographer's choice.
- **The width of the roads.** They are about 8 px wide. The bare path in the texture is about 3 to 5 px, with a grass verge on both sides. I took path and verge together as the road, as the game map draws it (L-05).
- **The wooden boardwalks** are not drawn, as on the game map. They would help a player little, but an editor may want them.
- **The drops.** Of the listed drops with no line I looked closely at three of the tallest spots; all are tree crowns. I did not look at the shorter ones one by one.
""")
