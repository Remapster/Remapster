import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="A clean map of one arena: the lowest platform, two long stairs, the court with its basin and the last platform. The rim is closed all round and follows the parapet, the levels read from dark to light. Nothing to fix in this review."
c=d['coverage']
c['H-8']+="; the drops listed at (1004, 1040) to (1028, 1062) are low plants on the patch, no ledge"
c['I-8']+="; the drops listed at (1100, 1070) and (1150, 1096) are plants and an ornament of the rim"
c['G-10']+="; the drops listed at (860, 1286) to (882, 1320) are the shrubs on the patch"
c['D-13']+="; the drops listed at (574, 1590) and (574, 1706) are rock ornaments on the rim"
c['J-8']+="; so is the drop listed at (1242, 1012)"
c['J-5']+="; the bar in the heights at y 574 is an arch overhead, people walk under it"
json.dump(d,open(p,'w'),indent=1)
