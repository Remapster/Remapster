import re,json
p='out/decor.svg';s=open(p).read()
for g in ['crag-of-mea','tunnel-west','tunnel-maze','exit-meriphataud','exit-sarutabaruta','exit-buburimu','exit-maze-of-shakrami']:
    s,n=re.subn(r'<g id="%s"[^>]*>.*?</g>\n'%g,'',s,flags=re.S);print(g,n)
open(p,'w').write(s)
p='out/labels.json';d=json.load(open(p));d['labels']=[l for l in d['labels'] if l['id']!='crag'];json.dump(d,open(p,'w'),indent=2)
json.dump([
{"id":"crag-not-drawn","for":["reviewer"],"text":"The Crag of Mea of the original, landmark and label, is left out: the texture shows plain ground and the game map draws and names nothing there.","applies_to":{"box":[1088,576,1248,800]}},
{"id":"no-exit-labels","for":["reviewer"],"text":"There are no exit labels: this map has no exits. The one name on the game map is Ahropahgo Pass.","applies_to":{"box":[620,490,1400,1620]}},
{"id":"changed-ground-no-decor","for":["reviewer"],"text":"The north bay (G-4), the east bay (J-8), the closed tunnel mouths (E-5, K-5) and the pocket at H-13 get no decor: the game map draws nothing in them. The channel's light bands near G-4 and J-8 stay as in the original: the texture shows the dry channel in the same place, and ending there too. Bones lie on the ground at E-5 and K-5; the game map does not show them, so they are not drawn.","applies_to":{"box":[620,490,1400,1620]}}
],open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 45/0, round r0

An alternate of 117/0. There were no remarks and no findings.

## Changed
- Crag of Mea (I-5): landmark, label and leader removed. The ground is plain, and the game map shows nothing there.
- The empty groups of the crag, the two tunnels and the four exits removed. The drawing has none of them.

## Kept
- All hills and mountains, the light bands of the dry channel, and the label "Ahropahgo Pass", as in the original.
- Nothing added in the bays at G-4 and J-8, at the closed tunnel mouths (E-5, K-5) or in the pocket at H-13: the game map draws nothing there.

## Unsure
- UNSURE
""")
