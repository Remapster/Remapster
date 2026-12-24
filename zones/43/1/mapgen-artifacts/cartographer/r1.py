import re
p='out/drawing.svg';s=open(p).read()
def el(i):
    m=re.search(rf'<path id="{re.escape(i)}"[^>]*/>',s);assert m,i;return m[0]
def rep(i,*prs):
    global s
    o=n=el(i)
    for a,b in prs: assert n.count(a)==1,(i,a,n.count(a)); n=n.replace(a,b)
    s=s.replace(o,n)
def setd(i,d,extra=''): 
    global s
    o=el(i);s=s.replace(o,re.sub(r' d="[^"]*"',f'{extra} d="{d}"',o))
def after(i,new,d,layer='walls',cls=None,extra=''):
    global s
    o=el(i);c=cls or re.search('class="([^"]+)"',o)[1]
    s=s.replace(o,o+f'\n<path id="{new}" class="{c}" data-layer="{layer}"{extra} d="{d}"/>')
def pts(i): return re.search(r' d="M([^"]+)"',el(i))[1].split(' L')
L=lambda q:'M'+' L'.join(q)
# F001
rep('wall-t6f03d.1',('M1160,828','M1161,826'));rep('wall-t6f03d.2',('M1187,776','M1184,776'),('L1170,826 L1162,828','L1168,826'))
rep('wall-t4f154.5',('L1165,830','L1168,826'));rep('floor-26',('L1165,830','L1168,826'));rep('floor-5',('M1170,826 L1160,828','M1168,826 L1161,826'),(' M1183,799 L1183,797 L1181,799 Z',''))
# F002
rep('wall-tcb75e.4',('L1180,729','L1177,728'));rep('wall-tcb75e.3',('M1178,730 L1177,730','M1177,728'))
# F005
V1=['929,928','930,920','937,912','942,907','944,899','944,888','941,879'];V2=['930,939','932,946','936,957','939,967','946,970','960,970']
P=['948,884','951,890','951,906','947,916','946,926','946,933','946,940','950,948','953,957','954,967','960,970']
FT=['1128,881','1133,888','1133,896','1122,916','1127,930','1133,944','1133,976','1125,992','1117,1003','1111,1009']
j=' L'.join
rep('floor-1',('L1168,732 L1177,730 L1180,730 L1178,722','L1168,732 L1177,728 L1178,722'),(' M1184,726 L1183,726 L1184,727 Z',''),
 ('L1160,828 L1170,826','L1161,826 L1168,826'),
 ('L941,879 L948,884 L949,902 L947,912 L942,916 L939,923 L942,925 L943,943 L941,948 L946,956 L946,963 L951,968 L959,971 L971,970','L'+j(V1[::-1]+V2)+' L971,970'),
 ('L1111,1009 L1111,999 L1115,991 L1116,980 L1119,975 L1119,949 L1120,942 L1117,932 L1114,929 L1114,917 L1119,908 L1123,905 L1127,891 L1128,881','L'+j(FT[::-1])),
 ('L1158,1122 L1145,1122 L1147,1120 L1179,1120','L1157,1120 L1179,1120'))
rep('floor-4',('M949,902 L948,884','M951,906 L951,890 L948,884'),('L971,970 L959,971 L951,968 L946,963 L946,956 L941,948 L943,943 L942,925 L939,923 L942,916 L947,912 Z','L971,970 L'+j(P[::-1][:-3])+' Z'))
setd('wall-8',L(P[:6]));rep('wall-t20e72.1',('L959,971 L951,968 L946,963 L946,956 L941,948 L943,943 L943,939','L'+j(P[5:][::-1])))
q=pts('wall-t396db.2');k=q.index('948,884');setd('wall-t396db.2',L(q[:k+1]));after('wall-t396db.2','wall-t396db.4',L(V1+q[k+2:]))
after('wall-t396db.4','wall-t78109.1',L(V2));after('wall-t78109.1','wall-t3478a.1',L(FT))
rep('floor-6',('L943,939 L942,929','L930,939 L929,929'))
rep('wall-1',('L944,929','L946,929'));after('wall-1','wall-18','M946,929 L929,929')
rep('wall-tdb603.1',('M945,939 L950,940','M946,939 L950,940'));after('wall-tdb603.1','wall-19','M930,939 L946,939')
# F003
U=' data-unreached="1"'
q=pts('wall-t90857.1');k=q.index('725,1010');setd('wall-t90857.1',L(q[k:]));after('wall-t90857.1','wall-t90857.3',L(q[:k+1]),extra=U)
q=pts('wall-t004e8.1');k=q.index('723,979');print(q[k-3:]);setd('wall-t004e8.1',L(q[:k+1]));after('wall-t004e8.1','wall-t004e8.2',L(q[k:]),extra=U)
# F006, F007
q=pts('wall-t490b6.1');a,b=q.index('984,1039'),q.index('1005,1109')
q=q[:a+1]+['990,1050','994,1060','995,1072','994,1084','994,1094','997,1102','1002,1106']+q[b:]
k=q.index('1147,1119');n=q.index('1166,1131')
setd('wall-t490b6.1',L(q[:k]+['1147,1120']));after('wall-t490b6.1','wall-t490b6.5',L(['1157,1120']+q[n:]))
# layer of the visible cave sides
s=s.replace('id="wall-18" class="rm-s-trail" data-layer="walls-hidden"','id="wall-18" class="rm-s-trail" data-layer="walls"')
open(p,'w').write(s)
