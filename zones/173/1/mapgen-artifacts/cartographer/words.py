import json
json.dump([{"id":"F010","reply":"fixed","text":"Both rocks have a closed natural wall line round the foot the height map shows, with bare paper inside and their floor taken out of floor-1: wall-12 (x 524-544, y 1106-1123) and wall-13 (x 544-571, y 1141-1164). The way between wall-13 and the hall wall stays open, about 12 px at (566, 1172). The low mounds get none. The handoff hall-rocks asks the decorator to take out outcrop-1 and outcrop-2.","changed":["wall-12","wall-13","floor-1"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','a').write("""
# Regeneration ticket, 2026-12-31

- Remark hollows-with-water: the two west hollows are ponds. data-pit is off ledge-2 and ledge-3, and nothing fills them brown now. Lines, rims and walls are where they were, with no floor inside. The handoff west-ponds asks the decorator for the pond colour and takes back the older west-pits. What the sections above say about dry pits there no longer holds.
- F010: the two free-standing rocks in the hall have closed outlines, wall-12 and wall-13, and their floor is taken out. The decorator takes out outcrop-1 and outcrop-2.
- `svgq.py finish` still names one door and 42 low drops with no line. The door is the giant clam on open floor. The drops are up to 2 yalms; I did not go through them one by one, and most lie where the boulder plates left out on purpose are.

Unsure: two rock stubs at (525, 1248) and (1165, 1120) are 10 px from tip to tip and under 6 square yalms, at the lower limit of W-08. F010 does not name them, so they have no line.
""")
