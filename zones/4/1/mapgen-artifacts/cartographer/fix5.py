import json
s=open('scratch/build.py').read()
for a,b in [("1048,895 1048,890 1030,890 1030,908 1048,908 1048,902","1049,895 1049,890 1028,890 1028,910 1049,910 1049,902"),("1036,896 1042,896 1042,902 1036,902","1034,896 1043,896 1043,904 1034,904")]:
    assert a in s,a
    s=s.replace(a,b)
open('scratch/build.py','w').write(s)
H=json.load(open('out/handoff.json'))
for e in H:
    if e['id']=='pier-size':
        e['text']="The walkways of the pier are 3 px wide in the data. They are drawn 6 to 8 px wide, because built walls (F004) would close them otherwise. The square walkway and the walkway to it lie up to 4 px further south and west than in the data, clear of the shore line. The square is a ring; water shows through its middle (1034,896 to 1043,904), and in the small notch between the round platform and the walkway (1049 to 1060, 890 to 895). The mouth to the ferry is open from 1060 to 1068 at y 906, its middle where it was; the gangway of the ferry should meet it there."
        e['applies_to']['box']=[1026,885,1075,912]
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"All three lines are rm-s-wall_built now. They would have left only 2 px of floor, so the pier is wider: the walkway to the ferry is 8 px, the walkway to the square 7 px, the square ring 6 px. The mouth to the ferry is open from 1060 to 1068 at y 906, with its middle where it was, so the gangway still meets it; the handoff entry pier-size tells the decorator. The square and its walkway moved up to 4 px south and west to stay clear of the shore line.","changed":["wall-t265a6","wall-t6b3e1","wall-3","floor-6"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("## Round r1\n","""## Round r2
- F004, fixed: the edges of the pier are built walls, as on 4/2. The pier is wider so that its floor still shows: 8 px at the ferry, 7 px to the square, 6 px round the square. The square and its walkway lie up to 4 px south and west of their place in the data, clear of the shore line. The mouth to the ferry is open.
- The decorator's water and the ferry's gangway have to follow the new edges.
- Nothing else in the drawing changed.

## Round r1
""",1)
open('out/report.md','w').write(r)
