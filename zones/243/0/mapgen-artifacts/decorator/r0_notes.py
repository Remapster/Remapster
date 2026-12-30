import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='pits-clear':
        e['text']="No decor or label lies on the two pits of the audience hall (W-12), and their pillars are not drawn. The five openings of the Quadrangle are open sky by the remark quadrangle-openings-sky: the decor adds no fill there. The bed at (950-973, 1066-1088) is a real planter in the corner of the north-west one."
    if e['id']=='short-corridor-stairs':
        e['id']='hall-stairs'
        e['text']="The big stair between the hall's two pits (y 829-868) is drawn, though the hall is a building: people walk it from the lower floor at -2 to the gallery at 5 (F-08, wording of 2026-12-29). The short flights at y 703-715 and y 934-944 climb 1 yalm each and lie nearly whole under the hall and its south bar, so they are left out."
    if e['id']=='pillars-true-place':
        e['text']="Six small pillars stand at their place in the texture (M-03). The game map has five, some of them elsewhere. A seventh, in the north-east opening of the Quadrangle at about (1085, 1071), is left out: the game map has none there."
h.append({"id":"dynamis-no-label","for":["reviewer"],"applies_to":{"box":[800,1116,1145,1192]},"text":"The brief lists Dynamis - Jeuno at (1135, 1182) and Dynamis - Jeuno [D] at (810, 1126), set by hand and with no zone line. They have no label: E-04 asks for one at a door, gate or boat, and mg view shows only open paving and parapets there. Both have a marker in Remapster, and the game map prints no name. If E-04 is meant to cover them too, two red exit names are to be added."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; s=open(p).read()
new='''# Decorator, map 243/0

## Run of 2026-12-30, round r0 (regeneration ticket: the Quadrangle's openings)

No findings and no feedback for the decorator.

- **Quadrangle openings** (remark quadrangle-openings-sky): the five are no longer filled brown. The decor adds nothing in them but the planter in the corner of the north-west one, which was there before. No change was needed.
- **Stair in the audience hall** (F-08, wording of 2026-12-29): drawn now, nine lines between the two pits, from the lower floor up to the gallery. The last run left it out, as the older wording had no stairs inside a building.
- Labels and all other decor are unchanged. F002, F008, F009 and F010 are kept, F001 as far as R-06 allows (see below).

**Unsure**
- Dynamis - Jeuno and Dynamis - Jeuno [D] have no label. The brief lists both without a zone line. E-04 now asks for a name at a door, gate or boat, but the 3D view shows only open paving at both points. The reviewer decides.
- The points under "Unsure" below still hold, except the one about brown Quadrangle pits, which the remark settled.

'''
s=s.replace('# Decorator, map 243/0\n\n',new,1)
open(p,'w').write(s)
