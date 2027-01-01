import json
p='out/handoff.json'; s=open(p).read()
s=s.replace("(data-covered no, found so on master)","(data-covered no, as the drawing placed for this run had it)"); open(p,'w').write(s); json.loads(s)
json.dump([
{"id":"F005","reply":"fixed","text":"The seven rings wall-101 to wall-107 are out, and their seven holes in floor-1 are closed: the ground runs on there. Nothing else in the drawing changed. The preview here holds no trees, so I have not seen the crowns over the new floor.","changed":["wall-101","wall-102","wall-103","wall-104","wall-105","wall-106","wall-107","floor-1"]},
{"id":"F003","reply":"question","text":"Not changed. My last run left data-covered=\"yes\" on floor-3; the drawing placed for this run has \"no\", and nothing here says who set it or why. The message of this run asks me to take back none of the changes made on master, and E-02 of 2026-12-30 wants solid sides in a cave but for the stretch under a gate. Against that, floor-4 is dashed, and your 3D check found the same gate at both ways. Was the \"no\" an editor's choice? If not, \"yes\" on floor-3 makes the two alike; if it was, floor-4 may need \"no\" too.","changed":[]}
],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
i=s.index("## Round r1")
s="""# Cartographer's report, 66/1 Mamool Ja Training Grounds, regeneration ticket, r0

## This round

- ticket-2026-12-31 and F005, fixed: the seven trunk rings (wall-101 to wall-107) are out and their holes in floor-1 are closed. Nothing else in the drawing changed; the trees are the decorator's and stay.
- F003, a question, nothing changed: the way to 66/3 (floor-3) has solid sides, the way to 66/4 (floor-4) dashed ones. My last run set both to dashed, and somebody set floor-3 to solid since. I left it, because this run is to take back no change made on master. An editor or the reviewer has to say which look is right for both.
- Handoff: the entries on the trunks and the passages are brought up to date.

"""+s[i:].replace("## Round r1","## Last run, round r1",1).replace("- F001, fixed: the seven tree trunks have small closed outlines.","- F001, fixed then: the seven tree trunks got small closed outlines. They are out again now (F005).").replace("- F003, fixed: the sides of the ways past both passages are dashed.","- F003, fixed then: the sides of the ways past both passages were dashed. See this round.")
s=s.rstrip()+"\n- Whether the solid sides of the way to 66/3 are meant (F003).\n- How the crowns look without the rings: the preview here has no trees.\n"
open(p,'w').write(s)
