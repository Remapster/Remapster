import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='teleporters-drawn':
        e['text']=("The five teleporter platforms are the stencil teleporter-aht-urhgan, upright, 20 by 20 px instead of its own 24, as the remark platform-stencil asks. "
          "This replaces the square with a disc that F001 asked for; the shapes teleporter-*.base and teleporter-*.disc are gone on purpose. "
          "The game map does not draw the platforms. They have no label: teleports inside the zone get none (N-02).")
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
i=s.index('## On the map')
s='''# Decorator, map 75/2, round r0

One remark was new, and it is done. No findings were open. `labels.json` is unchanged.

## The remark

- **platform-stencil**: done. Each of the five teleporter platforms is now the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with its middle at (896,1024), (1152,1024), (1024,1280), (960,1408) and (1088,1408). The ten old shapes, a square and a disc at each, are taken out. The new ids are `teleporter-northwest`, `-northeast`, `-centre`, `-southwest` and `-southeast`.

Nothing else in `decor.svg` changed.

'''+s[i:]
s=s.replace('five, each a square with a disc. The game map','five, each the stencil. The game map')
j=s.index('## Checked')
s=s[:j]+'''## Checked

The preview of the whole map beside the game map, and all five platforms over the texture: each disc lies on the blue disc there. `decor-check` and `labels` report nothing. `reach` calls the whole map an island, because no exit leads out of it.

## Unsure

- The grid lines at x 960 and x 1088 run through the middle of the two southern platforms. The remark gives these places, and the platforms are there in the game, so they stay.
- Whether the plinths and the column have the shape, class and drawing layer of those on 75/1, which cannot be seen from here.
- In the preview, the last 4 px of each pale outer wall, where it meets the ledge (y 832 to 836), show at full strength. It is hardly visible at normal size, and not the decor's.
'''
open(p,'w').write(s)
