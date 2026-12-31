import json
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def el(id):
    i=s.index('<path id="%s"'%id); return s[i:s.index('/>',i)+2]
W=lambda id,d:'<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'%(id,d)
rep(el('wall-13'),el('wall-13')+'\n'+W('ledge-41','M914,1082 L916,1078 L921,1077 L928,1076 L934,1077 L938,1079 L940,1083'))
rep(el('wall-t87073'),el('wall-t87073')+'\n'+W('ledge-42','M1170,1082 L1172,1078 L1177,1077 L1184,1076 L1190,1077 L1194,1079 L1196,1082'))
L='864,1229 L862,1235 L856,1239 L854,1242 L854,1249 L857,1253 L864,1257 L867,1264'
rep(el('wall-19')+'\n','')
rep(el('ledge-tba459'),W('ledge-tba459','M'+L))
rep('L868,1229 L863,1229 L856,1230 L847,1233 L842,1238 L843,1255 L846,1260 L851,1263 L861,1265 L870,1264','L868,1229 L'+L+' L870,1264')
open(p,'w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='mushroom-shelf']
D=["decorator","reviewer"]
h+=[{"id":"mushroom-shelf","for":D,"applies_to":{"box":[840,1227,870,1267]},"text":"The shelf in the west of this cave is raised ground nobody can get onto: a closed outline with bare paper inside and no floor (F-05). ledge-tba459 runs along its lower step, 1.1 yalm or more, from wall to wall. The higher step inside it is left out. The game map draws no shelf."},
{"id":"south-bank-mouths","for":D,"applies_to":{"box":[912,1074,1198,1085]},"text":"ledge-41 (928, 1076) and ledge-42 (1184, 1076) close two mouths on the south bank of the canal on purpose: a rock face 1.9 yalm high with an unseen wall stops people both ways. No red arrow there. The game map draws both mouths open. The mouths at the three bridges stay open."}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F011","reply":"fixed","changed":["ledge-41","ledge-42"],"text":"One natural ledge line crosses each mouth along the unseen wall: ledge-41 at x 928 and ledge-42 at x 1184, each ending on the bank's rear wall on both sides. The heights and mg view show the face from side to side at both. The floor stays on both sides, no arrow is asked for, and the mouths at the bridges stay open."},
{"id":"F012","reply":"fixed","changed":["ledge-tba459","wall-19","floor-12"],"text":"ledge-tba459 now runs in one line from wall to wall along the lower step, by (854, 1242); wall-19 is joined into it and gone as an id. The heights show a sharp step of 1.1 yalm or more there. floor-12 ends at the ledge, so the shelf is bare paper. The handoff mushroom-shelf is rewritten."}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("# Palborough Mines, map 143/3, regeneration run, round r0\n\n## This round\n","""# Palborough Mines, map 143/3, regeneration run, round r1

## This round
- F011, fixed: a natural ledge line closes each of the two mouths on the canal's south bank, at x 928 and x 1184. A rock face with an unseen wall stands there. The game map draws both open.
- F012, fixed: the ledge of the mushroom shelf in G-10 has no gap any more, and the shelf is bare paper, as nobody can get onto it.
- Nothing else in the drawing changed.

## Round r0
""",1)
assert 'round r1\n\n' in r
open('out/report.md','w').write(r)
