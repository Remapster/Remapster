import re,json
p='out/drawing.svg';s=open(p).read()
R=[('floor-6','wall-10','wall-17','M605,1330 L611,1331 L614,1337 L609,1342 L604,1340 L603,1335 Z'),
('floor-6','wall-10','wall-18','M557,1363 L561,1365 L559,1371 L554,1377 L549,1376 L551,1368 Z'),
('floor-3','wall-16','wall-19','M800,1777 L805,1778 L811,1785 L810,1787 L804,1786 L798,1783 L797,1779 Z')]
for f,after,i,d in R:
  assert f'id="{i}"' not in s
  s,n=re.subn(rf'(<path id="{f}" [^>]*? d="[^"]*)"',lambda m:m[1]+' '+d+'"',s);assert n==1
  s,n=re.subn(rf'(<path id="{after}" [^>]*/>\n)',lambda m:m[1]+f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n',s);assert n==1
open(p,'w').write(s)
p='out/handoff.json';h=json.load(open(p))
for e in h:
  if e['id']=='pit-f14':
    e['id']='pond-f14'
    e['applies_to']={'box':[858,1753,916,1826]}
    e['text']="The basin at G-14, east of the cave at F-14, is a pond, not a pit (remark hollows-with-water, W-12): the floor data has deep water at its bottom. Its edge is the closed line wall-t305da, without a mark and with no floor inside. Decorator: fill it up to that line with the pond colour, rm-f-pond (S-03). This takes back the older handoff pit-f14, which called it a dry pit and asked for no water; what chasm-f14 leaves open about water is settled by it too. The rock ledges on its far side are left out."
  if e['id']=='cave-rocks':
    e['text']="The loose rocks in the caves from about 10 px across have a closed outline, wall-10 to wall-19 (W-08): rocks, not holes. New in this run: wall-17 and wall-18 in the cave at E-11, wall-19 in the cave at F-14. Left out: the low mound at (1597, 1253), about 1.2 yalms high, a rock of 7 px at (829, 1766), and the rock heads with red eyes on the walls. The game map draws none."
  if e['id']=='trap-pits':
    e['text']+=" The stop lines run across both gaps, and at E-11 they show no way back up; the full-size height map has a smooth slope there (W-05), so the gaps stay."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write('\n')
