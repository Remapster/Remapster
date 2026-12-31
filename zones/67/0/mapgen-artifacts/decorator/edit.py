import re,json
p='out/decor.svg';s=open(p).read()
s,n=re.subn(r'<g id="(west-tunnel|arena)"[^>]*>\s*</g>\n','',s);print(n)
open(p,'w').write(s)
p='out/labels.json';d=json.load(open(p));l=d['labels'][0]
l['arrow']['length']=76
l['note']="exits.json: the exit label compose generates (rid:z1v0>z1gl); moved up 24 px, its arrow 28 px, so that the arrow starts at the end of the way (E-05) and no grid line runs through the name (N-05); the arrow is 76 px long, so that its head stays clear of the grid line at y 832 (E-05)"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
h=[{"id":"decor-empty","for":["reviewer"],"text":"decor.svg has no shapes, on purpose. The data shows no water, stairs or free rocks in the halls, and there is no game map whose landmarks could be followed. A dungeon has no trees (L-09). South of the two gates at y 1136 nothing is drawn, after the remark no-torn-arena.","applies_to":{"box":[690,420,1240,1140]}},
{"id":"ledges-no-arrow","for":["reviewer"],"text":"No red arrow at the three ledges: each is a grassy bank with a slope round its end in the same hall, so people get back up (E-09). stops.geojson lists no drop.","applies_to":{"box":[690,596,1044,1100]}}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 67/0 (Jade Sepulcher), r0

There were no remarks for the decorator and no open findings for it.

- **The arena is gone from the floorplan** (remark no-torn-arena): the two empty groups for it and the west tunnel are out of decor.svg, and the note about the arena's posts is out of the handoff. Nothing is drawn or named south of the gates at y 1136.
- **Water, stairs, landmarks, decorations:** none drawn. The pictures show grassy halls with slopes, no water, no treads and no free rocks, and there is no game map to follow.
- **Ledges:** no red arrows. People walk round each of the three in the same hall.
- **Exit label:** Bhaflau Thickets keeps its place. Its arrow is 8 px shorter, so that its head no longer lies on the grid line at y 832.

## Unsure

- The two shut gates have no name or sign, so the map does not say that the fight is on map 67/101. No file here gives a name for them.
""")
