import json
json.dump([{"id":"F006","reply":"fixed","text":"The mill is drawn as the plain rectangle (1116, 797) to (1124, 817), with a landmark's outline and paper fill. It stands over the south edge of the opening, as in the 3D view. Map 2 is not in this sandbox, so size and place are taken from the finding.","changed":["refining-mill"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json';h=[x for x in json.load(open(p)) if x['id']!='refining-mill']
h.append({"id":"refining-mill","for":["reviewer"],"text":"The mill lies over the south edge of the opening (wall-25) on purpose: it stands across that edge in 3D and on the game map. decor-check reports it. It must stay the same as the landmark refining-mill of map 143/2 (F006).","applies_to":{"box":[1114,795,1126,819]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','a').write("""
## Round r2

- **F006**: the refining mill stands in the mill chamber, a plain rectangle over the south edge of the opening. Its size and place come from the finding, as map 2 is not in this sandbox. The game map prints its bar about 8 px farther south, to about y 825.
- **Floorplan changed**: the opening is now a hole. Nothing else of the decor is touched.
""")
