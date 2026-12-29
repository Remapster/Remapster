import json,re
d=open('out/drawing.svg').read()
ids=[i for i in re.findall(r' id="((?:wall|floor)-[^"]+)"',d) if i not in('wall-t682c4','wall-t59a0c')]
json.dump([{"id":"F004","reply":"fixed","text":"Every corridor is now 18 px wide, on the edge of the walkable floor. The nine chambers are full octagons, 54 px across, with their slanted sides running to the corridor mouths. The six passage doors and door _7mk keep 12 px, each with two jambs of 3 px. One thing for the zone: the thin wall faces in the data stand about 12 px apart, with the floor running on under them; that is why the corridors were narrow. The other maps and the game map use the wide floor, so this map now does too.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
  if e['id']=='corridor-width': e.update({"for":["decorator","reviewer"],"text":"Corridors are 18 px wide, on the edge of the walkable floor, as on the other maps of the zone (F004). The thin wall faces in the data stand about 12 px apart; that difference is known."})
  if e['id']=='west-platform': e['text']="A stepped, diamond-shaped platform about 1.5 yalms high stands in the middle of the west hall, with steps on its east side. People walk over it, so the drawing has plain floor and no ledge (F001)."
  if e['id']=='south-door': e['applies_to']['box']=[915,1331,941,1372]
  if e['id']=='east-door': e['applies_to']['box']=[1079,1167,1120,1193]
h.append({"id":"door-jambs","for":["decorator","reviewer"],"text":"The pairs of 3 px lines at the six passages and at the west hall's door are door jambs: the doorway is 12 px wide, the corridor 18 px. lint calls them stubs.","applies_to":{"box":[704,595,1200,1372]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("- Corridor walls stand at their inner face, 12 px apart, as wide as the doors. The game map draws them wider.","- Corridors are 18 px wide, on the edge of the walkable floor; the doorways are 12 px wide (since r2, F004).")
r=r.replace("- `lint`, `doors` and `reach` are fine;","- `lint` names 14 stubs, the door jambs. `doors` and `reach` are fine;")
r=re.sub(r"- `drops` still names.*","- `drops` names 29 places without a line: the tops of the arches at the chamber mouths and other door parts, the broken floor round the root, and edges at the pillars and slanted walls.",r)
r+="\n## Round r2\n- F004, fixed: corridors 18 px wide in place of 12, chambers as full octagons 54 px across, door jambs at the seven doors. The great hall's own outline changed only at the corridor mouths.\n- The thin wall faces in the data stand about 12 px apart, so the wide corridor follows the floor, the game map and the zone's other maps, not those faces.\n- The other maps of the zone are not in this folder: how they draw their doorways could not be compared.\n"
open('out/report.md','w').write(r)
