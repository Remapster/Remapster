import json
p='out/handoff.json'; h=json.load(open(p))
for i,e in enumerate(h):
    if e['id']=='crag-of-mea':
        h[i]={"id":"crag-of-mea","for":["decorator","reviewer"],
          "text":"By the remark crag-lines-out the outline of the Crag of Mea is gone: its closed middle and its four feet have no lines, and the floor runs on under them as plain floor, so that no bare patch shows beside the stencil. Nobody can walk through the Crag itself: the stencil stands for it, with its foot at (1168, 793). Until it is placed, the spot looks like open ground. The three pavilions at (1104, 720), (1232, 720) and (1168, 784) are plain floor without lines.",
          "applies_to":{"box":[1080,640,1256,808]}}
        h.insert(i+1,{"id":"crystal-ridge","for":["decorator","reviewer","editor"],
          "text":"The one line from (1167, 591) to (1167, 639) is the crystal ridge north of the Crag, which the remark crag-lines-out asks for with the id chain-wall-1. mg compose refuses that id (a piece must be named by its kind and a number), so the line has the id wall-18; place, class and layer are as asked. Anything that looks for chain-wall-1 must use wall-18. Its two free ends are meant: the chain of crystals goes over it. compose bends the line by up to about 2 px, so look that the chain hides it. In the data the ridge goes on south to the Crag at (1168, 672), and the stencil begins at about y 657: about 18 px between line and stencil stay without a line, as the remark gives the end.",
          "applies_to":{"box":[1156,584,1180,672]}})
        break
h.append({"id":"trunks-over-channel","for":["reviewer"],
  "text":"The steps that svgq finish and stops.geojson report across the channel's bed at (882, 702), (884, 716), (942, 908) and (912, 1032) have no ledge on purpose: the bed has the same height on both sides of each, and what lies there is thin and hangs over it (dead wood).",
  "applies_to":{"box":[872,696,950,1040]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write('''# Tahrongi Canyon, 117/0, round r0

One remark, no open findings. The rest of the drawing is as in the last run.

## Remark

- **crag-lines-out**: followed, but for the id. The lines wall-tfadc4, wall-ta10bd, wall-t6cbbf, wall-t9ee41 and wall-t5e7ea are out. The crystal ridge is one natural wall from (1167, 591) to (1167, 639).
  - **The id is wall-18, not chain-wall-1**: `mg compose` refuses a name that is not a kind and a number.
  - The floor had holes inside the five outlines. I closed them, as they would show as bare patches where the stencil does not cover them. The remark does not say this in words.

## Looked at again, not changed

- The channel's ledges against the height map and the drops in `stops.geojson`: they agree, and the open ends lie where the banks turn into smooth slopes.
- Four steps across the channel's bed, at (882, 702), (884, 716), (942, 908) and (912, 1032): the bed is level on both sides, so they get no ledge.
- The three unseen walls stand at the pavilions of the Crag and stop people from one side only. They have no line; the Crag's stencil stands there.

## Left out on purpose, as before

- Short steep spots on open ground, 3 to 6 yalms high. W-05 asks for a ledge at every drop; people walk round these and the game map shows none.
- Trees, plants, bones, and nooks under about 2 px.
- The narrowest ways are about 3 px wider than the data.

## Checks

`svgq finish`: all four exits reachable, no island. 14 loose ends: 12 are the open ends of the channel's ledges, 2 those of the ridge. 87 drops without a line, the tallest at the dead wood over the channel, then the pavilions; I did not look at each of the small ones.

## Unsure

- Between the ridge's line (y 639) and the top of the stencil (about y 657) nothing closes the way, though the ridge goes on there in the data. The chain or the stencil may have to cover it.
- The short steep spots: the editors may want ledges on some.
- Whether people can pass under the four natural bridges: the 3D geometry has floor there, the walkable data does not.
''')
