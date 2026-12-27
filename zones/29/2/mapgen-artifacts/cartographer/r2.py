import re,json
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="wall-18"[^>]*/>\n','',s); assert n==1
s,n=re.subn(r'(id="wall-25"[^>]* d=")[^"]+',r'\g<1>M1418,1336 L1421,1326 L1423,1315 L1428,1300 L1440,1295 L1450,1300 L1460,1296 L1474,1295 L1484,1301 L1489,1312 L1494,1322 L1497,1335',s); assert n==1
m=re.search(r'<path id="wall-25"[^>]*/>\n',s)
s=s[:m.end()]+'<path id="wall-29" class="rm-s-wall" data-layer="walls" data-unreached="1" d="M1350,1316 L1358,1311 L1364,1303 L1371,1296 L1381,1294 L1389,1297 L1393,1308 L1391,1318 L1391,1323 L1393,1333"/>\n'+s[m.end():]
assert s.count('id="wall-29"')==1
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='south-lines': e['text']="South of y 1248 the geometry of this map is cut off in steps. The coast south-west of 946,1244, the hill line from 970,1240 to 962,1335 and the open line round 1050,1300 follow the game map alone there, and so does the arch wall-29 from 1350,1316 to 1393,1333. The arch wall-25 round 1455,1300 is open to the south, as on the game map, although its rock closes at y 1361 in the data. The ends at 1478,1399 and 1518,1398 stop at the cut."
h.append({"id":"hill-arc-wall","for":["decorator","reviewer"],"text":"The hill line from 1350,1316 to 1393,1333 is wall-29 in the floorplan now, with the points of the decorator's hill-arc. The decor shape hill-arc can go, or the line is drawn twice.","applies_to":{"box":[1346,1290,1397,1337]}})
h.append({"id":"south-bay","for":["decorator","reviewer"],"text":"The texture map shows a bay in the land at 1262,1196 to 1331,1248. It is left out on purpose (F009): neither the game map nor map 29/1 draws it.","applies_to":{"box":[1258,1192,1335,1250]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F008","reply":"fixed","text":"The line is wall-29 now, class rm-s-wall on walls with data-unreached, on the points given; both ends taper. The handoff hill-arc-wall tells the decorator to take the decor shape out.","changed":["wall-29"]},
{"id":"F009","reply":"fixed","text":"wall-18 is taken out. wall-25 is an arch open to the south, ending at 1418,1336 and 1497,1335 as on the game map. The bay that wall-18 followed is real in the data, so the handoff south-bay says it is left out on purpose.","changed":["wall-18","wall-25"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=re.sub(r'round r1\n\n.*\n',"round r2\n\nThere were no remarks. F001 to F005 were fixed in r1, F008 and F009 in this round; `replies.json` says how.\n",r,count=1)
r=r.replace("and one open line round 1050,1300.","one open line round 1050,1300 and the arch from 1350,1316 to 1393,1333.")
r=r.replace("- **Left out**: ","- **Left out**: the bay in the land at 1262,1196 to 1331,1248 (F009), ")
open('out/report.md','w').write(r)
