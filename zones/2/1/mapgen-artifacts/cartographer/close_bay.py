import re,json
p='out/drawing.svg'; s=open(p).read()
bay='L1249,1234 L1256,1232 L1262,1226 L1267,1212 L1268,1204 L1266,1198 L1267,1194 L1265,1192 L1266,1185 L1266,1176 L1274,1170 L1282,1170 L1285,1168 L1297,1168 L1302,1169 L1301,1169 L1296,1178 L1296,1188 L1294,1197 L1296,1202 L1296,1215 L1294,1228 L1282,1232 L1274,1232 L1266,1242 L1262,1260'
assert s.count(bay)==1 and 'wall-52"' not in s
s=s.replace(bay,'L1249,1234 L1255,1241 L1265,1246 L1262,1260')
own='M'+bay[1:].replace(' L1262,1260',' L1265,1246')
m=re.search(r'<path id="wall-26"[^>]*/>',s)
s=s[:m.end()]+f'\n<path id="wall-52" class="rm-s-wall" data-layer="walls" data-unreached="1" d="{own}"/>'+s[m.end():]
f='L1262,1260 L1266,1242'; assert s.count(f)==1
s=s.replace(f,'L1262,1260 L1265,1246 L1266,1242')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='bay-j9':
        e.clear(); e.update({"id":"bay-j9","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[1241,1164,1304,1251]},
        "text":"For south-landing-bay, which settles F009: the bay north of the South Landing is ground nobody can reach (F-03). It keeps its floor, its own line wall-52 is pale, and the landing's wall-26 crosses its neck at full strength, (1249,1234) to (1265,1246). No opening is missing there. The game map gives the bay the landing's floor colour; the editor's remark goes before that."})
json.dump(h,open(p,'w'),indent=1)
