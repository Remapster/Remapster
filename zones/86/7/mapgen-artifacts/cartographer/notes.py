import json
f='out/handoff.json'; h=json.load(open(f))
for e in h:
    if e['id']=='dark-sand-floor':
        e.update(id='pond-i8',for_=None,text="The hollow north-east of the pillar is a pond now (ticket-2026-12-31, W-12): the brief lists deep water at its bottom, though the 3D view and the game map show bare ground. Its floor is left out, so it shows bare paper until the decorator fills it with rm-f-pond, under the walls: 1112,1053 1106,1053 1101,1056 1099,1060 1099,1066 1100,1074 1107,1076 1111,1072 1115,1066 1117,1059. Its two shores, wall-1 and wall-2, are light landing lines on purpose: the way round the pillar leads through the pond, with no wall across. This replaces the surveyor's note dark-sand-is-floor.",applies_to={'box':[1096,1050,1120,1080]})
        e.pop('for_')
    if e['id']=='holes-closed':
        e['text']="The small dark holes in the rock are closed off by the wall on purpose: one north-east of the pond, one in the pillar, two at the head of the north-west bay. The small floor piece in the pillar is left out. The brief's hollow with water at (1120, 1049) lies in the north-east cleft: an unseen wall closes its mouth, so the cleft is left out (W-07) and has no pond; the water on the cave's side of the wall is drawn."
    if e['id']=='banks-no-line':
        e['text']="The low rock banks and the boulders at the walls have no ledge. svgq.py finish lists 5 short drops there of at most 1.2 yalm; the floor on both sides is connected and the game map draws none."
json.dump(h,open(f,'w'),indent=2); open(f,'a').write('\n')
open('out/report.md','w').write("""# Everbloom Hollow, map 86/7, round r0

## Remarks
- **ticket-2026-12-31**: done, as it holds here. The brief's table "Hollows with water" lists two hollows in I-8, both deep water. One, at (1104, 1075), lies in the box the remark names. The other, at (1120, 1049), lies just outside it, in the cleft behind the cave wall.
  - The dark hollow north-east of the pillar, (1099, 1053) to (1117, 1076), is no longer floor. The decorator fills it with the pond colour.
  - It reaches from the pillar to the cave wall, so the way round the pillar leads through it. Its two shores are light lines (S-04), and no wall crosses the way.

There were no findings. Nothing else in the drawing changed.

## Left out on purpose
- The cleft north-east of the pond, though the brief has water in it: an unseen wall closes its mouth, nobody can enter, and the game map does not draw it (W-07).
- The other small holes in the rock, and the small floor piece in the pillar.
- Ledges at the low rock banks. The drops check lists 5 short drops there, the tallest 1.2 yalm; the floor on both sides is connected.
- The four passages are open, each with 34 px of floor past it. The game map closes them.
- The way runs through door _2ee with no line across.

## Unsure
- Whether players can wade through the pond. The data calls the water deep and leaves it out of the walkable floor; the way is open because the remark asks for it.
- The pond's edge: no picture shows the water. It follows the rim of the dark ground and the edge of the walkable floor.
- Whether the cleft should show as part of the pond.
- The ways past the passages are straight pieces; their shape was not compared with the drawings of the neighbouring maps.
""")
