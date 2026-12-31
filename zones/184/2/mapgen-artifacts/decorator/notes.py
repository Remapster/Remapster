import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='stair-treads':
        a="to the line at x=1216 in the south; the south-east quarter is main floor and has none."
        assert a in e['text']
        e['text']=e['text'].replace(a,"to the open end at x=1216 in the south. The last tread stands just before that end, so that nothing lies across it (stairs-up-open). The south-east quarter is main floor and has none.")
h.append({"id":"stairs-up-dashes","for":["reviewer"],"text":"The three dashes on from the inner rim of the stair up, from (1216,1235) to (1232,1226), show that the steps go on to 184/3, as the remark stairs-up-go-on asks. They are rm-s-trail on landmarks. The outer rim has none on purpose: people walk through there to the east corridor. The dashes stop about 6 px before the other end of the rim at (1235,1221).","applies_to":{"box":[1210,1216,1242,1242]}})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
