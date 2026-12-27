import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='ledges-no-stairs-no-arrows']
for e in h:
    if e['id']=='no-decor-no-labels':
        e['id']='no-labels-no-landmarks'
        e['text']=e['text'].replace("decor.svg and labels.json are empty on purpose.","labels.json is empty on purpose, and decor.svg holds only the one-way arrow.")
h.append({"id":"one-arrow-for-the-steps","for":["reviewer"],"text":"One red arrow, oneway.tunnel, stands for all four ledges on the way down to the south cavern. It crosses ledge-3 and ledge-4, as two arrows do not fit in the tunnel. It is the stencil in its own size, turned and mirrored, so that its bow follows the bend. The game map does not show it. No stairs: each ledge is a single rock step without treads (F-08).","applies_to":{"box":[1005,1070,1085,1200]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"One arrow, oneway.tunnel, runs down the tunnel to the south. Its tail starts on the floor between ledge-2 and ledge-3, it crosses ledge-3 and ledge-4, and its head lies on clear floor below, near (1024, 1180). Two arrows do not fit. The stencil is mirrored, so that its bow follows the bend. I read the heights at ledge-2 and ledge-4 again: at the ends in question the steps run on to the wall, about 1.2 to 2 yalm high, and the cartographer has no proof of a way up. My reason for leaving the arrow out was wrong.","changed":["oneway.tunnel"]}],open('out/replies.json','w'),indent=1)
