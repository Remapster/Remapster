import json
ids=[f"rubble-{k}-{i}" for k in("north","northeast","southeast") for i in range(1,5)]
ids.remove("rubble-north-1")
json.dump([{"id":"F003","reply":"partly","text":"Done: how the stones sit with the new wall line. They hid most of it, so they are moved clear of it: one stone behind the line, two and a small one in front, the same at all three heaps. Two stones of each heap are also a little shorter, to fit. Number (4) and classes (rm-f-rock, rm-s-decoration) are as before. Not done: the comparison with 28/2. My folder does not hold that map's drawing either, so whether the stones are alike is still open. It needs the decor.svg of 28/2, or its rubble shapes, in this folder; then I can match them.","changed":ids}],open("out/replies.json","w"),indent=1)
p="out/handoff.json"; h=json.load(open(p))
for e in h:
    if e["id"]=="rubble-marks":
        e["applies_to"]["box"]=[883,745,909,794]
        e["text"]="The three heaps of stones are drawn although the game map shows none: rubble 2 to 4 yalm high blocks these corridors, seen in 3D. They are plain drawn shapes, not the rock stencil (L-09). The stones lie on both sides of the wall line across the way and leave it free on purpose, so that the way reads as shut (E-01). The other two heaps are at (1152, 892) and (1152, 1284)."
h.append({"id":"rubble-match-28-2","for":["reviewer","editor"],"text":"Open (F003, Z-01): the stones have not been compared with those on 28/2, as the decorator's folder does not hold that map. Someone who has both maps should compare them, or the decor.svg of 28/2 should be placed in this folder for the next round.","applies_to":{"box":[883,745,909,794]}})
json.dump(h,open(p,"w"),indent=2)
open("out/report.md","w").write("""# Decorator's report, Sacrarium 28/1, r0

This run is for the ticket about the ways closed by rubble. There were no remarks and one finding.

- **F003, partly done**: the cartographer's new wall lines cross the three ways at the heaps, and the old stones hid most of each line. The stones now lie clear of it, one behind and three in front, alike at all three heaps. Two stones of each heap are a little shorter than before.
- **Not done**: matching the stones to those on 28/2 (Z-01). That map's drawing is not in this folder, so nothing was compared.
- **Unchanged**: the stairs, the chamber steps and the label and arrow to Misareaux Coast. There is no water, and the game map shows no landmark.

## Unsure

- Whether the stones look like those on 28/2. With that map's decor.svg here they can be matched.
- The ladder shaft has no label, as the game map names nothing there. Where the ladder leads is not known from the data here.
""")
