import json
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="east-gate-nameless":
        e["text"]="The way out in the east wall has no label and no arrow yet (F003). features.geojson gives zone 267 as where its marker leads, but no file here has that zone's name, and exits.json lists no exit. Once the exit is in the data with its name, the label fits on the paper east of the gate or, if it is long, above or below the way."
json.dump(h,open("out/handoff.json","w"),indent=1)
p="out/report.md";s=open(p).read()
s=s.replace("The way out in the east has no name, as no file here gives one.","The way out in the east leads to zone 267 by its marker, but no file here gives that zone's name, so it has no label yet (F003).")
s+="""
## Round r1

There were no findings for the decorator. The four square halls got notches in their walls; no shape or label of mine touches them, and decor.svg and labels.json are unchanged. Only the note on the way out in the east is new.
"""
open(p,"w").write(s)
