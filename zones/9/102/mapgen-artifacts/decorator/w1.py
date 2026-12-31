import json
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="shrine-half": e["text"]="The shrine is drawn as the data has it: the north half. Its straight side lies on y 1306, on the straight side of the cartographer's wall-tb55d7, so the two share one line; decor-check names this and it is meant. Nothing is drawn in the half-round opening south of it until an editor has answered: what does one see there in the game?"
json.dump(h,open("out/handoff.json","w"),indent=1)
r=open("out/report.md").read().replace("round r0","rounds r0 and r1")
r=r.replace("## Drawn","""## Round r1
- The drawing now has the opening south of the shrine and five half-round pillars in the south room. The shrine's straight side lies on the edge of the opening, so it stays as it was.
- The four stumps are a little smaller and 1 px farther in, to keep clear of the new pillars.
- The rest is unchanged.

## Drawn""",1).replace("what stands south of it","what one sees in the opening south of it")
open("out/report.md","w").write(r)
