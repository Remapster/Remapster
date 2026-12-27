import re,json,subprocess
s=open('out/decor.svg').read()
s,n=re.subn(r'<path id="parapet-[^>]*/>\n?','',s); print('removed',n)
open('out/decor.svg','w').write(s)
F={'sewer-middle':[('stairs-channel-middle',[(1146,y,1158,y) for y in(1087,1091,1095)])],
'crossing':[('stairs-channel-south',[(874,1156,892,1174),(871,1159,889,1177),(868,1162,886,1180)])],
'sewer-north':[('stairs-channel-north',[(1402,y,1414,y) for y in(441,445,449)])],
'sewer-east':[('stairs-channel-east-1',[(x,762,x,774) for x in(1343,1347,1351)]),('stairs-channel-east-2',[(x,1018,x,1030) for x in(1605,1609,1613)]),('stairs-channel-room',[(1683,y,1695,y) for y in(645,649,653)])]}
ids=[]
for a,l in F.items():
  for b,ls in l:
    for i,(x,y,u,v) in enumerate(ls,1):
      id=f'{b}-{i}';ids.append(id)
      r=subprocess.run(['./mgpy','svgq.py','add',a,f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="M{x},{y} L{u},{v}"/>'],capture_output=True,text=True)
      if r.returncode: print(r.stdout,r.stderr)
json.dump([
{"id":"F001","reply":"fixed","text":"The three paths are gone. The pit outlines alone mark the bridges.","changed":["parapet-pit-hall-north","parapet-pit-hall-south","parapet-pit-hall-east"]},
{"id":"F003","reply":"fixed","text":"Each of the five places has three rm-s-stair lines across the climb, 4 px apart, from one channel line to the other. At (880, 1168) they lie slanted in the arch, from wall to wall, as the steps do. A sixth flight of the same kind, not in the finding, is in the room at M-5, at (1689, 649): the texture, the height map and the 3D view show it, and the cartographer left the line open there.","changed":ids}],open('out/replies.json','w'),indent=1)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='bridge-parapets']
for e in h:
  if e['id']=='no-water': e['text']+=" The sewer channels show by the cartographer's lines and the steps into them."
  if e['id']=='ladder-marks': e['text']=e['text'].split(' Ladders were seen')[0]+" The review of r0 checked the six hall ladders; those in the stubs were seen in 3D."
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 27/2, round r1

**Findings**
- F001, fixed: the lines beside the three bridges are gone.
- F003, fixed: three stair lines at each of the five places where steps lead into a channel. A sixth flight is added in the room at M-5, where the data shows the same steps.

The new channel lines of the cartographer touch nothing else of the decor.

**Drawn on this map**
- Three short flights at C-8, E-8 and M-8, with their low side walls, and six flights into the channels.
- Nine ladder marks: six where a hall meets a tunnel 6 yalm higher, three at the ends of the narrow stubs.

**Left out**
- Labels: the game map prints only the title, and there are no exits.
- Water: the channels and pits are dry in 3D and plain ground on the game map.

**Unsure**
- Whether the editors want ladder marks: there is no stencil or rule for them.
- Where the ladders in the three stubs lead.
''')
