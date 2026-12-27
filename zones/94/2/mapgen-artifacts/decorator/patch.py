p='scratch/build.py'; s=open(p).read()
s=s.replace('"points":[],"shape":"straight","start":"dot"','"points":[],"shape":"straight","attach":"top","start":"dot"')
s=s.replace("for k,v in G.items():","""def tufts(n,pts): return ''.join(f'<use id="{n}-{i}" data-layer="decorations" href="#rm-tuft" x="{x-12}" y="{y-15}" width="24" height="16"/>\\n' for i,(x,y) in enumerate(pts,1))
G['rhinostery']+=tufts('garden.rhinostery-plant',[(1296,936),(1322,938),(1308,955)])
G['lakeside-street']+=tufts('garden.lakeside-plant',[(1092,1012),(1118,1013),(1105,1031)])
for k,v in G.items():""",1)
open(p,'w').write(s)
import json
H=[
{"id":"broken-bridge","for":["reviewer"],"text":"The game map draws the east arm of the forked bridge whole. In this zone it is broken, so the gap stays open and shows the pond.","applies_to":{"box":[1108,808,1156,862]},"meant":True},
{"id":"shop-walkways","for":["reviewer"],"text":"The game map draws walkways from the middle and east shops to the street and one between the west and middle shops. The data has none; only the west shop has one. The middle shop is a burnt ruin in the data; it is gold because the game map fills it.","applies_to":{"box":[844,894,1026,992]},"meant":True},
{"id":"river-name","for":["reviewer"],"text":"Blacktea River stands where water-names.json gives it, 11 px higher to clear the grid line y=960. The river's true end is at (1600,756), so the name stands about 145 px below it, not beside the water as on the game map.","applies_to":{"box":[1612,898,1710,958]}},
{"id":"stone-bridge-ramp","for":["reviewer"],"text":"The stone bridge to the Rhinostery climbs 3 yalm without treads: a ramp, so no stairs are drawn.","applies_to":{"box":[1152,1043,1190,1069]}},
{"id":"grove-name","for":["reviewer"],"text":"Gingerberry Grove is printed across the road and the houses that have no geometry here. It stands west of the road's open end instead, clear of the walls.","applies_to":{"box":[338,1011,510,1088]}},
{"id":"north-arrow","for":["reviewer"],"text":"The game map prints an arrow north at (1079,654), towards map 94/1. The brief lists it as a marker and no exit, so there is no label or arrow in labels.json.","applies_to":{"box":[1057,560,1100,760]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Windurst Waters [S], map 94/2: decorator, round r0

No remarks and no findings were open.

## Drawn
- Water: the pond (pond colour) and the Blacktea River (river colour).
- Gold buildings: the three shops on the pond, the Rhinostery with its footbridge and stair block, and the Gingerberry Grove house with its porch.
- Stairs: the flight on the Rhinostery's south side. The stone bridge is a ramp and stays plain.
- Added for the player, not on the game map: two garden beds with plants, and one tree on the islet.
- Names: Baren-Moren - Hatter, Federal Magic Reserve, Rhinostery, Gingerberry Grove, Blacktea River.

## Unsure
- The dash in "Baren-Moren - Hatter" is kept as the game map prints it.
- Rhinostery moved west and Gingerberry Grove moved west of the road, as the true river and the road lie under the printed places.
- Blacktea River stands about 145 px below the river's true end. A place beside the water would read better, but the position was given.
- The game map's arrow north is left out: it is a passage, not an exit in the data.
- The game map shows no trees, so the woods around the pond are not drawn.
""")
