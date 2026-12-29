import json
json.dump([{"id":"F002","reply":"fixed","text":"The two sides of the way are short dashed lines (rm-s-trail, decorations) over the bone, at x 1139 and 1144, from y 998 north of it to y 1011 inside it. The dashes lie clear of the bone's two lines, so that they can be seen; the solid east side of the ramp goes on south of the bone. The west line ends inside the bone, since the upper flight turns west at y 1012 to 1016 and a line there would run across it. The bone keeps its whole shape. svgq.py reach still reports the ink there, as the bone's lines go on over the way: that is meant, see the handoff.","changed":["spine.way.west","spine.way.east"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id']!='spine-way']
h.append({"id":"spine-way","for":["reviewer"],"meant":True,"text":"The way down to the ramp at I-8 runs more than 20 yalm below Drogaroga's Spine. The lines of the bone cross it on the map, and two short dashed lines show its sides (F002).","applies_to":{"box":[1134,996,1149,1020]}})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','a').write('''
## Round r1
- F002: two short dashed lines over Drogaroga's Spine show the way that runs under it to the ramp at I-8. The bone stays whole.
- The ramps' lines are round now (the cartographer's change); nothing of the decor or the labels had to move.
''')
