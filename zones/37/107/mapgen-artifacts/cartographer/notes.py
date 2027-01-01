import json
H=json.load(open("out/handoff.json"))
for e in H:
    if e["id"] in("west-bays","east-bays"):
        s=e["id"][:4]; w="wall-t96f8b.2" if s=="west" else "wall-tbc3e5.2"
        e["text"]=(f"The four outer bays of the {s} chamber are closed off by the pillars and the shaft. They are the lower, sloping part of the chamber's wall, which the data counts as floor. Judged from the 3D view, nobody gets onto them; not tried in the game. Their own line, {w}, is marked as unreached (F-03), so it is paler on purpose; the floor is plain. The outline of the shaft along them keeps full strength, and so do the two northern bays, which join the corridor.")
    if e["id"]=="map-marker":
        e["text"]=e["text"].replace("a closed outer bay","an outer bay nobody reaches (pale lines)")
json.dump(H,open("out/handoff.json","w"),indent=2)
ids=[f"{w}.{i}" for w in("wall-t96f8b","wall-tbc3e5") for i in(1,2,3)]
json.dump([{"id":"F001","reply":"fixed","text":"Each chamber's wall is now three pieces that meet at the pillar tips, with no point moved. The middle piece (wall-t96f8b.2, wall-tbc3e5.2) bounds only the four outer bays and has data-unreached=\"1\". The pieces .1 and .3 with the two northern bays, and the shaft outlines wall-1 and wall-4, keep full lines. The floor is unchanged.","changed":ids}],open("out/replies.json","w"),indent=2)
p="out/report.md"; t=open(p).read()
t=t.replace("No remarks and no findings were open.\n","""This run is for a regeneration ticket. Only the lines of the outer bays changed.

## Remarks and findings
- ticket-2026-12-31, F001: done. In both chambers the line round the four outer bays is a piece of its own, marked as unreached, so the finished map draws it at half strength (F-03). The two northern bays, the corridor walls and the shaft's outline keep full lines. No point moved, and the floor is as it was.
""",1).replace("## Drawn","## Drawn in the earlier run, and kept")
t=t.replace("nobody reaches the four behind the pillars.","nobody reaches the four behind the pillars, and they are pale for that reason; nobody has tried it in the game. The marker map_to_g of the data lies in one of them, in the east.")
open(p,"w").write(t)
