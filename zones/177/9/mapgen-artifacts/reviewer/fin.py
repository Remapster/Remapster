import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is drawn as built again, and is the same as in the first review: straight corridors, smooth round halls and straight crosses for the small rooms. Every way, the passage and all five doors are open, and the stair lines meet the walls. What is left is the even tone of the long stairs, which goes to the editors."
c=d['coverage']
s="the drops finish lists here are outer faces of the vault, not floor; even tone, see F003"
c['G-10']="west leg and bend of the stairs: straight walls with cut corners, the stair lines meet them, open to 177/1; "+s
c['H-10']="east leg and bend of the stairs: walls join the corridor, the stair lines meet them; "+s
d['changes']=[
{"id":"F003","status":"open","why":"The stairs still have one tone from -16 to 0 yalm. Nothing in compose has changed for it; the drawing needs no change."},
{"id":"F004","status":"fixed","why":"All floor, the way past the passage too, and all 21 walls are built again; floor-3 is gone and leaves no mark. Corridors are straight with cut corners, halls smooth rounds, small rooms straight crosses. The hall door has a short wall on each side and 18 px between them. All five doors and the passage are open, and the stair lines meet the walls. The 3D view shows the six-sided tiles in the north-east hall. This replaces what F002 asked for. I could not compare with 177/2 from here."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 177/9, Ve'Lugannon Palace, after the second zone review

All 14 cells looked at again. F004 is fixed, F003 stays open for compose, and there is no new finding. Nothing is open for a role. The finished map is byte for byte the one of the first review.

What I am unsure of:

- **Built or natural.** In 3D the corridors and stairs look like bare, uneven stone; the plain sign of laid stone on this map is the floor of six-sided tiles in the north-east hall. The case for built rests mostly on the other maps of the palace, which the zone reviewer saw and I cannot. The drawing has now gone from built to natural and back (F002, F004), so a word from the editors would settle it.
- **Tone on the stairs (F003).** That no setting changes it is what the cartographer reports; I did not repeat the tests.
- **Door _mx2.** The drawing leaves 18 px between the two short walls. Their square ends reach farther in on the finished map, so about 15 px stay clear. It reads as a doorway, so I raised nothing.
""")
