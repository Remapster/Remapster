import json
p='out/handoff.json'
h=[e for e in json.load(open(p)) if e['id'] not in('loop-end','way-e7-covered')]
h.append({"id":"passage-l5","for":["decorator","reviewer"],"applies_to":{"box":[1560,594,1612,634]},
"text":"L-5, asked for in passage-at-gate-l5: the gate at (1568,608) is the passage to 62/3. Only a short way of about 35 px is drawn behind it (floor-20), open at its end; compose dashes its sides, as it lies behind a gate. The rest of that tunnel, down to (1605,725), is left out on purpose: it belongs to the next map. The marker for 62/3 at (1612,614) now lies just past the open end."})
h.append({"id":"wall-m5-closed","for":["decorator","reviewer"],"applies_to":{"box":[1574,676,1612,730]},
"text":"The line from (1590,686) to (1609,726) is now the plain north wall of the main way (wall-tf6c94), no longer a ledge. The data has the tunnel of 62/3 about 20 yalms lower behind it; people cannot get there from here, so it needs no arrow."})
h.append({"id":"ways-solid","for":["decorator","reviewer"],
"text":"The ways past the map at B-7, E-7, C-11, I-7, F-9 and J-7 have data-covered=\"no\", set on master: their sides are solid, as in a cave (E-02). Keep them so."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; t=open(p).read()
a=t.index('## This round'); b=t.index('## What is drawn')
t=t[:a]+'''## This round

The drawing goes on from the version on master. One place changed.

- passage-at-gate-l5, done: the tunnel behind the gate at L-5 is taken out. Behind the gate only a short way of about 35 px is left (`floor-20`), open at its end. compose dashes its sides, as it lies behind a gate, and fades it out.
- The main way had shared a line with that tunnel. This line, from (1590,686) to (1609,726), is now its plain north wall (`wall-tf6c94`); `ledge-31` is gone.
- tunnel-steps and tunnel-steps-m6-g12: done in the last run and unchanged, `ledge-75` to `ledge-79`.
- The changes on master stay as they are: the six ways at B-7, E-7, C-11, I-7, F-9 and J-7 have solid sides. This replaces the dashes that the last run set at E-7.

'''+t[b:]
def sub(x,y):
    global t
    assert t.count(x)==1,x; t=t.replace(x,y)
sub('- The end of the loop in the north-east (L-5 to M-6), behind a gate, is new.\n','- The short way behind the gate at L-5 is new; the game map ends at the gate.\n')
sub('and the passages to map 62/2, open','and the passages to maps 62/2 and 62/3, open')
sub('## Unsure\n\n','''## Unsure

- L-5: the sides of the short way are dashed because of the gate, while the other ways in this cave are solid. This is compose's own choice; `data-covered="no"` on `floor-20` would make them solid.
''')
open(p,'w').write(t)
