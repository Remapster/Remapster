import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map can be used as it is, and it has what the ticket asks for: all 20 round pillars of G-3, I-5, L-8, I-11 and G-13 are drawn like the hall pillars. All 15 doors are open, all pieces join, and no way is closed by a pillar. One blemish is left, for compose: the free ends of the partition walls are cut off square."
d['new']=[]
d['remarks']={"cartographer:ticket-2026-12-31":"followed","decorator:ticket-2026-12-31":"followed"}
d['changes']=[
{"id":"F001","status":"fixed","why":"All 20 pillars are on the finished map at the places given, as the circle of the hall pillars (radius 5 px, dark outline, paper inside, no base). In I-5 they lie on the rings of the height map at zoom 8; the other four rooms show the same rings at the same places. People can walk round each, and no opening is narrowed."},
{"id":"F002","status":"open","why":"Looked at again at zoom 8 in G-5, and in the cell pictures of the other seven rooms: the ends are still at full width with a square cut. The decorator's handoff partition-pillars is right that a round pillar stands at each outer end and corner (height map of G-5, and the 3D view from 864,655). If an editor wants those drawn, the circles would cover the 16 outer ends, and only the 8 ends of the middle walls would need the taper."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
a=r.index('## Routes'); b=r.index('## What the checks print')
routes=r[a:b].rstrip()
routes=routes.replace("- G-3 to the east side: G-4, stairs H-4, I-4, I-5. Clear;","- G-3 to the east side: G-4, stairs H-4, I-4, I-5. Clear, also round the new pillars of both rooms;")
routes+="\n\nAll routes were walked again on this drawing, at zoom 2. The new pillars stand clear of every opening in G-3, I-5, L-8, I-11 and G-13, and they read as the same thing as the hall pillars.\n\n"
new="""# Review r0 of map 77/6, Nyzul Isle (regeneration ticket of 2026-12-31)

The map has what the ticket asks for: all 20 round pillars of G-3, I-5, L-8, I-11 and G-13 are drawn like the hall pillars, at the places given. F001 is fixed. Nothing new was found. F002 (low, compose) stays open: the free ends of the partition walls are cut off square.

"""+routes+"""## What the checks print

- lint: 24 loose ends, all of them the partitions, which are real walls (handoff partitions).
- drops: 28, none over 0.8 yalm, at the feet of pillars. No ledge is due (W-05).
- reach: one island, as the map has no exit. doors: all 15 open. decor-check: nothing lies on a wall. There are no labels and no leaders to check.

## Unsure

- For the editors, from the decorator's handoff partition-pillars: the same round pillar stands at the corners and outer ends of the partitions in eight rooms (G-5, I-6, G-7, E-8, K-8, G-9, I-10, G-11). The height map shows the rings in all eight; I looked at G-5 in 3D. I raised no finding, as these pillars are part of a wall, neither the ticket nor a rule asks for them, and the pillars in the other walls are left out too. Drawing them would also settle the outer ends of F002.
- The west lies 4 yalm above the east, and the map shows both in one tone. By H-01 a map with little height hardly changes colour, so only the stairs tell of the two levels. An editor may want more difference.
- I did not try any wall or door in the game. That F-8 to G-8 and K-8 to L-8 are closed rests on the handoffs and on the 3D views of the earlier review; I did not repeat those views.
"""
open('out/report.md','w').write(new)
