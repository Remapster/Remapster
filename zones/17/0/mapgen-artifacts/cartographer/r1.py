import json,re
p='out/drawing.svg'; s=open(p).read()
new='''<g id="north-way" data-name="North way"><path id="floor-4" class="rm-f-floor_built" data-layer="floor-L0" d="M957,733 L957,688 L1002,688 L1002,464 L1046,464 L1046,688 L1091,688 L1091,733 Z"/>
<path id="wall-t7b847" class="rm-s-wall_built" data-layer="walls" d="M957,733 L957,688 L1002,688 L1002,464 L1046,464 L1046,688 L1091,688 L1091,733"/></g>'''
s,n=re.subn(r'<g id="north-way".*?</g>',new,s,flags=re.S); assert n==1
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='north-door':
        e['text']="The north door _0h0 is open, as wide as the door in the data. Behind it lie a landing and a straight way that ends at (1024,464) in empty space. No exit or passage is listed there, so it is floor of this map with a wall across its end, and needs no exit arrow or name. Question for the editor: do players ever walk through this door? If not, a wall line at the door takes the place of all of this."
        e['applies_to']={"box":[957,464,1091,733]}
    if e['id']=='platform-sides':
        e['text']=e['text'].replace("they are the traced lines wall-t7b847, wall-t9a691 and wall-tfdaab, open at the steps","they follow the traced lines wall-t7b847, wall-t9a691 and wall-tfdaab in walls.svg, open at the steps (the drawing has only the north part of wall-t7b847)")
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The north way is now laid floor of this map on floor-L0, x 1002 to 1046, down its whole length to y 464, with built walls on both sides and a wall across the end. The landing behind the door is as wide as its walkable floor, x 957 to 1091. The door is open as before, x 988 to 1060. The question to the editor stays in the handoff north-door.","changed":["floor-4","wall-t7b847"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
def sub(a,b):
    global r
    assert a in r,a; r=r.replace(a,b)
sub("cartographer, round r0\n\nThere were no remarks and no findings.","cartographer, round r1\n\nThere were no remarks. One finding, F001: fixed. The north way was drawn like an exit that fades out; it is now floor of this map, closed by a wall at its end (y 464), with its landing at full width.")
sub("each 72 px wide, with a short way behind that fades out.","each 72 px wide. Behind the exit a short way fades out. Behind the door lie the landing and the whole north way, with walls.")
sub("- The wide parts of both platforms behind the end walls. Only the way through is drawn.","- The wide part of the south platform past the exit, and the outer corners of the north landing, which are not walkable.")
sub("The data does not say.","The data does not say. If not, a wall at the door takes the place of the way behind it.")
open('out/report.md','w').write(r)
