import json
ids=json.load(open('scratch/ids.json')); T=ids['T']
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('fences')]
h+=[{"applies_to":{"box":[818,1034,996,1319]},"for":["decorator","reviewer"],"id":"fences","text":"The straight lines on the South-West Island are rows of iron fences between gravestones, 2 to 3 yalms high (finding F003): a large yard at G-9 and small groups at H-9, H-10 and H-11. Runs under about 13 px, gravestones and single posts are left out. Loose ends are meant. The game map does not show the fences."},
{"applies_to":{"box":[850,1150,866,1160]},"for":["decorator","reviewer"],"id":"fences-way-in","text":"The gap near 858,1154 is the only way into the part of the yard with the well. It is about 1.5 yalms wide in the data and drawn wider on purpose, so that compose does not close it. The gaps near 902,1083, 970,1186 and 962,1190 and those along x 942 are real too and drawn a little wider."},
{"applies_to":{"box":[818,1034,996,1319]},"for":["reviewer","editor"],"id":"fences-unsure","text":"Not proven to stop people: "+T[0]+" to "+T[-1]+", mostly the east side of the yard (x over 910) and the groups south of y 1205. The texture map and the 3D view show the same fences there, but the height map and the barriers have none. Whether people can walk through them has to be tried in the game. If they can, take these lines out."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F003","reply":"fixed","text":"The runs of about 13 px and longer are drawn as straight rm-s-wall_built lines, joined where they meet, with floor on both sides. wall-34 to wall-63 are in the height map at 2 to 3 yalms, over the climb of 1 yalm, and nearly all in the barriers too, so they stop people. "+T[0]+" to "+T[-1]+" are only in the texture map and the 3D view: the east side, a few runs at the edges of the yard, and more fences of the same kind south of the group at H-9, down to 977,1317. They look the same, so they are drawn, but the data does not prove that they stop people (handoff fences-unsure). The part with the well has one way in, a gap of about 1.5 yalms near 858,1154. It and a few other narrow gaps are drawn wider, as compose closes gaps of up to 6 px. Left out: gravestones, single posts and shorter runs, such as the small cross of fences near 872,1090.","changed":ids['H']+T}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write(f'''# Report, map 16/0, round r1 of the regeneration

**Finding F003: fixed**
- The iron fences on the South-West Island are drawn as built walls, wall-34 to {T[-1]}: the yard at G-9, the small group at H-9, and more of the same south of it, down to 977,1317.
- Runs under about 13 px, gravestones and single posts are left out.
- The scan of the other islands' texture and height maps found no fences there.

**Moved on purpose**
- Narrow gaps between fences are drawn a little wider, as compose closes gaps of up to 6 px. The main one, near 858,1154, is the only way into the part with the well.

**From round r0, unchanged**
- Remark openings-are-pits: the seven openings have data-pit="1" and are brown.
- Finding F002: wall-32 and wall-33.

**Unsure**
- {T[0]} to {T[-1]} are in the texture map and the 3D view, but not in the height map or the barriers. Whether they stop people has to be tried in the game.
- About a dozen free-standing ruins of 12 to 13 px are not drawn, though wall-33 is as short.
- The game map shows neither fences nor ruins, and could not be lined up exactly with the data. Positions follow the data.
''')
