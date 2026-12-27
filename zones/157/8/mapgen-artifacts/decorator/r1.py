import math,subprocess,json
def q(*a): r=subprocess.run(['./mgpy','svgq.py',*a],capture_output=True,text=True); print(r.stdout,r.stderr)
s=''
for i in range(14,19):
    a=math.radians(90+9*i);c,n=math.cos(a),math.sin(a)
    s+=f'<path id="stair-northwest-tread-{i+1}" class="rm-s-stair" data-layer="stairs" d="M{832+20.5*c:.1f},{832+20.5*n:.1f} L{832+55.5*c:.1f},{832+55.5*n:.1f}"/>\n'
q('add','stair-northwest',s)
q('set','tower-outline','data-unreached=1')
q('rm','grating')
q('label','add',json.dumps({"id":"floor.eighth","type":"place","anchor":{"map":[1024,417]},"label":{"text":"Eighth Floor","offset":[0,0],"align":"center"},"note":"gamemap: printed at (1024, 417), as ~Eighth Floor~; the tildes are left out as on 157/5 and 157/7"}))
json.dump([
{"id":"no-exits","for":["reviewer"],"text":"The one label is the floor's name. The game map prints no other name inside the map, there are no exits, and passages get no name (E-04).","applies_to":{"box":[464,384,1584,1584]}},
{"id":"tower-outline","for":["reviewer"],"text":"The thin scalloped ring round the floor is the tower's outline, as the game map draws it. This map's data has no such shape, so it is traced from the game map, made symmetric round the tower's centre at (1024, 1024).","applies_to":{"feature":"tower-outline"}},
{"id":"northwest-treads","for":["reviewer"],"text":"The treads of the stair down now go round to the curved edge wall-1, as its floor and outer wall do since F004. Those north of y 832 are not in this map's data; their spacing goes on from the south part.","applies_to":{"box":[772,772,853,892]}}
],open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"Added the label Eighth Floor, type place, centred at (1024, 417), without the tildes.","changed":["floor.eighth"]},
{"id":"F005","reply":"fixed","text":"The outline has data-unreached=\"1\" now. Its shape and position are as before.","changed":["tower-outline"]},
{"id":"F006","reply":"fixed","text":"The circle is taken out. The hole stays.","changed":["grating"]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 157/8, round r1

- F003: added the label "Eighth Floor" under the title's place, as the game map prints it.
- F005: the tower's outline has half its strength now.
- F006: the circle round the hole in the round room is gone.
- Not asked for, but called for by the new drawing (F004): the treads of the northwest stair go on round to the curved edge, as the floor there no longer fades.

As before: four spiral stairs with fanned treads every 9 degrees, no water, pillars left out as on the game map.

## Unsure

- The northwest treads north of y 832 are not in this map's data. Their spacing goes on from the part that is.
''')
