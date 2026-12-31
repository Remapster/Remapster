import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='north-door-passages':
        x['applies_to']['box']=[914,752,1072,816]
        x['text']="The three ways to map 196/15 run on dashed under the north deck and past its north wall, the outer two turning outwards, and have no arrow or name from me. The cartographer asked for a passage arrow or link at each. The style guide has none for a passage: E-04 gives passages no label. The game map marks nothing there either."
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Report of the decorator, map 196/1, round r0 (regeneration ticket)

## This round

- `decor.svg` and `labels.json` are unchanged. There were no remarks and no findings for me.
- I checked them against the cartographer's changed floorplan (bare paper in the raised ground, the bent north ways, the paler bridge), in the preview and beside the game map. The stairs, ponds and exit names still fit, and `decor-check` and `labels` report nothing.
- The raised ground stays empty: bare paper is what the editors asked for there.
- `handoff.json`: the note on the north ways now covers their new course.

## On the map

- **Water**: a pond at the west and at the east end of the long tunnel, in the pond colour as on the game map, with a thin edge along the shore.
- **Stairs**: the four flights in the great cavern, from the landing at 60 yalm to the floor at 40.
- **Labels**: Konschtat Highlands in two lines as the game map prints it, a little higher so that no grid line runs through it. Oldton Movalpolos, which the game map does not name, below its arrow.
- The game map has no landmarks and no other names.

## Unsure

- The three ways to map 196/15 have no arrow, though the cartographer asked for one: the style guide has none for passages.
- North of the deck their dashes are paler but end at y 760 without fading to nothing. That is the floorplan's and compose's part, so I left it.
- Rails run through most tunnels. They are left out, as on the game map.
''')
