import json
p='out/handoff.json'; h=json.load(open(p)); H={e['id']:e for e in h}
H['two-storeys-drawn']['text']="Two storeys: the gallery (16 yalms) is on floor-L1, the garden (0) on floor-L0. The scalloped line between them is a drop of 16 yalms with no stair in this map."
H['tone-points']['text']="No heights are set for the tone any more: mapgen's own are used (H-01). The garden, the larger floor, is the main floor and plain; the gallery is lighter."
H['west-garden-passage']['text']="The passage west out of the garden runs at garden height under the gallery and beside the south-west chamber. Dashed lines are its walls under the gallery; between x 966 and 948 they are solid beside the chamber, then dashed again, as the corridor beyond is vaulted (data-covered is set by hand). The gallery's own wall crosses over it at x 966 on purpose. The north dash also passes under the closed tower at (972, 1050), where compose makes it thin. The game's map does not show this way."
H['pool-shape']['text']="The water's hole in the garden floor is the shore at -0.5 yalm: pool and south-east pond are one shape joined by a neck at (1095, 1034), as on the game's map. The drawing has no shore line any more: the edge of the pool is the decorator's now (S-04), so please draw it along the hole. The island and the two sides of its bridge keep their wall lines, as they are drops of about 3 yalms. The arm north goes under the gallery's edge at (1056, 928): stop the water there. The bridge to the island is floor over the water."
H['garden-foot']['text']="The game's map has a faint line inside the gallery, the foot of the garden wall 6 to 10 px under the gallery's edge. By F-07 it could be dashed, but it is left out on purpose: it would run along the fronts of the towers and break into crumbs of dashes."
H['island-tower-trunk']['text']+=" It is solid, no hole or pit, so it has no mark (W-11, W-12)."
h.append({"id":"ground","for":["decorator","reviewer"],"text":"The garden is natural ground (floor_field); the gallery, its chambers, the east room, the passages and the island with its bridge are laid (floor_built). The walls round the garden stay built and straight although grass lies at their foot: in 3D they are laid masonry on a low stone kerb.","applies_to":{"box":[950,886,1264,1122]}})
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"wall-tba5cb goes on in walls-hidden from (980, 1050) to (966, 1050) and ends on wall-5. On the south side wall-t3942e now goes on to (956, 1061) and meets wall-6 as well. From x 973 to 966 the line lies under the closed tower, so compose draws it thin there.","changed":["wall-tba5cb","wall-t3942e"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# 151/5 Castle Oztroja, round r0 of the regeneration ticket

One finding was open (F001), no remarks. The ticket asks for the style guide of today.

- F001, fixed: the dashed north wall of the garden's west passage reaches the wall at (966, 1050). The south one now reaches (956, 1061) too.
- Floors (F-01): the garden is natural ground now. The island and its bridge are a piece of their own, laid.
- Walls (W-01, W-04): all stay built, also round the garden, where 3D shows laid masonry. The towers' lines end on the wall they stand at; they were 1 px short.
- Pool (S-04): the shore lines are taken out, as the edges of ponds inside the floor are the decorator's. The hole for the water is unchanged.
- Exits (E-02): the floor past the north-west and south passages is 4 px longer, so that at least 32 px lie beyond the data. The west passage is dashed beyond the map, as its corridor is vaulted.
- Holes and pits (W-11, W-12): none on this map, so no marks.
- Heights (H-01): the heights set by hand are cleared. The garden is the main floor now, the gallery lighter.
- Labels are the decorator's.
- Left as they were: gallery, towers, corner chambers, east room, the 14 px wide bridge east.

`svgq.py finish`: lint, reach and doors are clear. It lists 37 drops without a line; I did not look at each. The largest lie where the palms' crowns are, others at palm trunks and the garden wall's foot, which are left out on purpose.

Unsure:
- Whether the foot of the garden wall, faint on the game's map, should be dashed in under the gallery (F-07). I left it out: it would run along the towers' fronts.
- Whether the island is laid or natural; the data does not say. Drawn as laid.
- Until the decorator draws the pool, its hole has no edge in the preview.
""")
