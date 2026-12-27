import math,re,json
F={
"a":("983,650 988,672 1001,678 1013,680","1000,646 1006,661 1014,664"),
"b":("1030,682 1036,683 1045,685 1046,693","1030,664 1035,664 1056,668 1057,673 1062,681 1064,691"),
"c":("1049,711 1052,736 1067,742 1077,743","1064,709 1067,720 1073,726 1079,728"),
"d":("1160,808 1162,808 1170,811 1177,826","1160,793 1172,794 1188,800 1191,814 1191,823"),
"e":("1178,841 1178,852 1184,868 1208,871","1191,840 1197,851 1208,855"),
"f":("1351,872 1362,875 1367,891","1353,856 1366,858 1379,864 1383,878 1384,889"),
"g":("1368,907 1363,917 1350,919","1385,907 1375,932 1360,935 1351,935"),
"h":("1334,920 1319,923 1310,931 1305,947 1305,954","1335,935 1325,939 1323,954"),
"i":("1304,970 1299,978 1287,984","1321,970 1319,983 1311,996 1299,999 1288,999")}
def at(p,t):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])];s=t*sum(L)
    for a,b,l in zip(p,p[1:],L):
        if s<=l+1e-6: return [a[i]+(b[i]-a[i])*s/l for i in(0,1)]
        s-=l
    return p[-1]
out=[]
for k,(u,v) in F.items():
    u,v=[[tuple(map(float,q.split(','))) for q in w.split()] for w in(u,v)]
    m=[[(at(u,t/50)[i]+at(v,t/50)[i])/2 for i in(0,1)] for t in range(51)]
    n=round(sum(math.dist(a,b) for a,b in zip(m,m[1:]))/5.2)
    d=' '.join("M%d,%d L%d,%d"%tuple(round(c) for c in at(u,i/n)+at(v,i/n)) if 0 else "M%d,%d L%d,%d"%tuple(round(c) for c in [*at(u,i/n),*at(v,i/n)]) for i in range(n+1))
    out.append(f'<path id="stairs-{k}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
p='out/decor.svg';s=open(p).read()
s=re.sub(r'<path id="stairs-.*?/>\n','',s)
s=s.replace('''Ordelle's Caves">\n''','''Ordelle's Caves">\n'''+'\n'.join(out)+'\n');open(p,'w').write(s)
p='out/labels.json';j=json.load(open(p));l=j['labels'][0]
l['anchor']={"map":[864,1280]};l['arrow']={"angle":90.0,"gap":40,"length":80}
l['label'].update(align='center',offset=[0,158],valign='middle',wrap=400)
l['note']="exits: La Theine Plateau (z5d4). gamemap: printed at (856, 1480), in two lines; one line here, so that it stays between two grid lines under the arrow. The arrow points south from the end of the way, as on the game map."
json.dump(j,open(p,'w'),indent=2)
json.dump([
{"id":"exit-arrow-south","for":["reviewer"],"text":"The arrow to La Theine Plateau points south from the end of the drawn way, as on the game map, and not west from the zone line as in exits.json. Meant.","applies_to":{"box":[690,1280,1040,1472]}},
{"id":"rock-steps","for":["reviewer"],"text":"The nine bends of the two winding ways have rough rock steps in the texture and in 3D, so they carry stair lines, fanned, though the game map draws none. The sloping straight parts between them have no steps and stay plain. The lines are evenly spaced and do not follow each uneven tread.","applies_to":{"box":[980,640,1390,1000]}}],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, map 193/2, r0

- Water: none in the data or on the game map.
- Landmarks: the game map has none. The rock pillars and stalagmites carry no mark, as the cartographer noted.
- Stairs: nine flights of rough rock steps at the bends of the two winding ways, seen in the texture and in 3D. The straight slopes between them are plain.
- Labels: La Theine Plateau, on one line under a south arrow. The game map prints it on two lines.
- The two passages have no label: the game map names neither.
- No feedback and no findings to answer.

Unsure of: whether the editors want stair lines on natural rock steps that the game map leaves out.
""")
