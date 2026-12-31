import json
json.dump([{"id":"F013","reply":"fixed","text":"The wall of the lower tunnel (wall-t110e1, wall-17) is unbroken in the preview, and the stub and the scrap of floor are gone. Both walls and data-covered=\"no\" are as they were. floor-15 now ends at x 1232, not 1235, and begins at x 1257, not 1245: with the end at 1235 and the start at 1245 compose gave the piece no sides and no fade, and the road was cut off square. In the tries it did so for every piece up to about 22 px long. So floor-1, wall-19 and wall-t57753 now end at x 1257, and floor-15 goes on from there with the same edges. The exit line at x 1245 lies on floor-15.","changed":["floor-15","floor-1","wall-19","wall-t57753"]}],open('out/replies.json','w'),indent=2)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='exit-j7-short':
        e['applies_to']['box']=[1230,853,1259,878]
        e['text']="The way past the exit z1q8 (floor-15) is only 25 px long, from x 1257 to 1232: the lower tunnel lies right beyond it, and a longer way would fade into that tunnel's wall (F013). It begins 12 px before the exit line at x 1245, as compose gives a shorter piece no sides and no fade."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
sub('regeneration, round r0','regeneration, rounds r0 and r1')
sub('## This round\n','''## Round r1

- F013, fixed: the way past the exit to Mount Zhayolm at J-7 (`floor-15`) no longer cuts into the wall of the lower tunnel. It runs from x 1257 to 1232 now, with solid sides, and fades out clear of that wall.
- The finding asked for an end at about x 1235 and a start at x 1245. compose draws no sides and no fade on a piece that short, so the way begins 12 px before the exit line instead. `floor-1`, `wall-19` and `wall-t57753` end there.
- `floor-15` was changed on master. Its solid sides (`data-covered="no"`) stay; only its shape is new, as the finding asked.

## Round r0
''')
sub('## Unsure\n\n','''## Unsure

- J-7: the fade begins at about the exit line, so the last px before the exit look a little paler than at other exits.
''')
open(p,'w').write(t)
