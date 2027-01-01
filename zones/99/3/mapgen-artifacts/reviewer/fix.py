import json
p="out/review-delta.json";d=json.load(open(p));f=d["new"][0]
a="so it seems to come from how compose tones the way on a map with the [S] colours, not from the drawing."
assert a in f["text"]
f["text"]=f["text"].replace(a,"so it is not from the drawing: the pictures compose lays over the ways (context.shade.0 and context.shade.1) are filled with (226, 212, 179), while the floor class of this map's [S] colours is (228, 215, 185). On the original the two are equal.")
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
p="out/report.md";s=open(p).read()
a="I measured it in the pictures; that the [S] colours cause it is a guess. Other maps with these colours may have it too."
assert a in s
s=s.replace(a,"It comes from the two shade pictures that compose lays over the ways, whose colour is not that of this map's floor class. Why compose picks that colour I did not see. Other maps with the [S] colours may have it too.")
open(p,"w").write(s)
