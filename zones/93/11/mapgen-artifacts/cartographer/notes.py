import json
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='rubble-heap-floor'][0]
e['text']=("The rubble heap is solid in its upper part: people can only walk round it, as tried in the game client on 2026-12-29 (rubble-heap-solid). "
"wall-4 is the closed natural outline of the solid part, and floor-1 is cut out inside it. It is rock, not a hole or a pit, so it has no mark. "
"The low foot of the heap round it stays floor, open on all sides. walkable.geojson and walkable.floor-L0.png still run on unbroken over the heap; there they are wrong. "
"The game map does not draw the heap. The traced line wall-t69a53 is left out on purpose: wall-4 takes its place.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
a=s.index('There were no remarks.'); b=s.index('## Drawn')
s=s.replace('cartographer, round r1','cartographer, round r0 of the run of 2026-12-29')
a=s.index('There were no remarks.'); b=s.index('## Drawn')
s=s[:a]+'''## Remarks
- rubble-heap-solid, done: the solid part of the rubble heap in H-8 is a small rock now, one closed natural outline (wall-4, 13 by 13 px, x 1023 to 1036, y 1024 to 1037), with the floor cut out inside. The low foot round it stays floor, open on all sides. The handoff rubble-heap-floor is corrected. Nothing else in the drawing changed.

There were no open findings.

'''+s[b:]
s=s.replace('the line on the rubble heap (wall-t69a53)','the traced line on the rubble heap (wall-t69a53; wall-4 takes its place)')
c=s.index('- **Rubble heap.**'); d=s.index('- **Past the west door.**')
s=s[:c]+'''- **Rubble heap.** The outline joins the points where the tester was stopped. Two spots are less sure: the west side has only one such point, so its line follows the remark's size and the height map; and the tester's point (1031, 1034) lies 1 to 2 px inside the line, as a notch that small is left out (W-07).
'''+s[d:]
s=s.rstrip('\n')+'''
- **A small drop in the west of the cavern.** `svgq.py finish` lists a drop of 1.4 yalms, 2.8 yalms long, at about (1006, 976) with no line. It was there before and is left as it is, since rubble-heap-solid asks for no other change.
'''
open(p,'w').write(s)
