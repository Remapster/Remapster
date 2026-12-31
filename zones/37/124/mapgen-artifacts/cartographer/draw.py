import re,math
FB='rm-f-floor_built'
A={}  # area -> list of xml
def path(pts,close=False):
    return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
def add(area,layer,cls,pts,id,close=False,extra=''):
    A.setdefault(area,[]).append((id,'<path id="%s" class="%s" data-layer="%s"%s d="%s"/>'%(id,cls,layer,extra,path(pts,close))))
def both(area,layer,pts,wid,eid,close=False,cls='rm-s-wall_built',extra=''):
    add('west-'+area,layer,cls,pts,wid,close,extra)
    add('east-'+area,layer,cls,[(2048-x,y) for x,y in pts],eid,close,extra)
def floor(area,pts,n,lv=0): both(area,'floor-L%d'%lv,pts,'floor-w-'+n,'floor-e-'+n,True,FB)

# --- north hall
floor('north-hall',[(614,646),(666,646),(666,660),(676,670),(717,670),(742,695),(742,746),(768,746),(768,798),(742,798),(742,849),(717,874),(676,874),(666,884),(666,900),(614,900),(614,806),(606,798),(514,798),(514,746),(606,746),(614,738)],'north-hall')
both('north-hall','walls',[(768,763),(768,746)],'wall-w-gate-n1','wall-e-gate-n1')
both('north-hall','walls',[(742,746),(742,695),(717,670),(676,670),(666,660),(666,646),(614,646),(614,738),(606,746),(514,746),(514,798),(606,798),(614,806),(614,900),(631,900)],'wall-ta5d2a','wall-tf9826')
both('north-hall','walls',[(650,900),(666,900),(666,884),(676,874),(717,874),(742,849),(742,798)],'wall-t747fd','wall-t75ff2')
both('north-hall','walls',[(768,798),(768,781)],'wall-w-gate-n2','wall-e-gate-n2')
both('north-hall','walls',[(666,746),(768,746)],'ledge-t26353','ledge-t50f96')
both('north-hall','walls',[(666,798),(768,798)],'ledge-w-ramp-s','ledge-e-ramp-s')
# --- balcony hall
floor('balcony-hall',[(624,900),(656,900),(656,910),(670,910),(670,977),(656,990),(614,990),(602,1002),(602,1054),(614,1066),(656,1066),(670,1079),(670,1146),(656,1146),(656,1156),(624,1156),(624,1144),(550,1144),(524,1118),(524,938),(550,912),(624,912)],'balcony-hall')
both('balcony-hall','walls',[(631,900),(624,900),(624,912),(550,912),(524,938),(524,1118),(550,1144),(624,1144),(624,1156),(631,1156)],'wall-t43e56','wall-t63d5e')
both('balcony-hall','walls',[(650,900),(656,900),(656,910),(670,910),(670,977),(656,990)],'wall-tf96f4','wall-t34085')
both('balcony-hall','walls',[(656,1066),(670,1079),(670,1146),(656,1146),(656,1156),(650,1156)],'wall-w-hall-se','wall-e-hall-sw')
both('balcony-hall','walls-hidden',[(656,990),(614,990),(602,1002),(602,1054),(614,1066),(656,1066)],'wall-w-under','wall-e-under')
bal=[(656,978),(614,978),(600,983),(592,991),(589,1002),(589,1054),(592,1065),(600,1074),(614,1079),(656,1079)]
floor('balcony-hall',bal,'balcony',1)
both('balcony-hall','walls',[(656,1019)]+bal+[(656,1037)],'ledge-tb26c4','ledge-t03a03')
# --- chambers
floor('chambers',[(656,1019),(676,1019),(676,998),(707,998),(707,980),(688,980),(688,922),(746,922),(746,980),(726,980),(726,998),(758,998),(758,1019),(769,1019),(769,1037),(758,1037),(758,1058),(726,1058),(726,1076),(746,1076),(746,1134),(688,1134),(688,1076),(707,1076),(707,1058),(676,1058),(676,1037),(656,1037)],'chambers')
both('chambers','walls',[(656,1019),(676,1019),(676,998),(707,998),(707,980),(688,980),(688,922),(746,922),(746,980),(726,980),(726,998),(758,998),(758,1019),(769,1019)],'wall-tc63cd','wall-t4074e')
both('chambers','walls',[(656,1037),(676,1037),(676,1058),(707,1058),(707,1076),(688,1076),(688,1134),(746,1134),(746,1076),(726,1076),(726,1058),(758,1058),(758,1037),(769,1037)],'wall-tc7e80','wall-t132e8')
# --- south hall
floor('south-hall',[(614,1156),(666,1156),(666,1248),(676,1258),(768,1258),(768,1310),(740,1310),(730,1320),(730,1386),(717,1399),(563,1399),(525,1361),(525,1207),(538,1194),(604,1194),(614,1184)],'south-hall')
both('south-hall','walls',[(631,1156),(614,1156),(614,1184),(604,1194),(538,1194),(525,1207),(525,1361),(563,1399),(717,1399),(730,1386),(730,1320),(740,1310),(768,1310)],'wall-t82a57','wall-t7f741')
both('south-hall','walls',[(650,1156),(666,1156),(666,1248),(676,1258),(768,1258)],'wall-t47df3','wall-tec8e1')
both('south-hall','walls',[(576,1194),(576,1248)],'ledge-w-ramp-w','ledge-e-ramp-e')
both('south-hall','walls',[(614,1236),(614,1284),(640,1310),(688,1310)],'ledge-t46733','ledge-te8836')
both('south-hall','walls',[(730,1348),(676,1348)],'ledge-w-ramp-s2','ledge-e-ramp-s2')
# --- warp shaft
R=[(922+round(25*math.cos(math.radians(a))),1284+round(25*math.sin(math.radians(a)))) for a in range(150,-151,-30)]
ring=[(900,1298)]+R[1:-1]+[(900,1270)]
floor('shaft',[(768,1254),(860,1254),(860,1314),(768,1314)],'shaft')
floor('shaft',[(860,1270)]+ring[::-1]+[(860,1298)],'ring',1)
hexa=[(860,1270),(860,1242),(915,1210),(990,1253),(990,1315),(915,1358),(860,1326),(860,1298)]
both('shaft','walls',hexa+ring,'wall-w-shaft','wall-e-shaft',True,extra=' data-pit="1"')
both('shaft','walls',[(768,1275),(768,1254),(860,1254)],'wall-w-way-n','wall-t2c9c1')
both('shaft','walls',[(768,1293),(768,1314),(860,1314)],'wall-tb656b','wall-e-way-s')
# --- central hall
W=[(768,798),(822,798),(832,808),(832,836),(845,849),(886,849),(896,859),(896,941),(886,951),(845,951),(832,964),(832,992),(822,1002),(769,1002),(769,1054),(822,1054),(832,1064),(832,1092),(845,1105),(947,1105),(973,1079),(973,1038),(983,1028)]
N=[(768,746),(822,746),(832,736),(832,708),(845,695),(947,695),(973,721),(973,762),(983,772)]
m=lambda l:[(2048-x,y) for x,y in l]
add('central-hall','floor-L0',FB,N+m(N)[::-1]+m(W)+W[::-1],'floor-central',True)
C='rm-s-wall_built'
add('central-hall','walls',C,N+m(N)[::-1],'wall-t114aa')
def cw(pts,a,b):
    add('central-hall','walls',C,pts,a); add('central-hall','walls',C,m(pts),b)
