import json
p='scratch/build.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("wall('M966,671 A26,26 0 0 0 986,697 L986,716','ledge-tec48e')","wall('M966,671 A26,26 0 0 0 1018,671','ledge-tec48e')\nwall('M986,697 L986,716','ledge-2')")
r("wall('M1018,671 A26,26 0 0 1 998,697 L998,716','ledge-tab373')","wall('M998,697 L998,716','ledge-tab373')")
r("    wall(P(s([(933,708)","""    B=[[(959,674),(962,690),(968,695),(971,687)],[(943,686),(952,697),(957,700),(960,697),(951,679)],[(937,693),(950,702),(950,706),(946,706),(940,703),(934,697)]]
    for pts,i in zip(B,('ledge-t4c67d','ledge-t8f277','ledge-3') if side=='west' else ('ledge-t173c2','ledge-tf628e','ledge-ta96d5')): wall(P(s(pts)),i)
    wall(P(s([(933,708)""")
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for d in h:
    if d['id']=='terrace-passage': d['text']="The north terrace (72 yalm) lies over the passage that runs from the north bridge to the north corridor. The passage is dashed (walls-hidden) and open. The terrace edge at y 697 and the arena wall at y 656 cross above it on purpose: they are edges of the upper floor, no shut door. A door report on _479 is expected."
    if d['id']=='nests':
        d['text']="Left out: the six nests on the south half of the arena wall. The floor runs on under them. They could be landmarks or decoration."; d['applies_to']={"box":[912,744,1072,816]}
h.append({"id":"buttresses","for":["decorator","reviewer"],"text":"The three pointed outlines under each long ramp are solid rock buttresses, steep from the ground up to the ramp. Nobody walks on them; the bays between them are open ground.","applies_to":{"box":[930,670,1054,708]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
n=open('out/notes.md').read()
n=n.replace("round 1","round 2").replace("No notes and no findings to answer.","No notes. F001: the terrace edge now runs on over door _479 as one curve. F002: three buttresses drawn under each long ramp.").replace("nests, buttresses, fire bowls","nests, fire bowls").replace("- The buttresses under the ramps are real slopes; one could argue for drawing them.\n","")
n=n.replace("The parapet and","The terrace edge, the parapet and")
open('out/notes.md','w').write(n)
json.dump([
{"id":"F001","reply":"fixed","text":"The terrace edge is one solid curve from ramp to ramp, across x 986 to 998 at y 697. The bridge's sides are lines of their own and end at it; the passage below stays open and dashed.","changed":["ledge-tec48e","ledge-tab373","ledge-2"]},
{"id":"F002","reply":"fixed","text":"Three buttresses under each long ramp, each a simple outline joined to the ramp's ledge, the one nearest the terrace also to the terrace edge. Shapes follow the lower height map, the east mirrors the west; the bays between are open floor.","changed":["ledge-t4c67d","ledge-t8f277","ledge-3","ledge-t173c2","ledge-tf628e","ledge-ta96d5"]}],open('out/replies.json','w'),indent=1)
