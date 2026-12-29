import json
banks=[(850,935,875,960),(850,975,862,987),(914,1074,926,1086),(914,1146,926,1158),(929,910,941,922),(850,858,862,870),(862,807,1005,818),(1030,806,1042,818),(978,1298,990,1310)]
h=[{"id":f"bank-cut-{i+1}","for":["reviewer"],"meant":True,"text":"The data cuts through the top of a rock bank here, about 8 yalms up. It is no way to another map, so no floor and no opening is drawn.","applies_to":{"box":list(b)}} for i,b in enumerate(banks)]
A=["decorator","reviewer"]
def a(i,t,b,f=A): h.append({"id":i,"for":f,"text":t,"applies_to":{"box":b}})
a("game-map-differs","The game map draws only a patch of treetops, no paths. All walls and floor come from the height and texture maps.",[824,779,1170,1421])
a("bank-line","The rock banks rise in one or two steps. One line is drawn, along the upper edge at about 4 yalms; the lower step of the same bank has none.",[856,812,1168,1388])
a("passages","Five passages: west (856, 844) and north (1016, 812) to 264/4, west (920, 1100) to 264/0, west (984, 1356) and south (1080, 1388) to 264/9. Each is an open cut between banks, closed by a door of bushes, so its sides are marked as not covered.",[824,779,1170,1421])
a("fallen-log","The two lines that end in the open are the sides of a hollow fallen log people walk through, from north-west to south-east. A log drawn there would make the lines clear.",[944,1020,978,1060])
a("hollow-tree","The round bay is the inside of a big hollow tree, open to the south. It needs a landmark to make sense.",[1048,816,1112,880])
a("mounds","The knobs at the corners of the island are steep rock mounds, 3 to 5 yalms high, that join its bank.",[1020,1289,1151,1363])
a("props-left-out","Two thin fallen poles at (1071, 1238) and (1003, 1277) are not drawn as walls.",[995,1230,1080,1284])
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Yorcia Weald [U], map 264/6, round r0

There were no remarks and no findings.

## What I drew
- One floor of natural ground: the forest paths and clearings. The rock banks stay bare land, as the surveyor asked.
- Walls from the traced lines, joined, with the gaps closed that the surveyor named. Each bank has one line, along its upper edge.
- Five passages, each with a short way beyond: two to 264/4, one to 264/0, two to 264/9. Their sides are solid, as each is an open cut between banks.
- The two sides of the hollow fallen log at (960, 1040), by hand from the pictures.
- The hollow tree at (1080, 850) as a round bay, open to the south.

## Left out on purpose
- The lower steps of banks that have two (8 traced lines, about 300 px).
- The level 1 pieces P224 and P81: they lie on the log.
- The other ways in the brief, at a height of about 8: they are bank tops.
- Two thin fallen poles in the lower clearing.

## Unsure
- That nobody gets up the banks was judged by the surveyor and not measured. If people can, floor is missing.
- The upper edge of a bank lies up to about 10 px behind its foot, so clearings look slightly wider than the flat ground.
- The lengths past the passages are the usual short piece, not measured on the next map.
- The strips between the log and the banks are drawn as floor; they are steep and may not be walkable.
- `svgq.py finish` still names drops: I read the list of the tallest ones, and took them for bank faces inside the line, props and bank tops. I did not look at each of the smaller ones.
""")