cw(W[:14]+[(769,1019)],'wall-t8327e','wall-td47e5')
S=[(769,1037)]+W[14:]
add('central-hall','walls',C,S+m(S)[::-1],'wall-t90591')
cw([(909,695),(909,790)],'ledge-w-nramp-e','ledge-e-nramp-w')
cw([(870,754),(870,849)],'ledge-w-nramp-w','ledge-e-nramp-e')
cw([(870,951),(870,1046)],'ledge-w-sramp-w','ledge-e-sramp-e')
cw([(909,1010),(909,1105)],'ledge-w-sramp-e','ledge-e-sramp-w')
add('central-hall','walls',C,[(973,823),(1075,823)],'ledge-t9e040')
add('central-hall','walls',C,[(973,977),(1075,977)],'ledge-t47cbf')
cw([(947,849),(947,951)],'ledge-t1e1c2','ledge-tb65cd')
names={'central-hall':'Central hall'}
out=''
for a,l in A.items():
    out+='<g id="%s" data-name="%s">\n'%(a,names.get(a,a.replace('-',' ').capitalize()))+'\n'.join(x for _,x in sorted(l,key=lambda t:0 if t[0].startswith('floor') else 1))+'\n</g>\n'
ids={}
def num(m):
    i=m.group(1)
    if re.match(r'(wall|ledge)-t[0-9a-f]{5}$',i): return m.group(0)
    k=i.split('-')[0]; n=sum(v.startswith(k+'-') for v in ids.values())+1
    ids[i]='%s-%d'%(k,n); return '<path id="%s"'%ids[i]
out=re.sub(r'<path id="([^"]+)"',num,out)
print(ids)
s=open('drawing.svg').read()
i=s.index('</defs>')+7
open('out/drawing.svg','w').write(s[:i]+'\n'+out+'</svg>\n')
