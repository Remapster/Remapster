import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('decor-empty','trees-left-out')]
h[:0]=[
{"id":"trees-over-trunks","for":["cartographer","reviewer"],"applies_to":{"box":[745,930,1240,1178]},
"text":"Each of the seven trunks now has a conifer (tree-1 to tree-7). With its foot on the trunk, a tree covers the ledge north of it in most places, so each crown lies over its trunk instead and the foot stands 14 to 31 px south of it. The trunk rings wall-101 to wall-107 show faintly through the crowns. With the trees drawn they are no longer needed: I suggest taking them out and closing the floor under them. That goes against the answer to F001, so the reviewer decides."},
{"id":"no-names-no-water","for":["reviewer"],"applies_to":{"box":[700,840,1320,1215]},
"text":"labels.json is empty on purpose, and the trees are the only decor. The game map draws no water, landmark, building or name here. There is no exit, and the two passages get no label (E-04)."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"Checked in 3D: all six are tall trees, and so is the thicker trunk at 759,1024, which the finding does not list. All seven have a conifer, at 90 % of its size. To keep clear of the ledges, each crown lies over its trunk and the foot stands 14 to 31 px south of it. I cannot see 66/9 from here, so its size and placing there may differ. The cartographer's trunk rings (F001) show faintly through the crowns; the handoff suggests taking them out.","changed":["tree-%d"%i for i in range(1,8)]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator report, map 66/1, round r1

**F004, the big trees: fixed.** Seven conifers (tree-1 to tree-7), one for each big trunk on the arena floors. In 3D all seven are tall trees, the thicker one at 759,1024 too, which the finding does not list. In r0 I had left the trees out because they covered the ledges. Now they are at 90 % of their size, with the crown over the trunk and the foot 14 to 31 px south of it, and they cover no ledge or wall.

**Still not drawn:** the water tank in the north-east cave (about 7 px wide, not on the game map), one-way arrows at the 14 corner hollows (too long for them) and stairs (none found). The game map has no names inside its frame, so there are no labels.

**Unsure**

- The trunk rings the cartographer drew for F001 show faintly through the crowns. I suggest taking them out; the reviewer decides.
- I cannot see 66/9, so the size and placing of the trees there may differ.
""")
