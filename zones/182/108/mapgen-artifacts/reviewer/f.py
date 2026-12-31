import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
c['K-10']='east hall narrows into the south-east corridor; corner at (1387,1289) joined, clean'
c['K-11']='south-east corridor climbs by steps and breaks off; closed by wall-t7fbba as no exit is there (E-01); stairs right'
c['H-8']='corridor opens into the conflux hall at full width; wall thin at spire-north and spire-west, raised'
c['I-8']='round north-east side of the conflux hall; spires at their true place; wall thin at spire-north-east and spire-east, raised'
c['H-9']='round south-west side of the conflux hall, closed as people leave by the conflux; wall thin at spire-south and spire-south-west, raised'
c['I-9']='conflux at (1104,1108) lies on open floor, no sign for it yet (P-01); wall thin at spire-south-east, raised; drops there are spire feet'
c['K-7']+='; drops listed there are bushes'
c['J-8']+='; drops listed there are bushes'
c['K-8']+='; the ground there is an even ramp of 5 yalms'
c['J-9']+=', an even ramp of 5 yalms'
c['K-9']+='; drops listed there are bushes'
d['summary']="The map reads well: five halls, their corridors and stairs are all joined, the walls follow the parapet, and the two cracks are clear pits with a way round each. Only two blemishes: three soil beds of the east hall lack the natural floor colour the fourth has, and the wall of the conflux hall is thinner where the spires meet it."
d['new']=[
{"role":"cartographer","cell":"K-8/a4","box":[1259,960,1400,1230],"ids":["floor-1","floor-2"],"severity":"low","category":"design",
 "title":"Three of the four soil beds have the colour of laid floor",
 "text":"The east hall has four beds of the same bare soil, but only the north-east one (floor-2) is natural ground on the map. The texture and the 3D view show the same soil, with a clear edge against the paving, at three more places: about x 1259 to 1279, y 962 to 1007 (J-8); x 1336 to 1367, y 1068 to 1102 (J-8, K-8, J-9, K-9); and x 1354 to 1398, y 1168 to about 1224 (K-9, K-10). By F-01 the floor colour follows the ground. Right: one simple rm-f-floor_field shape for each of the three, along its edge in the texture, like floor-2, with no wall line, as people walk over them. Leave floor-2 as it is."},
{"role":"compose","cell":"H-9/d3","box":[976,979,1184,1189],"ids":["spire-north","spire-north-east","spire-east","spire-south-east","spire-south","spire-south-west","spire-west","wall-t1ec66","wall-t2d1ae"],"severity":"low","category":"correctness",
 "title":"Paper fill of the spires covers half the wall line",
 "text":"At the base of each of the seven spires the wall of the conflux hall is only about half as wide as beside it, for example at (1080,1161) and (1157,1084). In decor.svg the open bases end about 2 px outside the wall; in map.svg their ends are moved onto the wall's middle line, and the paper fill lies over the outer half of the wall. Right: the wall keeps its full 3 px past each spire and lies on top (W-04). Also in: H-8, I-8, I-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of map 182/108, Walk of Echoes

All 31 drawn cells were looked at. Two findings, both low: three soil beds of the east hall without the natural floor colour, and the wall of the conflux hall made thin by the fill of the spires.

## Routes

The map has no exit or passage in a wall; the only way out is the conflux at (1104,1108). There are no names, so the halls are given by their place.

- Conflux hall to west hall: I-9, H-8, G-8, F-8. Stairs up, open at both ends. Clean but for the thin wall at the spires, raised.
- West hall to south hall: E-8, F-9, G-10. A smooth slope of about 8 yalms with no steps in the texture, so no stairs. Clean.
- South hall to east hall: G-10, H-10, I-10, J-10. Two flights with a landing. Clean.
- East hall, south to north: K-10, J-9, K-8, K-7. Round the west end of the south crack and the east end of the north one; the heights show an even ramp at both. The cracks read as pits. Soil beds raised.
- East hall to north hall: J-7, I-7, H-7. Stairs up. Clean.
- North hall to the end of its corridor: H-6, I-6. The way ends broken in the air; closed, as no exit is there.
- West hall to its west end (D-8) and its south-west end (E-9, E-10): both broken off and closed for the same reason.
- East hall to its south-east end: K-10, K-11. The same.

## Tools

lint, doors, labels, leaders and decor-check are clean. reach names one island, which the handoff conflux-no-opening explains: rightly, as the way out is no gap in a wall. The 59 drops with no line are bushes in the soil beds and the feet of the spires; none is an edge of the floor. The long drops in stops.geojson lie at unseen planes under the halls.

## Unsure

- The four broken ends have stairs that lead to a closing line. A player may wonder why they end. The style guide asks for the line (E-01), so this is no finding.
- The game draws more ruins beyond those ends. They are left out by F-04, and an editor may want them pale (F-03); see the handoff background-halls-left-out.
- Each crack opens to the sky where it meets the outer wall. Most of it shows dark rock, so the brown fill of a pit was accepted (W-12).
- No game map exists here, so landmarks could only be held against the texture and the 3D view.
''')
