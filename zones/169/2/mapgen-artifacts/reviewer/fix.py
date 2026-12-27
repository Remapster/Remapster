import json
p='out/review-delta.json'; d=json.load(open(p))
f=d['new'][1]
f['ids']=["ledge-t180d3","ledge-t892c8","ledge-42","ledge-43","floor-27","ledge-49","ledge-50","ledge-td8376","ledge-t9421b","floor-28"]
f['text']=f['text'].replace("the same four outlines there (ledge-49, ledge-50 and the two others) on floor-28","where the four outlines are ledge-49, ledge-50, ledge-td8376 and ledge-t9421b, on floor-28")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
