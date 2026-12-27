import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The cave is in the looks of today: uneven walls that join, natural ground with its darker edge, two brown pits filled up to their line, ponds in the greener colour, and both passages open and fading out. Every way is open and the shape agrees with the data and the game map. Nothing new is raised, and the three older findings are fixed."
d["changes"]=[
{"id":"F001","status":"fixed","why":"At zoom 8 the brown fill meets the line all round both pits, with no pale gap and no lighter patch on the line. It comes from the pit mark; the decor has no fill there."},
{"id":"F002","status":"fixed","why":"wall-10, wall-12 and wall-14 end on the chamber wall and the water fills the bays up to it; no strip of floor is left behind them. Covering the narrow rock bank at pools 10 and 14 is fine, as it is no way."},
{"id":"F003","status":"fixed","why":"Looked at all eight joints at zoom 8 to 10: the line runs through each one without a nick."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review 0, map 173/4

- The ticket's points are met: walls, floor, passages, pits. The map has no labels: the game map prints no name but the title, and both open ends are passages inside the zone.
- F001, F002 and F003 are fixed. No new finding.
- Unsure: the ponds have the greener pond colour. Whether the pools on the zone's other maps have the same one cannot be seen from here (Z-01).
- Unsure: the game map draws only the south pool. The other 22 come from the data; the narrow east tunnels are busier for it, but the ways stay readable.
- Four pools at the east end are drawn after the dark patch in the texture, larger than the water in the data. The texture agrees, so no finding.
- The drops check still lists 16 spots. I compared them with the texture and the heights from above, not in 3D: they look like corals, flowers and shelves, which get no line.
""")
