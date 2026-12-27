import json
ch=[f'water-channel-{k}' for k in ('nw','ne','sw','se')]
json.dump([
{"id":"F002","reply":"fixed","text":"All four channels now have the class rm-f-pond. Their shapes and outlines are as before.","changed":ch},
{"id":"F003","reply":"refused","text":"The way up is a flight of steps, not a smooth ramp, so F-08 asks for the lines. Height map: `measure.py line 764 644 782 626 --climb 0.2` gives ten rises of 0.2 to 0.3 yalm, from -100.6 to -98.0, with level treads between them. 3D: `mg view 178 3 --at 758,650 --yaw 45 --pitch -5 --fov 60` shows the steps between the two side walls; the views of the other three platforms show the same. From above the slope looks even because a tread is only about 1.5 px deep and has the colour of the hall. The brief calls it a stair too. I agree that one model needs one drawing (Z-01): if it is the same model on the other maps, the drawing that fits the data is the ring, the two side walls and the thin stair lines between them, on all five. If you still want it plain for the whole zone, say so and I take the four sets out.","changed":[]}
],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='channels-as-water': e['text']=e['text'].replace('are drawn as water.','are drawn as water, in the pond colour (F002).')
h=[e for e in h if e['id']!='warp-stairs']+[{"id":"warp-stairs","for":["reviewer"],"text":"The four warp platforms have stair lines on purpose: the height map and the 3D view show ten steps of 0.2 to 0.3 yalm between the side walls. See the answer to F003.","applies_to":{"box":[758,598,1290,1450]}}]
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Decor of 178/3, r2

- **F002, fixed**: the four side channels have the pond colour, as on 178/2 and 178/5.
- **F003, refused**: the stair lines on the four warp platforms stay. The height map has ten steps of 0.2 to 0.3 yalm there, and the 3D view shows them. The reviewer decides.

The rest is as in r1:

- **Water**: the four side channels, up to the line of the floorplan.
- **Labels**: none. The game map prints no name but its title, and there are no exits.
- **Not drawn**: the eight standing stones and the eight gates, which the game map does not show either.

## Unsure

- The warp platforms should look the same on all five maps of the zone. I only see this one; if the others stay plain, they and this map differ.
""")
