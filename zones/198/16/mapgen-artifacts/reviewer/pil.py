import subprocess,re,sys
# mark px that are void or more than 1 yalm over the cave floor round each pillar
for name,x,y in [("U",1202,1013),("U",1358,1038),("U",1141,891),("U",1151,1034),("U",1147,1093),("U",1394,1012),("U",1220,1026),("L",1161,895),("L",1189,1031),("L",1143,1059),("L",1166,1070),("L",1102,1079),("L",1126,1089),("L",1339,1025),("L",1308,1116),("L",1371,1025),("L",1406,1032)]:
    out=subprocess.run(["./mgpy","measure.py","grid","--step","1",str(x-9),str(y-9),str(x+9),str(y+9)],capture_output=True,text=True).stdout.splitlines()
    out=[l for l in out if re.match(r'\s*\d+\s+[-\d]',l) and 'u' not in l]
    rows=[l.split()[1:] for l in out]
    v=sorted(float(a) for r in rows for a in r if a!='-'); med=v[len(v)//2]
    print(name,x,y,"floor",med,"top",max(v))
    for r in rows: print("   "+"".join('o' if a=='-' else '#' if float(a)>med+1.5 else '.' for a in r))
