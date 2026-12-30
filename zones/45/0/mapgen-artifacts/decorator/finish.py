import json
json.dump([{"id":"F002","reply":"fixed","text":"crystal-ridge-1 is out, with its group crag-of-mea, which was then empty. Nothing is drawn in its place. Texture, height map, 3D view and game map show no crystal chain there, only low rock steps that cross the old line, and the preview shows plain floor.","changed":["crystal-ridge-1","crag-of-mea"]}],open("out/replies.json","w"),indent=2)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="crag-not-drawn":
        e["text"]="The Crag of Mea of the original, landmark and label, is left out, and so is the crystal chain north of it, at (1167, 591) to (1167, 639) (F002): the texture shows plain ground and the game map draws and names nothing there."
json.dump(h,open("out/handoff.json","w"),indent=2)
r=open("out/report.md").read()
a=r.index("An alternate of"); b=r.index("## Changed against")
r=r[:a]+"""An alternate of 117/0, run again for a regeneration ticket: the original changed on master. There were no remarks and one finding, F002.

## This run
- F002, fixed: the crystal chain at I-5 (crystal-ridge-1) is out, with its group, which was then empty. It came over with the original's last change, but this zone has no chain there: texture, height map, 3D view and game map show none. Nothing is drawn in its place.
- The rest of decor.svg, and labels.json, are unchanged.
- Looked at the preview of the whole map beside the game map. The label and leader checks are clear.

"""+r[b:]
r=r.replace("landmark, label and leader removed.","landmark, label and leader removed, and in this run the crystal chain north of it.")
open("out/report.md","w").write(r)
