import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='corridor-piers']
h.append({"id":"corridor-piers","for":["decorator","reviewer"],"applies_to":{"box":[382,923,1341,1304]},
"text":"The corridor's walls are one straight line along each side, on purpose (F001, ticket-2026-12-31). The texture shows six pairs of piers under the arches, each standing about 9 px (0.5 yalm) past the line into the corridor and 27 px wide: they are left out as small jogs (W-07). Only the narrowing at the west door stays. Anything that ended at a pier, such as an edge of the steps near x 733 to 782, now ends at the straight wall: north from (384,1226) to (1316,923), south from (410,1304) to (1341,1001)."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","changed":["wall-tc895c","wall-tf8c45","wall-1","wall-t02749","floor-1"],
"text":"Each side of the corridor is now one straight line along the bays: north from (384,1226) to the arena corner (1316,923), south from (410,1304) to (1341,1001), with floor-1 on the same lines. The old corners of the bays lie within 1.2 px of them. The narrowing at the west door stays as it was."}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("No remarks and no findings were open. The map","""## Remarks and findings
- ticket-2026-12-31 and F001: checked, and they hold. Each pier stands 9 to 10 px (0.5 yalm) past the wall line and is 27 px (1.5 yalm) wide, under both limits of W-07. In the 3D view they carry open arches; none is a doorway. I took out all twelve jogs: each side of the corridor is one straight line from the west door to the arena, and the floor follows it. The narrowing at the west door stays.
- Not checked: that the sister arena 180/104 leaves the piers out. Its drawing is not in my folder.

The map""")
r=r.replace("- The corridor's piers at each arch, square and at their true width. The walls beside the two flights of steps, which the traced lines lacked, go on in line with the other bays.","- The corridor's walls as one straight line along each side, also beside the two flights of steps, where the traced lines have none.")
r=r.replace("## Left out on purpose\n","## Left out on purpose\n- The six pairs of piers under the corridor's arches (W-07).\n")
open('out/report.md','w').write(r)
