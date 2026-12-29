import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('L870,801 L858,801 L856,810','L870,798 L858,798 L856,810')
r('L858,798 L858,801 L870,801 L870,798','L858,798 L870,798')
r('L1247,998 L1247,986','L1250,998 L1250,986')
r('L1247,742 L1247,730','L1250,742 L1250,730')
r('L1250,730 L1247,730 L1247,742 L1250,742','L1250,730 L1250,742')
r('L1250,986 L1247,986 L1247,998 L1250,998','L1250,986 L1250,998')
r('L1024,1312"/>\n','L1024,1312"/>\n<path id="wall-33" class="rm-s-wall_built" data-layer="walls" d="M952,1240 L952,1253 L965,1253 L965,1240"/>\n')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='platform-to-190-2':
        e['text']="The way down to map 190/2 is in the paved platform in the west half of the south court. The three-sided line wall-33 is the edge of its stairwell, x 952 to 965, y 1240 to 1253: open to the north at the top step, closed to the south, where the flight goes down under the platform. The texture of 190/1 shows a closed slab there; the opening is drawn on purpose, from the stair of 190/2, which fits it exactly. Stairs to draw inside it: treads running west to east, between about y 1242 and y 1251, climbing north. Nothing runs on in context, as the way lies under the court. The passage's label belongs here."
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
 {"id":"F004","reply":"fixed","text":"The stairwell now has the three-sided line, open to the north: M952,1240 L952,1253 L965,1253 L965,1240. Seen from above in 3D, the opening of the 190/2 stair is x 952 to 965, y 1240 to 1253, so the south side is at 1253, not 1254. The slab's floor stays under it as plain floor for the stair lines.","changed":["wall-33"]},
 {"id":"F002","reply":"fixed","text":"The three stair floors end at the court wall (x 1250, x 1250, y 798), and the caves' ground reaches the same line, with shared points and no gap.","changed":["floor-9","floor-14","floor-19","floor-1","floor-3"]}],open('out/replies.json','w'),indent=1)
