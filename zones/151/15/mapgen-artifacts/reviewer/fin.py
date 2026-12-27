import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({"I-10":"ring's south-east corner joined; east corridor with one flight and a plain landing, clean",
"J-10":"passage to 151/5 is open and fades out north of y 1344",
"I-11":"corridor turns east, stairs on both sides of the corner, walls meet",
"J-11":"corridor turns north to the passage, stairs clear, outer corner closed"})
d["summary"]="The map follows the game map and the data, and has the looks of today's style guide: straight built walls, laid floor with height tones, thin stairs, open ends that fade, the pool as a pond, one exit label with its arrow at the road's end. It has no hole or pit to fill. One fault is left, for compose: the pale border of the one-way arrow washes out the walls and the ledge in the narrow east corridor."
d["new"]=[{"role":"compose","cell":"I-9/a1","box":[1108,1032,1134,1136],"ids":["drop-arrow","ledge-t4cca5","wall-t0d3a7","wall-t9d629"],"severity":"medium","category":"readability",
"title":"the one-way arrow's pale border washes out the ledge and the corridor walls",
"text":"The light border in the stencil rm-one-way is laid over the walls with a screen blend. In this corridor, 12 px wide, it turns the ledge at y 1100 and parts of both walls, from about y 1055 to 1135, from dark brown to a pale grey-brown, so the walls look rubbed out and the drop itself is hard to see. The arrow's place and direction are right, and the decorator cannot avoid this with a stencil of fixed size. Right: the border lightens the floor only and leaves wall and ledge lines at full strength, as L-06 asks of the halo round symbols (no line is taken away); E-09 asks only for a soft light border. Also in: I-8."}]
d["changes"]=[{"id":"F001","status":"fixed","why":"The statue stands at (1056, 1190), on the dark statue in the texture. The dais closes at y 1194; 1 px short of what was asked is right, as it keeps clear of the wall at y 1197."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 151/15 (ticket #429)

The map has what the ticket asks for. F001 (shrine statue) is fixed. One new finding, medium, for compose: the one-way arrow's pale border washes out the ledge and the walls in the narrow east corridor (I-8, I-9). It goes to the editors and sends no role back.

Unsure of:

- **Trapdoor room (I-8)**: a closed outline with no sign that its way out is a trapdoor (_47d) in its floor. The rules leave out such signs, so this is no finding. How people get in is not clear from the data I have: if nobody can, F-03 would give its walls half their opacity.
- **Dashes under that room**: the end of the low corridor is only 12 px wide there, so its dashes are few and the two corner ones look notched. I left it as too small to raise.
- **Pool in the big hall**: drawn as a pond after the brief and the texture. The game map shows plain floor there.
- **Way to the Altar Room (F-10)**: the old map drew a bent, dashed way further west. It is now a short piece that fades, as E-02 allows; the game map also fades it out there.
- **Open ends at (864, 704) and (1248, 1344)**: passages to 151/6 and 151/5, without a label, as E-04 asks.
""")
