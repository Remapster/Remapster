import json,re
s=open('out/decor.svg').read()
s=re.sub(r'(id="cauldron"[^>]*?)r="5"',r'\1r="5.5"',s)
s=re.sub(r'<circle id="cauldron.inner"[^>]*/>','<circle id="cauldron.inner" data-layer="landmarks" class="rm-f-ink" cx="1312" cy="1068" r="1.5"/>',s)
open('out/decor.svg','w').write(s)
json.dump([
{"id":"F004","reply":"fixed","text":"floor-5 now ends in the south, open at y 872. The arrow starts there, at (608,873), and points south. It is short, so that its head ends at y 897, above the lower cave. The name stands to the left of it, clear of both caves.","changed":["exit.zone_line:z1qk"]},
{"id":"F008","reply":"fixed","text":"The ring has a radius of 5.5 in place of 8, and its centre is 1 px further north, at (1312,1068): with 6 at the old centre the two strokes would still all but touch. Floor now shows between ring and wall. Two circles merge into a blot at this size, so the inner one is now a dot.","changed":["cauldron","cauldron.inner"]}
],open('out/replies.json','w'),indent=2)
p='out/report.md';t=open(p).read()
a,b=t.split('## Unsure\n')
a=a.replace('decorator, r0','decorator, r1').replace('There were no remarks and no findings.','There were no remarks. Answered this round: F004 (the arrow of the west loop starts at the open end of its road) and F008 (the cauldron is smaller and clear of the wall).').replace('(1312, 1069)','(1312, 1068)').replace('to the left of the tunnel.','to the left of its short arrow, which points south from the end of the road, as on the game map.')
b='\n'.join(l for l in b.split('\n') if not l.startswith(('- The arrow of the west','- Two small lava')))
open(p,'w').write(a+'## Unsure\n'+b)
