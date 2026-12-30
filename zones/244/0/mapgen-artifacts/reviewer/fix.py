import json
p="out/review-delta.json";d=json.load(open(p))
f=d["new"][0]
f["text"]=f["text"].replace("the stretch of wall-t33cf5 from the new line round the alley's end, get data-unreached so that they step back (F-03); split the wall there.","the stretch of wall-t33cf5 from (1160,925) to (1178,988), get data-unreached so that they step back (F-03); split the wall for that.")
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
