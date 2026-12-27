import json
f='out/drawing.svg'; s=open(f).read()
for a,b in [('L1131,1010 L1251,1010','L1131,1010 L1216,1010 L1251,1010'),('L1251,1038 L1131,1038','L1251,1038 L1216,1038 L1131,1038')]:
    print(s.count(a)); s=s.replace(a,b)
j=''.join(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>\n' for i,d in [('wall-9','M1216,1010 L1216,1015'),('wall-10','M1216,1038 L1216,1033')])
k=s.index('</g>',s.index('id="hall"')); s=s[:k]+j+s[k:]
open(f,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='door-4e1':
        e['text']='The doorway of _4e1 is drawn as two short jambs at x 1216, with 18 px open between them, about the width of the door. The corridor on both sides is 28 px wide. The game map draws a line across it there; the way is open, so none is drawn.'
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"You are right, the frame is there: base shows it at x 1214 to 1217 on both sides, and my handoff was wrong. Two jambs now stand at x 1216, from wall-1 down to y 1015 and from wall-6 up to y 1033, with 18 px open between them and no door symbol. The handoff door-4e1 is corrected.","changed":["wall-1","wall-6","wall-9","wall-10","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('map 158/6, r0\n\nThere were no remarks and no findings.','map 158/6, r1\n\nThere are no remarks.\n\n## This round\n\n- F001, fixed: the doorway of _4e1 now has a jamb on each side at x 1216, with 18 px open between them. In r0 I had missed the frame in the height map.\n- The brief changed only by the handoffs of r0. Nothing else in the drawing changed.')
open('out/report.md','w').write(r)
