import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
  if e['id']=='plants':
    e['text']+=" In the conflux arena the strip of sand is narrow: the tree stands at its west edge, and the tips of the bush reach a few px over its south-west edge, as the shrubs in the texture map do."
h.append({"id":"basin-edge","for":["cartographer","reviewer"],"applies_to":{"box":[738,846,814,922]},
"text":"The rim of the basin now shows as floor up to wall-2 (F001). wall-2 is a full wall line of 3 px, while S-04 gives a basin inside the floor a thin edge (rm-s-water_edge, the decorator's). It reads well enough as it is, so this is a choice: if the cartographer takes wall-2 out, the decorator has to add that thin edge on the same line."})
json.dump(h,open(p,'w'),indent=2)
json.dump([
{"id":"F001","reply":"fixed","text":"Checked: walkable.geojson and reachable.geojson both have the rim as floor on all four sides, up to the water. basin.rim, the fill, is removed, so the floor shows. basin.rim-edge stays as the outline; water, wall-2 and fountain are unchanged. The weight of wall-2 is in the handoff as basin-edge.","changed":["basin.rim"]},
{"id":"F002","reply":"fixed","text":"Checked against the texture map: both stood on the paving. The bush now lies on the sand, its middle at about (1250, 1371), 6 px west of the place you named, to keep clear of rock.edge; a few tips reach over the sand's south-west edge. The tree has its foot at (1235, 1364), at the west edge of the sand, its crown clear of the wall. Both are at 0.9 of their size.","changed":["tree.conflux","bush.conflux"]}
],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 182/104, round r0 of the run for the ticket of 2026-12-31

Only the two places of the remark are changed; the rest of the decor is as it was.

## Remark and findings
- ticket-2026-12-31, both parts checked first, and both hold:
  - F-7, finding F001: the data has the stone rim of the basin as floor that people reach, up to the water. Its fill is removed, so the floor shows; its outline stays.
  - J-11, finding F002: the tree and the bush stood on the paving. The bush now lies on the sand, and the tree stands at the sand's west edge. Both are clear of the wall and of the rock.

## Unsure
- The sand at J-11 is narrow. A few tips of the bush reach over its edge, and most of the tree's crown is over the paving or the edge.
- The line at the water of the basin is a full wall line of the cartographer's, heavier than the thin edge S-04 gives a basin. It reads well enough; the handoff names it.
- From the last run, still open: the rock on the edge at (1280, 1363) hides a short piece of the wall, and the platforms in the void are left out; an editor may want them as pale scenery.
- There are no labels: no game map, exit or data gives a name.
""")
