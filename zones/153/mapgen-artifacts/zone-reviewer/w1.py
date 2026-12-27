import json
c=[("F001","The trunk has one closed natural line, with paper and the tree symbol inside and a strip of floor all round. It lies on the foot of the trunk in the texture and reads like the two trees of 153/1."),
("F002","The four mounds have ledges that follow the steep edges in the height map, start at the wall and taper out, as on 153/1. The fifth one, in F-5, is right too."),
("F003","In G-4, F-7, G-7 and G-9 a single wall runs along the foot of the bank and no floor is left behind it, as on 153/1. F-5 is drawn the same way."),
("F004","The shore lines are soft curves at full width and the fill follows them. Next to 153/1 they look like one hand."),
("F005","The edges of the stream, the west pond and its island are curved and at full width, and the fills follow. Next to 153/1 they look like one hand.")]
json.dump({"format":"remapster-review-delta/1","summary":"All five findings are fixed, and the four maps now look as if one hand drew them. The passages on the two changed maps are still open and line up with their neighbours. Nothing new.","new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in c]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, zone 153

I looked at the two changed maps, 153/2 and 153/3, whole and at each spot of the open findings, and compared them with my pictures of 153/1 from r0. All five findings are fixed. There are no new ones.

## What I am unsure of

- **The small shelf at the stream on 153/3** (ledge-8, G-6). It is still a closed strip, while 153/1 has one wall along the water at the same piece. The cartographer asked whether it should go the same way: to match 153/1, yes. The reviewer of 153/3 says it has a finding of its own, so I raise no second one. I cannot see that finding from here.
""")
