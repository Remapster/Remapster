import json
p='out/decor.svg'; s=open(p).read()
s=s.replace('class="rm-f-vegetation rm-s-detail"','class="rm-f-vegetation rm-s-ripple"')
for n,a,b,y0 in(('west',832,818,985),('east',1192,1206,985)):
    s=s.replace(f'x="{a-28.6:.1f}"',f'x="{b-28.6:.1f}"').replace(f'rotate(90 {a} 987)',f'rotate(90 {b} 987)')
open(p,'w').write(s)
json.dump([
 {"id":"no-labels","for":["reviewer"],"text":"There are no labels on purpose. The map has no exits, no game map and no names in its data, so any name would come from memory (N-01, T-06).","applies_to":{"box":[740,400,1330,1650]}},
 {"id":"pool-shaft","for":["reviewer"],"text":"The dark shaft in the middle of the pool is water like the rest and has no line of its own. The small round shapes on the pool are the larger of its lily pads, placed from the texture map; the tall flowers are left out.","applies_to":{"box":[844,925,1180,1124]}},
 {"id":"hanging-ornament","for":["reviewer"],"text":"The carved stone ornament over the pool hangs about 20 yalm above it from the roof. It is left out: it is not on the ground, and no game map shows it.","applies_to":{"box":[972,972,1052,1044]}},
 {"id":"one-way-drops","for":["reviewer"],"text":"Three drops have a red arrow: down to the south on both sides of the pool, and down to the north in the north tunnel. The walker found no way back up at any of them. How people get onto the ground north of the pool is not known.","applies_to":{"box":[788,660,1236,1020]}}
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, 170/101 Full Moon Fountain, r0

No feedback and no findings were open.

Drawn:
- The pool, in the pond green, up to the cartographer's line, with 24 of its larger lily pads.
- On each of the three domes, the ring at the top and the line where the low tail begins.
- The steps on the west side of the stone platform.
- Red one-way arrows at the three ledges: both sides of the pool, and the north tunnel.

No labels: the map has no exits, no game map, and nothing in the data names a place.

Unsure of:
- The pond green. The game's pool looks nearly black.
- The lily pads. With no game map to follow, they are my choice; they can go without loss.
- How people reach the ground north of the pool. The data shows only ways down from it, and calls its north-east part out of reach.
- The hanging ornament over the pool is left out.
''')
