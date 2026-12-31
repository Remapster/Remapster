import json
f="out/drawing.svg"; s=open(f).read(); assert s.count("L1029,1036 ")==2
open(f,"w").write(s.replace("L1029,1036 ","L1029,1035 "))
rocks=["wall-%d"%i for i in range(3,10)]
h=json.load(open("out/handoff.json"))
h=[e for e in h if e["id"] not in("rocks-big-cave","spur-big-cave")]
h+=[{"id":"rocks-big-cave","for":["decorator","reviewer"],"applies_to":{"box":[1122,986,1190,1062]},
"text":"wall-3 to wall-9 are seven solid rocks that stand free in the big cave, 2 to 7 yalms high (W-08, F002). The game map leaves them out. They have bare paper inside and are no holes or pits, so they have no mark. People walk round each, also between the rock and the cave wall. The slim rocks elsewhere, 4 to 6 px thick, such as at (1034, 1011), and the ice spikes have no line on purpose."},
{"id":"spur-big-cave","for":["decorator","reviewer"],"applies_to":{"box":[1014,1025,1034,1044]},
"text":"The rock spur of wall-t40790 now reaches east to x 1032 (F003). The way south of it, into the south tunnel, is narrow, about 6 px of floor, but open: keep it free."}]
json.dump(h,open("out/handoff.json","w"),indent=2)
json.dump([{"id":"F002","reply":"fixed","text":"Each of the seven rocks has one closed rm-s-wall along its steep edge in the height map, the floor is taken out inside, and there is no mark. The floor between the rocks and the cave wall is open. The slim rocks and the ice spikes stay without a line.","changed":["floor-1"]+rocks},
{"id":"F003","reply":"fixed","text":"The wall now runs round the spur, out to (1032, 1033), between y 1027 and 1035. The floor's edge follows it, and the way south of it is open.","changed":["wall-t40790","floor-1"]}],open("out/replies.json","w"),indent=2)
open("out/report.md","w").write("""# Leujaoam Sanctum, map 69/6, round r0 of the regeneration

No remarks were open for the cartographer. Two findings were, and both are fixed. The rest of the drawing is as it was.

## Changed
- **F002**: the seven free-standing rocks in the big cave are drawn, `wall-3` to `wall-9`: closed natural outlines along their steep edge in the height map, with no floor inside and no hole or pit mark.
- **F003**: `wall-t40790` runs round the rock spur at the west end of the big cave, 15 px further east than before. The way south of it stays open.

## Left out on purpose
- The slim rocks in the other caves and in the west of the big cave, 4 to 6 px thick, and the single ice spikes. I looked over the height map of the whole map for more rocks of the size W-08 means and found none.
- The drops `svgq finish` still lists: the four tall ones, 6.8 to 6.9 yalms, are single ice spikes. The others are up to 1.9 yalms, or have a drawn line just beside them. I read those from the list and did not look at each one.
- `svgq doors` reports a wall through all five doors. These are the tunnel's two side walls; nothing crosses the way.

## Unsure
- The rock at about (1034, 1011) is 10 px long but only 5 to 6 px thick. I left it out, as F002 sets the slim ones aside; W-08 could be read either way.
- Whether both ledges can be dropped down in the game. That is read from the heights only, as in the last run.
""")
