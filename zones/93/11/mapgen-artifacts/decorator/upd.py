import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='scenery-left-out':
        e['text']="The rubble heap is the cartographer's wall-4, the small closed rock at about px (1030, 1031), drawn after the remark rubble-heap-solid. It needs nothing from the decorator: its inside shows the paper colour. The game map does not draw it; that is a known difference. The boulders and the wooden scaffold in the cavern are left out: the game map shows neither, and an arena gets no scenery the game map does not draw (T-06)."
json.dump(h,open('out/handoff.json','w'),indent=2); open('out/handoff.json','a').write('\n')
open('out/report.md','w').write("""# Decorator's report, map 93/11, round r0

There were no remarks and no findings for me. `decor.svg` and `labels.json` are the same as after the last run.

- **New on the floorplan**: the cartographer drew the solid part of the rubble heap as a small closed rock (rubble-heap-solid). It reads as a rock in the preview, with floor all round it, and I added nothing to it. My handoff said the heap was not drawn; that is corrected.
- **Water**: the pool at the north end of the cavern, in the pond colour, as the game map draws it green. It still follows the cartographer's shore.
- **Landmarks, decorations, stairs**: none from me. The game map draws none, and I saw no steps in the texture.
- **Labels**: none. The game map prints only the title, and there are no exits to other zones.

## Unsure

- The wooden scaffold and the boulders are left out, as T-06 asks.
- The end of the pool's tongue is a plain edge, while the game map fades it out. No class gives a fade on a pond.
- The surveyor saw no water surface in the pool in the 3D view. The game map's green and the water data are the reason to draw it.
""")
