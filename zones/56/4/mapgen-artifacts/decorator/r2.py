import json
t="""Both banks have the arrow in its full size, each across one ledge. North-east: across ledge-4 at (1099,993), from the bank at 15 yalm west to the hall's floor at 5 to 7. South-west: across ledge-2 at (1080,1062), from the bank at 16 yalm east to the floor at 5 to 8. The south one points east, not west: on the west side the arrow would run into the hall's wall. Heads and tails lie clear of water, pillar and walls. That people can drop there is taken from the finding: this folder shows the heights, not whether the game lets them."""
json.dump([{"id":"F005","reply":"fixed","text":t,"changed":["one-way-north","one-way-south"]}],open("out/replies.json","w"),indent=1)
p="out/report.md"; s=open(p).read()
s=s.replace("(Periqia), r1","(Periqia), r2").replace("No remarks and no findings this round.","No remarks. One finding this round, F005, answered below.")
a=s.index("- One-way arrows: none"); b=s.index("- The data has a trap door")
s=s[:a]+"- One-way arrows: the heights fit a drop at both ledges, but that people can drop down there rests on F005; nothing in this folder shows it.\n"+s[b:]
s=s.replace("## Unsure of","""## Round r2
- F005: two one-way arrows in the big cavern, one from each bank down to the hall's floor. The north one points west, the south one east, where there is room for the whole arrow.
- The floorplan's change (the narrow door _jk2) touches nothing of mine.

## Unsure of""")
open(p,"w").write(s)
