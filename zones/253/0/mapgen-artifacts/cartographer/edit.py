import re
p='out/drawing.svg'; s=open(p).read()
def rng(a,b): return [f'wall-{i}' for i in range(a,b+1)]
rm=['floor-10','floor-11','floor-12','floor-15','floor-16','floor-18','floor-19','floor-20','floor-36','floor-23','floor-35','floor-26','floor-38','floor-24','floor-37','floor-39',
 'wall-91','wall-92','wall-95','wall-132','wall-133','wall-85','wall-86','wall-40']+rng(33,38)+rng(42,49)+rng(56,62)+rng(65,80)+rng(87,90)+rng(14,24)
for i in rm:
    s,n=re.subn(r'<path id="%s"[^>]*/>\n?'%i,'',s); assert n==1,(i,n)
for g in('east-tunnels','pinnacle-tunnels'):
    s,n=re.subn(r'<g id="%s"[^>]*>\s*</g>\n?'%g,'',s); assert n==1,g
def get(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
def put(i,d):
    global s
    a=get(i); assert s.count(' d="'+a+'"')==1,i
    s=s.replace(' d="'+a+'"',' d="'+d+'"')
def mid(i,a,b,new):
    "replace from a to b, both included"
    d=get(i); x=d.index(a); y=d.index(b,x)+len(b); put(i,d[:x]+new+d[y:])
# holes of the gone tunnels closed
for i in('floor-1','floor-2','floor-3'): put(i,get(i).split(' Z')[0]+' Z')
# K-7 / L-8: the side way behind the field
mid('floor-1','L1509,1034 L1512,1039','L1515,1032','L1509,1034 L1515,1032')
mid('wall-2','M1548,1004','L1515,1032','M1515,1032')
mid('wall-3','L1509,1034','L1556,1004','L1509,1034 L1515,1032')
# F-12
mid('floor-6','L822,1478 L815,1483','L827,1482','L822,1474 L827,1482')
mid('wall-10','L822,1478','L779,1512','L822,1474 L827,1482')
mid('wall-11','M788,1509','L827,1482','M827,1482')
# H-8
mid('floor-4','L1006,1067','L1031,1065','L1015,1067 L1031,1065')
mid('floor-4','L1027,1008 L1026,1000','L1010,997','L1027,1008 L1026,1002 L1021,999 L1010,997')
mid('wall-12','L1006,1067','L1047,1108','')
put('wall-12',get('wall-12').strip())
mid('wall-13','M1046,1101','L1031,1065','M1003,1065 L1015,1067 L1031,1065')
mid('wall-13','L1027,1005','L1027,1005','L1026,1002 L1021,999')
# J-5 to K-6 with its closed arm
put('floor-9','M1344,716 L1356,716 L1356,685 L1364,685 L1364,716 L1386,716 L1393,719 L1396,726 L1396,748 L1388,748 L1388,728 L1387,725 L1384,724 L1344,724 Z')
put('wall-39','M1396,745 L1396,726 L1393,719 L1386,716 L1364,716 L1364,685 L1356,685 L1356,716 L1345,716')
# G-9
mid('wall-121','L848,1108','L867,1108','L867,1108')
mid('floor-33','L848,1108','L872,1108','L872,1108')
open(p,'w').write(s)
