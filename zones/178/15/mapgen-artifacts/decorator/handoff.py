import json
p='out/handoff.json'
h=json.load(open(p))
h=[e for e in h if e['id']!='spiral-dashes']
h.append({"id":"spiral-dashes","for":["reviewer","cartographer"],"applies_to":{"box":[1004,1066,1026,1082]},
"text":"Remark spiral-goes-on-up: the dashed arc on the inner rim shows that the spiral stairs go on up to 178/1, over the low floor. There is no arc on the outer rim: from x 1024 to (984, 1047) the outer wall stands there, and from there to the end of the 60 degrees the low way opens, where people walk through. The line at x 1024 (ledge-tec311) stays, as the remark asks."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
