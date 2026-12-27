import json
json.dump({"format":"remapster-review-delta/1","summary":"The three maps fit together and look like one hand. Passages line up, are open and dashed alike; streams, huts, rocks and doors are drawn the same way. Nothing is open.","new":[],"changes":[
dict(id="F004",status="fixed",why="Both streams on 65/3 are now green, with the pond fill and thin edge of 65/1, and run under the walkways."),
dict(id="F010",status="fixed",why="The sides of the way out on 65/2 are dashed and fade out, as on 65/1 and 65/3. It is no duplicate of F001: that one was about the piece past the edge, which was missing; this one about how its sides are drawn."),
]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r3, zone 65 (Mamook)

F004 and F010 are fixed. No finding is open and there is no new one.

F010 is no duplicate of F001. F001 was about the missing piece past the edge of 65/2, F010 about its solid sides.

## For the editors

- **The streams in the courts of 65/1 and 65/3.** The game map shows them on neither map, and in 3D the beds look like dark, leafy mud. They are drawn on both now. You may want them off both.
- **Their colour.** Both maps have the green of ponds, as the beds are closed at both ends. If you count them as rivers, both maps have to change (S-03).
- **How 65/1 and 65/2 join.** passages.json has no passage between them. The caves behind the doors `_1t1` on 65/1 and `_1t0` on 65/2 have the same shape, so I take it for a warp there. That is a guess.
- **The fronts of the four big huts on 65/3** are a little thicker than on 65/1, from short walls beside them. It is a blemish, which the reviewer of 65/3 has said is raised there, so I raised nothing.
""")
