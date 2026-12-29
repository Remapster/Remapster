import re
s=open('scratch/draw.py').read()
s=s.replace("s=open('drawing.svg').read()","s=re.sub(r'<g id=.*</g>\\n','',open('drawing.svg').read(),flags=re.S)")
both={1021:1020,1027:1028,893:892,899:900,1149:1148,1155:1156}
small={829:828,835:836,957:956,963:964,1085:1084,1091:1092,1213:1212,1219:1220}
out=[]
for l in s.split('\n'):
    if l.startswith("a('"):
        m=dict(both)
        if not l.startswith(("a('west-hall'","a('east-hall'")): m.update(small)
        l=re.sub(r'(?<![\w])([MHVL]?)(\d{3,4})(?=[ ,"V H]|$)',lambda x:x[1]+str(m.get(int(x[2]),int(x[2]))),l)
        l=re.sub(r'(?<=,)(\d{3,4})\b',lambda x:str(m.get(int(x[1]),int(x[1]))),l)
    out.append(l)
open('scratch/draw.py','w').write('\n'.join(out))
