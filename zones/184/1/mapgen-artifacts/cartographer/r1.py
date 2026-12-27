import json
s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("w('wall-t02a5f',wn)","w('wall-t02a5f',wn.L((704,889)))")
r("w('wall-tf0988',ws)","w('wall-tf0988',ws.L((704,1159)))")
r("'M1009,1430 L1039,1430 L1039,1472 L1009,1472 Z','context')","'M1009,1430 L1039,1430 L1039,1472 L1009,1472 Z','context').replace(' d=',' data-covered=\"no\" d=')")
open('scratch/build.py','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('stair-tops-open')]
t="The line across the top end of this spiral, at u 704, is the edge of the stairs 12 yalms above the hall floor. The passage to map 2 leads on over it at that height, so it shuts nothing for people on the stairs. The way in from the hall is the open foot on the east side, at v %d."
h[:0]=[{"id":"stair-top-line","for":["decorator","reviewer"],"meant":True,"text":t%832,"applies_to":{"box":[696,848,722,892]}},
{"id":"stair-top-line-south","for":["decorator","reviewer"],"meant":True,"text":t%1216+" The way out of the west corridor passes below the line.","applies_to":{"box":[696,1156,722,1200]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"Both inner walls now run on along the top edge to the ring: north-west from 704,851 to 704,889, south-west from 704,1197 to 704,1159. The feet at v 832 and v 1216 stay open, the hall floor beside them has no ring, and the dashed wall-908 is unchanged.","changed":["wall-t02a5f","wall-tf0988"]},
{"id":"F002","reply":"fixed","text":"floor-4 has data-covered=\"no\", so its sides go on solid and fade.","changed":["floor-4"]}],open('out/replies.json','w'),indent=1)
p=open('out/report.md').read()
a=p.index("- The top ends of the spirals"); b=p.index("- Water or pit")
p=p[:a]+p[b:]
p=p.replace("round r0\n\nNo remarks and no findings this round.","round r1\n\n## This round\n- F001: a wall line now closes the top end of both spirals at u 704, 12 yalms above the hall. Each spiral has one opening, its foot on the east side.\n- F002: the sides of the way past the south exit are solid and fade.\n- Nothing else changed. There are no remarks.")
open('out/report.md','w').write(p)
