import subprocess,json
def add(a,x): 
    r=subprocess.run(["./mgpy","svgq.py","add",a,x],capture_output=True,text=True)
    if r.returncode: print(r.stdout,r.stderr)
F=[("north",1024,768,'v'),("west",768,960,'v'),("east",1280,960,'v'),("west",896,960,'h'),("east",1152,960,'h'),("west",832,1088,'v'),("west",896,1088,'v'),("east",1152,1088,'v'),("east",1216,1088,'v'),("west",832,1152,'v'),("east",1216,1152,'v'),("centre",1024,1216,'v')]
for n,(a,x,y,d) in enumerate(F,1):
    s=""
    for i,o in enumerate((-10,-5,0,5,10),1):
        p=(x-12,y+o,x+12,y+o) if d=='v' else (x+o,y-12,x+o,y+12)
        s+='<path id="stair-%d.%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>\n'%((n,i)+p)
    add(a,s)
add("centre",'<rect id="platform" data-layer="landmarks" class="rm-f-paper rm-s-building" x="1014" y="950" width="20" height="20"/><circle id="platform-disc" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1024" cy="960" r="6"/>')
P=[('M',(1000,1058)),('L',(1011,1058)),('Q',(1017,1058),(1017,1064)),('Q',(1017,1067),(1015,1069)),('L',(1005,1079)),('Q',(1003,1081),(1000,1081)),('Q',(994,1081),(994,1075)),('L',(994,1064)),('Q',(994,1058),(1000,1058))]
for n,mx,my in(("nw",0,0),("ne",1,0),("sw",0,1),("se",1,1)):
    d=' '.join(c[0]+' '.join('%d,%d'%(2048-x if mx else x,2176-y if my else y) for x,y in c[1:]) for c in P)+' Z'
    add("centre",'<path id="plinth-%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="%s"/>'%(n,d))
json.dump([
 {"id":"platform-not-pool","for":["reviewer","surveyor","cartographer"],"text":"The round blue-green shape at (1024, 960), called a pool or basin before, is drawn as a square platform with a round plate, in the paper colour and without water. The height map shows a flat top 1 yalm up, the plate level with its rim, and a short step up from the south; the texture is the only sign of blue and the map has no water picture. The game map does not draw it. It is the one landmark in the hall and teleporter_a stands beside it.","applies_to":{"box":[1012,948,1036,974]}},
 {"id":"plinths-drawn","for":["reviewer"],"text":"The four plinths, each with three columns, are drawn as decorations though the game map leaves them out: they show what people walk round in the central hall. They are 0.5 yalm high, so the data counts them as floor. The nine single columns, about 5 px wide, are left out as on the game map.","applies_to":{"box":[992,1056,1056,1120]}},
 {"id":"no-labels","for":["reviewer"],"text":"labels.json is empty on purpose: the game map prints no name but the title, the brief gives none, and the map has no exit. The markers assault_seal and teleporter_a are not named."}
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Report, decorator, map 76/1, round r0

There were no remarks, findings or feedback.

- **Stairs**: twelve flights, five lines each, 5 px apart, from wall to wall. Their ends were measured in the height map, and each climbs 4 yalms.
- **Landmark**: the platform at (1024, 960) in the north chamber of the central hall, a square with a round plate.
- **Decorations**: the four plinths in the central hall.
- **Water**: none. **Labels**: none; the game map prints only the title, and there are no exits.

## Unsure

- The platform was handed on as a pool. The heights show a flat top with a step up from the south, so it has no water colour.
- The game map draws neither the platform nor the plinths. They are there because they help people find their way in the hall; the plinths can go if the hall should stay as empty as on the game map.
- The nine single columns are left out.
""")
