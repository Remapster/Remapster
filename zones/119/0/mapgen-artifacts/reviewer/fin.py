import json,re
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="Both changed remarks are followed: the four rock bridges have solid edges, two faint lines for the road below and no road on top, and the banks beside them are as they were. The rest follows the data and the game map, and every exit can be reached. One thing is wrong: the name Meriphataud Mountains [S] stands twice beside the Cavernous Maw."
d['remarks']={"cartographer:road-rock-bridges-edges":"followed","decorator:road-under-rock-bridges":"followed"}
d['new']=[{"role":"decorator","cell":"K-6/d3","box":[1400,756,1716,820],"ids":["teleport.maw","teleport.maw_present_left:97"],"severity":"medium","category":"wrong",
"title":"The name Meriphataud Mountains [S] stands twice beside the Cavernous Maw",
"text":"Two labels with the same text and type stand 32 px apart, one under the other: teleport.maw_present_left:97 at (1426, 770), which mg places by itself from exits.json (list names), and teleport.maw at (1405, 802), which labels.json adds for the same marker at (1377, 801). A player reads two places or two exits where there is one Maw. N-02 asks for one name. Right: take teleport.maw out of labels.json, and the handoff maw-name with it or put right, and leave teleport.maw_present_left:97 where it is: it is clear of the wall and of the grid lines. svgq labels does not show the fault, as it checks labels.json only. Also in: L-6."}]
d['changes']=[{"id":"F004","status":"open","why":"looked at again in close crops: the faint dark patches still lie on the high ground at (538, 1180) beside ledge-44, (934, 793) beside ledge-39 and (1016, 952) beside ledge-50; low, for compose"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
i=r.index('## Routes'); 
head="""# Review r0 of map 119/0, Meriphataud Mountains (regeneration ticket #921)

All 75 cells were looked at. Both changed remarks are followed, and nothing of the earlier ones got lost. One new finding, medium, for the decorator: the name Meriphataud Mountains [S] stands twice beside the Cavernous Maw (K-6, L-6). F004, the faint shadows on the high ground beside some ends of the road banks, is still so and stays open for compose, low.

"""
r=head+r[i:]
r=r.replace("Banks whole, ends and rock bridges open.","Banks whole, their ends open. The two rock bridges read as bridges: solid edges, the road's sides faint under them, and people cross from north to south.")
r=r.replace("The road goes on at both sides of the chain, so the way under it can be read.","The road goes on at both sides of the chain, so the way under it can be read. It runs on under the rock bridge at E-10 too.")
r=r.replace("Fork at G-7 to the Castle Oztroja exit: G-7, H-7, H-8, I-8, I-7, J-7, J-8, K-8, L-8.","Fork at G-7 to the Castle Oztroja exit: G-7, H-7, H-8, I-8, I-7 (rock bridge), J-7, J-8, K-8, L-8.")
r=r.replace("Clear, both ways round the rock islands open.","Ways clear, both ways round the rock islands open. Raised: the doubled name beside the Maw at K-6.")
r=r.replace("- **The cause of the shadows** in the new finding was not looked for in compose.","- **The cause of the shadows** of F004 was not looked for in compose.\n- **The place of the Cavernous Maw** is set by hand and not exact, so its name may stand a little off. The map draws no sign for the Maw itself.")
r=r[:r.index('## Checks')]+"""## Checks that say NOT OK, and why that is fine

- lint, 40 loose ends: the ends of the road banks, the canyon steps, the free ends of the two ridges and the ledges under the chain.
- drops, 13 without a line: spots at the edges of the rock bridges, spots beside the ridges that the chain covers, and drops of 1 to 2 yalms.
- decor-check, 29: the road lies on its own banks and on the edges of the rock bridges, which the decorator's handoff road-width explains, and the Outpost house on its own outline.
- leaders: the Outpost's leader crosses the outer wall and the road, which has no outline.
- reach, 2 islands, both meant: the sunken road between the first two rock bridges, which runs on under them, and the Outpost house.
- labels says OK for its 8, but it does not check the names mg adds from exits.json, so it misses the doubled name.
"""
open('out/report.md','w').write(r)
