import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='zegham-label':
        e['text']="Zegham Hill stands on the hilltop, wrapped and in the type door, moved 6 px west and 2 px down for the new ledge-1 (zegham-hilltop-step). The letters touch no line, but the hilltop is too narrow for the 3 px of N-06 on both sides: by measurement about 1 px stays free at the tightest spots, the last letter at ledge-1 and the foot of the H at ledge-t25933. svgq labels names both ledges, as its box is wider than the letters."
    if e['id']=='nation-header':
        e['id']='banner-place'; e['applies_to']={'box':[1472,1347,1816,1732]}
        e['text']="The banner of Bastok stands at (1472, 1347), full size, as banner-bastok asks. svgq banner has a place 128 px further west, at x 1344, as the nearest to the gate; it lies partly outside L-10 to N-14, which the remark names, so the banner stands at the west edge of that area, near where the game map prints it (1424-1785)."
    if e['id']=='oldton-one-label':
        e['text']="Two exits lead to Oldton Movalpolos, at (1361, 723) and (1457, 755), 102 px apart. They share one label (E-05). The arrow of the west way is drawn by hand in decor.svg, arrow.oldton-west.shaft and arrow.oldton-west.head, with the paths that oldton-west-arrow gives. It crosses the grid line at y 704."
        e['applies_to']={'box':[1340,680,1500,770]}
h.append({"id":"zeikt-name-place","for":["reviewer"],"applies_to":{"box":[270,890,400,1025]},"text":"water-names.json suggests Zeikt Creek at (272, 914), 92 px north of where the game map prints it. It is not taken over: the name stands at the height of the game map, moved 60 px east, so that its side facing the creek is where the game map has it, at x 396 (N-08). The suggested places of Obere Creek and Drachenfall are taken over."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# North Gustaberg, 106/0, decorator, round r0

A run for a regeneration ticket. The drawing of the last run stays; these are the changes.

## Remarks
- oldton-west-arrow: done. The west way to Oldton Movalpolos has its own arrow, with the two paths of the remark. The name and the arrow of the east way are as they were.
- banner-bastok: done. The banner of the Republic of Bastok stands at (1472, 1347) to (1816, 1732), full size, inside L-10 to N-14. The map had no small label with that name to take out.

## Also changed
- Zegham Hill: 6 px west and 2 px down, clear of the new ledge line on the hilltop, as the cartographer's handoff asks.
- Zeikt Creek: 60 px east, so that its side facing the creek is where the game map has it (N-08).
- Obere Creek and Drachenfall: moved by 2 to 7 px, to the places in water-names.json.

## As before
- Water, waterfall, outpost hut, bridge planks, roads, and all exit labels.
- Left out: the obelisk on Zegham Hill at (1232, 912), which the game map does not draw; trees and mountains, as the game map draws none on this land that the floorplan does not show; the small wooden fences in the east field.

## Unsure
- Zegham Hill touches no line, but has only about 1 px free at the tightest spots, not the 3 px of N-06. The hilltop is too narrow for more in the smallest type.
- The banner could stand 128 px further west, nearer to the gate, but then partly outside the cells the remark names.
- Zeikt Creek does not stand where water-names.json suggests, (272, 914): that is 92 px north of the game map's place and further from the creek.
- The leader of Drachenfall follows the game map's, so it crosses the cliff and the dashed sides of the cave behind the fall.
- The roads are a reading of the texture map; the style guide says a map without them is complete.
""")
