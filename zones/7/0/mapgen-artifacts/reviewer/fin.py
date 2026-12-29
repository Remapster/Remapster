import json
d=json.load(open('out/review-delta.json')); r=json.load(open('round.json'))
d['summary']="The hills of both plains are now a readable maze of closed, empty outlines, and Parradamo Tor shows its ledges, cliffs and cracks as the data has them, with thin lines, no arrows and no route. Two ways between hills are drawn open though the walkable floor is blocked across them, while twelve alike are drawn shut. The chasm, bridges, covered ways, exits and names are right."
d['remarks']={k:'followed' for k in r['new_remarks']}
d['remarks']['cartographer:hill-maze']=d['remarks']['reviewer:hill-maze']='followed, but for two ways drawn open that the data blocks: see the finding'
d['new']=[
 {"role":"cartographer","cell":"K-8/b2","box":[1378,990,1394,1006],"ids":["wall-525","wall-530","wall-568","wall-584"],"severity":"medium","category":"wrong",
  "title":"Two ways between hills are drawn open where the data blocks them",
  "text":"In walkable.geojson a hole goes right across the way at two places the map leaves open: at (1386,998), x 1384 to 1387, between wall-525 and wall-530, and at (1220,1042), x 1218 to 1221, y 1039 to 1045, at the west mouth of the hole through the end of the hill between wall-568 and wall-584. Such a hole is no effect of the cracks in the ground: some 60 other cracked patches in the plains are walkable all through. At twelve places of the same kind the map is closed, as the data has it: (695,888), (696,983), (699,1050), (808,1129), (808,1159), (776,1194), (1315,974), (1400,1000), (1429,1160), (1234,1219), (1323,1224), (1225,1255). Right looks like this: these two are closed as well, the two hills joined at each. In 3D nothing visible stands in any of the fourteen gaps, so if you have a reason to hold the two for open, say it, as it would then count for the twelve too. Also in: J-8."},
 {"role":"decorator","cell":"J-9/b3","box":[1248,1024,1355,1164],"ids":["cliff-9","cliff-10","cliff-11","cliff-12","cliff-13","cliff-14","cliff-15","cliff-16"],"severity":"low","category":"readability",
  "title":"Eight loose chips of ink on open floor of the Tor",
  "text":"cliff-9 to cliff-14 lie alone on the top, cliff-15 and cliff-16 on the plain at the north foot. Each is 1 to 5 px long and nearly solid ink, with no floor edge going on from it, so zoomed in it reads as a speck and not as a cliff. On the top the ground there is only a short steep bit, with no step over 1 yalm, and people walk past its ends. Right looks like this: these eight are gone, or, where one is a real drop, it is a line like the others. Also in: J-8, K-8, K-9."},
 {"role":"cartographer","cell":"K-9/c1","box":[1430,1110,1440,1118],"ids":["wall-516"],"severity":"low","category":"readability",
  "title":"The small rock wall-516 has closed up",
  "text":"The outline at (1434,1114) is so flat that its two sides nearly touch and only a hair of paper is left inside: it reads as a blot of ink. Right looks like this: about 1 px more height, so that the hole stays open (W-01), with the ways beside it left as they are."}]
d['changes']=[]
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 7/0 (Attohwa Chasm)

All 35 cells looked at. Three new findings: one medium for the cartographer, one low each for the cartographer and the decorator. The new remarks are followed.

- The hill maze was held against the heights and the walkable floor: every walkable way between hills is open in the drawing. Two ways are open that the data blocks (the medium finding).
- The Tor: steps of 3 yalm and more lie on its lines or close to its foot; what else shows is standing plants, and rocks too small to draw. The six miasmas stand on open floor.
- The checks: exit z074 ends in a one-way drop with its red arrow; the islands and slivers are the Tor's ledges; the doors are the miasmas, open; the drops listed are the hills' flanks and the Tor's cliffs. The leader of Parradamo Tor must cross the cliffs to reach the top, and that of Kabhukka's Claws ends where the game map's does.

## Unsure

- **Fourteen gaps between hills**: the walkable floor has a hole right across each, but in 3D nothing visible stands there, only cracked ground. Twelve are drawn shut, two open. I went by the data. Somebody who knows the zone should walk one, for instance (695,888) or (1323,1224): if it is open in the game, all fourteen are.
- **The Tor's cliff lines** follow the data in steps of about a quarter px. Zoomed in very far they look like a staircase. The remark tor-cliff-lines asks for no simplifying, so I raised no finding; an editor may want them smoothed within that quarter px.
- **The way up the Tor**: the ledges are there, but how people get from the ground to the lower ones is not proven by the data.
- **Ledge ways along the chasm**: the short lines at (861,871), (1002,1160) and (1020,1159) are drops of about 20 yalm. If players use them as a way down, each needs a small red arrow (E-09).
""")
