import json
h=[
{"id":"exit-leader","for":["reviewer"],"text":"The exit z1s6 lies on the round north platform with only lava past it. Its label therefore has a leader to the platform and no arrow (cartographer's note exit-place). The leader crosses the platform's inner ring, its edge and the pale rim of the low rock: any way out of the platform to the east does.","applies_to":{"box":[1097,760,1515,858]}},
{"id":"lava-plain","for":["reviewer"],"text":"The lava has no colour, as the style guide keeps lava ochre. The cave's far rock walls and the small rock spikes in the lava and on the rims of the low islands are left out on purpose: a single arena shows no surroundings (T-06), and nobody walks round the spikes.","applies_to":{"box":[680,700,1400,1340]}},
{"id":"no-drop-arrows","for":["reviewer"],"text":"The drops in the brief go from the arena, bridge hall and north ramp down to the lava, and unseen walls stand along most of these edges. They are no ways to go, so there are no red arrows.","applies_to":{"box":[880,880,1190,1100]}},
{"id":"ramps-plain","for":["reviewer"],"text":"The north and south ramps are smooth slopes; the few dark lines in their texture are cracks in the rock, far apart and uneven. No stairs are drawn (F-08).","applies_to":{"box":[1104,896,1140,1150]}},
{"id":"north-gate-open","for":["reviewer"],"text":"The shut metal gate across the north ramp, at y 951, is not drawn: the cartographer left the way open because the exit lies behind it. Whether and when it opens is not in the data.","applies_to":{"box":[1104,944,1140,960]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, 64/101 Navukgo Execution Chamber, r0

No feedback and no findings. There is no game map, so shapes come from the texture map, the height map and the 3D view.

## Drawn
- The twelve stone towers in the lava: four large, eight small, as two rings with paper inside.
- The gong between its two posts, with the edge of the raised floor in front of it.
- The ten posts round the arena, the two in the bridge hall, the stone flower in the middle of the arena floor (simplified), and the inner ring of both platforms.
- The one label, Mount Zhayolm, with a leader to the north platform and no arrow.

## Left out
- Water: there is none. Lava stays ochre.
- Stairs: the ramps are smooth.
- Red arrows: the drops lead only into the lava.
- The far cave walls, the rock spikes and the outer stones of the arena's paving.
- Other names: no source here has any.

## Unsure
- Whether the exit should have an arrow after all, and if so where to. `svgq.py leaders` reports that the leader crosses three lines; I left it so.
- Whether the gate on the north ramp opens. It is not drawn.
- Whether people come in by the tunnel's north-west end, which the floorplan closes.
- Whether the rock spikes are missed as scenery.
''')
