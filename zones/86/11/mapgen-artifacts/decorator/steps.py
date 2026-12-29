import json
S={
'nw':["1105,721 1115,716 1124,714 1137,714","1107,726 1116,721 1125,719 1135,719","1109,731 1117,727 1125,724 1136,724","1111,736 1118,732 1125,729 1139,729","1113,741 1120,737 1127,734 1141,733"],
'ne':["1265,722 1268,729 1270,737 1270,745 1269,752","1260,724 1263,731 1265,738 1265,746 1264,753","1254,726 1257,733 1260,740 1260,747 1259,754","1249,728 1252,734 1255,741 1255,749 1254,755","1244,730 1247,736 1250,743 1250,750 1249,757"],
'w':["1100,849 1098,856 1098,863 1101,870 1104,876","1105,851 1103,857 1103,863 1106,869 1109,874","1110,847 1108,854 1108,860 1111,867 1114,872","1115,844 1113,851 1113,857 1116,865 1119,870","1120,842 1118,848 1118,854 1121,863 1124,868"],
'e':["1168,886 1177,886 1187,884 1198,880","1167,881 1177,881 1187,878 1195,875","1165,876 1175,876 1184,873 1193,869","1164,871 1173,871 1182,868 1191,864","1163,866 1172,866 1181,863 1189,859"],
'sw':["1103,1234 1099,1243 1098,1250 1098,1257 1099,1264","1108,1236 1104,1244 1103,1251 1103,1256 1104,1262","1114,1239 1110,1246 1108,1252 1108,1258 1109,1264","1120,1241 1116,1247 1113,1253 1113,1260 1114,1267","1125,1243 1121,1249 1118,1255 1117,1262 1118,1268"],
'se':["1231,1226 1241,1225 1250,1227 1262,1231","1232,1231 1241,1230 1250,1232 1260,1236","1231,1236 1240,1235 1249,1238 1257,1242","1229,1240 1238,1240 1247,1243 1255,1247","1228,1245 1237,1245 1245,1248 1253,1252"]}
p='out/decor.svg'; s=open(p).read(); assert 'stairs.nw' not in s
ids=[];x=''
for k,v in S.items():
    for i,l in enumerate(v,1):
        ids.append(f'stairs.{k}-{i}')
        x+=f'<path id="{ids[-1]}" class="rm-s-stair" data-layer="stairs" d="M{l.replace(" "," L")}"/>\n'
m='<g id="hollow" data-name="Everbloom Hollow">\n'; assert m in s
open(p,'w').write(s.replace(m,m+x))
h=[e for e in json.load(open('out/handoff.json')) if e['id']!='ramps-no-stairs']
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{'id':'F001','reply':'fixed','text':'All six slopes now have five thin stair lines each, from wall to wall across the climb, along the rock bands of the texture and about 5 px apart: four round the north hall, two at the south hall.','changed':ids}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Decorator, map 86/11, round r0\n\nNo remarks and no findings to answer.','# Decorator, map 86/11, round r1\n\nF001 (steps on the six slopes): fixed. Each slope has five stair lines along its rock bands. No remarks.')
r=r.replace('- Stairs: the slopes out of the two halls are natural ramps with broken slabs of rock.\n','').replace('- Whether the rock slabs on the slopes should count as stairs (F-08).\n','')
open('out/report.md','w').write(r)
