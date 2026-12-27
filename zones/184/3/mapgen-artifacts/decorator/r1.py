import json
w=lambda n,o:open('out/'+n,'w').write(json.dumps(o,indent=1,ensure_ascii=False)+'\n')
w('labels.json',{"units":"px","labels":[{"id":"floor.third","type":"place","anchor":{"map":[1024,416]},"label":{"text":"Third Floor","offset":[0,0],"align":"center"},"note":"gamemap: printed at (1024, 416), as ~Third Floor~ under the title; same type and place as Basement on 184/15 (F005)"}]})
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('no-names','stair-end')]
h+=[{"id":"one-name","for":["reviewer"],"text":"Third Floor is the only label on purpose. The game map prints no other name besides its title, the brief lists no exits, and passages to 184/2 get no label (E-04).","applies_to":{"box":[900,390,1150,440]}},
{"id":"stair-end","for":["reviewer"],"text":"The treads of the spiral stair run from the east side through the south to the curved ledge, which covers the rest of the flight (F003). The last tread stops about 4 px short of the ledge, so that no line touches it. The game map's line across the top, at y 1216, is not drawn as a wall: people walk over it.","applies_to":{"box":[1160,1212,1274,1274]}}]
w('handoff.json',h)
w('replies.json',[{"id":"F005","reply":"fixed","text":"Third Floor is now a place label at (1024, 416), the type and position the finding gives for Basement on 184/15. The game map prints it there.","changed":["floor.third"]},
{"id":"F003","reply":"fixed","text":"Ten more treads carry the flight on over floor-5, in the same fan, to the curved ledge. mg view of 184/2 shows the steps going on there. The last one stops just short of the ledge.","changed":["stair-%d"%i for i in range(13,23)]}])
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a
    r=r.replace(a,b)
sub("# Decorator, 184/3, round r0\n\nThere were no remarks and no findings.","# Decorator, 184/3, round r1\n\nThere are no remarks. Findings:\n- F005, fixed: the name Third Floor stands at (1024, 416), as a place label.\n- F003, fixed: the treads of the spiral stair go on through the south-west part to the curved ledge.\n\nThe pillar in the hall is now a square in the floorplan; nothing of the decor had to change for it.")
sub("12 fanned treads","22 fanned treads")
sub("- Labels: none. The game map prints only the title, the map has no exits, and passages get no label.","- Labels: Third Floor only. The game map prints no other name besides its title, the map has no exits, and passages get no label.")
sub("- The stair may go on a little past x 1216 on 184/2. No treads are drawn there.\n","- The place and type of Third Floor match Basement on 184/15 by what F005 says; that map is not in this sandbox.\n")
open('out/report.md','w').write(r)
