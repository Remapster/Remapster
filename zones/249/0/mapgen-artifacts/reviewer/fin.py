import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Mhaura is complete and reads well, and both points of the ticket are carried out: the road north of the Main Gate has solid sides up to the rock's edge and dashed ones only beyond, and the dot of Orlando's Antiques stands in the middle of its room. The ferry is as its remark has it. No findings."
d["remarks"]={k:"followed" for k in ["cartographer:road-open-to-the-tunnel","decorator:ships","decorator:orlando-dot-middle"]}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(len(d["coverage"]))
