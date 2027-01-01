import json
p='out/drawing.svg'; s=open(p).read()
for i in ('floor-2','floor-5'):
    a=f'<path id="{i}" data-layer="context" class="rm-f-floor_built" data-covered="yes"'
    assert s.count(a)==1
    s=s.replace(a,a.replace('"yes"','"no"'))
assert 'data-covered="yes"' not in s
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='passage-sides']; assert len(e)==1
e[0]['text']=('The ways past both passages (to 99/4 here, to 99/2 at (816, 1120)) have data-covered="no" on purpose, for ticket-2026-12-31 and F002: their sides are solid, as on the original 151/3 and the game map, though a stone vault lies over both. '
 'The one to 99/4 ends at x 992 on purpose, because the way meets a wall at about x 986 and turns north.')
open(p,'w').write(json.dumps(h,indent=2,ensure_ascii=False)+'\n')
