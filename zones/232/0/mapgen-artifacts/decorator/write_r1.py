import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='water-wall-top':
        e['for']=['reviewer']
        e['text']="The pale patch in the water at the top of the hall's east wall, about x 1205 to 1254, y 600 to 690, comes from compose's fade round the inner corner at (1254, 640); finding F007 has it for compose. water.docks keeps exactly the shape that remark harbour-water-east gives."
h.append({"applies_to":{"box":[934,660,976,694]},"for":["reviewer"],"id":"avenue-north-stairs","text":"The avenue's north flight has five lines, y 667 to 687. The sixth, at y 692, is left out because wall-3 lies there now. The flight lies on the side nobody reaches and stays, as the floor there does (F-03). The rope is the cartographer's wall line; no bar (E-15) is drawn."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
s=s.replace("(232/0), r0","(232/0), r1",1).replace("## This round, 2026-12-31","""## Round r1, 2026-12-31

- The cartographer closed the avenue at y 692, where a rope hangs (F006). The stair line that lay under the new wall, stair-avenue-north-6, is out. The other five lines of the flight stay.
- No findings were open for the decorator. F005 is settled; the pale patch is now finding F007, for compose.

## Round r0, 2026-12-31""",1)
s=s.replace("Nothing else was changed.","Nothing else was changed in r0.").replace("The handoff asks which (water-wall-top).","It is now finding F007, for compose.")
s=s.replace("east wall, see above.","east wall, which waits for compose (F007).")
open(p,'w').write(s)
