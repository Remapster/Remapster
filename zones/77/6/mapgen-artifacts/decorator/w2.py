import json
p='out/handoff.json';h=json.load(open(p))
h.append({"id":"partition-pillars","for":["reviewer","editor"],"text":"The same round pillar also stands at each corner and each free end of the three-sided partitions in G-5, I-6, G-7, E-8, K-8, G-9, I-10 and G-11 (height map; mg view from 864,655 at yaw 45). In G-5: (835,611), (893,611), (835,669), (893,669). They are not drawn: ticket-2026-12-31 and F001 name only the five rooms where the pillars stand free, and here the circles would lie on the wall lines. Question: should they be drawn too? It bears on F002: these outer ends stop at a pillar, so a circle there would replace the taper. The middle wall's end, as at (864,640), has no pillar.","applies_to":{"box":[806,582,922,698]}})
json.dump(h,open(p,'w'),indent=2)
t=open('out/report.md').read().rstrip()+"\n- Whether the pillars at the corners and free ends of the partitions, in eight other rooms (G-5, I-6, G-7, E-8, K-8, G-9, I-10, G-11), should be drawn too. They are the same pillars, but the ticket does not name them and they would lie on the wall lines. See `partition-pillars` in the handoff.\n"
open('out/report.md','w').write(t)
