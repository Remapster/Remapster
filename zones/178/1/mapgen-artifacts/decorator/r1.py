import re,json,subprocess
d=open('drawing.svg').read()
for w,g,n in (('wall-17','rosette-south-west','west'),('wall-38','rosette-south-east','east')):
    p=re.search(rf'id="{w}"[^>]* d="([^"]+)"',d).group(1)
    r=subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="basin-{n}" data-layer="water" class="rm-f-pond" d="{p}"/>'],capture_output=True,text=True);print(r.stdout+r.stderr)
json.dump([{"id":"F002","reply":"fixed","text":"Both basins are filled with rm-f-pond, on the points of the cartographer's new outlines, wall-17 and wall-38.","changed":["basin-west","basin-east"]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"basins-water","for":["reviewer"],"text":"The two basins beside the southern great halls are filled as water for F002, to match the zone's other maps. The game map of this map does not tint them blue.","applies_to":{"box":[784,1352,824,1390]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
s=open('out/report.md').read()
s=s.replace("# Decorator, r0, map 178/1\n\nThere were no remarks and no findings.","# Decorator, r1, map 178/1\n\n## This round\n- F002, fixed: both basins beside the southern great halls are filled with water, in the pond colour of the zone's other maps, on the cartographer's new outlines.\n- The drawing's other changes, the closed side ways of the entrance halls, touch nothing of the decor or labels.")
s=s.replace("- No water: the data flags only the fountains and the two dark shafts, and the game map shows water at neither.","- Water only in the two basins (F002). The fountains stay dry: the game map shows plain ground there.")
open('out/report.md','w').write(s)
