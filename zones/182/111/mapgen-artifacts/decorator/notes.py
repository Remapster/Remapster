import json
ids=["spire-bay-g6-nw","spire-bay-g6-ne","spire-bay-g10-nw","spire-bay-g10-ne","spire-bay-g10-sw","spire-bay-g10-se","spire-bay-j9-sw","spire-bay-j9-se"]
json.dump([{"id":"F001","reply":"fixed","text":"The texture map and the 3D views show all eight spires. Each is now a square landmark with the paper colour inside, 13 px wide: the outer part of its foot, ending at the corner of the bay, so the floor stays free and the wall unbroken.","changed":ids}],open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="rim-spires":
        e["text"]+=" The eight spires at the corners of the bays are in the entry bay-spires."
h.append({"id":"bay-spires","for":["reviewer"],"text":"The eight small squares at the outer corners of the four bays (G-6 north, fountain terrace north and south, J-9 south) are tall stone spires, asked for in F001 and ticket-2026-12-31. Their real feet are about 19 px wide and reach about 6 px over the corner of the bay; they are drawn 13 px wide on purpose, so that they end at the corner.","applies_to":{"box":[785,656,1399,1424]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
p="out/report.md";s=open(p).read()
s=s.replace("There was no feedback and there were no findings. The map","""This run is for a regeneration ticket, with one remark and one open finding on the same thing.

- **ticket-2026-12-31** and **F001**: checked, and it holds. The texture map shows the eight square feet and the 3D views show the tall spires with their gold band. Each is now a small square landmark with the paper colour inside, at the outer corners of the bays of G-6 (north), the fountain terrace (north and south) and J-9 (south). Nothing else was changed.

## What is drawn

The map""")
s=s.replace("and the ten stone spires on the round rims of J-5 and G-6.","the ten stone spires on the round rims of J-5 and G-6, and the eight tall spires at the corners of the four bays.")
s=s.replace("## Unsure\n","## Unsure\n\n- The bay spires are 13 px wide, though their feet are about 19 px, so that they stay off the floor. They therefore look smaller than the rim spires, which are lower in the game.",1)
open(p,"w").write(s)
