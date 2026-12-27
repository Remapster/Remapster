import re,json
s=open('out/drawing.svg').read()
def e(i,a,b):
  global s
  m=re.search(r'<path id="%s" [^>]*/>'%i,s);t=m.group(0);assert t.count(a)==1,(i,a,t.count(a))
  s=s.replace(t,t.replace(a,b))
def add(after,i,d):
  global s
  m=re.search(r'<path id="%s" [^>]*/>'%after,s)
  assert f'id="{i}"' not in s
  s=s.replace(m.group(0),m.group(0)+f'\n<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
# F001
add('ledge-1','ledge-7','M1210,959 L1222,959')
# F004
e('wall-32','L764,743','L765,743'); e('wall-33','M764,743 L766,745','M765,743')
e('floor-5','L764,743 L766,745 L767,745','L765,743 L767,745'); e('floor-7','L767,745 L766,745','L767,745 L765,743')
e('wall-22','L1391,1114 L1390,1116','L1390,1114'); e('wall-23','M1390,1116 L1385,1114','M1390,1114')
e('floor-39','L1390,1116 L1385,1114','L1390,1114'); e('floor-41','L1391,1114 L1390,1116','L1390,1114')
# F005
P='L484,1394 L490,1406 L525,1406 L534,1402 L538,1394 '
e('wall-3','L506,1382 L506,1384 L484,1384 '+P+'L538,1384 L518,1384 L518,1382','L484,1382 '+P+'L538,1382')
e('floor-1','M506,1382 L506,1384 L484,1384 '+P+'L538,1384 L518,1384 L518,1382','M484,1382 '+P+'L538,1382')
add('wall-3','ledge-8','M484,1382 L506,1382'); add('ledge-8','ledge-9','M518,1382 L538,1382')
Q='L1222,1114 L1222,1112 L1243,1112 L1243,1097 L1238,1092 L1198,1092 L1190,1099 L1190,1112 L1210,1112 L1210,1114'
Q2='L1243,1114 L1243,1097 L1238,1092 L1198,1092 L1190,1099 L1190,1114'
e('wall-64',Q,Q2); e('floor-39',Q,Q2)
add('wall-64','ledge-10','M1190,1114 L1210,1114'); add('ledge-10','ledge-11','M1222,1114 L1243,1114')
# F006
A='L1544,1142 L1538,1152 L1538,1162 L1550,1166 L1550,1171 L1556,1171 L1560,1157 L1554,1150 L1556,1126'
A2='L1544,1143 L1538,1143 L1538,1161 L1544,1161 L1544,1171 L1557,1171 L1557,1165 L1560,1165 L1560,1152 L1557,1152 L1557,1126'
e('wall-17',A,A2); e('floor-36',A,A2)
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
h.append({"id":"one-way-north-walk","for":["decorator","reviewer"],"text":"The line at y 959 is a drop of 4 yalms, from -16 in the south to -20 in the north. It works one way, northwards, and answers the decorator's ledge-missing-north-walk.","applies_to":{"box":[1200,948,1232,970]},"meant":True})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
 {"id":"F001","reply":"fixed","text":"Measured: the floor steps from -20 to -16 at y 958 to 959 across the walk. A built line now runs from wall to wall at y 959. ledge-1 is unchanged.","changed":["ledge-7"]},
 {"id":"F004","reply":"fixed","text":"Each pair now meets in one point on the bend, at (765,743) and (1390,1114), and the floor's edge runs along it.","changed":["wall-32","wall-33","wall-22","wall-23","floor-5","floor-7","floor-39","floor-41"]},
 {"id":"F005","reply":"fixed","text":"One line on each side of both ramps, at the walkway's edge: y 1382 and y 1114. The platform's outline ends on it. The openings at x 506 to 518 and x 1210 to 1222 stay.","changed":["wall-3","wall-64","ledge-8","ledge-9","ledge-10","ledge-11","floor-1","floor-39"]},
 {"id":"F006","reply":"fixed","text":"The sides are straight at x 1544 and x 1557 and the south end at y 1171. The wider part follows the height map: x 1538 from y 1143 to 1161 in the west, x 1560 from y 1152 to 1165 in the east.","changed":["wall-17","floor-36"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Newton Movalpolos, map 12/0, round r0\n\n','''# Newton Movalpolos, map 12/0

## Round r1

- **F001:** a line now marks the 4 yalm drop across the north walk at y 959 (`ledge-7`).
- **F004:** the two small jogs at (765,743) and (1390,1114) are gone.
- **F005:** the walkway and the lower platforms at (512,1382) and (1216,1114) share one line, open at the ramps.
- **F006:** the south arm of the cross hall is straight.

Nothing else in the drawing changed.

## Round r0

''').replace('\n## What was done','\n### What was done').replace('\n## Left','\n### Left').replace('\n## Reports','\n### Reports').replace('\n## Unsure','\n### Unsure')
open('out/report.md','w').write(r)
