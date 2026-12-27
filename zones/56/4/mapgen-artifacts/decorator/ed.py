import json
p="out/handoff.json"; h=json.load(open(p))
json.dump([e for e in h if e["id"]!="east-chamber-west-deck"],open(p,"w"),indent=1)
p="out/report.md"; s=open(p).read()
a=s.index("## For the cartographer"); b=s.index("## Unsure of")
s=s[:a]+"""## Round r1
- The cartographer closed the west deck of the east chamber, which has no stairway (F002). My handoff entry on it is settled and taken out.
- The other changes (ledge-12, two nooks of the cavern, the sides of one passage) touch no water and no stairs. decor.svg and labels.json are as in r0.

"""+s[b:]
s=s.replace("(Periqia), r0","(Periqia), r1")
open(p,"w").write(s)
