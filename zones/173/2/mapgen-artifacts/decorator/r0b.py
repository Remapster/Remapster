import re,json
p='out/decor.svg'; s=open(p).read()
s,k=re.subn(r'[ \t]*<use id="rock-hall-\d".*?/>\n?','',s); assert k==4,k
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-pools':
        e['text']="The seven small pools are filled with the pond colour (rm-f-pond), as remark pools-pond-colour asks, though the game's map does not draw them: the textures and the measured water show them, and the floorplan has holes there."
    if e['id']=='decor-shell':
        e['applies_to']={'box':[1095,1255,1111,1270]}
        e['text']="The giant shell (door _4t2) is the stencil giant-clam, 16 px wide, its foot at (1103, 1268), as remark giant-clam-stencil asks. The old paths are gone. The game's map does not draw it. It has no label, as no name for it is printed."
h+=[{"id":"decor-hall-rocks","for":["reviewer"],"applies_to":{"box":[1340,974,1472,1080]},
"text":"Remark hall-rocks is not carried out, on purpose: no rm-rock stencils on the four outcrops. The cartographer has since drawn them as closed outlines with bare paper inside (wall-15 to wall-18), by W-08, which Akaden and Spalose decided on 2026-12-30; the remark says itself that an editor's word counts more. I tried both together in the preview: the stencil does not cover the outline, and each rock shows twice. If the stencils are wanted after all, the four outlines have to go first; the stencils then go at x, y (1347, 1013), (1437, 1015), (1414, 975), (1372, 1054), 28 by 20 px. Map 173/1 has stencils for its two rocks, so the two maps differ here (Z-01)."},
{"id":"decor-hall-steps","for":["reviewer"],"applies_to":{"box":[786,1106,848,1172]},
"text":"Seven stair lines for remark hall-steps, traced from the step edges in the texture and the height map. Gaps are up to about 10 px, as the real steps lie. The top line starts at x 788, a little west of the 792 in the remark, because that edge runs from x 788 to 791. The lines stop short of the walls where rock banks stand."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, 173/2, round 0

What I did with each remark:

- pools-pond-colour: done. All seven pools have the class rm-f-pond; shapes and edges are as they were.
- hall-steps: done. Seven thin, bowed stair lines at F-9 and G-9, along the step edges in the texture; the upper four are shorter, between the rock banks.
- giant-clam-stencil: done. The stencil giant-clam, 16 px wide, foot at (1103, 1268); the paths shell and shell-ribs are taken out. It is clear of the pools.
- hall-rocks: not done, on purpose. The cartographer now draws the four rocks as outlines with bare paper inside, as the editors' rule W-08 of 2026-12-30 says. With the stencils on top each rock showed twice, so I took them out again.

The ticket (E-02): nothing to do in my files. In the preview the sides of the way past the exit and of the passages are solid. The exit label and its arrow are unchanged.

Unsure of:

- hall-rocks: Bev's remark and W-08 ask for different things. An editor should say which holds. Map 173/1 is said to have stencils for its rocks, so the two maps differ until then.
- The top stair line lies at x 788 to 791, just west of the range in the remark, where the texture has the edge.
- The drops from the galleries and the north shelf still have no red arrows, as in the last run. I did not look into them again.
""")
