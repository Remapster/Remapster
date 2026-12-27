p='scratch/build.py'
s=open(p).read()
s=s.replace("fin=np.isfinite(f)\n","""f[f>38]=np.nan
for a,b,c,e in ((1009,930,1040,975),(1604,1359,1630,1375),(1080,1249,1151,1290),(1202,1249,1262,1290)):
    f[max(0,int((b-o[1])*k)):int((e-o[1])*k),int((a-o[0])*k):int((c-o[0])*k)]=np.nan
""")
s=s.replace("for i in main.interiors: add(i,'hole')\n","""ring=Polygon([(1070,1105),(1098,1102),(1129,1102),(1136,1097),(1134,1075),(1164,1070),(1172,1079),(1170,1133),(1141,1138),(1136,1165),(1109,1168),(1103,1141),(1079,1138),(1069,1129)])
lines.append((LineString(ring.exterior.coords),'ring'))
u=poly(f,k,o,np.nan_to_num(f,nan=-999)>2).intersection(ring.buffer(-6))
u=max(parts(oc(u,3)),key=lambda q:q.area).simplify(1.4); print('rock',u.area,u.bounds)
lines.append((LineString(u.exterior.coords),'rock'))
bay=poly(f,k,o,np.nan_to_num(f,nan=-999)>-20).intersection(box(1388,1004,1464,1076)).difference(main.buffer(5))
bay=max(parts(oc(bay,2.5)),key=lambda q:q.area).simplify(1.4); print('bay rock',bay.area,bay.bounds)
lines.append((LineString(bay.exterior.coords),'bay rock'))
""")
s=s.replace("        add(p.exterior,f'hill{h}')\n        for i in p.interiors: add(i,f'hill{h}i')\n","""        if ring.contains(p.representative_point()): continue
        add(p.exterior,f'hill{h}')
""")
s=s.replace("for l in lines: print","""lines=[l for l in lines if not (l[0].length<80 or (l[1]=='hill8' and l[0].bounds[1]>1190 and l[0].bounds[2]<1340))]
for l in lines: print""")
s=s.replace("body=[wall","""ends=[e for l,w in lines if w=='coast' for e in (l.coords[0],l.coords[-1])]
gm[0]=[min(ends,key=lambda e:(e[0]-945)**2+(e[1]-1246)**2)]+gm[0][1:]
print(gm[0][0],[ (q.contains(Point(428,1328)),q.contains(Point(672,1036))) for q in isl if q.distance(Point(428,1328))<3 or q.contains(Point(672,1036))])
body=[wall""")
open(p,'w').write(s)
