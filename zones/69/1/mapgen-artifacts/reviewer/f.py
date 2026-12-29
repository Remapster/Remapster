import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-10":"stairs at the bend, door _1xy open (16 px), way into the east chamber open; clean","J-10":"south bay: the dark ground is walked floor about 1 yalm lower, no water, so plain is right; the frozen waterfall is left out as on the game map; clean","K-10":"passage to 69/3 open and fading; clean"})
d['summary']="The map follows the data and the game map well: every way, passage and door is open, the two stacked chambers read clearly, and nothing is invented. One fault: the rock banks across the two big halls, 3 to 4 yalms high, have no line, while the same kind of bank in the two tunnels has one."
d['new']=[{"role":"cartographer","cell":"G-8/b2","box":[864,998,876,1050],"ids":["ledge-1","ledge-2","ledge-3","ledge-4"],"severity":"medium","category":"missing",
"title":"The rock banks across the west and the east hall have no ledge",
"text":"West hall: the floor rises from about -8.6 to -4.9 yalms between x 867 and 871, on every line measured from y 1005 to 1044. East hall, also in H-8/d4 and I-8/a4, box [1062, 1056, 1116, 1066]: from about -4.6 in the north to -1.0 in the south between y 1059 and 1063, on every line from x 1068 to 1108. Each is 3 to 4 yalms up within 2 to 3 yalms of ground, and mg view from (862, 1008) at yaw 90 and from (1078, 1046) at yaw 180 shows a rock face higher than the player's eye. The handoff hall-steps calls them rounded humps with steps of about 1 yalm; single samples do step by 1 to 2 yalms, but they add up to one face without a landing. W-05 asks for a line, and the banks in the tunnels (ledge-1 to ledge-4), about as high, have one, so a player now reads the halls as level. Right: a natural ledge along the top edge of each bank, x about 871 and y about 1063, from the hall's one side wall to the other, joined to both walls. The walkable floor runs over both banks, so leave a gap as in the tunnels, at the gentlest spot you find, so that the hall does not read as closed. ledge-1 to ledge-4 are right and stay as they are. If you find that people walk up the face anywhere along it, say how you can tell."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 69/1

All 17 cells looked at, one new finding (medium, cartographer): the rock banks across the west and the east hall have no ledge.

Unsure of:
- Whether people can climb the four rock banks from the low side. Heights and pictures cannot prove it; the walkable floor runs over all four. If they work one way only, each needs a red arrow (E-09). An editor who knows the zone could settle it.
- The game map draws none of the banks. The finding rests on the heights, on W-05 and on the two tunnel banks that do have a ledge.

Judged and fine:
- Door _1x3 is flagged as walled through, but its box only reaches over the tunnel's two sides; the way is open.
- The other drops without a line are 2.3 yalms at most and lie at the foot of walls, on the flanks of the banks or on uneven ground.
- The upper chamber's edges cross the lower hall and tunnel mouths on purpose.
- The dark ground in the south of the east chamber is floor, not water.
""")
