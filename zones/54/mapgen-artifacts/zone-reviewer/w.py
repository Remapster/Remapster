import json
def f(cell,box,ids,sev,cat,title,text): return dict(map="54/2",role="decorator",cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
new=[
f("D-5",[64,438,1984,842],["coast.north-west","coast.north-east","water.sea"],"medium","wrong","The northern coast is assumed too, yet runs at full strength to both edges of the map",
"The remark assumed-coast wants coast that no data shows to fade out where the data ends. That is done in the south, but not here. The texture and the 3D view of the whole zone show land and water only from about x 832 in the west to about x 1344 in the east; past that there is neither, up to both edges, and the game map has no coast there. The neighbouring maps do not show this coast either, and in part they speak against it: the tunnels of 54/1 at about (1860-1984, 480-590) and of 54/3 at about (410-500, 880-980) lie in this sea. On 54/1, 54/10 and 54/11 the coast ends soon after the data does. Right is the same as in the south of this map: let coast.north-west end a short way west of x 832 and coast.north-east a short way east of x 1344, both fading, and let water.sea fade out there with them. The coast beside the reef, at about (850-918, 560-608) and (1216-1306, 684-842), stays."),
f("D-8",[430,880,704,1090],["coast.south-west","water.sea"],"low","correctness","The coast between maps 54/3 and 54/2 leaves two tunnels of other maps in the sea",
"Between the headland of 54/3 and the reef nobody reaches, from about (440, 992) to (704, 1078), coast.south-west is assumed: the 3D view of the whole zone shows neither shore nor water there. The tunnel of 54/3 at about (410-500, 880-980) and that of 54/9 at about (530-620, 970-1040) come out north of the line, in the sea, though both run through rock. Let the line fade out east of the headland and again west of the reef, or run north of both tunnels, and let water.sea follow it. The headland, the cove and the south point, which follow 54/3, stay."),
]
json.dump({"format":"remapster-review-delta/1","summary":"The passages between the eleven maps are open and in line on both sides, and names, wrecks and reefs still agree. On 54/2 the assumed coast in the south now fades out as asked, and the shore of 54/3 is kept. Its northern coast is just as assumed and still runs at full strength to both edges of the map; a smaller stretch leaves two tunnels of other maps in the sea.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review of 54, r0

All eleven maps were looked at whole beside the game map, and the passages from both sides. Only 54/2 has changed. There are two new findings, both on 54/2 for the decorator: one medium, one low. No finding was open.

The south of 54/2 is as the remark assumed-coast asks: coast and sea fade out below about y 1300 in the south-west and y 1500 in the south, and the shore that follows 54/3 is kept.

## What I am unsure of

- **The northern coast of 54/2 (medium).** The remark names only the south. I took its reason to hold for the north as well, as no data and no other map shows that coast. The severity follows the remark, which calls the same fault medium. If the editors left the north out on purpose, the finding can be withdrawn.
- **My earlier finding F009** asked for full strength on these same coast lines. That was right for coast the data shows; I did not check then how far the data goes.
- **The tunnels in the sea (low).** They lie under the ground, and I judged by the plan and a view from above. How the land really runs there, no data says.
- **Solid and dashed sides of passages** still differ between some maps, such as 54/1 and 54/4, 54/2 and 54/6, 54/5 and 54/10. All are open and in line, so I raised nothing.
- **Dead ends** on 54/5, 54/6, 54/9 and 54/10 are closed on the game map too. A warp there would not be in passages.json.
""")
