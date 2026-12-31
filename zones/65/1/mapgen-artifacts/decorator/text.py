import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id']!='arrival-b4']
for e in h:
  if e['id']=='one-way-size':
    e['text']="The nine one-way arrows at drops are 0.4 to 0.75 of the stencil's size, and so fit the narrow tunnels. The six at slanted ledges (C-4, E-9, two at G-9, I-10, K-11) have 0.55 and cross the middle of the ledge about square, as the remark arrows-clear-of-ledge asks. They are turned up to 9 degrees off square, so that the head keeps clear of the ledge and of the walls."
h.append({"id":"exit-b4-two-way","for":["reviewer"],"applies_to":{"box":[100,255,410,480]},"text":"The exit z1t8 at B-4 has a brown arrow, as the remark b4-exit-arrow-back asks: people leave there. The brief still marks it as a place where people only arrive; the remark goes before that."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
ids=["drop.c4","drop.e9","drop.g9-north","drop.g9-south","drop.k11"]
json.dump([{"id":"F010","reply":"fixed","text":"The five drop arrows you name, and drop.i10, are now 0.55 of the stencil's size and cross the middle of their ledge about square, as arrows-clear-of-ledge asks. The red of each head is over 2 px clear of the ledge and the walls, and each tail ends about 7 px past the ledge on the high side. arrive.b4 is not moved but taken out: b4-exit-arrow-back makes B-4 an ordinary exit again, with a brown arrow.","changed":ids+["drop.i10","arrive.b4","exit.zone_line:z1t8"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
a=r.index('# Mamook');b=r.index('## Drawn')
r='''# Mamook, map 65/1: decorator, r0 of the run of 2026-12-31

## This round

- **arrows-clear-of-ledge** (Bev) and finding F010: done. The six red arrows at C-4, E-9, G-9 (two), I-10 and K-11 are 0.55 of the stencil's size and cross the middle of their ledge about square, in the directions the remark gives. Head and tail are clear of the ledge and the walls. The heights on both sides show that each points down.
- **b4-exit-arrow-back** (Bev): done. The red arrow `arrive.b4` is out. The exit has its brown arrow again, and the name stands 76 px higher, above the arrow's head.
- **no-tunnel-arrows** (Remy): still as asked. No arrow at G-8 (877, 993) or H-7 (1024, 945).
- The other three arrows (I-8, K-9, J-11), the water, the landmarks and the other four names are as they were.

'''+r[b:]
r=r.replace("a red arrow at each of the nine drops that close a whole tunnel, and one at the mouth of the exit at B-4, where people only arrive.","a red arrow at each of the nine drops that close a whole tunnel.")
r='\n'.join(l for l in r.split('\n') if not l.startswith('- The exit at B-4 is one way by the data'))
open('out/report.md','w').write(r)
