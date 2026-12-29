import json
p='out/drawing.svg';s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
assert 'wall-56"' not in s and 'floor-57"' not in s
sub('L801,887 L960,887 L960,905 L801,905 L801,929 L777,929 L777,951"/>','L801,887 L960,887"/>\n<path id="wall-56" class="rm-s-wall_built" data-layer="walls" d="M960,905 L801,905 L801,929 L777,929 L777,951"/>\n<path id="floor-57" class="rm-f-floor_built" data-layer="context" d="M960,887 L1000,887 L1000,905 L960,905 Z"/>')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='north-chamber-drawn':
        t=x['text'];i=t.index('Stairs go up east')
        x['text']=t[:i]+'Stairs go up east in the corridor from about x 928 and climb on past x 960. The end is open there and a short piece of floor runs on and fades out, as on maps 2, 5 and 15 (F004); the game map closes it with a line.'
        x['applies_to']={"box":[704,832,1004,970]}
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"The corridor is open at x 960 between y 887 and 905, and its floor runs on in context to x 1000, where it fades out. wall-55 is now the north side only; wall-56 is the south side.","changed":["wall-55","wall-56","floor-57"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a=r.index('## Findings');b=r.index('## Drawn')
r='# Cartographer, map 259/3, round r2\n\n## Findings\n- F004, fixed: the corridor of the north chamber is open at x 960, and its floor runs on a little and fades out, as on maps 2, 5 and 15. The game map closes it with a line.\n\n'+r[b:]
a=r.index('- The top of the stairs');b=r.index('- The gates:')
r=r[:a]+'- Where the stairs at (960, 896) lead: the brief lists no exit there.\n'+r[b:]
open('out/report.md','w').write(r)
