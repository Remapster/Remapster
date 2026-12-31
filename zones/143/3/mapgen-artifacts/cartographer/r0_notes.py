import json
h=[e for e in json.load(open('out/handoff.json')) if e['id'] not in('east-rockfall','canal-stub')]
D=["decorator","reviewer"]
for e in h:
    if e['id']=='west-tunnel-end':
        e['text']="The game map ends this tunnel at the rockfall near (865, 951), so it is closed there. The tunnel behind it is drawn paler with data-unreached (F-03). Its two far ends, at (858 to 870, 896) and (832, 922 to 934), are closed with paler lines, as the remark cut-ends-closed asks."
    if e['id']=='north-gallery':
        e['text']+=" Its north half is cut off by two fences: see gallery-north."
h+=[
{"id":"east-rockfall","for":D,"applies_to":{"box":[1238,940,1262,964]},"text":"The tunnel is closed at the rocks, as the remark east-rockfall-closed asks: the north arm ends at about y 949, the south arm at about y 957, with no floor between. The game map draws it through; that is wrong. Both arms are reached and keep full lines."},
{"id":"closed-gates","for":D,"applies_to":{"box":[984,894,1218,1154]},"text":"Six short straight lines across corridors are wooden gates that stay shut (remark closed-gates): wall-28 (992, 896), wall-29 (1056, 896), wall-30 (1024, 960), wall-31 (1152, 928), wall-32 (1216, 992), wall-33 (992, 1152). The game map does not show most of them. The floor goes on at both sides on purpose."},
{"id":"gallery-north","for":D,"meant":True,"applies_to":{"box":[1088,758,1152,796]},"text":"Nobody reaches the north half of the gallery (remark gallery-north-unreached). The fences wall-39 and wall-40 close it at y 793 with full lines; the arc wall-23 north of them is paler. The rim of the hole, wall-25, stays one full closed line."},
{"id":"canal-stub","for":["reviewer"],"applies_to":{"box":[1490,1018,1516,1034]},"text":"The tunnel mouth at y 1024 is closed with wall-36, as the remark cut-ends-closed asks: the ground ends there."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read()
def rep(a,b):
    global r
    assert r.count(a)==1,a
    r=r.replace(a,b)
rep("## This round\n","""## This round
- closed-gates: six straight built lines, one at each gate, at the places given. All halls are still reached by other ways.
- cut-ends-closed: the tunnel mouth in L-8 and the two ends of the pale tunnel in G-7 are closed; the two in G-7 are paler. The canal ends stay open.
- east-rockfall-closed: the tunnel at (1248, 952) now ends in a rounded wall on each side, with no floor between. The curve of the north end reaches down to y 949, two px past the y named, so that it reads as round.
- gallery-north-unreached: a full line along each fence, the arc north of them paler. The hole keeps its closed line and its fill.
- Nothing else in the drawing changed. There were no open findings.

## Run of 2026-12-30, round r0
""")
L=r.split('\n')
L=[l for l in L if not l.startswith('- East rockfall (1248, 953)')]
r='\n'.join(L)
i=r.index('## Checks')
r=r[:i]+"""## Checks
`svgq.py finish`: no loose ends. reach has two islands, the tunnel behind the west rockfall and the north half of the gallery, and the exit z3z4 shut from the north by ledge-27: all three are meant. It still names three small door boxes at the tubs, and drops. The drops were read in an earlier run and left out on purpose; the one at the east rockfall is now between the two closed ends.
I looked at the preview of the whole map, and closely at the places changed this round, except the gate in H-9 and the far tunnels, which I saw only at a smaller size.
"""
open('out/report.md','w').write(r)
