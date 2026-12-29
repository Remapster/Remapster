import json
p='out/drawing.svg'; s=open(p).read()
a='L1460,1312 L1472,1312 L1472,1298'; assert s.count(a)==1
s=s.replace(a,'L1460,1312 L1463,1317 L1467,1319 L1471,1317 L1472,1312 L1472,1298')
a='L1472,1298 L1472,1312"/>'; assert s.count(a)==1
s=s.replace(a,'L1472,1298 L1472,1312 L1471,1317 L1467,1319 L1463,1317 Z"/>')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='river': e['text']=e['text'].replace('(1440..1472, 1312..1376)','(1440..1472, 1344..1376)'); assert '1344..1376' in e['text']
h.append({"id":"island-south-tip","for":["decorator","reviewer"],"text":"The data stops at y 1312 in the north arm of the southern island. The rounded tip below it, to y 1319, is drawn by hand for F002.","applies_to":{"box":[1456,1306,1476,1322]}})
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The two ends of wall-32 now meet in a rounded tip at (1467,1319), 7 px south of the data's edge, and floor-12 runs up to it. The line is closed. The river beside it is unchanged.","changed":["wall-32","floor-12"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
r=r.replace('cartographer, r0','cartographer').replace('First drawing. There were no remarks and no findings.','''## Round r1
- F002: fixed. The north arm of the southern island ends in a rounded tip at (1467,1319), closed by hand, as the data stops at y 1312. Nothing else in the drawing changed.
- The new brief only adds the handoff entries of the last round.

## Round r0
First drawing. There were no remarks and no findings.''')
open(p,'w').write(r)
