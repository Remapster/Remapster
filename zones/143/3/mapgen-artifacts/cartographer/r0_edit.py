p='out/drawing.svg'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
def el(id): 
    i=s.index('<path id="%s"'%id); return s[i:s.index('/>',i)+2]
def d(id,new):
    e=el(id); i=e.index(' d="'); rep(e,e[:i]+' d="'+new+'"/>')
def after(id,xml):
    e=el(id); rep(e,e+'\n'+xml)
W=lambda id,d,c='rm-s-wall',x='':'<path id="%s" class="%s" data-layer="walls"%s d="%s"/>'%(id,c,x,d)
U=' data-unreached="1"'
# east-rockfall-closed
capN='L1243,946 L1246,949 L1253,949 L1258,947'
d('wall-t963f6','M1216,934 L1234,935 L1240,930 L1247,920 L1251,918 L1255,923 L1255,931 L1251,937 '+capN+' L1268,937 L1271,928 L1268,916 L1257,904 L1254,896')
d('wall-t82735','M1216,986 L1227,988 L1241,985 L1243,979 L1243,960 L1246,957 L1251,957 L1254,960 L1254,975 L1257,985 L1266,986 L1290,985 L1298,980 L1304,971 L1306,952 L1306,911 L1305,885 L1298,870 L1280,870')
e=el('floor-4'); dd=e[e.index(' d="')+4:-3]
a,rest=dd.split(' L1241,948 L1243,953 L1243,979 ')
b,c=rest.split(' L1254,951 ')
north=a+' '+capN+' '+c
south='M1243,960 L1243,979 '+b+' L1254,960 L1251,957 L1246,957 Z'
d('floor-4',south)
after('floor-4',e[:e.index(' d="')].replace('floor-4"','floor-22"')+' d="'+north+'"/>')
# closed-gates
B='rm-s-wall_built'
gates=[('wall-28','M986,896 L998,896'),('wall-29','M1050,896 L1062,896'),('wall-30','M1024,954 L1024,966'),('wall-31','M1152,922 L1152,934'),('wall-32','M1216,986 L1216,998')]
after('wall-25','\n'.join(W(i,q,B) for i,q in gates))
after('wall-tcfcac',W('wall-33','M986,1152 L998,1152',B))
# cut-ends-closed
after('wall-t64c94',W('wall-34','M858,896 L870,896',x=U)+'\n'+W('wall-35','M832,922 L832,934',x=U))
after('wall-10',W('wall-36','M1497,1024 L1510,1024'))
# gallery-north-unreached
rep(el('wall-23'),W('wall-23','M1092,793 L1093,785 L1097,776 L1107,766 L1120,762 L1133,766 L1142,776 L1147,786 L1148,792',x=U)
 +'\n'+W('wall-37','M1091,800 L1092,793')+'\n'+W('wall-38','M1148,792 L1149,800')
 +'\n'+W('wall-39','M1092,793 L1103,793')+'\n'+W('wall-40','M1136,793 L1148,792'))
for a,b in [('L1093,785 L1091,800 Z','L1093,785 L1092,793 L1091,800 Z'),('L1149,800 L1147,786','L1149,800 L1148,792 L1147,786')]: rep(a,b)
rep('L1136,790 L1135,800','L1136,790 L1136,793 L1135,800',2); rep('L1103,799 L1103,789','L1103,799 L1103,793 L1103,789',2)
open(p,'w').write(s)
