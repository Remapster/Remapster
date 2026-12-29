import json
p='scratch/build.py';s=open(p).read()
for a,b in [("L1344,936 Z')","L1344,936 Z',' data-covered=\"no\"')"),("data-covered=\"yes\"","data-covered=\"no\"")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='ice-gates':
        i=e['text'].index('The passages to 69/9')
        e['text']=e['text'][:i]+"The passages to 69/9 (1344, 928) and 69/5 (1280, 1119) have ice gates too. The ways past them still have solid, fading sides, as at all passages of the zone (F004)."
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"Both ways past the passages now have data-covered=\"no\", so their sides are solid and fade out, as on the other maps of the zone.","changed":["floor-6","floor-7"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Report, map 69/8, r1\n","# Report, map 69/8, r2\n\n## Finding F004: fixed\nThe ways past the passages to 69/9 and 69/5 had dashed sides because of their ice gates. They are now solid and fade out, as at the other passages of the zone. Nothing else in the drawing changed.\n")
r=r.replace("## Finding F001: fixed","## Finding F001 (r1): fixed").replace("## As in r0","## As before")
i=r.index("- The ways past both passages are dashed"); r=r[:i]
open('out/report.md','w').write(r)
