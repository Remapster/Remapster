import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='exit-names-place':
        e['applies_to']['box']=[640,600,1380,1600]
        e['text']="Three exit names stand on the open sea: the two Alzadaal Undersea Ruins south of the island, with long arrows, and since the numbers came the Arrapago Reef of z27g (Map #3), north-west of it. Beside the tunnel of z27g there is room for one name with its number only, and z27c has it (Map #5). The arrow of z27g ends on the land, 38 px below its name, so that its head lies on no coast line."
    if e['id']=='f010-left-as-is':
        e['text']="F010 (accepted) stays as it was: the arrow of z27c still ends about 95 px below the shared name. The name of z27c did not have to move for the number."
h+=[{"id":"bushes","for":["reviewer"],"text":"By the remark bushes-not-hills all hills and both mountains are gone, also mountain-1 and mountain-2, which F009 had asked for: the remark goes before the finding. 82 bushes in 29 clumps of two to five stand where the game map draws its clusters. Four clusters are moved or left out: those at 925,845 and 865-920,815 are one clump east of the tunnel of z27g; the one at 920,910 and the one at 1225,1008 lie under the names of z27c and z27a and have no bushes of their own.","applies_to":{"box":[720,710,1300,1392]}}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 79/2, r0

Hills and mountains are bushes now, and each exit's map number stands clear.

- **bushes-not-hills**, done: all 48 hills and the 2 mountains are out. In their place stand 82 bushes in 29 clumps of two to five that overlap, where the game map draws its clusters, clear of walls, dashed ways, names and arrows. Clusters that lie under a name or a tunnel are shifted, joined with the next one, or left out (handoff `bushes`).
- **g9-drop-arrow**, kept: one-way-3 has its middle at px x 928, unchanged.
- **Map numbers (#92)**:
  - Arrapago Reef, Map #3 (z27g) moved to the open water north-west of the island, with a new arrow. It lay on the name of z27c.
  - Arrapago Reef, Map #9 (z27a) moved 2 px up, clear of the coast. The mountain under its number is gone.
  - Both Alzadaal Undersea Ruins moved 9 px up, off the grid line, and 4 px apart.
  - Arrapago Reef, Map #5 (z27c, z27e) did not have to move.
- The signal tower of the ticket is on other maps; nothing to do here.

## Unsure

- Whether the name of z27g is good on the sea. Beside its tunnel there is room for one name with its number only.
- The arrow of z27a still starts 18 px above the bend of floor-12 (F011, the cartographer's).
- The drops in F-6 and F-7 are judged from the heights; I know of no test of them in the game.
""")
