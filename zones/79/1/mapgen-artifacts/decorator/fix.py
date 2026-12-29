import re
s=open('scratch/hills.py').read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
r(' hills(M,(1160,792))','')
r('mtn(M,1030,882,1,1); mtn(M,1400,885,.95)','mtn(M,1040,882,.9,1); mtn(M,1391,897,.9)')
r('(1420,945),(1446,934)','(1402,946),(1436,958)'); r('(1462,806),(1476,792)','(1456,806),(1470,792)')
r('(1236,922),(1262,912)','(1236,930),(1262,922)'); r('(1246,1202),(1280,1208)','(1246,1212),(1280,1216)')
r('(1306,1324)','(1308,1334)'); r('(1312,1448),(1344,1440)','(1334,1444),(1362,1432)')
r('(1096,1414),(1120,1406),(990,1444),(1012,1430)','(1112,1416),(1136,1406)'); r('mtn(M,1036,1410,.95)','mtn(M,1030,1446,.95)')
r('mtn(M,900,1180,.92)','mtn(M,885,1180,.9)'); r('(980,1186),(1002,1204),(838,1228)','(986,1186),(1008,1204),(850,1208)')
r('(572,1150),(596,1166),','(592,1144),'); r('(496,1184),','(444,1172),')
open('scratch/hills.py','w').write(s)
g=open('scratch/gen.py').read()
g=g.replace("# --- marsh and ponds","""def R(p,z=True):
    n=len(p); o='M%d,%d'%p[0]; q=lambda i:p[i%n] if z else p[max(0,min(n-1,i))]
    for i in range(n if z else n-1):
        a,b,c,d=q(i-1),q(i),q(i+1),q(i+2)
        o+=' C%d,%d %d,%d %d,%d'%(round(b[0]+(c[0]-a[0])/7),round(b[1]+(c[1]-a[1])/7),round(c[0]-(d[0]-b[0])/7),round(c[1]-(d[1]-b[1])/7),*c)
    return o+(' Z' if z else '')
# --- marsh and ponds""",1)
g=g.replace("""data-layer="water" d="%s"/>'%(name,D(p)))""","""data-layer="water" d="%s"/>'%(name,R(p)))""").replace("name,D(edge or p,not edge)","name,R(edge or p,not edge)")
open('scratch/gen.py','w').write(g)
l=open('scratch/lab.py').read()
l=l.replace("(944,1140),115,38","(946,1147),90,38").replace("(1155,634)","(1150,634)").replace("(1312,1536)","(1312,1538)").replace("json.dump","L['water.marsh']['label']['offset']=[103,-6]\njson.dump")
open('scratch/lab.py','w').write(l)
