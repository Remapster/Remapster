import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket's wish is carried out: the four patches of bare earth on the rim have the natural colour and read as earth, not as holes. The arena is complete, its rim closed and its ways open. Only the position of the conflux marker is left, a question for the editors."
d['remarks']={"cartographer:ticket-2026-12-31":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"Looked at zoom 8: plant.5 has about 4 px of free floor before the rim line, and plant.4 stands about 4 px clear above it."},
{"id":"F002","status":"fixed","why":"floor-2 to floor-5 have rm-f-floor_field, follow the texture and have no line towards the paving. In the finished map, with its plants, they get darker to the rim and do not read as holes. The three patches left laid, at about (940, 1080), (1092, 1125) and (1152, 1310), are smaller; the remark asks for the larger ones, and the reason given for them is good."},
{"id":"F003","status":"accepted","why":"mg tone keeps at least 120 yalms from lowest to highest, as its own output says, so five shades for these terraces are not possible. G-6 is now a shade lighter than I-7, with the change on the ramp. The other terraces share the plain tone, and the ways between them can still be read."},
{"id":"F004","status":"open","why":"Unchanged: the marker at (1260, 1032) lies in the pond. Only a check in the game can settle where the conflux stands."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
r=r.replace("""The map is complete and can be read. Four findings: three low ones (decorator 1, cartographer 2) and one for the data.""","""The run for regeneration ticket #1734. The ticket's wish is carried out: the four patches of bare earth on the rim (G-6, H-9 to H-10, J-9, K-8 to K-9) have the natural colour. In the finished map they get darker to the rim and read as earth, not as holes.

No new finding. F001 and F002 are fixed, F003 is accepted (the tool allows no closer steps of tone), F004 stays open for the editors. All 37 cells were looked at.""")
r=r.replace("The ramps show no change of tone (raised).","The ramp from I-7 to H-6 now gets lighter as it climbs; the one from J-8 to I-7 stays plain (F003, accepted).")
r=r.replace("the 3D view shows a parapet across its end, so","the 3D view of the last run showed a parapet across its end, so")
r=r.replace("The 3D view shows only air behind it;","The 3D view of the last run showed only air behind it;")
r=r.replace("- drops: the 43 beside walked floor are up to 2.1 yalms high. By their places they are plants, lamp bases, the rock spikes at the rim and the broken edges, not ledges across a way. No line is missing.","- drops: six beside walked floor, up to 1.2 yalms high and 1.6 long, all at the corner pillars of the pond. They are no ledges; no line is missing.")
r=r.replace("(raised for the data)","(F004, for the data)")
i=r.index("- Whether mg tone"); r=r[:i]+"""- Three small or inner patches of earth, at about (940, 1080), (1092, 1125) and (1152, 1310), keep the laid colour. The cartographer tried the natural one and saw gaps in the floor; I did not see that trial. An editor may want them alike.
- The sister arenas 182/103 and 182/110 are not in my folder, so I could not compare the earth with theirs.
- The title says Map #6, the brief calls it Remapster map 7. The number comes from zone.json; I take it as meant.
"""
open('out/report.md','w').write(r)
