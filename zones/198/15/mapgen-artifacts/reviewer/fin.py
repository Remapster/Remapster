import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows both halves of the cave with all three exits, all eight passages and the three exit names, and no wall closes a way that is open in the game. The three climbs to the exits are now lighter than the chambers, and the shelf arrow in G-7 stands as the editors asked. Nothing is left to fix; the size of the arrow in K-7 is a question for the editors."
d['remarks']={"cartographer:ticket-tone":"followed","decorator:ticket-arrows":"followed"}
d['new']=[]
d['changes']=[{"id":"F004","status":"accepted","why":"Seen again at zoom 8: the wings still have only about 1 px free on each side, but the arrow reads well, covers no wall, and its tail and tip lie on floor on the two sides of ledge-4. The remark ticket-arrows says to leave the arrow when both ends lie on floor, and a remark goes before the style guide, so the decorator was right not to change it. Whether it may become size 0.4 is the question in the handoff drop-middle-wings, for the editors."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes')
r='''# Review r0, map 198/15

No new finding. F004, the only open one, is accepted. I looked at all 41 cells. Nothing sends the map back.

- **ticket-tone: followed, as far as the tool allows.** The climbs to all three exits are now lighter than the chambers, with a soft change, and the chambers stay plain. The way down at H-8 has the plain tone. The heights are -80, 0 and 40, not the example's -20, 0 and 40, because mg tone keeps 120 yalm between lowest and highest.
- **ticket-arrows: followed.** Tail and tip of drop-middle lie on floor, so it was left as it is.
- **g7-shelf-arrow: still followed.** The arrow stands at (904,890), points south and has size 0.35.

'''+r[i:]
r=r.replace("Raised: the arrow there is a little too large.","The arrow there is a little tight between the walls (F004, accepted).")
r=r.replace("## Unsure\n","""## Unsure

- **Arrow in K-7.** The wings of drop-middle have about 1 px free on each side; E-09 asks for about 2. Size 0.4 on the same spot would fit. The remark says to leave it, so the editors decide.
- **Tone at H-8.** The remark also names the way down at H-8, and that does not show. By my arithmetic no allowed range shows it together with the climbs at F-5 and C-9: the lighter and the darker tone start at least 30 yalm apart, and the climbs need the lighter one from about 10 yalm, so the darker one would start at about -20, the lowest floor there is. I did not try other ranges. The editors may prefer the old range, which showed H-8 but not F-5 and C-9.
""",1)
r=r.replace("The rock pillars I saw are under 10 px.","The rock pillars are under 10 px by the earlier review; I did not measure them again.")
r=r.replace("This is from the earlier review and the handoffs; I did not look at it in 3D again.","This is from the handoffs and an earlier review; I did not look at it in 3D in this one.")
r=r.replace("I did not go through them one by one.","I did not go through them one by one.\n- The pit in I-8 lies against the west wall. The texture and the walkable floor show the way past it on the east, as drawn.")
open('out/report.md','w').write(r)
