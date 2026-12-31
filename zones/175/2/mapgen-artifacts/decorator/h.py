import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"m8-no-arrow","for":["reviewer"],"meant":True,"applies_to":{"box":[1676,972,1724,1010]},"text":"No red arrow here, unlike the original 195/16, as the remark no-arrow-m-8 asks: people walk this slope both ways. The arrow came over from the original and is taken out. The one in L-7, at (1565,928), pointing east, stays."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
