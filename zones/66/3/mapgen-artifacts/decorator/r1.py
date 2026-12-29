import json
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="east-cave-pit-kept":
        e["id"]="east-cave-pool-drawn"
        e["text"]="The hollow in the east cave is drawn as a pond (F002), over the whole space between wall-20 and the edge of floor-10. Towards the floor it has only the thin water edge; the rock side has the wall. It has no name, as the game map prints none."
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The pool is drawn as a pond, rm-f-pond, from the rock line of wall-20 to the edge of floor-10. The thin rm-s-water_edge runs along the floor side only, from 1173,919 to 1205,931. It has no name.","changed":["east-cave-pool","east-cave-pool-edge"]}],open("out/replies.json","w"),indent=1)
p="out/report.md"; s=open(p).read()
s=s.replace("decorator, round r0\n\nThere were no remarks and no findings.","decorator, round r1\n\nThere are no remarks. The one finding, F002, is fixed: the hollow in the east cave holds water and is now drawn as a pond, with a thin edge towards the floor. In round r0 I had taken it for a dry pit.")
s=s.replace("- Water: the only spot the data calls water is a dark hollow in the east cave. It stays a pit.\n","")
open(p,"w").write(s)
