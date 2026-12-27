import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
h['two-storeys-drawn'].update(text="Two storeys on one map. The inner scalloped line is the open edge of the gallery (about 16 yalms, built floor, light), a drop to the garden (about 0 yalms, natural ground, dark). People can drop into the garden but not climb back, so svgq reach calls it an island. The garden runs on a little way under the gallery; that part has no floor piece and its far walls are not drawn, because they would darken and clutter the gallery above.")
h['garden-island']={"id":"garden-island","meant":True,"for":["decorator","reviewer"],"applies_to":{"box":[966,922,1127,1083]},"text":"The garden is cut off from the gallery on purpose: no stairs join them. Its ways out are the covered ways west and east under the gallery."}
h['gallery-bays']['text']="The thirteen round bays in front of the gallery's straight outer wall are solid stone, not rooms or alcoves: no floor inside them, though their outlines are closed. Neighbouring bays now meet in one point on the wall; the slits of about 2 px between them are left out (W-07)."
h['west-passage']['text']="The passage to the Altar Room is a tunnel on the garden storey that the game map leaves out, so it is a covered way (E-08): paper colour, two thin dashed sides, from past the exit to the edge of the gallery over the garden. The outer wall is open for it at x 966, y 922 to 934. The front of the first west bay is drawn across it on purpose, as it stands on the gallery above. Keep labels and decorations off the dashed lines."
h['stacked-exits']['text']="The east opening exists on both storeys, one above the other: the gallery's leads to 151/2, the garden's to 151/1. The thin dashed lines from the opening to the edge of the gallery are the garden's way below. North-east only the gallery's opening leads on, to 151/15. The garden's one below it is a short dead end under the gallery: its dashed lines are taken out on purpose. All these ways are roofed, seen in 3D, so their floor past the opening has data-covered yes. Their bends follow the game map, and the east one runs about 26 px further south than printed, so that the way to the map's marker at (1188,1097) shows."
h['ground-classes']={"id":"ground-classes","for":["decorator","reviewer"],"applies_to":{"box":[960,886,1162,1098]},"text":"The garden is natural ground (grass, earth, rock behind its low south-west border), so its outer wall is an uneven line. The gallery, towers, island and bridge are masonry in 3D, so floor and lines there are built. The gallery's edge is a built line though it also borders the garden. The palms are real trees in a walled garden (L-09)."}
h['pool']['text']="The pool, its south-west pond and the channel are left open in the floor. Their shore line is in my drawing (wall-1, wall-2): draw no second one round the water. The channel ends at the south wall, at a grate. The bridge at y 988 to 996 crosses the water and slopes down to the ground at about x 1106, where its open end is. The shore meets it at (1102,988) and (1098,996)."
json.dump(list(h.values()),open(p,'w'),indent=2)
open('out/report.md','w').write("""# Castle Oztroja, map 6: report of the cartographer

There are no remarks and no open findings on this map. This round brings the drawing to the style guide of today, for the regeneration ticket.

## Changed

- Floor (F-01): the garden is natural ground now. The gallery, corner towers, island and bridge stay built.
- Walls (W-01): the garden's south-west and south wall is a natural line. The island's edge is a built line, as it is masonry in 3D.
- Bays (W-04, W-07): the bay fronts end on the outer wall, and neighbours meet in one point. The slits of about 2 px between them are gone.
- West passage (E-08): a covered way now, in the paper colour with thin dashed sides, from past the exit to the gallery's edge.
- East opening: the garden's way below the gallery has the same thin dashed sides, now up to the gallery's edge.
- North-east opening: the dashed lines of the garden's opening are taken out. The surveyor found that it leads nowhere.
- Ways out (E-02): all three are marked as covered, as all are roofed in 3D. The east one had solid sides before.
- Holes and pits (W-11, W-12): the map has none, so there is no mark. The ring on the island is the foot of a tower.

## Kept

- The tone heights (lowest -14, main floor 16), the straight outer wall, the thirteen bays and the shore at the bridge, as settled in F001 to F006.
- Left out on purpose: palms, jars and plants; the garden's floor and far walls under the gallery; the small grate recess in the south wall. The drops that `svgq.py finish` still lists were not each looked at again.

## Unsure

- The front of the first west bay still crosses the covered way, as it stands on the storey above. E-08 wants open mouths; F004 and F005 settled it this way.
- The bends of the ways north-east and east come from the game map. The 3D view east agrees with the first bend; the rest is not measured.
- The style guide gives the edges of ponds inside the floor to the decorator (S-04). The shore line stays in this drawing, as F001 settled it there.
- The texture of the gallery and island floor is brown and trodden, with no paving. Built is a judgement from the masonry round it.
""")
