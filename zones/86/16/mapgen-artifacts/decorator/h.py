import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='dip-ponds-filled':
        e['text']=e['text'].replace("lists deep water at all three.","lists deep water for all three; for the one near (1128, 1003) its point, (1141, 1017), lies in the side hole beside the pond, and I took both for one water.").replace("The data's water runs on into side holes at (921, 1054) and (1141, 1017); these are","The side holes at (921, 1054) and (1141, 1017), which the water runs on into, are")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
