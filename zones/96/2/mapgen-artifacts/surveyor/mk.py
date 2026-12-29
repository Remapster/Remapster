import json
W="the vault over a shut gate (tr_dalgate01, no door in the data): its roof stands 4 yalms over the terrace, and the ground inside it is sealed"
V=[[239.8,152.9,253,160.9],[239.8,351.1,253,359.1],[319.2,163,327.2,176.2],[319.2,335.8,327.2,349]]
nf=[{"op":"notfloor","box":b,"h":[67.5,86],"why":W} for b in V]+[{"op":"notfloor","box":[120,120,360,392],"h":[81.3,110],"why":"window sills, tower ledges and roof ornaments; the highest ground people walk on is the centre at 80 to 81"}]
keep={"op":"keep","ids":["0:5641","0:5623","0:5643","0:5619"],"why":"the four gate vaults: the game map draws them, and no floor people walk on is under them"}
t={"format":"remapster-trim/2","trims":[
 {"name":"upper","why":"the terraces, platforms, bridges and tunnels at about 76 yalms, and the centre at 80",
  "target":[{"source":"main","level":1},{"source":"main","level":0,"h":[72,81.3]}],
  "ops":[{"op":"cut","above":3,"why":"towers, and the rock over the tunnels at 76 and round the terraces"},keep]+nf},
 {"name":"ground","why":"the courts, the tower rooms and the tunnels at about 68 yalms, under the platforms, ramps and bridges",
  "target":[{"source":"main","level":0}],
  "ops":[{"op":"cut","above":3,"why":"platforms, bridges, ramps, towers and rock over the courts, rooms and tunnels"},keep]}]}
json.dump(t,open("out/trim.json","w"),indent=1)
k2={"op":"keep","ids":["0:5314","0:5315","0:5316","0:5795","0:5796","0:5797","0:5798"],"why":"the seven turrets set in the rock round the courts: the game map draws them, and they hide no way"}
for x in t["trims"]: x["ops"].insert(2,k2)
json.dump(t,open("out/trim.json","w"),indent=1)
B=lambda *b:{"box":list(b)}
h=[
 {"id":"towers-cut","for":["reviewer","cartographer","decorator"],"text":"The five round towers (Rabbitear, Spiderleg, Tigermaw, Wolfsnout, Falconeye) are cut in both trims: each has a room at 68 yalms people enter by a door from the court. The game map draws each tower as a gold round shape. The ground trim shows the room; the dark block in the upper trim is only its ceiling at 76, no floor.","applies_to":B(124,124,356,388)},
 {"id":"spiritwell-cut","for":["reviewer","cartographer","decorator"],"text":"The central tower, the Spiritwell, is cut 3 yalms over its foot in both trims, because the data has floor at 80 under it that counts as reached. No door leads in. The ring in the pictures is the foot of its wall: outline of the gold shape the game map draws.","applies_to":B(248,247,265,265)},
 {"id":"gate-vaults","for":["cartographer","reviewer","decorator"],"text":"Four stone vaults over shut gates stand on the courts' outer sides and stay in both trims. They are buildings: roof at 80, no floor inside, the gate leads nowhere and is not in the list of doors. The terrace at 76 ends at both sides of a vault. The game map draws them as gold squares. The other three boxes: 239.8 351.1 253 359.1, 319.2 163 327.2 176.2, 319.2 335.8 327.2 349.","applies_to":B(239.8,152.9,253,160.9)},
 {"id":"rim-turrets","for":["cartographer","reviewer","decorator"],"text":"Seven turrets set in the rock at the back of the terraces stay in both trims: the game map draws them as gold squares. Centres in map units: 148 227, 148 285, 195 242, 195 270, 256 196, 256 316, 316 256. The rock behind them is cut, so they show only as thin open rings, and no wall line is traced for them: draw them from the position and size of the ring (about 10 by 10 map units). No floor inside.","applies_to":B(143,191,321,321)},
 {"id":"two-storeys","for":["cartographer","reviewer"],"text":"Tunnels run at two heights, partly one over the other. At 76 the upper trim shows them, at 68 the ground trim. In the east the tunnels at 68 run on to map 96/1 at x 352; in the upper trim the coarse rock there is their roof, no floor.","applies_to":B(312,228,352,281)},
 {"id":"under-ramps","for":["cartographer","reviewer"],"text":"In the centre the ways up to 80 are ramps and rock arches over the court at 68, which goes on under them. The upper trim shows the ramps, the ground trim the court below. The round block in the middle is solid rock: its top at 80 shows in both trims.","applies_to":B(218,211,294,301)},
 {"id":"rock-scraps","for":["cartographer","reviewer"],"text":"Thin strips of rock outside the courts and the loose pieces beyond them are what the cut leaves of the cliffs. No floor there; lines on them can go.","applies_to":B(90,100,392,412)}]
json.dump(h,open("out/handoff.json","w"),indent=1)
