import json
p='out/review-delta.json'; d=json.load(open(p))
c=d['coverage']
T="; the doors flagged here stand in a covered street people walk through: the street is open, a line across is the deck's edge above"
for k in "I-6 J-6 G-7 H-7 G-8 H-8 I-8 J-8 G-9 H-9 H-10 I-10 J-10".split(): c[k]+=T
c['J-5']+="; the flagged small doors lie in the open way under the deck"
for k in ("K-7","K-8"): c[k]+="; the gate's side doors open onto the way, which is open"
d['summary']="Al Zahbi reads well: the squares, walkways, decks over the covered streets, stairs, moat and all four exits agree with the data and the game map, and every way people walk is open. One thing misleads: the two drawbridges are filled like obstacles though they are the way into the Bastion. The rest is small: the Hall of Binding's lower floor, the bends past the three gates, the gate towers and one crowded label."
d['new']=[
{"role":"decorator","cell":"H-7/a1","box":[951,854,969,867],"ids":["drawbridge-north","drawbridge-west"],"severity":"medium","category":"wrong","title":"the drawbridges are filled like obstacles on walked floor",
"text":"drawbridge-north and drawbridge-west are filled with the paper colour (rm-f-paper), darker than the floor round them, in the middle of the only street-level ways from the two plazas into the Bastion. Paper inside an outline says nobody walks there (L-01, R-05), but walkable.geojson has walked floor under both, and every floor people can walk on shows (F-02). The game map draws a plain square with the floor's own colour inside. Take the fill off both and keep their thin outline, so the floor runs on through them. Also in: G-7, G-8."},
{"role":"cartographer","cell":"L-5/c4","box":[1457,646,1572,762],"ids":["wall-tee398"],"severity":"low","category":"design","title":"the unreachable hall floor is drawn at full strength",
"text":"The big east hall of the Hall of Binding lies about 5 yalm or more below the walkway that juts into it, and walkable.geojson has only the walkway there, no floor of the hall. A part players cannot reach steps back, with its lines at half opacity (F-03); here it looks like a room to walk about in. Split wall-tee398 at 1457,672 and 1457,736 and put data-unreached=\"1\" on the hall's part (1457,672 to 1457,646 to 1572,646 to 1572,762 to 1457,762 to 1457,736). The entry rooms west of x 1457 and wall-tf0930, the walkway's edge, are reached and stay as they are. Also in: K-5, K-6, L-6."},
{"role":"compose","cell":"L-6/a1","box":[1457,646,1572,762],"ids":["wall-tf0930","floor-27"],"severity":"low","category":"missing","title":"no shadow at the foot of the walkway in the Hall of Binding",
"text":"The walkway in the Hall of Binding (wall-tf0930) stands well over a storey above the hall's floor: the height map drops from about -2 to the hall's floor along both of its sides. The hall's floor has no shadow along it, while the squares and the plazas have one below their walkways (H-06). The entry rooms, the walkway and the hall share one floor piece, floor-27, which may be why. Right would be the soft shadow on the hall's floor along wall-tf0930. Also in: L-5."},
{"role":"cartographer","cell":"G-5/b4","box":[828,667,881,704],"ids":["floor-1","floor-2","floor-28"],"severity":"low","category":"design","title":"the ways past the three gates bend away from their arrows",
"text":"Past the North, West and Victory Gates the drawn way turns a corner and fades out sideways, while the exit's arrow starts beside that corner and points straight on. An arrow starts where the drawn road ends (E-05). The game map draws no way past these gates, so a short straight piece of at least 32 px is enough (E-02), and each way is about 37 to 40 px long up to the outer side of its corner. End floor-1 at y 667 between x 860 and 881, and end floor-2 and floor-28 at the outer side of their corners in the same way, without the side leg. Then each way fades towards its arrow. Also in: F-5, E-7, L-7, L-8."},
{"role":"decorator","cell":"K-7/d4","box":[1434,922,1473,998],"ids":[],"severity":"low","category":"missing","title":"the gate towers are not drawn as the game map has them",
"text":"The game map draws a pair of small closed boxes, the gate towers, set across the wall on both sides of the North Gate, the West Gate and the Victory Gate. Our map has only the notches the towers leave in the wall line, open at the back, so they read as jogs of the wall. A landmark of the game map is drawn as it draws it, outline and paper inside where it is not gold (L-01). Add the six towers as closed boxes over those notches: at the Victory Gate about x 1434 to 1473, y 922 to 934 and y 986 to 998, and in the same way at the other two gates. Keep them off the open way between them. Also in: K-8, G-6, F-7."},
{"role":"decorator","cell":"L-9/b1","box":[1510,1022,1549,1198],"ids":["place.victory-gate"],"severity":"low","category":"readability","title":"Victory Gate runs close beside Galeserpent Square",
"text":"place.victory-gate runs down x 1510 to 1548 from y 1022 to 1198, and place.galeserpent ends at x 1506 at the same height, about 5 px away; their glows run together, and Culinarian ends close by too. The name reads as part of that group and not as the gate's. Move it about 30 to 40 px east, between the grid lines at x 1472 and 1600, where the paper is bare. It stays just below the way out of the gate."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Al Zahbi (48/0)

The map is in good shape: ways, drops, stairs, decks, moat, labels and exits agree with the data and the game map. One medium finding (the fill of the two drawbridges), the others are low.

## Checks
- reach: one island, the lower hall of the Hall of Binding. Nobody gets down there; the finding asks only for lighter lines.
- lint: 34 loose ends. They are the free side walls at the top and foot of stairs and ramps, and the open ends of the Ulthalam terrace; right as drawn.
- doors: 27 flagged. They stand in the covered streets and gates, which people walk through; the lines across are deck edges above.
- leaders: 5 cross two lines. Accepted: the shops stand inside squares with a walkway round them, and the game map leads three of them the same way.
- drops: what is left is stalls, crates, fountains, gold buildings and lines a few px off.

## Unsure of
- Whether the lower hall counts as a "whole part nobody can reach" (F-03), as the walkway inside it is reached.
- Whether the bends past the three gates should stay, as the data has them. The game map draws no way there.
- Whether the missing shadow in the hall is meant: compose may leave it out in one floor piece on purpose.
- The four stalls of Ulthalam Parade carry the shop names on the decorator's word (signs in the 3D view); I did not check the signs myself.
""")
