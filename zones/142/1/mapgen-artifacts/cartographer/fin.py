import json,re
t=open('out/drawing.svg').read()
for i,d in {'ledge-15':'M1169,970 L1172,974 L1176,973 L1178,968 L1174,966 L1171,966 Z','ledge-12':'M1318,884 L1319,889 L1323,890 L1326,887 L1325,883 L1322,881 Z'}.items():
  t,k=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,t); assert k==1
open('out/drawing.svg','w').write(t)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='rock-ledges']
for e in h:
  if e['id']=='pillars': e['text']="The small closed shapes near (654,1238), (689,1233), (1005,1133), (1140,916) and (1268,1005) are rock pillars, drawn because the game map draws them; they are no holes or pits. The last three are now 5 px wide, their size in the data (3 px before). The pillar near (1460,756) is left out: it is under 9 square yalms and the game map does not show it."
h.append({"id":"rock-ledges","for":["decorator","reviewer"],"text":"Twenty closed ledges stand in the floor of the caves: rocks people cannot walk up. The game map leaves them out. ledge-12 to ledge-19 are new in this run: rocks of 15 to 20 square yalms, which W-05 and W-08 ask for (over 9 square yalms). F002 had said they may stay out. Decorator: the new ones have no rock fill yet; give them the fill the other twelve have (F003). None is a hole or pit."})
for a,ids,b in [('great-cave','ledge-t0e864, ledge-1 to ledge-5 and ledge-12 to ledge-16',[1137,879,1328,1011]),('north-east-cave','ledge-6, ledge-7, ledge-17 and ledge-18',[1480,720,1523,815]),('middle-cave','ledge-9, ledge-10, ledge-11 and ledge-19',[937,1063,982,1171]),('small-cave','ledge-8',[1030,1057,1043,1071])]:
  h.append({"id":"rock-tops-"+a,"for":["reviewer"],"meant":True,"applies_to":{"box":b},"text":f"The insides of {ids} are islands on purpose: the tops of rocks (see rock-ledges)."})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Yughott Grotto (142/1), round r0 of the run of 2026-12-27

There was no feedback and no open finding. The ticket asks to bring the drawing to today's style guide.

## Changed
- Eight more rocks have a closed ledge, `ledge-12` to `ledge-19`: near (1322, 885), (1266, 944), (1234, 912), (1173, 970) and (1142, 938) in the great cave, (1494, 726) and (1489, 784) in the north-east cave, (976, 1134) in the middle cave. They are 15 to 20 square yalms and people cannot walk up them. W-05 wants a line there, and W-08 leaves out only what is under 9 square yalms. F002 had said they may stay out because they are small; small outlines are now drawn thinner and stay open.
- Three pillars, `wall-4`, `wall-6` and `wall-7`, have their size in the data again, 5 px in place of 3, in the wall and in the floor. At 3 px they closed up to dots.

## Checked against the style guide, left as it was
- Walls and floors: all ground is rock, so all lines are natural and the floor is natural ground. The wall and the floor's edge share their points.
- Exits: all three are open, with only floor in `context`, about as far as the game map draws it. compose dashes their sides because rock lies over them (E-02); I did not overrule it.
- Holes and pits: none found. The closed shapes in the floor are rocks and pillars, and the dark patches are pools, so nothing has a hole or pit mark.
- Labels are the decorator's. Ghelsba Outpost still runs across the pool cave at its starting place (handoff `outpost-label`).

## Moved or left out on purpose
- Thin rock spurs are closed up a little, so that their two sides read as one line.
- The dead-end side tunnel east of the pool cave is drawn, 2 to 3 px wider than the data. The game map leaves it out.
- Traced lines dropped: `wall-tb0e38` (inside the west pool) and `wall-tbc0ef` (bank of the east pool). `wall-tf47fd` is part of `wall-t93346`.
- The pillar near (1460, 756) has no line: under 9 square yalms, and not on the game map.

## Checks
CHECKS

## Unsure
- East pool, box 1256,900 to 1302,926: left as plain floor, as the game map shows it (M-03). But the texture shows the same dark water as in the west pool, the surveyor calls it a pool, and nobody walks there. If it is to be water, its floor must be cut out first.
- Whether the editors want all twenty rocks, which the game map leaves out.
- The dashed sides of the exits: the game map draws them solid.
- Tone: heights not set, so the caves show almost one colour although the floor climbs about 28 yalms.
''')
