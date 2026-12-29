p='scratch/build.py';s=open(p).read()
for a,b in [("'1001,946 998,940 1005,937 1014,941'","'1001,946 1005,939 1014,941'"),
 ("1192,982 1194,989 1200,998'","1192,982 1194,989 1196,995'"),
 ("P('1200,998 1194,989 1192,982')","P('1194,989 1192,982')"),
 ("934,1190 924,1185 936,1177","934,1190 926,1187 925,1182 936,1177"),
 ("L1280,1127 Z')]","L1280,1127 Z',' data-covered=\"yes\"')]")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
import json
H=[
("two-storeys",["decorator","reviewer"],"Four upper halls lie about 28 yalm over the lower halls. They are floor-L1 with solid rims. The lower floor runs on under them. Its walls are dashed only where they part from the upper rim: at the mouths of the four tunnels. Elsewhere both walls lie within a few px of each other and only the upper one is drawn.",[984,920,1244,1128]),
("tunnel-mouths",["decorator","reviewer"],"The short dashed lines across the tunnel mouths near (1006, 941), (994, 1112), (1194, 985) and (1173, 1059) are walls of the lower floor. They close nothing: the tunnels run into the upper halls there.",[984,930,1204,1128]),
("holes",["decorator","reviewer"],"One hole in the floor of each upper hall, marked data-hole. People drop through to the lower hall. The game map does not draw them.",[1008,944,1232,1103]),
("rock-pillars",["decorator","reviewer"],"The two small closed outlines at (904, 973) and (1209, 1010) are rock pillars up to the roof, not holes.",[899,969,1213,1014]),
("low-steps",["reviewer"],"No line on purpose at three cracked slopes across the way: v 998 in the middle hall, v 1050 in the east hall and u 1320 in the north-east tunnel, and one at u 1000 in the north tunnel. They measure 1.2 to 1.6 yalm in places and are a gentle slope beside that, the walkable floor runs on over them, and the game map draws none.",[980,785,1330,1060]),
("ice-gates",["decorator","reviewer"],"Door _1xo (992, 1152) is an ice gate across the tunnel. The tunnel is as wide as the gate, so its two walls run through and the way is open; svgq doors reports it as 'wall through'. The passages to 69/9 (1344, 928) and 69/5 (1280, 1119) have ice gates too, so the ways past them are dashed.",[976,910,1360,1164]),
]
json.dump([dict(zip(("id","for","text"),h[:3]),applies_to={"box":h[3]}) for h in H],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 69/8, r0

First drawing. There were no remarks and no findings.

## Done
- All walls and floors are drawn as natural ground (rock and ice), from the traced lines, simplified and joined.
- The four upper halls are on floor-L1 over the lower halls, as on the game map. The lower walls are dashed at the four tunnel mouths, where they part from the upper rims.
- Each upper hall has its hole down to the lower hall. The game map leaves them out.
- The passages to 69/5 and 69/9 are open and run on a short way.

## Left out on purpose
- The low cracked steps at v 998, v 1050, u 1320 and u 1000 (1.2 to 1.6 yalm in places). The walkable floor crosses them.
- The remains of the ice gates, the waterfall, the ice pillar in the south-east lower hall and the stalagmites.
- Lower walls that lie within a few px of an upper rim.

## Unsure
- Whether the dashed lines at the tunnel mouths could be read as closings. They are true to the data.
- Whether the four low steps can be walked up in the game everywhere; the data says so for the floor as a whole.
- The ways past both passages are dashed because of their ice gates. For 69/5 I set that by hand.
''')
