# Report, cartographer, 66/2 r2

**F002, fixed:** the pit mark is off. `wall-6` is only the rock wall behind the pond; the decorator draws the water and its near edge.
**F005, fixed:** the ten footbridges had floor, but in the colour of the ground. It is laid floor now and shows.
**F006, fixed:** the three ways past the passages are marked as covered, so their sides are dashed.

## From r1

**F001, fixed:** the ledge now follows both banks of the west slope, to (739,1000) and (752,994); the slope is open to the north between them. The same fault, smaller, was on the north bank of the south slope: that ledge now goes on to (801,1040).

## The whole map

**Drawn:** one natural cave floor with its rock walls, laid along the edge of the walkable floor (within 3 px of the traced lines for 95 % of their length). The three passages run on 34 px in `context`. All nine doors in the tunnels are open at the tunnel's width.

**More than the game map shows, on purpose**
- The cavern: ledge of the raised walkway, five corner terraces and the low shelf in the middle; the ledge is open at the two slopes.
- Ten footbridges as `floor-L1`, each reaching the rim wall, with two faint lines for the gap below.
- Five short ledges in the tunnels, at real steps of about 1.5 yalm with a slope beside them.

**The pond** at the end of the cave is an opening in the floor. The surveyor took it for a dry hole and found no water there; the zone's review compares it with the ponds of 66/3 and 66/9.

**Left out on purpose:** the three cages and the stove (things on the floor), and the raised banks of about 1.4 yalm along one wall of the end chambers.

**Unsure**
- Whether the five short tunnel ledges help a player or only distract.
- Whether the banks in the end chambers should have a line after all: by height W-05 asks for one, but they are only some 5 px wide.
- The terraces beside the walkway are narrow, so the cavern's corners are dense with lines at full size.
- The 1.5 px or so by which the passage doors are narrower than the tunnel is not drawn.
- The heights were left as mapgen sets them: the low ground, 8 yalm down, is only a little darker.

`svgq finish` still lists the cages' doors, the free ends of the five short ledges, and the drops left out above.
