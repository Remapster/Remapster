import json
ring="M994,1025 L999,1008 L1004,1001 L1014,996 L1026,994 L1038,997 L1048,1001 L1054,1010 L1053,1030 L1050,1037 L1042,1042 L1036,1051 L1025,1053 L1011,1050 L1003,1046 L999,1036 Z"
p='out/drawing.svg';t=open(p).read()
a="L979,1002 L975,1018 Z\"/>"
assert t.count(a)==1
t=t.replace(a,a[:-3]+" "+ring+'"/>\n<path id="wall-t6e6ae" class="rm-s-wall" data-layer="walls" d="'+ring+'"/>')
open(p,'w').write(t)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='great-tree': e['text']="The closed line on the island is the foot of the great tree's trunk (F002). It is solid, so the floor is taken out inside and it has no hole or pit mark: paper shows there. The strip of floor round it stays. The tree symbol belongs in the middle, at about 1025,1023."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The trunk has one closed natural wall now, along the three traced lines of its foot and, in their gaps, along the foot seen in the texture and height maps. The floor is taken out inside, with no hole or pit mark, and the strip of floor round it is kept. The tree symbol is not touched.","changed":["wall-t6e6ae","floor-4"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("map 153/2, r0\n\nThere were no remarks and no findings.","map 153/2, r1\n\n## This round\n- F002, fixed: the great tree's trunk on the island has a closed outline, with the floor taken out inside. Nothing else in the drawing changed.\n- There were no remarks.")
r=r.replace("the ring at the foot of the great tree, the lines","the lines")
open('out/report.md','w').write(r)
