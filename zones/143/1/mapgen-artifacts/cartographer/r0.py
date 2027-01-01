import json
p='out/drawing.svg'; s=open(p).read()
a='L920,862 L923,855 L930,853"/>\n'
assert s.count(a)==1 and 'ledge-7' not in s
s=s.replace(a,a+'<path id="ledge-7" class="rm-s-wall" data-layer="walls" d="M918,871 L932,870 L940,872 L948,869 L956,865 L964,865 L970,868 L978,872 L985,872"/>\n')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='great-hall-ledge'][0]
e['applies_to']={'box':[913,850,992,880]}; e['for']=['decorator','reviewer']
e['text']=("Two ledges in the big hall. ledge-6, at the west end, is a drop of 1.5 to 4 yalm beside the ramp from the west tunnel. ledge-7 starts on it at (918,871) and follows the step across the hall to (985,872), by the remark hall-step-line: the high side is north, the drop 1.2 to 2.3 yalm. Its east end is open on purpose: from x 987 on the floor is a smooth slope, and people walk up there. The gap between ledge-6 and the north wall is open on purpose too. The game map has neither line. No red arrow is needed: the slope in the same hall leads back up (E-09).")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
