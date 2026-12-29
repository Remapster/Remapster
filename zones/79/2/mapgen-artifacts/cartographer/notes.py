import json
def e(i,to,box,t,**k): return dict(id=i,**({'for':to} if to else {}),text=t,applies_to={'box':box},**k)
D,R=['decorator','reviewer'],['reviewer']
json.dump([
e('one-way-drops',D,[800,800,955,1200],'Three banks cross places the game map draws as open: F-6 at 838,807; F-7/G-7 at 825,873; G-9/G-10 at 935,1190. Each is 3 to 5 yalms high and about 60 degrees steep, like the banks round the basins, so each has a ledge. People can probably only drop here: north to south at all three. That is judged from the heights, not from a source. A one-way arrow (E-09) fits if you agree.'),
e('nw-island',R,[768,772,888,956],'The checks call exits z27g and z27e not reachable and the middle basin an island: they are joined only by drops people can go down and not up, see one-way-drops.',meant=True),
e('coast',D,[540,64,1984,1640],'The coasts of all islands come from the game map: the data has no ground there. Land lies inside the closed lines; where a line runs out at the east edge, land lies east of it (rows 1, 3, 4, 5, 6, 8) and south of the coast in O-10. The two bays in H-6 and J-6 to J-7 and the strait in I-5 are sea.'),
e('coast-under-lettering',D,[1340,340,1910,440],'Under the lettering THE ARRAPAGO ISLANDS, and under Dvucca Isle in J-7 and K-7, the coast on the game map is hardly visible. The lines there follow the traces of blue and are partly a guess.'),
e('ponds',['decorator'],[830,1056,1120,1276],'The floor has holes for the five ponds and for two springs in the banks at 838,1268 and 857,1264 (G-10). The holes have no line: the water edge is yours. The ponds at 945,1070 and 978,1137 touch the wall on one side.'),
e('open-hill-edges',R,[771,824,1217,1304],'Where a basin rises gently and no bank stands, the wall follows the end of the walkable data, bent to the shape on the game map: F-6 and F-7 west side, H-9 east at 1020,1110, H-9 to I-9 west at 1030,1190, I-9 north at 1175,1088, H-10 to I-10 south at 1060,1279. The data has only straight square ends there.'),
e('south-of-g10',R,[816,1316,890,1410],'South of the bank in G-10 lies ground 3 to 7 yalms lower that the walkable data has as far as y 1344. It has no exit and no way back up, and the game map does not draw it, so it is left out.'),
e('periqia-door',D,[1084,1064,1132,1112],'The tunnel behind door _273 in I-9 ends in the data with no exit listed. The assault marker stands at its mouth, so it is probably the way into an assault area. Drawn as a covered way that fades out; not joined to the tunnel from H-8 to H-9.'),
e('west-pit',R,[782,1100,828,1206],'The basin in F-9 and its way to G-10 are not on the game map. They are walked floor and lead to exit z27c, so they are drawn.')],
open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 79/2, round r0

No remarks and no findings were open.

## Done
- Coasts of all islands, from the game map, as natural walls.
- The basins of the mire with their banks as walls, placed by the height map. The game map's outlines fit them closely.
- Eight tunnels and the way behind door _273 as covered ways; past each zone line the floor is on `context`.
- Holes in the floor for the five ponds and two springs. Two low hollows and a few shelves have a ledge.

## Different from the game map on purpose
- F-9: the west basin and its way to G-10 are added. The game map leaves them out.
- Three places the game map shows open have a ledge: F-6, F-7/G-7 and G-9/G-10 (handoff `one-way-drops`).
- Lines are my own, in place of the traced ones, which cover the banks only in short pieces.

## Left out
- The ground south of the bank in G-10, the hilltops, and the hilltop in H-8.
- Narrow shelves at 943,1045 and 945,1220, and the smallest specks of land in the sea.

## Unsure
- Whether people can climb any of the three ledges.
- The coast under the two lines of lettering.
- Wall lines where the ground rises gently and the data ends in straight squares (handoff `open-hill-edges`).
- Where the tunnel behind door _273 leads.
''')
