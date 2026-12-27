import json,re
R=[]
for l in open('scratch/m.txt'):
    if '_uge_md01' in l: R.append(json.loads(l.split('|')[3]))
P=[]
while R:
    a=R.pop(0); ca=((a[0]+a[2])/2,(a[1]+a[3])/2)
    j=min(range(len(R)),key=lambda i:abs((R[i][0]+R[i][2])/2-ca[0])+abs((R[i][1]+R[i][3])/2-ca[1]))
    b=R.pop(j); P.append((round((min(a[0],b[0])+max(a[2],b[2]))/2),round((min(a[1],b[1])+max(a[3],b[3]))/2)))
P.sort(); pts='; '.join(f'{x},{y}' for x,y in P); print(len(P),pts)
C=["cartographer","reviewer"]
h=[
{"id":"two-trims","for":C,"text":"fort is the whole map. lower shows only two small places that lie under it: the tunnel to the south exit z3x6, and the foot of the lift. Take from lower only the lines in the boxes 236,294 to 257,305 and 240,215 to 243,219 (map units); all its other lines repeat fort or are strays."},
{"id":"south-tunnel","for":C,"text":"The way to exit z3x6 (floor at 19 to 21) runs under the south terrace (44 to 48) and shows only in lower. In fort the terrace and its rock lie over it. The game map does not draw the tunnel: it ends the yard at a wall there.","applies_to":{"box":[236,294,257,305]}},
{"id":"lift","for":C,"text":"A lift goes from the yard at 26 to a stop at 52, and a plank bridge leads east from the stop to the terrace. fort shows the platform at its upper stop and the bridge, as the game map does; its winch is removed. lower shows the foot of the shaft, a square open to the yard on the west. The slope under the bridge is cliff, not a way.","applies_to":{"box":[240,214.5,250.5,219]}},
{"id":"middle-tunnel","for":C,"text":"A short tunnel through rock joins the middle terrace (48) and the way south of it. fort shows it open because the rock over it is cut; the white strips beside it are that cut, not floor. The game map draws it as a narrow way with two thin lines.","applies_to":{"box":[258,266.5,263.5,276.5]}},
{"id":"exit-tunnels","for":C,"text":"The ways to exits z3x0, z3x4 and z3x2 are tunnels in the rock. Their roofs are cut in fort, so the white ground beside them is cut rock and the straight lines at its edges are the ends of the data, no walls."},
{"id":"big-huts","for":C,"text":"Six big eight-sided huts have floor inside that people reach; their roofs are cut in fort, about 4 yalm over the floor. The one at 314,214 leads on to exit z3x4 and the one at 313,248 to exit z3x2: people walk through both, and each is open on two sides. The other four, at 267,248, 288,235, 288,261 and 297,299, show one opening. The game map draws none of the six."},
{"id":"watchtowers","for":C,"text":f"{len(P)} watchtowers stand on the floor, centred at (map units) {pts}. Their platforms, about 10 yalm up, and the raised huts and ramps joined to six of them are cut in fort, because floor lies under their rims. Each tower's foot is solid, but its walls are so thin that the picture shows plain floor there and the preview has no line. Nobody gets in or up. The game map draws none of them."},
{"id":"land-outside","for":C,"text":"The green water in the north and south-west, and the wide green field south of y 320, lie far below the fort and are out of reach. They are no floor."}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write(f'''# Surveyor's report, Fort Ghelsba (141/0), round r0

## The trims

**fort**: the whole map. Untrimmed, 94.7% of the floor shows. Hidden were the floors of six big huts, four tunnels, the rims round {len(P)} watchtowers and the lift.
Each cut has a box, about 4 yalm over the floor. One cut over the whole map also passed the cover, but took off the hills between the ways, so I did not keep it. The winch over the lift is dropped.

**lower**: the two places where floor lies under other floor: the tunnel to the south exit z3x6 under the south terrace, and the foot of the lift.

## Cover

It passes: fort 99.5%, lower 98.9%, the whole floor 99.8%. "Floor no picture shows" lists nothing.

## Wall lines

Both trims were previewed with the default settings. `waist_yalm` 0.6 in fort gave 4 more lines and 8 more loose ends, so I left it. Most of the lines in lower are of no use outside its two places; handoff `two-trims` says which to take.

## Remarks and findings

None in this round.

## Unsure

- The watchtowers and big huts are not on the game map. I left the huts' walls in; whether to draw the towers' feet is for the later roles (handoff `watchtowers`, `big-huts`).
- The game map does not draw the tunnel to z3x6. The data says people reach it, so lower shows it.
- That the other four big huts have only one opening I judged from the top view, not from every side.
''')
