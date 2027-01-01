import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket asks for. All trees stand clear of every line, their trunk outlines went along, and the terrace way past the hut's deck reads open. The caves, yards, bridges, pool and all five passages are as they were. No new findings."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The east side and the front of hut-deck are gone; the west side at x 1079 is a faint line, no stronger than the plank edges. The terrace reads open from the ramp to the planks, and the reach check no longer counts the strip as closed."},
{"id":"F002","status":"fixed","why":"tree-1, tree-2, tree-3, tree-4 and tree-6 are moved. Measured against drawing.svg, each crown is 2.2 px or more from every line but its own trunk outline. The ledge ends, the raised corners and the planks all show."},
{"id":"F003","status":"fixed","why":"wall-9, wall-10, wall-11 and wall-14 and their openings in floor-1 moved with the trees; each tree has its foot in its outline, and no outline is left alone."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes'); j=r.index('## What I am unsure of')
routes=r[i:j]
for a,b in [("; trees 1 and 2 hide the ledge at a ramp and at a corner, raised.","; the ledge ends at the ramps and corners now show."),
 ("looks shut at the deck's two sides, F001.","open; only a faint line of the deck is left, F001 fixed."),
 ("open, but tree 6 hides the ledge beside the planks, raised.","clear, tree 6 no longer hides the ledge beside the planks.")]:
    assert a in routes; routes=routes.replace(a,b)
open('out/report.md','w').write("""# Review r1 of map 66/9

The map has what the ticket asks for. F001, F002 and F003 are fixed, and there is nothing new. 17 cells were looked at again; I-5 has not changed since r0. The seven doors and five passages are open.

## Ticket

- **Deck (I-8, H-8):** the east side is gone, the west side is a faint line like the edges of the planks. The terrace way reads open.
- **Trees 1, 2 and 6:** moved by 23, 18 and 17 px. Trees 3 and 4, which the ticket does not name, moved by 10 and 4 px. Every crown is at least 2 px clear of all lines but its own trunk outline. No tree was left out.

"""+routes+"""## What I am unsure of

- **Trunk outlines.** Four of them now stand up to 23 px, about 14 yalms, beside the real trunks, so that they stay under their trees. An editor may prefer to drop them.
- **Trees 2 and 3** now stand close one above the other. They do not touch, and I raised nothing.
- **The faint deck line** at x 1079 says little by itself. It does not close the way, so it can stay or go.
- **The other maps.** 66/3, 66/7 and the zone finding F038 are not in this sandbox. Nobody here has compared the hut with its drawings there, and I take the ticket's word on the trees.
- **Ground under the hut.** The hut's fill hides a strip of terrace and paving. Not raised, as an earlier remark asks for the hut and the way past it stays open.
- **Lines the checks name.** The four loose ends are banks or ledges that run out into slopes. The two drops in the west room are a table and a hanging shelf, seen in 3D in r0. The hut lies over the cliff wall on purpose.
""")
