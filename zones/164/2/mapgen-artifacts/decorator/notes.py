import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='platform-ladder':
        e['text']="The ladder mark follows the remark platform-ladder to the half px: it stands at a right angle to the platform's edge, in the notch, with two rungs. The half px and its small size (about 8.5 px long) are meant. In 3D the ladder stands there too. People go up and down it, so there is no red one-way arrow."
        e['applies_to']={'box':[1154,1040,1174,1058]}
h.append({"id":"gates-no-lines","for":["reviewer"],"text":"At the gates of the two covered ways, about (831,992) and (992,1214), I drew no gate lines (R-03). They are drawn where the feedback names a gate as one that stands shut, and gate-ways-covered asks only for dashed sides with open ends.","applies_to":{"box":[800,980,1004,1248]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 164/2, round r0

One remark was open for the decor, and no findings.

- **platform-ladder** (I-8), done: the ladder now stands at a right angle to the platform's edge, in the notch. Its rails run as the remark gives them, from (1164.5, 1044.5) to (1158.5, 1050.5) and from (1167.5, 1047.5) to (1161.5, 1053.5). The two rungs, whose places the remark leaves open, are at a quarter and three quarters of the rails. The 3D view shows the ladder on that edge.
- **The cartographer's changes** (dashed ways at the gates, slanted hall corners, shared cell walls, the notch): looked at in the preview. They touch no stairs, pillars or label, so all of these stay as they were.

As before: 16 stair flights, four pillars in each of the north, south and east halls, and one label, the exit to Sauromugue Champaign [S]. The game map shows no water, landmarks or names. Crates, furniture, huts and stages are left out as too small to read.

The label and decor checks are clean. `svgq.py reach` names one way to 164/1 at (736, 1088) without floor: that is the edge of the slab under the halls, no real way (`slab-under-halls` in the brief).

Unsure:

- At full size the ladder is small, and its upper end runs under the platform's thick line.
- The two gates at about (831, 992) and (992, 1214) have no gate lines (R-03), as no remark names them as standing shut (handoff `gates-no-lines`).
- The game map draws several cells that the drawing leaves out, as the data has no floor there (handoff `cells-only-on-game-map`).
- The pillars are not on the game map. They can go if the halls should stay plain.
''')
