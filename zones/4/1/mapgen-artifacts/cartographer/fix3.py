import json
s=open('scratch/build.py').read()
a="wall(N,'ledge-ta1ab9'"
s=s.replace(a,"wall(N,'ledge-1',P('912,761 913,771'))\n"+a,1)
open('scratch/build.py','w').write(s)
H=json.load(open('out/handoff.json'))
for e in H:
    if e['id']=='terrace-ledge':
        e['text']="The two lines on the northern path, ledge-1 at the north wall and ledge-ta1ab9 south of it, are the edge of one terrace 2 to 7 yalms high. The game map does not draw it. People walk up and down between the two lines, at y 771 to 781, and round the west end at 882,815. Both have to stay open."
        e['applies_to']['box']=[878,758,920,820]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Right: the floor in the data has a gap there from the wall to y 771. A short ledge, ledge-1, now runs from the north wall at 912,761 to 913,771. The way from y 771 to 781 stays open, and ledge-ta1ab9 is as it was. The handoff entry terrace-ledge said that people walk round both ends; it now names the two real openings.","changed":["ledge-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Bibiki Bay, map 4/1, round r0\n\nFirst drawing. There were no remarks and no findings.\n","""# Bibiki Bay, map 4/1

## Round r1
- F001, fixed: the terrace on the northern path has the missing north piece of its ledge (ledge-1, from the wall at 912,761 to 913,771). The way up at y 771 to 781 stays open. The handoff entry on the terrace was wrong about its north end and is put right.
- The brief changed only by taking in the handoff of round r0. Nothing else in the drawing changed.

## Round r0
First drawing. There were no remarks and no findings.
""")
open('out/report.md','w').write(r)
