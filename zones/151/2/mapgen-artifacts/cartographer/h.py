import json
p='out/handoff.json'; J=json.load(open(p))
for h in J:
    if h['id']=='open-ends':
        h['text']="Four corridors end open on purpose, where they go on in another map of the zone: (896, 864), (1280, 992), (832, 1120), (1152, 1184). The short floor past each is context: it only shows that the way goes on, and its direction is taken straight on. The north corridor is not one of them: a stone wall about 6 yalm high closes it at (992, 782)."
    if h['id']=='secret-wall':
        h['text']=h['text'].replace('The wall across the south hall at x 1087 is','The wall across the south hall at x 1085 is')+" It stands about 1 yalm west of its true place (x 1086.7) to keep clear of the grid line at x 1088."
        assert 'x 1085' in h['text']
J.append({"id":"flat-tone","for":["reviewer"],"text":"The floor has one height tone although the passages run from about 8 to 55 yalm. All of it is one area between the drawn walls, and compose gives that area one band; neither mg tone nor cutting the floor into pieces changes it. It is for compose.","applies_to":{"box":[721,730,1327,1261]}})
json.dump(J,open(p,'w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Seen in 3D: the stone wall closes the corridor. Both side walls now run on to y 782 and wall-t1feae turns across from (986, 782) to (998, 782). floor-1 reaches y 782 and floor-2 is gone. The open-ends handoff names the other four ends only.","changed":["wall-t1feae","wall-t3dcdf","floor-1","floor-2"]},
{"id":"F002","reply":"fixed","text":"Both stubs moved to x 1085, clear of the grid line, still joined to the hall's walls at y 1235 and y 1261, with the same opening.","changed":["wall-tea386","wall-1"]},
{"id":"F003","reply":"partly","text":"Not solved in the drawing; it goes to compose. mg tone with lowest 8, main 15.7, highest 55 was widened to -14.3, 15.7, 105.7, as the scale has a minimum of 120 yalm, and the floor stayed in one tone (tone.L0.b0). Cutting floor-1 into five pieces at the climbs gave one tone too: compose takes the whole floor as one area. The style sheet says an area that spans more than one band is banded inside, which does not happen here. I took the tone heights and the cuts out again: they changed nothing, and the default step of 15 yalm shows the climb better than the 22.5 the set heights gave.","changed":[]}
],open('out/replies.json','w'),indent=1)
s=open('out/notes.md').read()
s=s.replace("# Castle Oztroja, map 151/2, round 1\n\nNo notes and no findings to answer.","""# Castle Oztroja, map 151/2, round 2

## Findings
- F001: the north corridor is closed at y 782 by the stone wall seen in 3D.
- F002: the two pieces of the secret wall stand at x 1085, clear of the grid line.
- F003: not solved here. The floor stays in one tone with other tone heights and with the floor cut into pieces; it goes to compose.""")
s=s.replace("- The five open ends: the short floor past each is a guess at the direction. The game's map closes the north one.","- The four open ends: the short floor past each is a guess at the direction.")
open('out/notes.md','w').write(s)
