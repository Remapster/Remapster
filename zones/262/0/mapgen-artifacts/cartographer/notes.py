import json
H=json.load(open('out/handoff.json'))
gone={'island-north-centre','island-north','island-south-east','island-exit-z7a2','island-exit-z7a4','island-exit-z7a6','exit-z7a0-land'}
H=[h for h in H if h['id'] not in gone]
for h in H:
    if h['id']=='island-sand-clearing':
        h['text']="The rivers part this land from all others, and no palm bridge leads to it: people get here by its landing on the river at (844,1336). So no floor joins it. No mistake."
    if h['id']=='landing-shore':
        h['text']="Where a path or beach meets the water the shore is the lighter water edge, not a wall: people step into the water, or a boat, there. At the five crossings two such edges face each other, and the palm bridges (palm-bridges) lead over the water between them; the edge is open only at the ends of the bridges. The water itself is yours: rivers, and the sea in the west and south."
dr=["decorator","reviewer"]
H+=[{"id":"palm-bridges","for":dr,"applies_to":{"box":[568,704,1202,1320]},"text":"Ten felled palms lie over the river as narrow bridges, two at each of the five crossings (H-7, G-6, G-9/G-10, I-10, E-8), drawn as the remark palm-bridges asks: floor-17 to floor-26, 6 px wide, with a thin line (rm-s-detail, wall-102 to wall-121) along each side, 4 px of free floor between them. Their ends are open on purpose. The river runs on under them, so let the water pass through; keep stencils, labels and arrows off them."},
{"id":"lands-north","for":dr,"meant":True,"applies_to":{"feature":"z7a0"},"text":"The palm bridges at G-6 and H-7 join the three lands in the north and north-east, with the exit z7a0. The rivers part them from the lands with the other three exits, and no palm lies between the two groups: people go by boat. No mistake."},
{"id":"lands-south","for":dr,"applies_to":{"box":[550,848,1387,1427]},"text":"The palm bridges at E-8, G-9/G-10 and I-10 join the four lands in the west, south-west, south and south-east, with the exits z7a2, z7a4 and z7a6."}]
json.dump(H,open('out/handoff.json','w'),indent=2)
t=open('out/report.md').read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
i=t.index('## Changed in r1'); j=t.index('## What I drew')
t=t[:i]+"""## Changed in this round
- palm-bridges: the ten felled palms are narrow bridges now, two at each of the five crossings, on the middle lines the remark gives. Each is a strip of floor 6 px wide that reaches 2 px into the landing at both ends (floor-17 to floor-26), with a thin line along each side (wall-102 to wall-121).
- The lighter shore line is cut open at the 20 ends, over the 6 px of the strip. The pieces between and beside the bridges stay where they were, some under new ids (wall-122 to wall-141).
- Nothing else in the drawing changed. The handoffs on the crossings are written anew to fit: the bridges join the lands into a northern group (exit z7a0) and a southern one (exits z7a2, z7a4, z7a6).

"""+t[j:]
r('round r1','round r0 of the regeneration run')
r("- Whether the lighter shore line is right at the five river crossings, or whether they should be open.","- Whether the northern and the southern group of lands, and the sand clearing, are joined by boat only. I found no other way, and the remark names no palm between them.")
open('out/report.md','w').write(t)
