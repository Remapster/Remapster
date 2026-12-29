import json,pathlib
r=pathlib.Path(__file__).resolve().parent.parent
p=r/'out/review-delta.json'; d=json.loads(p.read_text())
d["summary"]="The map is clean. The large isles have full coast lines again, each in one piece to the frame, and only the small islets are pale. Sharug Isle with its floor, the names and the sea are as they were, and nothing is left to fix."
d["remarks"]={}; d["new"]=[]
d["changes"]=[
{"id":"F005","status":"fixed","why":"All eight coasts run to the frame as one line each, and the decorator's 16 ends are gone, so there are no dots, gaps or thin ends left. It is not a duplicate: F001 was about the strength of the coasts and F003 about the headland, this one about the joins."},
{"id":"F006","status":"fixed","why":"The 19 lines named have the full line on the finished map; the 21 small islets and coast-islet stay pale. This goes before what I asked in F001 for the large isles."},
{"id":"F007","status":"fixed","why":"The 16 pieces are taken out, as the walls now reach the frame themselves at full strength. No coast changes its strength on its way to the edge, and coast-islet stays pale."}]
p.write_text(json.dumps(d,indent=1,ensure_ascii=False))
(r/'out/report.md').write_text("""# Review r0 of map 79/3, Caedarva Mire, after the zone review

All 75 cells looked at. F005, F006 and F007 are fixed. No new finding.

- F005 is not a duplicate of F001 or F003: it was about the dots at the joins, not about the strength of the coasts or the headland. It is closed as fixed.
- F006 takes back what I asked in F001 for the large isles. I followed the zone review, as it sees all maps of the zone and I see this one only.

## Flagged by the tools, and fine

- The loose ends in lint are ledges that stop where the ground can be walked, and coasts that end at the frame.
- Doors _27b and _275, the floor as an island and the drops beside the floor: as in the earlier reviews, nothing there has changed.

## What I am unsure of

- F-03 and S-02 say that every part nobody can reach has lines of half opacity; S-04 says that coast looks like a wall also where nobody can walk. The large isles now follow S-04. The style guide could say which one counts for a large isle, and from what size an islet is pale. Here wall-135, about 46 by 34 px, is pale and wall-105, about 34 by 84 px, is full.
- I can not see maps 79/1, 79/2 and 79/4 from here, so I have not checked that the lines match theirs.
- The floor is larger than on the game map, by up to about 15 px. The data counts that ground as walkable, but no bank stands at most of its edge. Somebody who can stand there in the game could settle it.
""")
