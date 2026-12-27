import json,subprocess
def v(p,xs,y0,y1): return [f'<path id="{p}-{i}" data-layer="stairs" class="rm-s-stair" d="M{x},{y0} V{y1}"/>' for i,x in enumerate(xs,1)]
def h(p,ys,x0,x1): return [f'<path id="{p}-{i}" data-layer="stairs" class="rm-s-stair" d="M{x0},{y} H{x1}"/>' for i,y in enumerate(ys,1)]
sets=[('west-wing',h('stair-nw',range(904,955,5),853,875)),
('glacier-passage',v('stair-glacier',range(1229,1330,5),1141,1163)+v('stair-glacier-upper',range(1348,1384,5),1141,1163)),
('east-wing',v('stair-east-foot',(1114,1119,1124,1129),1018,1030)+h('stair-east-west',(982,987,992,997,1002),1096,1106)+v('stair-east-north',(1110,1115,1120,1125,1130),967,977))]
for g,els in sets:
    for e in els: subprocess.run(['./mgpy','svgq.py','add',g,e],check=True,stdout=subprocess.DEVNULL)
p='out/labels.json';d=json.load(open(p))
for l in d['labels']:
    if l['id']=='lift.shaft':
        l['type']='door';l['label']['text']='Elevator';l['anchor']['map']=[1024,1020]
        l['note']='brief: lift @093; the word is the one of E-10. The game map prints no name here. Type door: the larger types do not fit in the shaft'
    else: l['note']='gamemap: printed at (1357, 1285), two lines'
json.dump(d,open(p,'w'),indent=2)
json.dump([
{"id":"no-water-or-landmarks","for":["reviewer"],"text":"The game's map shows no water, no landmarks and no room names here, so none are drawn. The stairs and the label Elevator are the additions.","applies_to":{"box":[836,836,1212,1212]}},
{"id":"lift-label","for":["reviewer"],"text":"The label Elevator (E-10) is not on the game's map. It stands in the open shaft, as no platform shows at this level, and has the size of type door because the larger types do not fit in the circle.","applies_to":{"box":[967,967,1081,1081]}},
{"id":"stairs-drawn","for":["reviewer"],"text":"The game's map draws no stairs. Texture, heights and 3D show steps in the east hall, in the north-west passage and in two flights on the way to Beaucedine Glacier. The second of these goes on past the zone line at x 1360; its lines stop where the way starts to fade.","applies_to":{"box":[851,890,1390,1165]}}
],open('out/handoff.json','w'),indent=1)
