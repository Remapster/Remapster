import re
P={}
def w(area,id,d,un=False,close=False):
    s='M'+' L'.join(d.split())+(' Z' if close else '')
    P.setdefault(area,[]).append(f'<path id="{id}" class="rm-s-wall" data-layer="walls"{" data-unreached=\"1\"" if un else ""} d="{s}"/>')
def f(area,id,d,holes=()):
    s='M'+' L'.join(d.split())+' Z'+''.join(' M'+' L'.join(h.split())+' Z' for h in holes)
    P.setdefault(area,[]).insert(0,f'<path id="{id}" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{s}"/>')
cn='618,1068 577,1109 520,1108 452,1110 423,1071 416,1066 416,987 452,944 492,943 578,945 618,986'
hn='618,986 650,986 700,991 743,988'
hs='743,1073 720,1068 684,1068 618,1068'
nw='743,988 745,946 785,903 826,903 868,908 946,906'
ne='946,906 966,902 994,902 1034,943'
e='1034,943 1034,983 1045,989 1076,989 1121,983'
drop='1121,983 1130,997 1130,1010 1124,1026 1124,1068 1118,1074'
es='1118,1074 1107,1069 1074,1072 1046,1079 1037,1094 1035,1107 996,1147'
s='996,1147 951,1153 868,1152 785,1153'
sw='785,1153 743,1111 743,1073'
bo='806,963 819,958 831,965 833,977 822,986 809,982'
ln='1121,983 1127,964 1121,945 1125,908 1154,908 1154,945 1150,976 1159,988 1201,994 1242,984 1266,964'
br='1266,964 1279,974 1287,990 1282,1012 1282,1040 1279,1070 1267,1108'
ls='1267,1108 1240,1074 1201,1073 1159,1082 1155,1111'
sc='1122,1111 1122,1187 1152,1187 1155,1111'
lw='1118,1074 1122,1092 1122,1111'
A,B,C='west-cave','arena','east-ledge'
w(A,'wall-te2c46',cn); w(A,'wall-t98467',hs); w(A,'wall-tb1976',hn)
w(A,'ledge-ta734b','577,1109 577,1070 616,1057 680,1057 684,1068')
w(B,'wall-t3a49a',nw); w(B,'wall-t1ec51',ne); w(B,'wall-tb01ab',e); w(B,'wall-t0deb8',s); w(B,'wall-tc7b6d',sw); w(B,'wall-1',es)
w(B,'ledge-t86df1',drop); w(B,'wall-tccc79',bo,close=True)
w(C,'wall-t86df1',ln,1); w(C,'wall-t4d6ce',ls,1); w(C,'wall-2',br,1); w(C,'wall-3',lw,1)
w(C,'ledge-1','1122,1111 1155,1111',1); w(C,'wall-tfa9ca',sc,1)
def ring(*a):
    r=[]
    for x in a:
        for p in x.split():
            if not r or r[-1]!=p:r.append(p)
    if r[0]==r[-1]:r.pop()
    return ' '.join(r)
f(A,'floor-1',ring('684,1068 680,1057 616,1057 577,1070 577,1109',' '.join(cn.split()[1:]),hn,'743,1073 720,1068'))
f(B,'floor-2',ring(nw,ne,e,drop,es,s,sw),[bo])
rev=lambda x:' '.join(x.split()[::-1])
f(C,'floor-3',ring(ln,br,ls,rev(sc),rev(lw),rev(drop)))
names={A:'West Cave',B:'Arena',C:'East Ledge'}
t=re.sub(r'<g id=.*</g>\n','',open('drawing.svg').read(),flags=re.S)
g='\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in P.items())
open('out/drawing.svg','w').write(t.replace('</svg>',g+'\n</svg>'))
