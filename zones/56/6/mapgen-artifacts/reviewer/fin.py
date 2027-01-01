import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map has what the ticket asks for: wall-76 and wall-85 are as strong as the decks beside them, and the four banks have unbroken ledges without an arrow. Ways, levels, water, doors and passages match the data. One blemish is left, low: the sides of the way to 56/2 are dashed, those of the same kind of way to 56/5 solid."
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:no-drop-banks":"followed"}
d['new']=[{"role":"cartographer","cell":"G-6/b4","box":[856,798,873,832],"ids":["floor-16"],"severity":"low","category":"design",
"title":"The way to 56/2 has dashed sides, in a cave they are solid",
"text":"The sides of the way past to 56/2 are dashed, because floor-16 has data-covered=\"yes\" from F005. Since 2026-12-30, E-02 asks for solid sides past a passage in a cave, and dashes only under a gate, a building or an upper floor. The way to 56/5 (floor-17, H-6/c4) is the same kind of rock tunnel with a door of the same kind, and its sides are solid now, so one map draws the two in two ways. In mg view both look alike: bare rock on all sides, no gate building or upper floor over the way. Right: take data-covered off floor-16, so that its sides are solid and fade out like those of floor-17; its shape stays."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, 56/6, Periqia

The map has what the ticket asks for. wall-76 (F-7) and wall-85 (H-10) have no data-unreached any more and are as strong as the decks beside them. The four red arrows are gone, as no-drop-banks asks, and the ledges run on without a gap. One new finding, low: the dashed sides of the way to 56/2.

## Routes

- 56/2 to 56/5: G-6, G-7, tunnel north to the spiral chamber in G-6, H-6. Clear; the line from the rock to the wall is the drop between the low and the high way. Raised: the way to 56/2 is dashed, the one to 56/5 solid.
- 56/5 to the north-east bank and over the north bridge: H-6, H-7, G-7, G-8. Clear; the ledge of the bank reads as closed.
- North-west bank to the western store chambers: G-8, door _jk5, F-8, F-7. Clear; the deck without a stair in F-7 reads as closed.
- Western tunnels to the cavern floor: F-8, spiral chamber, G-8. Clear.
- 56/5 to the south-east bank and over the south bridge: H-6, H-7, H-8. Clear.
- South-west bank to the southern store chambers: H-8, door _jk6, H-9, H-10, G-9, G-10. Clear; the deck without a stair in H-10 reads as closed.
- Cavern floor to the round cave and the southern spiral chamber: G-8, G-9, F-9, G-10. Clear.
- Cavern to 56/7: H-8, I-8, north and south of the ravine. Clear; both sides and the water fade out.

## Unsure of

- **The sides of the way to 56/2:** F005 had them dashed to match 56/2. The rule in E-02 is newer. This folder does not show how 56/2 draws its side now; both maps should be alike. The brief has a door at both passages, and a door can be a reason for dashes: if the editors want them here, the way to 56/5 needs them too.
- **Whether nobody can drop from the banks** comes from the editor's remark; stops.geojson agrees, with an unseen wall along each ledge.

## The checks

- lint: three short door jambs (wall-35, wall-36, wall-37), which are right.
- reach: two places at the east edge, both explained by handoffs: the rock, and the bed of the pool.
- doors: all four open. Labels and leaders: none on this map.
- drops: I measured seven of the tallest without a line. They are boulders about 4 to 6 px across, too small for an outline (W-08), or lie inside the outline of the rock at 929,1030. I did not measure the lower ones one by one; most lie at the decks' edges or at the foot of a wall.
""")
