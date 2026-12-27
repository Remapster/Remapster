import json
H=json.load(open('out/handoff.json'))
H=[e for e in H if e['id'] not in('exit-frames','pillars')]
T="The door frame at the zone line is drawn with its true narrow opening, about 7 px clear (R-06); the game map draws the exit as wide as the corridor. The way through is open, though svgq reach calls it shut because it expects 40 px."
H+=[dict(id="exit-frame-nw",**{"for":["decorator","reviewer"]},text=T,applies_to={"box":[858,690,870,718]},meant=True),
dict(id="exit-frame-se",**{"for":["decorator","reviewer"]},text=T,applies_to={"box":[1330,1114,1358,1126]},meant=True),
dict(id="pillars",**{"for":["decorator","reviewer"]},text="The four small closed outlines on the lower floors, at (868, 902), (924, 902), (1146, 1124) and (1146, 1180), are large round columns, not holes. The game map leaves them out.")]
json.dump(H,open('out/handoff.json','w'),indent=1)
j=["wall-102","wall-103","wall-202","wall-203"]
json.dump([
dict(id="F001",reply="fixed",text="Both exit doorways now have a short wall from each side, at u 864 and at v 1120, with the middle open.",changed=j),
dict(id="F003",reply="fixed",text="The four columns are drawn as small closed built outlines along their traced lines.",changed=["wall-tac3a0","wall-t8e604","wall-t324ef","wall-t6d52c"]),
dict(id="F004",reply="fixed",text="Same change as for F001, at the coordinates given.",changed=j)],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 72/12, round r1

## Findings
- F001 and F004, fixed: the doorways at both exits, (864, 704) and (1344, 1120), have their door frames, with the middle open.
- F003, fixed: the two columns on each lower floor are drawn as small closed outlines.

Nothing else in the drawing changed.

## The drawing as a whole
- Two halls of the same shape, the south-east one turned by 90 degrees, each with its corridor to Caedarva Mire.
- The drop of 4.5 yalms inside each hall and all the narrow doorways are drawn, though the game map has neither.
- Left out on purpose: the terrace outside the arches and the bend past each exit. The stairs and the low platforms are for the decorator.

## Unsure
- The columns are small: with a 3 px line only a dot of floor shows inside. I cannot see the other maps of the zone from here, so I could not compare the size.
- The lower floors: neither the surveyor nor the height map shows a way back up.

## Checks
- `svgq reach` calls both exits shut because it expects an opening of 40 px. The doorways are open, about 7 px clear; the handoff marks this as meant.
- `svgq doors` finds no line across the doors, so they are open. Doors _20r and _20s lie far from this map's floor.
- The drops listed are posts, pillar bases and the terrace that is left out.
""")
