import json
from PIL import Image
im=Image.open('views/map-704-576-1472-1472-x1.png').convert('RGB')
for p in [(992,720),(960,630),(1184,672),(1075,857),(985,1439),(1120,1090)]: print(p,'%02x%02x%02x'%im.getpixel((p[0]-704,p[1]-576)))
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['I-11']='end cave closed and joined on the redrawn line; clean'
d['summary']='The seven lava pools are now drawn and filled, each where the texture has it and with a way past; tunnels, bridges and passages are all open. What is left is one low point for compose: the whole cavern has one tone, though the north tunnel lies about 20 yalm above the rest.'
d['new']=[{"role":"compose","cell":"H-6/b3","box":[871,599,1110,875],"ids":["floor-1"],"severity":"low","category":"design",
"title":"the cavern has one tone though its north tunnel is 20 yalm higher",
"text":"Takes over F001. The north tunnel lies at about 60 yalm, the main floor at about 40, and the path between the pits falls from one to the other, but all of it is #eac883. H-01 wants higher floor lighter, and H-02 a long ramp that goes from shade to shade. The cartographer has set the points (main floor 40.21, highest 70.21), so one step is 7.5 yalm and the tunnel lies more than two steps up; map.svg still holds a single band, tone.L0.b0, over the whole floor. By the cartographer's trials the bands come only with a main floor at 32 or lower, which turns the caves almost to the colour of the paper, so that is no way out. Right would be the caves plain, the tunnel lighter and the path in shades between. Also in: G-5, H-5, H-7, I-7."}]
d['changes']=[
{"id":"F001","status":"withdrawn","why":"It was sent to the wrong role: the cartographer set the points as asked and the tone did not change. A main floor at 32 is not wanted, as it would turn the caves almost to the colour of the paper. The point goes on in the new finding for compose."},
{"id":"F002","status":"fixed","why":"All seven pools are closed lines with the floor cut out, at the places of the texture within a few px; the rock in the hall's ring has its own line, and a way past every pool is open. The two beside the way into the hall join the cave wall, which reads well."},
{"id":"F003","status":"fixed","why":"All seven pools have the ochre fill right up to their lines, nothing sticks out, and the rock in the ring stays free."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review of 63/5, Lebros Cavern, after the zone review

All 22 cells looked at. F002 and F003 are fixed, F001 is withdrawn, one new low finding goes to compose.

Unsure of:

- **Tone by height.** My advice in F001 (highest point about 70) did not work. That the cause is in compose rests on the cartographer's trials and on the single tone band in map.svg; I did not see compose's code or repeat the trials.
- **Lava pools against 63/2 and 63/4.** This folder has only map 63/5, so I judged the pools by the findings' description and the texture, not beside the other maps.
- **Lava pools and the data.** The game map draws none and the data has unseen floor over them, so people may be able to cross where the map now shows a pool. The zone review asked for them; I followed it.
- **Two pools beside the way into the hall** touch the cave wall; in the texture 1 to 4 px of rock lie between.
- `svgq.py doors` still says "wall through" at nine doors. All are open on the map.
''')
