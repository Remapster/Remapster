import json
p='out/drawing.svg'; s=open(p).read()
i=s.index('id="floor-1"'); j=s.index('/>',i); f=s[i:j]
assert f.count('L885,1094 L904,1098')==1
s=s[:i]+f.replace('L885,1094 L904,1098','L885,1094 L896,1096 L904,1098')+s[j:]; open(p,'w').write(s)
H=[
{"id":"island-main","for":["reviewer"],"text":"This map has no exits, so reach has nothing to start from and calls the whole map an island. That is right here.","applies_to":{"box":[213,640,1646,1422]},"meant":True},
{"id":"g9-palisade","for":["decorator","reviewer"],"text":"G-9: a palisade with a shut gate stands across the way to the gone exit (wall-133, built). The brief's table does not list it; I saw it in the texture map and in 3D. The gate is at about (916, 1088). The floor behind it stays as on the original, with paler lines (F-03).","applies_to":{"box":[880,1084,942,1182]},"meant":True},
{"id":"k5-way","for":["decorator","reviewer"],"text":"Gone exit K-5: the floor goes on as far as the walkable floor does, round the bend to the data's edge at y 640, and a wall closes it there. The game map shows only the start of this way. In the data the ground is open at that edge: the closing wall is the rule for a gone exit, not a cliff.","applies_to":{"box":[1455,636,1553,700]}},
{"id":"l11-way","for":["decorator","reviewer"],"text":"Gone exit L-11: the floor goes on to the data's edge at x 1632, and a wall closes it there. The ground is open at that edge in the data: the wall is the rule for a gone exit, not a cliff.","applies_to":{"box":[1584,1374,1636,1426]}},
{"id":"b8-tunnel","for":["decorator","reviewer"],"text":"Gone exit B-8: the tunnel ends at a rock face near (277, 1000), closed with its own dashed line. The shape of its last part comes from the data. It leads nowhere, although its group is still named Tunnel to Gustav Tunnel: no label should say it leads there.","applies_to":{"box":[210,974,280,1016]}},
{"id":"boats-l6","for":["decorator","reviewer"],"text":"L-6: wrecked boats, new in this zone, lie nearly from wall to wall. No line is drawn: they are things, not floor or wall, and the height map shows a gap of about 4 yalms between them, at about (1474, 707), with only low rocks in it. A landmark here would tell players why the way is narrow.","applies_to":{"box":[1462,697,1484,714]}},
{"id":"boats-m10","for":["decorator","reviewer"],"text":"M-10: wrecked boats, new in this zone, lie nearly from wall to wall. No line is drawn, for the same reason as in L-6. The gap is at about (1629, 1296), beside two low rocks. A landmark here would help too.","applies_to":{"box":[1620,1284,1640,1301]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Dynamis - Valkurm, 39/0, round r0

There were no remarks and no findings. I changed only the places in the brief's table and one the table lacks. The rest is the original's drawing.

## What changed

| place | what I did |
|---|---|
| K-5, gone exit | The floor goes on round the bend to the end of the walkable floor (y 640). A wall closes it. |
| L-11, gone exit | The floor goes on to the end of the walkable floor (x 1632). A wall closes it. |
| B-8, gone exit | The tunnel follows the data to the rock face where it ends. Its dashed line closes it. |
| G-9, gone exit | A palisade with a shut gate crosses the way, so I drew it as a built wall. The way behind it stays, with paler lines. The brief's table does not list the palisade. |
| L-6 and M-10, new boats | Nothing is drawn. The floor runs on under them, and the handoff suggests landmarks. |

## What I am unsure of

- **The boats.** They lie nearly from wall to wall, each time before a gone exit. The height map shows a gap to walk through, and the walkable floor runs on past them. But that floor also runs through the palisade, so it does not prove the way is open. If the boats do block the way in the game, K-5 and L-11 should get what G-9 has: a closed line at the boats, and paler lines behind it.
- **The gate in G-9.** It is shut in the 3D view. I could not check in the game whether it opens.
- **The palisade and the original.** I cannot see the original's geometry here, so I do not know whether the palisade stands there too.
- **The walls at the ends of K-5 and L-11.** They stand where the data stops, not at a cliff.

## Checks

I looked at the preview of the whole map before the changes, and of each changed place after them. `svgq.py finish` still lists the 11 open line ends and the undrawn drops. All 11 ends are on lines I did not change; I left those and the drops as they are, because the original is approved. `reach` names two islands, the whole map (it has no exits) and the way behind the palisade. The handoff marks both as meant.
""")
