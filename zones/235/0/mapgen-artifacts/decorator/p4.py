s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("(980,1180),(920,1206),(850,1190)","(985,1180),(962,1202),(915,1210),(850,1195)")
r("(860,1100),(860,740),","(860,1100),(860,750),")
r("g=Polygon(pts).buffer(0).difference","g=Polygon(pts).buffer(0).buffer(-1.6,join_style='mitre').difference")
r("poly(M,'metalworks.pipe-w'","""for k,q in enumerate(([(673,922),(676,931),(685,941),(698,944),(710,941),(719,931),(722,922)],[(737,922),(740,931),(749,941),(762,944),(774,941),(783,931),(786,922)])): path(M,f'metalworks.tower-foot{k+1}',pd(Polygon(q+[(q[-1][0]-1,916),(q[0][0]+1,916)]).buffer(-1.6,join_style='mitre')),'rm-f-paper')
poly(M,'metalworks.pipe-w'""")
open('scratch/build.py','w').write(s)
s=open('scratch/labels.py').read()
r("(1168,1500)]","(1374,1500)]");r("(1375,1500)","(1410,1500)")
r("'Galkan Bridge',(1014,1435),al='right'","'Galkan Bridge',(1086,1440)")
r("across the bridge and a grid line, so moved beside it","across the bridge and a grid line, so a size smaller and moved beside it")
open('scratch/labels.py','w').write(s)
import json
json.dump([
{"id":"firewater-label","for":["reviewer"],"text":"Firewater Circle is printed over the fountain and grid line y=960 on the game's map. The only clear strip in the plaza is above the fountain, 23 to 38 px high, so it is set in the smallest type there. Its text box, with room for descenders, overlaps the corner of the raised block at (945-963, 947-955); the letters have no descenders and end above that line.","applies_to":{"box":[786,922,966,958]}},
{"id":"auction-hall-not-gold","for":["reviewer"],"text":"The game's map fills the auction house gold up to about x 662. Notes auction-hall and auction-counter ask for the hall behind the counter as floor and for the counter, so gold covers only the closed body and its two wings, and the counter is the curved gold bar at x 637 to 655.","applies_to":{"box":[556,954,668,1144]}},
{"id":"two-residential-labels","for":["reviewer"],"text":"The game's map prints Residential Area once, at (1772, 838), for both streets. The two exits each keep a label here, by their arrows.","applies_to":{"box":[1240,700,1640,960]}},
{"id":"brunhilde-leader","for":["reviewer"],"text":"Brunhilde's leader drops from ground floor room 276 across the round upper room 286 of the same shop, because that room lies between the front room and the river; the game's map takes the same line down.","applies_to":{"box":[700,1290,730,1370]}},
{"id":"port-bastok-road-long","for":["cartographer"],"text":"The context road to Port Bastok (floor-2) is drawn north to y 128 and does not fade in the preview. The data's floor ends at y 499 and the game's map fades the road out at about y 440. It should be cut there. The Port Bastok arrow stands at the game map's place, on this road.","applies_to":{"box":[915,128,980,492]}},
{"id":"west-gate-court","for":["cartographer"],"text":"The game's map draws the outline of two courts outside the West Gate, at about (483-606, 1370-1552). The drawing has only the context road there. They are ground edges, not landmarks, so they are not in the decor.","applies_to":{"box":[480,1365,610,1555]}},
{"id":"chimney-feet-floor","for":["cartographer"],"text":"The floor fill runs into the feet of the two south chimneys of the Metalworks, below y 922. They are solid; the decor covers them with the building's colour.","applies_to":{"box":[672,918,788,946]}}
],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Decorator, round 1

- Note auction-counter: done. The counter is a curved gold bar between the walked floor and the hall behind it; the hall stays floor.
- Water: the river north and south, the pit north of Gold Street, the moat and the canal. The narrow drops beside the West Gate stairs are left without water: the game's map shows none there.
- Landmarks: the Metalworks (hall, nave, walls, towers, tanks, pipe, east block with its five stacks), both timber trusses, the bridge's gate towers, the West Gate posts, the fountain, the two market tents, the auction house, and the shops the game's map fills gold.
- The raised terrace edge south of the plaza at (1146-1238, 666-717) is drawn as the game's map has it.
- Labels: every name of the game's map. Each note in labels.json says where it is printed and why it moved.

Unsure of:
- Firewater Circle has very little room (see handoff firewater-label).
- Tanks the pictures show by the plaza's east side, such as (1317, 648), are left out: the game's map does not draw them.
- The Metalworks' inner lines are drawn thinner than on the game's map, so that its outline stands out.
- Gold covers the shops' rooms too, with the room outline left visible, as the game's map fills the whole shop.
""")
json.dump([],open('out/replies.json','w'))
