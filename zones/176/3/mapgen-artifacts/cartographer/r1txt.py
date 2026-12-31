import json
p='out/handoff.json'; h=json.load(open(p)); B=["decorator","reviewer"]
h=[e for e in h if e['id']!='west-shelf']
i=[e['id'] for e in h].index('west-pool-cut')
h.insert(i+1,{"id":"west-bed","for":B,"applies_to":{"box":[489,1139,571,1214]},"text":"The low dark gravel bed round the east and south of the pond in D-9 is water too (F006): wall-26, with no floor inside. Decorator: fill it up to its line with rm-f-pond (S-03), as wall-21 to wall-24. This takes back the handoff west-shelf, which kept it as floor. Its outer edge is the lighter shore line, as people can wade in. wall-10 stays a full wall between the two waters, on purpose: an unseen wall runs along its east rim, where the ground falls to the deep hollow. The narrow dry banks along wall-2, also the one west of x 513, are under the pond: a strip of floor there would be cut off."})
for e in h:
  if e['id']=='wade-ponds': e['text']=e['text'].replace('are ponds now,','are ponds,')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"The bed is out of floor-1 and has a closed light shore line of its own, wall-26 (rm-s-water_edge, data-landing), on the course you gave; wall-10 is unchanged. I know no reason why the bed is dry. One thing goes further than your course: wall-26 follows wall-2 all the way to its west end at (489, 1166), so the third dry bank, near (500, 1180), is under the pond too. Left as floor it would be a strip of about 10 px cut off from the rest. wall-2 has one more point, (571, 1210), where the shore meets it. The open end of ledge-12 now joins the shore. The handoff west-shelf is taken back; west-bed asks the decorator for rm-f-pond.","changed":["floor-1","wall-26","wall-2"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
s=s.replace("## This run, round r0\n","""## This run, round r1

- **F006, fixed:** the dark gravel bed east and south of the pond in D-9 is water now, not floor: wall-26, with the lighter shore line. It also covers the narrow dry bank at the west end of wall-2, which would have been cut off. wall-10 is unchanged. The handoff asks the decorator to fill the bed.

## This run, round r0
""",1)
a=s.index("- Whether the dark gravel east"); b=s.index("- Whether the pool in D-10")
s=s[:a]+s[b:]
s=s.replace("- The four large ponds rest on the data","- The four large ponds and the bed in D-9 rest on the data").replace("and the five ponds above","and the ponds above")
open(p,'w').write(s)
