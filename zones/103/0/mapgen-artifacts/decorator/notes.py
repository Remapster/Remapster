import json
p='out/handoff.json'; h=json.load(open(p))
e=next(x for x in h if x['id']=='roads-at-data-place')
e['text']=e['text'].replace("where the game map hides it under palms.","where the game map hides it under palms. Our palm group stands east of the road instead, so that the road is seen whole: L-07 goes before the game map there.")
assert 'L-07' in e['text']
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F006","reply":"fixed","text":"The three palms now stand on the open sand east of the road, 34 to 48 px apart, in the same sizes. Their feet are at 1012,1042 (palm-selbina-3), 1059,1051 (palm-selbina-1) and 1036,1074 (palm-selbina-2). The frond nearest the road ends at about x 990, some 11 px from the road's edge. In the preview the road is seen without a break from the outpost to its end at 916,1086, and the group is clear of the cliff wall-ta7fc6 and the ledge ledge-tb7f36. Road and cliff are as they were. The handoff roads-at-data-place now says that L-07 goes before the game map here.","changed":["palm-selbina-1","palm-selbina-2","palm-selbina-3"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; s=open(p).read()
a=s.index('## The regeneration ticket'); b=s.index('## Unsure')
s=s[:a]+"""## The regeneration ticket and F006
- The three palms south of the outpost (palm-selbina-1, -2, -3) covered the road, against L-07. They now stand beside it, on the open sand to the east. The road is seen whole from the outpost to its end above Selbina.
- The other roads were checked for the same fault: no palm covers them.

All other decor and all labels are as in the last run. I looked at the whole map in the preview, and at the outpost, the oasis palms and Selbina close up.

"""+s[b:]
s=s.replace("## Unsure\n","""## Unsure
- The palm group now stands about 45 to 95 px east of where the game map draws it. West of the road there is no room for it.
- The right frond of palm-oasis-2 ends about 2 px above the soft edge of the road, at about (1149, 938). It covers nothing, so it was left.
""")
open(p,'w').write(s)
