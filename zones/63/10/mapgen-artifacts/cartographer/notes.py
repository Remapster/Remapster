import json
h=json.load(open("out/handoff.json"))
for e in h:
  if e["id"]=="lava-pools":
    e["text"]="F001: the 19 lava pools now have closed wall lines, wall-1 to wall-19, and the floor is cut out inside them. Decorator: take out the thin edges of lava-1 to lava-19, keep the ochre fill (rm-f-canopy) and fit it to these lines, as they differ a little from the texture. The rock inside wall-13 stays floor, without fill. The pools have no data-hole or data-pit mark on purpose: that would fill them brown. The five large pools are one shape, turned and moved, and so are the seven in the small caves. The arms of the large ones are drawn a little wider than they are, so that lava shows between the lines. The six small pools at the hall's walls are drawn up to the cave wall; in the data 1 to 3 px of rock lie between. The game map draws no pools."
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"All 19 lava pools have a closed wall line (rm-s-wall) and the floor is cut out inside. They have no hole or pit mark, so the ochre can stay. Same pools have the same drawing: one shape for the five large ones, one for the seven in the small caves. I could not see 63/2 and 63/4 from this sandbox, so I followed the finding's description of them. Removing the thin edges and fitting the ochre fill to the new lines is left to the decorator (handoff lava-pools).","changed":["floor-1","wall-t99ff0","wall-t86118","wall-t961bb"]+[f"wall-{i}" for i in range(1,20)]}],open("out/replies.json","w"),indent=1)
open("out/report.md","w").write("""# Lebros Cavern, 63/10, round r1

- F001, fixed: the 19 lava pools have closed wall lines (`wall-1` to `wall-19`) and the floor is cut out inside them. The ochre fill and the removal of the thin edges are the decorator's.
- The five large pools are one shape, turned and moved; so are the seven in the small caves. The arms of the large ones are a little wider than in the data, so that lava shows between the lines.
- The six small pools at the hall's walls are drawn up to the cave wall. Five points were added to the wall lines where they meet; the wall's course is the same.
- One pool sliver near (974,1141), about 2 px wide, is left out.
- The rest of the cave is as in r0: one natural floor, six rock masses, and three open passages to map 63/8 that the game map draws closed.
- Checks: `lint`, `reach` and `doors` are clean. `drops` lists 21 places without a line, none of them at a pool. Most are slopes of about 1 yalm in the south-east ring and the west chamber; the tallest, 3.4 yalm, is a rock at the cave wall near (1199,1170).

## Unsure

- Maps 63/2 and 63/4 are not in this sandbox, so the match with them is not checked by eye.
- Beside the large pools the strip of rock to the cave wall is only 3 to 4 px, so the two lines run close together there.
- The height tone is at its default; the north and west caves hardly differ in colour from the hall.
""")
