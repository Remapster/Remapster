import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map matches the data and the game map: four halls, four rotundas, the great hall with its sunken cross, and every way open where it should be. No fault for the surveyor, cartographer or decorator. Two points go to the editors: the balconies cast no shadow on the rotunda floors, and no red arrow fits the one-way drops."
led=["ledge-%d"%i for i in range(1,13)]
d['new']=[
{"role":"compose","cell":"G-6/c4","box":[868,804,924,860],"ids":led,"severity":"medium","category":"design",
"title":"The balconies cast no shadow on the rotunda floor",
"text":"H-06 wants a soft shadow at the foot of every drop. The ledges of the great hall, 4 yalm high, have one; the balcony ledges, 4 to 12 yalm above the rotunda floor at -4, have none. Balcony and floor below have exactly the same colour, #f1daa4, so nothing shows which lies higher. Right would be a shadow on the rotunda floor along each balcony's ledge, as in the sunken cross. The balconies are on floor-L1 and the hall's quarters on floor-L0, which may be why; not checked. Also in: G-7, H-6, H-7, I-6, I-7, G-9, H-9, I-9."},
{"role":"compose","cell":"G-7/c1","box":[868,804,1116,1180],"ids":led+["ledge-13","ledge-14","ledge-15","ledge-16"],"severity":"low","category":"missing",
"title":"One-way drops have no red arrow, as the stencil is too large",
"text":"E-09 asks for a red arrow where a drop works one way. The 12 balconies (0, 4 and 8 down to -4) and the ledges of the great hall (4 down to 0) are too high to climb back, and the 3D view shows no railing at the north-west balcony at 8. The decorator left the arrows out: rm-one-way is 112 px long, a rotunda 52 px wide and an arm of the cross 24 px, and L-06 keeps stencils in their own size. That reason is good, so nothing is asked of the decorator. For the editors: is there to be a smaller arrow for narrow places, or do such drops go without? Whether the game lets people drop there was not checked. Also in: G-6, H-6, H-7, I-6, I-7, G-8, H-8, G-9, H-9, I-9."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 161/15

All 21 cells looked at. No finding for the surveyor, cartographer or decorator; two for the editors, both under `compose`.

## Unsure of

- **Upright sheets of rock in the great hall.** Three stand on the floor: across the north arm of the cross (y 960), across the south arm (y 1024) and on the south-east quarter (y 1024). In the 3D view the two in the arms fill the arm from side to side. The floor data runs on through them and the game map draws none, so leaving them out is accepted. If they are walls or doors that shut in the game, the north and south arms are closed there and the map is wrong. Someone should look in the game.
- **One-way drops.** The balcony looked at has no railing, but whether people can drop from it was not tested in the game.
- **The hole in the cross.** The game map does not draw it. The data has no floor there and the surveyor found a chamber below, so it is right by W-11. I did not check the chamber myself.

## For the editors

- The balconies cast no shadow on the rotunda floors, though the ledges of the great hall do.
- The arrow stencil is too long for the rotundas and the cross. A smaller one, or a rule for narrow places, would settle it.
- All levels but the cross look alike. The map's 12 yalm of height are less than one step of tone (15 yalm), so this follows H-01 and is no finding.
""")
