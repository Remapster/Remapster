import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='narrow-doorways':
        e['text']="All 42 doorways are 8 px wide from the middle of one side's line to the middle of the other's, 4 px to each side of the doorway's middle, as ticket-2026-12-31 asks. The lines are 3 px thick, so 5 px of floor show between them. The game map draws most doorways as wide as the corridor (R-06 on the dungeon page)."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a=s.index('## Round r1'); b=s.index('The whole map is drawn')
s=s[:a]+"""## Round r0, regeneration ticket of 2026-12-31
- ticket-2026-12-31, done: the two sides of every doorway now stand 8 px apart, 4 px to each side of its middle. They were 10 px apart. At H-6 (1024,800) they are on x 1020 and 1028.
- This holds for all 42 doorways, also the four between two chambers side by side: (800,1024), (864,1024), (1184,1024) and (1248,1024).
- The ends of the walls and the floor moved with the sides. All ids are kept.
- Nothing else was changed. The necks are still 6 px long.

"""+s[b:]
s=s.replace('# Report: 76/1 Silver Sea Remnants, r1','# Report: 76/1 Silver Sea Remnants, r0')
s=s.replace("- Doorways have their true width, about 8 px. The","- Doorways have their true width, 8 px between the middles of the lines. The")
s=s.replace("## Unsure\n","## Unsure\n- With lines 3 px thick, 5 px of floor show in a doorway, where 7 px did before. That follows from the 8 px asked for.\n")
open(p,'w').write(s)
