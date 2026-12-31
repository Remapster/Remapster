import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='seam-east-ways':
        e['text']="In this run's preview the dark upright line at x 1151 across the two side ways east (F002) no longer shows; at zoom 8 only a very faint change of tone is left there. The pale strip past the end of the north side way (F003) no longer shows either. Both were compose's, not the decor's; the reviewer may want to check whether they can be closed."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
a="- The faint seam at x 1151 on those two ways (F002) is for compose; see the handoff."
assert a in s
open(p,'w').write(s.replace(a,"- The seam and the pale strip on those two ways (F002, F003, both for compose) hardly show or are gone in this preview. The reviewer decides; see the handoff."))
