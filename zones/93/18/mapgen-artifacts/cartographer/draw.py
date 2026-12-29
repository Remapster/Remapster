import re
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
west=P("858,896 857,909 860,918 868,926 874,932 881,935 905,935 921,934 926,938 928,944 928,957 925,967 924,978 920,985 919,996 920,1008 925,1017 926,1027 929,1040 928,1050 923,1065 922,1080 922,1090 915,1098 914,1118 912,1127 918,1133 935,1133 944,1136 952,1133 967,1133 976,1138 985,1145 987,1158 987,1170 1002,1187 1007,1190 1036,1190 1044,1196 1050,1204 1050,1225 1053,1237 1068,1253 1088,1254")
north=P("870,896 870,905 874,913 884,922 918,922 935,929 946,929 957,926 966,926 970,924 976,920 988,919 999,920 1005,924 1027,926 1033,929 1042,928 1049,924 1051,920 1050,908 1050,896")
east=P("1063,896 1062,910 1061,919 1055,936 1056,947 1058,958 1060,970 1064,976 1065,989 1063,999 1060,1005 1058,1027 1055,1034 1056,1042 1053,1048 1044,1055 1027,1058 1018,1058 1014,1060 1008,1064 1000,1065 986,1064 979,1060 957,1058 951,1055 941,1056 935,1060 933,1066 935,1080 935,1096 946,1104 953,1107 968,1107 977,1104 985,1107 1002,1106 1008,1113 1006,1120 1009,1126 1006,1131 1006,1141 1000,1146 998,1152 998,1166 1012,1178 1043,1179 1050,1185 1061,1194 1063,1200 1062,1229 1075,1241 1088,1242")
pill=dict(n=P("974,942 982,943 982,949 978,951 972,949"),e=P("1034,973 1041,973 1042,979 1040,983 1034,981"),w=P("944,1001 950,1003 950,1009 947,1012 942,1010"),c=P("1005,1002 1011,1002 1012,1007 1008,1010 1004,1008"),s=P("1005,1033 1012,1036 1011,1041 1007,1042 1001,1040"))
# shelf ledges; same shape on the four sides, turned about (992,992)
n=P("970,924 977,925 980,929 985,931 989,928 996,925 1005,924")
d=[(x-992,y-992) for x,y in n]
led=dict(n=n,e=[(992-y,992+x) for x,y in d],s=[(992-x,992-y) for x,y in d],w=[(992+y,992-x) for x,y in d])
# the wall runs through both ends of each ledge
def through(line,pts):
    for p in pts:
        if p in line: continue
        def dist(i):
            (ax,ay),(bx,by)=line[i],line[i+1];L=(bx-ax)**2+(by-ay)**2
            t=max(0,min(1,((p[0]-ax)*(bx-ax)+(p[1]-ay)*(by-ay))/L))
            return ((ax+t*(bx-ax)-p[0])**2+(ay+t*(by-ay)-p[1])**2)**.5
        i=min(range(len(line)-1),key=dist); print('through',p,round(dist(i),1)); line.insert(i+1,p)
through(north,[led['n'][0],led['n'][-1]])
through(east,[led[k][j] for k in 'es' for j in (0,-1)]); through(west,[led['w'][0],led['w'][-1]])
def D(p,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def area(p): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
floor=west+east[::-1]+north[::-1]
f=D(floor,True)
for p in pill.values(): f+=' '+D(p if area(p)*area(floor)<0 else p[::-1],True)
o=['<g id="hall" data-name="Mine hall">',f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{f}"/>']
for i,p in (('wall-tebf98',west),('wall-t904b9',north),('wall-taddbd',east)): o.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{D(p)}"/>')
for k,p in enumerate(pill.values(),1): o.append(f'<path id="wall-{k}" class="rm-s-wall" data-layer="walls" d="{D(p,True)}"/>')
for k,p in enumerate(led.values(),1): o.append(f'<path id="ledge-{k}" class="rm-s-wall" data-layer="walls" d="{D(p)}"/>')
o+=['</g>','<g id="passages" data-name="Passages">']
for i,s in ((2,"858,896 857,881 853,873 845,866 854,857 865,867 870,876 870,896"),(3,"1050,896 1050,864 1063,864 1063,896"),(4,"1088,1242 1120,1242 1120,1254 1088,1254")):
    o.append(f'<path id="floor-{i}" class="rm-f-floor_field" data-layer="context" d="{D(P(s),True)}"/>')
o.append('</g>')
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(o)+'\n</svg>'))
