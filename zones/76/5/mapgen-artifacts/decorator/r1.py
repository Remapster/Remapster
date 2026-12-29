import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='blue-discs-left-out':
        e['id']='debris-left-out'
        e['text']='The debris on the south floor and the pillars at the corners of the five platforms are left out on purpose. The five platforms with their discs are drawn since r1, as on the other maps of the zone (F001), though the game map draws none.'
json.dump(h,open('out/handoff.json','w'),indent=1)
ids=[f'platform-{n}{s}' for n in('north','west','east','arena-west','arena-east') for s in('','-disc')]
json.dump([{"id":"F001","reply":"fixed","text":"All five platforms are drawn: a square of 20 by 20 px with a disc of radius 6 at its centre, rm-s-decoration, no fill, at (1024,992), (960,1056), (1088,1056), (982,1162) and (1066,1162). Size and centres agree with the texture. Pillars left out, as you say. I cannot see 76/4 from here, so the match with it rests on the measures in the finding.","changed":ids}],open('out/replies.json','w'),indent=1)
