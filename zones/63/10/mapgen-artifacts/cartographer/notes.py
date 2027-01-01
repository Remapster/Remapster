import json
p="out/handoff.json";h=json.load(open(p))
ids=["wall-3","wall-4","wall-8","wall-9","wall-11"]
h.insert(0,{"id":"pool-openings","for":["decorator","reviewer"],
 "applies_to":{"box":[960,974,1138,1088]},
 "text":"F002, ticket-2026-12-31: the two arms of the five large lava pools (wall-3, wall-4, wall-8, wall-9, wall-11) end earlier, so that the rocks inside open to the hall. The lines are 7 px apart there, at wall-3 from (992,986) to (992,993). The tip of the lower arm also stands back from the neck between the two rocks, now about 5 px wide. Decorator: fit the fills of lava-1 to lava-5 to the new lines; nothing else of the pools changed. Reviewer: one arm ends about 3 px before the lava does in the texture, on purpose, and drops lists that spot on some of the pools."})
json.dump(h,open(p,"w"),indent=2,ensure_ascii=False)
json.dump([{"id":"F002","reply":"fixed","text":"Both arms of each large pool end earlier. Their lines are now 7 px apart at the opening (wall-3: (992,986) to (992,993)), the same on all five, as they are still one shape, turned and moved. The neck between the two joined rocks was pinched too, 2 px between the lines; the same arm tip now leaves about 5 px, as in the texture. The holes in floor-1 follow the lines. In the preview the rocks read as open to the hall. The fills of lava-1 to lava-5 are left to the decorator (handoff pool-openings).","changed":ids+["floor-1"]}],open("out/replies.json","w"),indent=2)
open("out/report.md","w").write("""# Lebros Cavern, 63/10, round r0 of the run for ticket-2026-12-31

- F002 and ticket-2026-12-31, fixed: the two arms of the five large lava pools (`wall-3`, `wall-4`, `wall-8`, `wall-9`, `wall-11`) end earlier. Their lines are 7 px apart at the opening, where they were 3 to 4 px apart. The five are still exactly one shape, turned and moved, and the holes in `floor-1` have the same points.
- Beyond the remark: the neck between the two joined rocks was only 2 px wide between the lines, which shut off the inner rock. The tip of the same arm now leaves about 5 px there, as in the texture.
- Nothing else is changed. The fills of `lava-1` to `lava-5` are the decorator's.
- Checks: `lint`, `reach` and `doors` are clean. `drops` lists 30 places without a line beside walked floor, the tallest 3.1 yalm. Some are at the large pools: at the ends of the shortened arms, and along their outer edge, which was not changed. The others I did not look at again in this round.

## Unsure

- One arm of each large pool now ends about 3 px before the lava does in the texture. Ending it later would leave a tip that is all ink.
- The strip of rock between the large pools and the cave wall is only 3 to 5 px wide in places. That is close to the data, but the way round to an opening looks narrow there.
- The preview was made without the decorator's new fills, so how the lava looks in the shorter arms is not checked.
- Maps 63/2 and 63/4 are not in this sandbox, so the match with their pools is not checked by eye.
""")
