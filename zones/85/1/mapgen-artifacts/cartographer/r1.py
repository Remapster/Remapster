import re,json
f='out/drawing.svg'; s=open(f).read()
def rep(a,b,n):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# F001
s,k=re.subn(r'<path id="wall-17"[^>]*/>\n','',s); assert k==1
i=s.index('id="wall-t4a2e4"'); j=s.index('/>',i); e=s[i:j]; assert 'd="M538,926 L548,921' in e,e[:200]
s=s[:i]+e.replace('d="M538,926','d="M532,926 L538,926')+s[j:]
# F004: the same new points in the shore and the floor's hole, whichever way round
new=['1267,1015','1268,1009','1274,1004','1277,1002','1284,1002','1287,996','1290,993','1294,992','1298,995','1303,1002','1305,1009','1309,1012']
old=['1267,1015','1273,1005','1284,1000','1292,991','1305,1008','1309,1012']
j=lambda p:' L'.join(p)
n=s.count(j(old))+s.count(j(old[::-1])); print('pond lines',n); assert n==2
s=s.replace(j(old),j(new)).replace(j(old[::-1]),j(new[::-1]))
# F005
nid=max(int(x) for x in re.findall(r'id="(?:wall|ledge)-(\d+)"',s))+1
add=''.join(f'<path id="ledge-{nid+q}" class="rm-s-wall" data-layer="walls" d="{d}"/>\n' for q,d in enumerate(['M967,1137 L967,1140 L970,1142 L971,1147 L977,1148 L979,1142 L984,1142 L990,1141 L996,1140','M977,1124 L974,1129 L974,1133']))
g=s.index('<g id="south-west"'); e=s.index('</g>',g); s=s[:e]+add+s[e:]
open(f,'w').write(s)
L=[f'ledge-{nid}',f'ledge-{nid+1}']; print(L)
json.dump([
{"id":"F005","reply":"fixed","text":"Both ledges are drawn. The long one runs from (967, 1137) round the rock to the yard's wall at (996, 1140); the short one from the yard's north wall at (977, 1124) to (974, 1133). The way up between them and the way onto the bridge are open.","changed":L},
{"id":"F001","reply":"fixed","text":"wall-17 is gone. The north shore now runs on to (532, 926), level with the end of the south shore at (532, 937), and the river's end between them is open.","changed":["wall-17","wall-t4a2e4"]},
{"id":"F004","reply":"fixed","text":"The land between the arms has a blunt end, over (1287, 996), (1290, 993), (1294, 992) and (1298, 995), with a steep east side down to (1305, 1009). The hole in the floor has the same points.","changed":["wall-t072eb","floor-"+re.findall(r'id="floor-(\d+)"[^>]*1290,993',s)[0]]}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='river-ends': x['text']=x['text'].replace('In the west it stops at the rocks at (531, 934), where','In the west it stops, open, between (532, 926) and (532, 937), where')
h.append({"id":"south-west-bridge-foot","for":["decorator","reviewer"],"text":"The two ledges at the foot of the south-west bridge are rock faces of 2 to 4 yalms. The way up from the yard goes between them at (970, 1135): keep it clear.","applies_to":{"box":[964,1122,998,1150]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Lavaule [S], map 85/1, round r0','# Lavaule [S], map 85/1, round r1').replace('First drawing. There were no remarks and no findings.','''Three findings, all fixed; the rest of the drawing is as in r0.

- F005: the two ledges at the foot of the south-west bridge are drawn, with the way up open between them.
- F001: the line across the river's west end is gone; the end is open between the two shores.
- F004: the land between the pond's arms has a blunt end, in the shore and in the floor.''')
open('out/report.md','w').write(r)
