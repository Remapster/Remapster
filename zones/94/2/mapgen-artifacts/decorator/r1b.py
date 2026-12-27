import json
p='scratch/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('M1280,915 L1318,915 L1331,919 L1341,928 L1344,941 L1344,960 L1280,960 Z','M1280,917 L1318,917 L1330,920 L1339,929 L1342,941 L1342,960 L1280,960 Z')
r('M1280,915 L1280,960 L1344,960','M1280,917 L1280,960 L1342,960')
r('M1076,992 L1114,992 L1126,995 L1136,1005 L1139,1018 L1139,1036 L1076,1036 Z','M1076,994 L1114,994 L1125,997 L1134,1006 L1137,1018 L1137,1036 L1076,1036 Z')
r('M1076,992 L1076,1036 L1139,1036','M1076,994 L1076,1036 L1137,1036')
open(p,'w').write(s)
R=[("F005","water.pond is rm-f-water now, the colour of the Blacktea River. Its shape and id are unchanged.",["water.pond"]),
("F003","The beds have no line along the wall any more: the green reaches the wall's inner edge, and the thin brown edge is a line of its own on the west and south side only, with its ends at the wall.",["garden.lakeside","garden.lakeside-edge","garden.rhinostery","garden.rhinostery-edge"]),
("F004","The leader goes straight up from the dot at x 1264 and bends at y 745, 16 px from the bed. Label and dot stand where they were.",["building.rhinostery"]),
("F006","Four eight-sided towers, 18 px wide, rm-f-paper rm-s-building, stand at the four places given. The walls and their openings are unchanged. They are drawn whole: where they reach past the street's edge, the texture and height maps show the tower itself, not floor people walk on.",["west-gate-north","west-gate-south","south-gate-west","south-gate-east"])]
json.dump([dict(id=a,reply="fixed",text=b,changed=c) for a,b,c in R],open('out/replies.json','w'),indent=1)
H=[h for h in json.load(open('out/handoff.json')) if h['id']!='gate-towers']
H.append({"id":"gate-towers","for":["reviewer","cartographer"],"text":"The four gate towers are solid and lie over the ends of the street walls on purpose; svgq.py decor-check lists them for that. The gate walls may be drawn back at the opening without touching them.","applies_to":{"box":[808,976,1070,1101]},"meant":True})
json.dump(H,open('out/handoff.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("the pond (pond colour) and the Blacktea River (river colour)","the lake with the shops and the Blacktea River, both in the lake and river colour").replace("- Stairs:","- Gate towers: two at each of the two stone gates (added in r1).\n- Stairs:")
t+="""
## Round r1
- F005: the lake has the lake colour, as on 94/1.
- F003: the garden beds have an edge only toward the street.
- F004: the Rhinostery's leader rises straight, 16 px from the bed.
- F006: four gate towers drawn, whole, as they are solid in the data where they reach past the street's edge.
"""
open('out/report.md','w').write(t)
