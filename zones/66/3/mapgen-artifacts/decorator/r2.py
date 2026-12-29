import json
h=[e for e in json.load(open("out/handoff.json")) if e["id"]!="corner-planks-left-out"]
for e in h:
    if e["id"]=="hut-drawn":
        e["text"]="The hut is drawn as its eight-sided deck, with the six-sided hut on it as the inner line, paper inside (F005). The game map does not draw it, but its wall bulges round this spot. The hut stands half in the rock, so it lies over wall-4 on purpose: compose opens the wall there and the wall ends meet the deck. decor-check reports it. The long upper storey, which hangs over the terrace on both sides, is left out: people walk under it."
h.append({"id":"trees-moved","for":["reviewer"],"text":"Seven conifers stand for the seven big trunks on the court floors (F006). The symbol is about 50 px tall and the courts are narrow, so six stand beside their trunk to keep clear of the lines. True trunk, then drawn foot: tree-1 (834, 902), (830, 912); tree-2 (968, 959), (963, 959); tree-3 (1029, 1016), (1023, 1018); tree-4 (1040, 826), (1035, 849); tree-5 (1090, 956), the same; tree-6 (881, 1156), (891, 1170); tree-7 (935, 1142), (936, 1160). All are 10 % smaller than the stencil, the most L-06 allows.","applies_to":{"box":[815,800,1106,1172]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([
{"id":"F005","reply":"fixed","text":"hut is now the eight-sided deck, 26 px wide, and hut-roof the six-sided hut on it, both measured in 3D from above. My sandbox does not show 66/7, so please compare the two for size and inner line.","changed":["hut","hut-roof"]},
{"id":"F006","reply":"partly","text":"All five trunks are conifers in 3D and are drawn. The height map shows two more of the same kind, at (834, 902) and (935, 1142); I checked them in 3D and drew them too, so there are seven. At 90 % of its size the symbol is still about 50 px tall, and only tree-5 fits clear of the lines right at its trunk. The others are moved: tree-2 and tree-3 by 5 to 6 px, tree-1 by 11, tree-6 by 17, tree-7 by 18 and tree-4 by 24. I could not see how 66/9 solves this. If true place matters more than size, about half size would bring them nearly back to their trunks, but L-06 does not allow that.","changed":["tree-1","tree-2","tree-3","tree-4","tree-5","tree-6","tree-7"]}
],open("out/replies.json","w"),indent=1)
open("out/report.md","w").write("""# Mamool Ja Training Grounds, map 66/3: decorator, round r2

There are no remarks. This round had two findings.

- **F005, fixed:** the hut is now its eight-sided deck with the six-sided hut on it, in place of two circles.
- **F006, partly:** the big trees are drawn as conifers. There are seven, two more than the finding lists. Six stand 5 to 24 px beside their trunks, because the symbol is too tall to fit there clear of the lines.

**Drawn before:** the pond in the east cave (F002, settled).

**Left out, on purpose**

- Labels: the game map prints only the title, and there are no exits to other zones.
- Stairs: the texture shows no steps on the ramps.
- The smaller trees with thin trunks, the small stall and the tank in the south-east cave: the game map draws none of them, and no finding asks for them.

The small bridges at the court corners are now in the cartographer's drawing.

**Unsure**

- Maps 66/7 and 66/9 are not in this sandbox, so the likeness of hut and trees to theirs is not checked.
- The part of the hut inside the rock is measured from above, to about 2 px.
- The hollows at the court corners are one-way drops, but have no red arrows: there is no room for them.
- The short terrace at the west end of the north court seems out of reach. That is a question for the cartographer.
""")
